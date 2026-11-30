"""Knowledge base loading, scoring and differential diagnosis.

The engine is deliberately deterministic. The vision model contributes
observations (tags); this module turns those observations plus the user's
answers into a ranked differential. Nothing here calls the network.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from .taxonomy import CROPS, NUTRIENTS, TAGS, TYPES, normalize_crop

ROOT = Path(__file__).resolve().parents[2]
KB_DIR = ROOT / "data" / "knowledge"
CONDITION_DIR = KB_DIR / "conditions"

# How much a single observation is worth. User-confirmed observations beat
# model guesses, and a test beats both.
EVIDENCE_WEIGHT = {"vision": 0.8, "user": 1.4, "test": 2.2}


@dataclass
class Condition:
    id: str
    name: str
    type: str
    crops: list[str]
    summary: str
    tags: dict[str, float]
    context: dict[str, float]
    confused_with: list[str] = field(default_factory=list)
    mineral: list[dict] = field(default_factory=list)
    confirm: list[str] = field(default_factory=list)
    actions: list[str] = field(default_factory=list)
    avoid: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    sci: str = ""
    nutrient: str | None = None

    @property
    def is_wildcard(self) -> bool:
        return "*" in self.crops


_BY_ID: dict[str, Condition] = {}


def _clean_tags(raw: dict) -> dict[str, float]:
    out = {}
    for k, v in (raw or {}).items():
        if k in TAGS and isinstance(v, (int, float)) and v:
            out[k] = float(v)
    return out


def load_conditions(path: Path | None = None) -> dict[str, Condition]:
    global _BY_ID
    if _BY_ID:
        return _BY_ID
    directory = path or CONDITION_DIR
    for f in sorted(directory.glob("*.json")):
        raw = json.loads(f.read_text())
        cid = raw.get("id") or f.stem
        cond = Condition(
            id=cid,
            name=raw.get("name", cid.replace("_", " ").title()),
            type=raw.get("type", "unknown"),
            crops=raw.get("crops") or ["*"],
            summary=raw.get("summary", ""),
            tags=_clean_tags(raw.get("tags", {})),
            context={k: float(v) for k, v in (raw.get("context") or {}).items() if v},
            confused_with=[x for x in (raw.get("confused_with") or []) if isinstance(x, str)],
            mineral=raw.get("mineral") or [],
            confirm=raw.get("confirm") or [],
            actions=raw.get("actions") or [],
            avoid=raw.get("avoid") or [],
            sources=raw.get("sources") or [],
            sci=raw.get("sci", ""),
            nutrient=raw.get("nutrient"),
        )
        _BY_ID[cid] = cond
    return _BY_ID


def get(cid: str) -> Condition | None:
    return load_conditions().get(cid)


def for_crop(crop: str | None) -> list[Condition]:
    conds = list(load_conditions().values())
    if not crop:
        return conds
    cid = normalize_crop(crop)
    if not cid:
        return conds
    return [c for c in conds if c.is_wildcard or cid in c.crops]


# --------------------------------------------------------------------------- #
# Scoring
# --------------------------------------------------------------------------- #


@dataclass
class Hypothesis:
    condition: Condition
    score: float
    confidence: float  # relative, 0-1
    matched: list[str]
    missing: list[str]
    evidence: str = "A"

    @property
    def name(self) -> str:
        return self.condition.name

    @property
    def type(self) -> str:
        return self.condition.type


@dataclass
class Differential:
    crop: str | None
    hypotheses: list[Hypothesis]
    observations: dict[str, list[str]]
    context: dict[str, str]
    tier: str = "A"

    @property
    def top(self) -> Hypothesis | None:
        return self.hypotheses[0] if self.hypotheses else None

    def by_id(self, cid: str) -> Hypothesis | None:
        for h in self.hypotheses:
            if h.condition.id == cid:
                return h
        return None


def _crop_prior(cond: Condition, crop: str | None) -> float:
    if not crop:
        return 0.0
    cid = normalize_crop(crop)
    if not cid:
        return 0.0
    if cid in cond.crops:
        return 2.5
    if cond.is_wildcard:
        return 0.35
    return -1.6


def _pattern_match(cond: Condition, observed: dict[str, float]) -> tuple[float, list[str], list[str]]:
    """Weighted evidence for observed tags, normalised by the condition's own
    tag mass so that a condition matching its two key signs beats one that
    matches five incidental ones."""
    if not cond.tags:
        return 0.0, [], []
    matched, missing = [], []
    hit = total = 0.0
    for tag, weight in cond.tags.items():
        total += weight
        got = observed.get(tag, 0.0)
        if got:
            hit += weight * min(1.0, got)
            matched.append(tag)
        else:
            missing.append(tag)
    if not total:
        return 0.0, matched, missing
    coverage = hit / total
    # 55% absolute evidence + 45% coverage of the condition's signature.
    return hit * (0.55 + 0.45 * coverage), matched, missing


def score(
    crop: str | None,
    observations: dict[str, float],
    context: dict[str, str] | None = None,
    vision_candidate: str | None = None,
    max_results: int = 6,
    tier: str = "A",
) -> Differential:
    load_conditions()
    context = context or {}
    cid = normalize_crop(crop) if crop else None
    pool = for_crop(cid)
    scored: list[Hypothesis] = []

    for cond in pool:
        pattern, matched, missing = _pattern_match(cond, observations)
        ctx = sum(w for k, w in cond.context.items() if k in context)
        prior = _crop_prior(cond, cid)
        bonus = 0.0
        if vision_candidate:
            key = vision_candidate.strip().lower()
            if key == cond.id or key == cond.name.lower() or key in cond.name.lower():
                bonus += 3.0
        raw = pattern + ctx + prior + bonus
        # A category with none of its signature evidence should not lead.
        if cond.type == "nutrient" and not any(
            t in observations for t in ("interveinal_chlorosis", "marginal_necrosis", "uniform_chlorosis", "purple_tint")
        ):
            raw *= 0.45
        if cond.type == "pest" and not any(
            t in observations for t in ("visible_insects", "webbing", "stippling", "mining", "holes", "frass", "honeydew", "sooty_mold", "silvering")
        ):
            raw *= 0.55
        if cond.type == "viral" and not any(t in observations for t in ("mosaic", "blotchy_mottle")):
            raw *= 0.5
        if raw <= 0:
            continue
        scored.append(Hypothesis(cond, raw, 0.0, matched, missing, tier))

    scored.sort(key=lambda h: h.score, reverse=True)
    # Relative confidence via softmax over the top candidates. This is a
    # ranking aid, not a calibrated posterior.
    top = scored[:max_results]
    if top:
        mx = top[0].score
        temps = 5.0
        exps = [math.exp((h.score - mx) / temps) for h in top]
        z = sum(exps)
        for h, e in zip(top, exps):
            h.confidence = e / z
    return Differential(crop=cid, hypotheses=top, observations={}, context=context, tier=tier)


# --------------------------------------------------------------------------- #
# Observation assembly
# --------------------------------------------------------------------------- #


def observations_from_vision(obs: dict | None) -> tuple[dict[str, float], dict[str, str]]:
    """Convert a validated vision observation into tag evidence + context."""
    from .taxonomy import PATTERN_TAGS, SIGN_TAGS

    out: dict[str, float] = {}
    ctx: dict[str, str] = {}
    if not obs:
        return out, ctx
    pattern = obs.get("pattern")
    for tag in PATTERN_TAGS.get(pattern or "", []):
        out[tag] = max(out.get(tag, 0), 1.0)
    for sign in obs.get("signs") or []:
        for tag in SIGN_TAGS.get(sign, []):
            # A 1B model's free-form "signs" are the least reliable output;
            # keep them as weak corroboration, not as a diagnosis driver.
            out[tag] = max(out.get(tag, 0), 0.55)
    age = obs.get("affected_age")
    if age == "old_leaves":
        out["old_leaves_first"] = 1.0
    elif age == "young_leaves":
        out["young_leaves_first"] = 1.0
    if obs.get("asymmetry") == "symmetric":
        out["bilateral_symmetry"] = 1.0
    elif obs.get("asymmetry") == "patchy":
        out["asymmetric"] = 1.0
    if obs.get("visible_insects"):
        out["visible_insects"] = 1.0
    return out, ctx


def observations_from_answers(answers: dict) -> tuple[dict[str, float], dict[str, str], str]:
    """Map the questionnaire to tag evidence and context.

    Returns (tags, context, tier). Tier rises when the user supplies a
    measurement rather than an impression.
    """
    out: dict[str, float] = {}
    ctx: dict[str, str] = {}
    tier = "A"

    age = (answers.get("leaf_age") or "").strip()
    if age == "old":
        out["old_leaves_first"] = 1.0
    elif age == "young":
        out["young_leaves_first"] = 1.0

    pattern = (answers.get("pattern") or "").strip()
    pattern_map = {
        "interveinal": ["interveinal_chlorosis"],
        "uniform": ["uniform_chlorosis"],
        "marginal": ["marginal_necrosis"],
        "spots": ["necrotic_spots", "dark_spots"],
        "rings": ["necrotic_spots", "target_rings"],
        "powdery": ["powdery_white"],
        "downy": ["downy_underside"],
        "water_soaked": ["water_soaked"],
        "mosaic": ["mosaic", "blotchy_mottle"],
        "distortion": ["curl_distortion", "leaf_roll"],
        "stippling": ["stippling", "bronzing"],
        "mining": ["mining"],
        "holes": ["holes"],
        "webbing": ["webbing"],
        "none": [],
    }
    for tag in pattern_map.get(pattern, []):
        out[tag] = max(out.get(tag, 0), 1.0)

    signs = answers.get("signs") or []
    if isinstance(signs, str):
        signs = [signs]
    sign_map = {
        "powdery": ["powdery_white"],
        "fuzz_under": ["downy_underside"],
        "rust": ["rust_pustules"],
        "sooty": ["sooty_mold"],
        "sticky": ["honeydew"],
        "webbing": ["webbing"],
        "insects": ["visible_insects"],
        "frass": ["frass"],
        "holes": ["holes"],
        "silver": ["silvering"],
        "galls": ["galls"],
        "corky": ["oedema"],
    }
    for s in signs:
        for tag in sign_map.get(s, []):
            out[tag] = max(out.get(tag, 0), 1.0)

    dist = (answers.get("distribution") or "").strip()
    if dist == "uniform":
        out["bilateral_symmetry"] = 1.0
        ctx["uniform"] = "uniform"
    elif dist == "patchy":
        out["asymmetric"] = 1.0
        ctx["patchy"] = "patchy"
    elif dist == "edge":
        ctx["edge"] = "edge"
    elif dist == "low_spot":
        ctx["waterlogged"] = "low_spot"

    weather = (answers.get("weather") or "").strip()
    if weather:
        ctx[weather] = weather

    soil = (answers.get("soil") or "").strip()
    if soil and soil != "unknown":
        ctx[soil] = soil

    management = answers.get("management") or []
    if isinstance(management, str):
        management = [management]
    for m in management:
        if m and m != "unknown":
            ctx[m] = m

    # Measurements raise the evidence tier.
    if answers.get("soil_test") or answers.get("ec_ph") or answers.get("hand_lens"):
        tier = "B"
    if answers.get("lab_test"):
        tier = "C"
    return out, ctx, tier


# --------------------------------------------------------------------------- #
# Mineral analysis
# --------------------------------------------------------------------------- #

LOCKOUT_RULES = [
    ("high_ph", ["Fe", "Mn", "Zn", "B"], "High pH locks up iron, manganese, zinc and boron."),
    ("low_ph", ["Mo", "Ca", "Mg"], "Acid soil reduces molybdenum availability and can limit calcium and magnesium."),
    ("waterlogged", ["Fe", "Mn", "N"], "Saturated soil blocks nitrogen uptake and can induce iron deficiency or manganese toxicity."),
    ("saline", ["K", "Ca"], "High sodium competes with potassium and calcium uptake."),
    ("low_om", ["N", "S", "B"], "Low organic matter reduces nitrogen, sulfur and boron supply."),
    ("compacted", ["N", "K"], "Compaction limits root exploration for nitrogen and potassium."),
    ("high_n", ["Mg", "K", "Ca"], "Excess nitrogen can antagonise magnesium, potassium and calcium."),
    ("drought", ["K", "Ca", "B"], "Dry soil limits potassium, calcium and boron delivery."),
]


def mineral_analysis(diff: Differential) -> dict:
    """Aggregate mineral links from the leading hypotheses and the context.

    A link only becomes a headline when at least one source grades it M or S.
    Otherwise it is returned as a weak/indirect signal, which is what a photo
    alone can honestly support.
    """
    grade_value = {"S": 4, "M": 3, "L": 2, "A": 1, "": 1}
    nutrients: dict[str, dict] = {}
    for rank, h in enumerate(diff.hypotheses[:4]):
        weight = max(0.15, h.confidence) * (1.0 if rank == 0 else 0.5)
        for link in h.condition.mineral:
            n = link.get("nutrient")
            if n not in NUTRIENTS:
                continue
            item = nutrients.setdefault(n, {"nutrient": n, "links": [], "weight": 0.0, "best": 0})
            item["weight"] += weight
            item["best"] = max(item["best"], grade_value.get(str(link.get("grade") or "").upper(), 1))
            rel = link.get("relation", "")
            if rel and rel not in [x["relation"] for x in item["links"]]:
                item["links"].append({"relation": rel, "grade": link.get("grade", ""), "condition": h.condition.name})
    for key, ns, why in LOCKOUT_RULES:
        if key in diff.context:
            for n in ns:
                item = nutrients.setdefault(n, {"nutrient": n, "links": [], "weight": 0.0, "best": 0})
                item["weight"] += 0.35
                item["best"] = max(item["best"], 2)
                if why not in [x["relation"] for x in item["links"]]:
                    item["links"].append({"relation": why, "grade": "M", "condition": "site condition"})

    ordered = sorted(nutrients.values(), key=lambda x: (x["best"], x["weight"]), reverse=True)
    for item in ordered:
        info = NUTRIENTS[item["nutrient"]]
        item.update({"name": info["name"], "role": info["role"], "test": info["test"], "mobile": info["mobile"]})
        item["weight"] = round(item["weight"], 2)
    strong = [x for x in ordered if x["best"] >= 3]
    weak = [x for x in ordered if x["best"] < 3]
    return {
        "nutrients": strong[:3],
        "weak": weak[:4],
        "top": strong[0] if strong else (weak[0] if weak else None),
        "has_strong": bool(strong),
    }


# --------------------------------------------------------------------------- #
# Report assembly
# --------------------------------------------------------------------------- #


CONFIDENCE_LABEL = [
    (0.55, "Strong lead"),
    (0.30, "Moderate lead"),
    (0.12, "Possible"),
    (0.0, "Low confidence"),
]


def confidence_label(p: float) -> str:
    for threshold, label in CONFIDENCE_LABEL:
        if p >= threshold:
            return label
    return "Low confidence"


def build_differential(
    crop: str | None,
    vision: dict | None,
    answers: dict,
    max_results: int = 6,
) -> tuple[Differential, dict]:
    vtags, _ = observations_from_vision(vision)
    atags, ctx, tier = observations_from_answers(answers)
    # User answers override / reinforce the model's tags.
    combined = dict(vtags)
    for k, v in atags.items():
        combined[k] = max(combined.get(k, 0.0), v * 1.6)
    diff = score(
        crop=crop,
        observations=combined,
        context=ctx,
        vision_candidate=(vision or {}).get("likely_cause"),
        max_results=max_results,
        tier=tier,
    )
    diff.observations = {
        "from_photo": sorted(vtags),
        "from_you": sorted(atags),
    }
    diff.context = ctx
    return diff, {"vision_tags": vtags, "answer_tags": atags, "tier": tier}


def report_payload(crop: str | None, vision: dict | None, answers: dict) -> dict:
    diff, meta = build_differential(crop, vision, answers)
    minerals = mineral_analysis(diff)
    top = diff.top

    # Union of confirmations and safe-anyway actions, prioritising the top two.
    confirm: list[str] = []
    actions: list[str] = []
    avoid: list[str] = []
    for h in diff.hypotheses[:3]:
        for c in h.condition.confirm:
            if c not in confirm:
                confirm.append(c)
        for a in h.condition.actions:
            if a not in actions:
                actions.append(a)
        for a in h.condition.avoid:
            if a not in avoid:
                avoid.append(a)

    # A safe-anyway action is correct under almost every hypothesis.
    safe_anyway = [
        "Remove and bin badly affected leaves or fruit; do not compost diseased material.",
        "Improve airflow and stop overhead irrigation while you confirm the cause.",
        "Check the underside of a few leaves with a hand lens before spraying anything.",
    ]

    hard_blocks = []
    if any(n["nutrient"] in {"B", "Cu", "Mo"} for n in minerals["nutrients"][:2]):
        hard_blocks.append(
            "Do not apply boron, copper or molybdenum without a soil or tissue test. "
            "These three have the worst harm-to-benefit ratio when guessed."
        )

    sources: list[str] = []
    for h in diff.hypotheses[:3]:
        for s in h.condition.sources:
            if s not in sources:
                sources.append(s)

    return {
        "crop": diff.crop,
        "tier": diff.tier,
        "observations": meta,
        "context": diff.context,
        "hypotheses": [
            {
                "id": h.condition.id,
                "name": h.condition.name,
                "sci": h.condition.sci,
                "type": h.condition.type,
                "type_label": TYPES.get(h.condition.type, h.condition.type),
                "summary": h.condition.summary,
                "confidence": round(h.confidence, 3),
                "confidence_label": confidence_label(h.confidence),
                "matched": [TAGS[t]["label"] for t in h.matched if t in TAGS],
                "missing": [TAGS[t]["label"] for t in h.missing if t in TAGS][:4],
                "nutrient": h.condition.nutrient,
            }
            for h in diff.hypotheses
        ],
        "minerals": minerals,
        "confirm": confirm[:6],
        "actions": actions[:8],
        "avoid": avoid[:6],
        "safe_anyway": safe_anyway,
        "hard_blocks": hard_blocks,
        "sources": sources[:6],
        "tier_note": {
            "A": "Photo and description only. This is a ranked differential, not a confirmed diagnosis.",
            "B": "You supplied a field measurement or hand-lens observation. Confidence is higher, but a lab test may still be needed.",
            "C": "A laboratory or tissue test was supplied. Treat this as confirmatory within the limits of that test.",
        }[diff.tier],
    }


# A shortlist is what the 1B model is allowed to choose from. Ten names fit a
# single grammar and keep the choice meaningful. Conditions that are not in the
# shortlist still compete in the deterministic ranking.
SHORTLIST: dict[str, list[str]] = {
    "tomato": ["late_blight", "early_blight", "septoria_leaf_spot", "bacterial_spot", "leaf_mold", "tylcv", "fusarium_wilt", "spider_mites", "magnesium_deficiency", "calcium_deficiency"],
    "potato": ["late_blight", "early_blight", "potato_leafroll", "colorado_potato_beetle", "aphids", "nitrogen_deficiency", "potassium_deficiency", "healthy"],
    "pepper": ["bacterial_spot", "phytophthora_blight", "powdery_mildew", "thrips", "aphids", "calcium_deficiency", "magnesium_deficiency", "healthy"],
    "apple": ["apple_scab", "apple_black_rot", "cedar_apple_rust", "fire_blight", "powdery_mildew", "aphids", "scale_insects", "calcium_deficiency", "healthy"],
    "grape": ["grape_powdery_mildew", "grape_downy_mildew", "botrytis", "grape_black_rot", "rust_generic", "spider_mites", "potassium_deficiency", "magnesium_deficiency", "healthy"],
    "citrus": ["citrus_hlb", "citrus_greasy_spot", "citrus_canker", "scale_insects", "spider_mites", "zinc_deficiency", "magnesium_deficiency", "iron_deficiency", "manganese_deficiency", "healthy"],
    "corn": ["gray_leaf_spot", "northern_corn_leaf_blight", "common_rust", "tar_spot", "fall_armyworm", "aphids", "nitrogen_deficiency", "potassium_deficiency", "phosphorus_deficiency", "healthy"],
    "wheat": ["wheat_stripe_rust", "fusarium_head_blight", "powdery_mildew", "aphids", "nitrogen_deficiency", "potassium_deficiency", "healthy"],
    "rice": ["rice_blast", "sheath_blight", "bacterial_leaf_blight", "rice_brown_spot", "nitrogen_deficiency", "potassium_deficiency", "healthy"],
    "soybean": ["soybean_rust", "frogeye_leaf_spot", "sudden_death_syndrome", "bacterial_blight_soy", "potassium_deficiency", "spider_mites", "healthy"],
    "cassava": ["cassava_mosaic", "cassava_brown_streak", "cassava_bacterial_blight", "cassava_green_mite", "nitrogen_deficiency", "healthy"],
    "strawberry": ["botrytis", "strawberry_powdery_mildew", "anthracnose", "spider_mites", "aphids", "calcium_deficiency", "healthy"],
    "lettuce": ["lettuce_downy_mildew", "lettuce_tipburn", "botrytis", "aphids", "slugs_snails", "calcium_deficiency", "nitrogen_deficiency", "healthy"],
    "brassica": ["black_rot_brassica", "clubroot", "downy_mildew", "flea_beetle", "caterpillars", "boron_deficiency", "nitrogen_deficiency", "healthy"],
    "cucumber": ["powdery_mildew", "downy_mildew", "bacterial_wilt_cucurbit", "spider_mites", "aphids", "thrips", "calcium_deficiency", "potassium_deficiency", "healthy"],
    "squash": ["powdery_mildew", "downy_mildew", "bacterial_wilt_cucurbit", "spider_mites", "aphids", "thrips", "calcium_deficiency", "potassium_deficiency", "healthy"],
    "eggplant": ["early_blight", "bacterial_spot", "spider_mites", "aphids", "flea_beetle", "calcium_deficiency", "nitrogen_deficiency", "healthy"],
    "bean": ["anthracnose", "rust_generic", "bacterial_spot", "spider_mites", "aphids", "nitrogen_deficiency", "potassium_deficiency", "healthy"],
    "okra": ["okra_yellow_vein_mosaic", "aphids", "thrips", "spider_mites", "alternaria_leaf_spot", "potassium_deficiency", "healthy"],
    "cotton": ["alternaria_leaf_spot", "aphids", "thrips", "spider_mites", "potassium_deficiency", "magnesium_deficiency", "healthy"],
    "coffee": ["coffee_leaf_rust", "scale_insects", "spider_mites", "nitrogen_deficiency", "potassium_deficiency", "healthy"],
    "tea": ["tea_blister_blight", "thrips", "spider_mites", "potassium_deficiency", "healthy"],
    "banana": ["fusarium_wilt", "banana_black_sigatoka", "aphids", "potassium_deficiency", "magnesium_deficiency", "healthy"],
    "mango": ["anthracnose", "mango_hopper", "powdery_mildew", "potassium_deficiency", "healthy"],
}

GENERIC_SHORTLIST = [
    "powdery_mildew", "downy_mildew", "rust_generic", "aphids", "spider_mites", "thrips",
    "nitrogen_deficiency", "potassium_deficiency", "magnesium_deficiency", "healthy",
]


def shortlist_for(crop: str | None) -> list[str]:
    load_conditions()
    cid = normalize_crop(crop) if crop else None
    ids = SHORTLIST.get(cid or "", GENERIC_SHORTLIST)
    names = [load_conditions()[i].name for i in ids if i in load_conditions()]
    # Always leave the model a "none of these" option in the schema.
    return names[:11]
