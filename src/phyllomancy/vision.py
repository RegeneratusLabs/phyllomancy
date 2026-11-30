"""Local vision inference through llama.cpp's OpenAI-compatible server.

The server owns the model; this module owns lifecycle, the constrained JSON
schema, and the small amount of repair needed when a 1B model colours outside
the lines. No network access is used beyond 127.0.0.1.
"""

from __future__ import annotations

import base64
import json
import os
import re
import socket
import subprocess
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from .taxonomy import VISION_AGES, VISION_PATTERNS, VISION_SIGNS, normalize_crop

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MODEL = ROOT / "models" / "minicpm-v-4.7-1b" / "MiniCPM-V-4_7-1B-Q4_K_M.gguf"
DEFAULT_MMPROJ = ROOT / "models" / "minicpm-v-4.7-1b" / "mmproj-model-f16.gguf"
DEFAULT_SERVER = ROOT / "bin" / "llama.cpp" / "llama-server"
LOG_DIR = ROOT / "data" / "logs"


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_health(url: str, timeout: float = 120.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url + "/health", timeout=2) as r:
                body = json.loads(r.read())
                if body.get("status") in {"ok", "healthy"}:
                    return True
        except Exception:
            time.sleep(0.5)
    return False


@dataclass
class ServerHandle:
    url: str
    proc: subprocess.Popen | None = None
    owned: bool = False

    def stop(self) -> None:
        if self.proc and self.owned and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.proc.kill()


@dataclass
class Observation:
    crop: str | None = None
    affected_age: str = "unknown"
    pattern: str = "none"
    signs: list[str] = field(default_factory=list)
    asymmetry: str = "unknown"
    severity: str = "moderate"
    description: str = ""
    likely_cause: str = ""
    confidence: float = 0.0
    raw: dict = field(default_factory=dict)
    error: str | None = None

    def as_dict(self) -> dict:
        return {
            "crop": self.crop,
            "affected_age": self.affected_age,
            "pattern": self.pattern,
            "signs": self.signs,
            "asymmetry": self.asymmetry,
            "severity": self.severity,
            "description": self.description,
            "likely_cause": self.likely_cause,
            "confidence": self.confidence,
            "error": self.error,
        }


class VisionClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8099", timeout: float = 300.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def healthy(self) -> bool:
        try:
            with urllib.request.urlopen(self.base_url + "/health", timeout=3) as r:
                return json.loads(r.read()).get("status") in {"ok", "healthy"}
        except Exception:
            return False

    def analyze(
        self,
        image: str | Path | bytes,
        crop: str | None = None,
        shortlist: list[str] | None = None,
        max_tokens: int = 260,
    ) -> Observation:
        if isinstance(image, (str, Path)):
            data = Path(image).read_bytes()
        else:
            data = image
        b64 = base64.b64encode(data).decode()
        schema = _schema(shortlist)
        prompt = _prompt(crop, shortlist)
        body = {
            "model": "minicpm-v",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + b64}},
                        {"type": "text", "text": prompt},
                    ],
                }
            ],
            "max_tokens": max_tokens,
            "temperature": 0.0,
            "top_k": 1,
            "stream": False,
            "response_format": {
                "type": "json_schema",
                "json_schema": {"name": "leaf_observation", "strict": True, "schema": schema},
            },
        }
        req = urllib.request.Request(
            self.base_url + "/v1/chat/completions",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                payload = json.loads(r.read())
            content = payload["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            return Observation(error=f"inference HTTP {e.code}: {e.read()[:300].decode(errors='replace')}")
        except Exception as e:  # timeout, connection, malformed
            return Observation(error=f"inference failed: {e}")
        return parse_observation(content, crop)

    def chat(self, messages: list[dict], max_tokens: int = 400) -> str:
        body = {"model": "minicpm-v", "messages": messages, "max_tokens": max_tokens, "temperature": 0.2, "stream": False}
        req = urllib.request.Request(
            self.base_url + "/v1/chat/completions",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"]


def _schema(shortlist: list[str] | None) -> dict:
    patterns = list(VISION_PATTERNS)
    signs = list(VISION_SIGNS)
    cause_schema: dict = {"type": "string"}
    if shortlist:
        cause_schema["enum"] = shortlist + ["unknown"]
    else:
        cause_schema["maxLength"] = 80
    return {
        "type": "object",
        "properties": {
            "crop": {"type": "string", "maxLength": 40},
            "affected_age": {"type": "string", "enum": list(VISION_AGES)},
            "pattern": {"type": "string", "enum": patterns},
            "signs": {
                "type": "array",
                "items": {"type": "string", "enum": signs},
                "minItems": 1,
                "maxItems": 4,
            },
            "asymmetry": {"type": "string", "enum": ["symmetric", "patchy", "unknown"]},
            "severity": {"type": "string", "enum": ["mild", "moderate", "severe"]},
            "description": {"type": "string", "maxLength": 240},
            "likely_cause": cause_schema,
            "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        },
        "required": [
            "crop",
            "affected_age",
            "pattern",
            "signs",
            "asymmetry",
            "severity",
            "description",
            "likely_cause",
            "confidence",
        ],
        "additionalProperties": False,
    }


def _prompt(crop: str | None, shortlist: list[str] | None) -> str:
    lines = [
        "You are a careful plant pathologist looking at one leaf photograph.",
        "Report only what is visible. If the photo is unclear, say so with low confidence.",
        "",
        "Diagnostic rules:",
        "- Symmetrical yellowing on many leaves suggests a nutrient or root problem; patchy, one-sided or scattered damage suggests a pest or pathogen.",
        "- White powder on the upper surface = powdery mildew. Grey/purple fuzz underneath = downy mildew or leaf mould.",
        "- Orange/brown pustules that rub off = rust. Corky blisters with no spores = oedema.",
        "- Fine stippling plus webbing = spider mites. Silvery scarring plus black flecks = thrips. Honeydew and sooty mould = aphids, whitefly or scale.",
        "- Concentric rings in brown spots = Alternaria-type leaf spot. Water-soaked greasy lesions = bacterial or Phytophthora.",
        "- Old leaves affected first = mobile nutrient (N, P, K, Mg). Young leaves affected first = immobile nutrient (Ca, Fe, Mn, Zn, B, S).",
    ]
    if crop:
        c = normalize_crop(crop) or crop
        lines.append(f"\nCrop: {c}.")
    else:
        lines.append("\nCrop: unknown; infer it if the leaf is distinctive.")
    if shortlist:
        lines.append("Candidate causes on this crop: " + "; ".join(shortlist) + ". Choose the best fit or 'unknown'.")
    lines.append("\nReturn only the JSON object required by the schema.")
    return "\n".join(lines)


def parse_observation(content: str, crop_hint: str | None = None) -> Observation:
    text = content.strip()
    # Strip a thinking block if the embedded template ever enables it.
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    text = re.sub(r"^```(?:json)?|```$", "", text, flags=re.M).strip()
    start, end = text.find("{"), text.rfind("}")
    if start >= 0 and end > start:
        text = text[start : end + 1]
    try:
        raw = json.loads(text)
    except Exception:
        return Observation(error="model did not return valid JSON", raw={"content": content[:400]})

    def one_of(value, allowed, default):
        return value if value in allowed else default

    signs = [s for s in (raw.get("signs") or []) if s in VISION_SIGNS][:4] or ["none"]
    obs = Observation(
        crop=normalize_crop(raw.get("crop")) or (normalize_crop(crop_hint) if crop_hint else None),
        affected_age=one_of(raw.get("affected_age"), VISION_AGES, "unknown"),
        pattern=one_of(raw.get("pattern"), VISION_PATTERNS, "none"),
        signs=signs,
        asymmetry=one_of(raw.get("asymmetry"), {"symmetric", "patchy", "unknown"}, "unknown"),
        severity=one_of(raw.get("severity"), {"mild", "moderate", "severe"}, "moderate"),
        description=str(raw.get("description") or "")[:240],
        likely_cause=str(raw.get("likely_cause") or ""),
        confidence=float(raw.get("confidence") or 0.0),
        raw=raw,
    )
    obs.confidence = min(1.0, max(0.0, obs.confidence))
    return obs


# --------------------------------------------------------------------------- #
# Server lifecycle
# --------------------------------------------------------------------------- #


def ensure_server(
    model: Path = DEFAULT_MODEL,
    mmproj: Path = DEFAULT_MMPROJ,
    binary: Path = DEFAULT_SERVER,
    port: int | None = None,
    threads: int | None = None,
    ctx: int = 4096,
    image_max_tokens: int = 256,
    startup_timeout: float = 180.0,
) -> ServerHandle:
    """Start a local llama-server if one is not already running.

    The caller owns the handle and should call stop() on shutdown.
    """
    port = port or _free_port()
    url = f"http://127.0.0.1:{port}"
    if not binary.exists():
        raise FileNotFoundError(f"llama-server not found at {binary}")
    if not model.exists():
        raise FileNotFoundError(f"model not found at {model}")
    if not mmproj.exists():
        raise FileNotFoundError(f"mmproj not found at {mmproj}")
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log = (LOG_DIR / "llama-server.log").open("ab")
    cmd = [
        str(binary),
        "-m", str(model),
        "--mmproj", str(mmproj),
        "--host", "127.0.0.1",
        "--port", str(port),
        "--no-webui",
        "-c", str(ctx),
        "-t", str(threads or max(2, (os.cpu_count() or 4) - 1)),
        "--image-max-tokens", str(image_max_tokens),
    ]
    proc = subprocess.Popen(cmd, stdout=log, stderr=log, cwd=str(ROOT))
    if not _wait_health(url, startup_timeout):
        proc.terminate()
        raise RuntimeError(f"llama-server did not become healthy; see {LOG_DIR / 'llama-server.log'}")
    return ServerHandle(url=url, proc=proc, owned=True)


def find_running(ports: list[int] | None = None) -> str | None:
    for p in ports or [8099]:
        url = f"http://127.0.0.1:{p}"
        try:
            with urllib.request.urlopen(url + "/health", timeout=1) as r:
                if json.loads(r.read()).get("status") in {"ok", "healthy"}:
                    return url
        except Exception:
            continue
    return None
