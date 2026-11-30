"""High-level diagnosis service shared by the CLI and the web app."""

from __future__ import annotations

import io
import json
import time
import uuid
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageFilter, ImageStat

from . import kb
from .report import render_markdown
from .taxonomy import crop_name
from .vision import Observation, VisionClient

ROOT = Path(__file__).resolve().parents[2]
CASE_DIR = ROOT / "data" / "cases"


def image_quality(data: bytes) -> dict:
    try:
        im = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception as e:
        return {"ok": False, "issue": f"Could not read the image: {e}"}
    w, h = im.size
    small = max(w, h) < 480
    gray = im.convert("L")
    stat = ImageStat.Stat(gray)
    brightness = stat.mean[0]
    contrast = stat.stddev[0]
    edges = gray.filter(ImageFilter.FIND_EDGES)
    sharpness = ImageStat.Stat(edges).stddev[0]
    issues = []
    if small:
        issues.append("Low resolution — a close-up of at least 800 px helps.")
    if brightness < 55:
        issues.append("The photo is dark; shoot in diffuse daylight.")
    elif brightness > 215:
        issues.append("The photo is overexposed; avoid direct flash.")
    if sharpness < 12:
        issues.append("The photo looks soft; steady the camera and refocus.")
    if contrast < 18:
        issues.append("Low contrast; the leaf may be too far away.")
    return {
        "ok": not issues,
        "width": w,
        "height": h,
        "brightness": round(brightness, 1),
        "contrast": round(contrast, 1),
        "sharpness": round(sharpness, 1),
        "issues": issues,
    }


@dataclass
class Service:
    client: VisionClient | None = None
    save_cases: bool = True

    def analyze(
        self,
        image: bytes,
        crop: str | None = None,
        answers: dict | None = None,
        filename: str | None = None,
    ) -> dict:
        answers = answers or {}
        started = time.time()
        quality = image_quality(image)
        shortlist = kb.shortlist_for(crop)
        vision: Observation | None = None
        if self.client is not None:
            vision = self.client.analyze(image, crop=crop, shortlist=shortlist)
        effective_crop = crop
        if not effective_crop and vision and vision.crop:
            effective_crop = vision.crop
        payload = kb.report_payload(effective_crop, vision.as_dict() if vision else None, answers)
        payload["crop_name"] = crop_name(effective_crop)
        payload["image"] = quality
        payload["filename"] = filename
        payload["elapsed_s"] = round(time.time() - started, 1)
        payload["vision"] = vision.as_dict() if vision else None
        payload["model"] = "MiniCPM-V 4.7 1B (Q4_K_M, llama.cpp)" if self.client else "no model (questionnaire only)"
        payload["shortlist"] = shortlist
        payload["markdown"] = render_markdown(payload, filename)
        if self.save_cases:
            self._save(payload, image)
        return payload

    def _save(self, payload: dict, image: bytes) -> None:
        try:
            CASE_DIR.mkdir(parents=True, exist_ok=True)
            case_id = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
            (CASE_DIR / f"{case_id}.jpg").write_bytes(image)
            payload["case_id"] = case_id
            (CASE_DIR / f"{case_id}.json").write_text(json.dumps(payload, indent=1))
        except Exception:
            pass

    def followup(self, payload: dict, question: str) -> str:
        """Ground a follow-up question in the case and the curated notes.

        The local model writes the answer; the retrieved notes are supplied as
        context and the prompt forbids inventing rates or products.
        """
        if self.client is None:
            return "The language model is not running, so follow-up chat is unavailable. The report above is still complete."
        context = _notes_context(question)
        sys = (
            "You are a careful organic horticulture adviser. Answer only from the case report and the reference notes. "
            "Do not invent application rates, product names, or jurisdiction rules. If the notes do not cover it, say so. "
            "Keep the answer under 180 words and separate observation, inference and recommendation."
        )
        case = json.dumps(
            {
                "crop": payload.get("crop_name"),
                "top": (payload.get("hypotheses") or [{}])[0].get("name"),
                "differential": [h["name"] for h in payload.get("hypotheses", [])[:4]],
                "minerals": [n["name"] for n in payload.get("minerals", {}).get("nutrients", [])[:3]],
                "actions": payload.get("actions", [])[:5],
                "confirm": payload.get("confirm", [])[:4],
            },
            indent=1,
        )
        user = f"CASE\n{case}\n\nREFERENCE NOTES\n{context}\n\nQUESTION\n{question}"
        try:
            return self.client.chat([{"role": "system", "content": sys}, {"role": "user", "content": user}], max_tokens=320)
        except Exception as e:
            return f"The model could not answer ({e}). Try the report sections above."


_NOTES: list[dict] | None = None


def _load_notes() -> list[dict]:
    global _NOTES
    if _NOTES is None:
        path = ROOT / "data" / "knowledge" / "reference_notes.json"
        try:
            _NOTES = json.loads(path.read_text())
        except Exception:
            _NOTES = []
    return _NOTES


def _notes_context(question: str, limit: int = 4) -> str:
    """Tiny keyword retriever over the 119 curated notes. Good enough for 119
    records and has no model or index dependency."""
    import re

    notes = _load_notes()
    q = set(re.findall(r"[a-z]{3,}", question.lower()))
    scored = []
    for n in notes:
        text = " ".join(
            str(n.get(k) or "")
            for k in ("title", "observation", "inference", "recommendation", "chunk", "contraindications")
        ).lower()
        score = sum(1 for w in q if w in text)
        if score:
            scored.append((score, n))
    scored.sort(key=lambda x: x[0], reverse=True)
    out = []
    for _, n in scored[:limit]:
        out.append(
            f"- {n.get('title')} (grade {n.get('evidence_grade')}): {str(n.get('inference') or n.get('recommendation') or '')[:400]}"
        )
    return "\n".join(out) if out else "(no matching notes; say that the reference base does not cover this)"
