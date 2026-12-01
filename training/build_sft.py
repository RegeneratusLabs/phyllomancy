#!/usr/bin/env python3
"""Build the fine-tuning corpus from the manifest and the condition cards.

The target is the same constrained observation JSON the runtime asks for. The
prompt is byte-identical to `phyllomancy.vision._prompt`, so training and inference
cannot drift apart silently.
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from phyllomancy import kb
from phyllomancy.taxonomy import TAGS, normalize_crop
from phyllomancy.vision import _prompt

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "processed" / "manifest.jsonl"
OUT = ROOT / "training" / "data"

PATTERN_PRIORITY = [
    ("water_soaked", "water_soaked"),
    ("target_rings", "concentric_rings"),
    ("powdery_white", "powdery_coating"),
    ("downy_underside", "fuzzy_growth"),
    ("rust_pustules", "rust_pustules"),
    ("mosaic", "mosaic_mottle"),
    ("blotchy_mottle", "mosaic_mottle"),
    ("mining", "mining"),
    ("stippling", "stippling"),
    ("holes", "holes"),
    ("interveinal_chlorosis", "interveinal_chlorosis"),
    ("marginal_necrosis", "marginal_browning"),
    ("uniform_chlorosis", "uniform_paling"),
    ("necrotic_spots", "spots"),
    ("dark_spots", "spots"),
    ("curl_distortion", "distortion"),
    ("leaf_roll", "distortion"),
    ("galls", "distortion"),
    ("oedema", "distortion"),
    ("sunscald", "marginal_browning"),
]

SIGN_PRIORITY = [
    ("powdery_white", "powdery_coating"),
    ("downy_underside", "downy_growth"),
    ("rust_pustules", "rust_pustules"),
    ("sooty_mold", "sooty_mould"),
    ("honeydew", "honeydew"),
    ("webbing", "webbing"),
    ("visible_insects", "insects"),
    ("frass", "frass"),
    ("holes", "none"),
    ("oedema", "galls"),
    ("galls", "galls"),
]

CROP_BY_CONDITION = {
    "okra_yellow_vein_mosaic": "okra", "cotton_leaf_reddening": "cotton",
    "peach_bacterial_spot": "peach", "strawberry_leaf_scorch": "strawberry",
}


def target_for(cond, crop: str | None, source: str, shortlist: list[str]) -> dict:
    tags = cond.tags
    pattern = "none"
    for tag, p in PATTERN_PRIORITY:
        if tags.get(tag):
            pattern = p
            break
    signs = []
    for tag, s in SIGN_PRIORITY:
        if tags.get(tag) and s not in signs and s != "none":
            signs.append(s)
    if not signs:
        signs = ["none"]
    if tags.get("young_leaves_first") and not tags.get("old_leaves_first"):
        age = "young_leaves"
    elif tags.get("old_leaves_first"):
        age = "old_leaves"
    elif tags.get("bilateral_symmetry"):
        age = "mixed"
    else:
        age = "unknown"
    if tags.get("asymmetric"):
        asym = "patchy"
    elif tags.get("bilateral_symmetry"):
        asym = "symmetric"
    else:
        asym = "unknown"
    severity = "moderate"
    if any(tags.get(t) for t in ("wilting", "soft_rot", "dieback", "water_soaked")):
        severity = "severe"
    if cond.type == "healthy":
        severity = "mild"
    labels = [TAGS[t]["label"] for t in list(tags)[:3] if t in TAGS]
    description = "; ".join(labels)[:220] if labels else cond.summary[:220]
    confidence = {"plantvillage": 0.85, "mpld": 0.8, "khetleaf": 0.72, "digigreen": 0.65}.get(source, 0.7)
    cause = cond.name if cond.name in shortlist else (shortlist[0] if shortlist else "unknown")
    return {
        "crop": crop or "unknown",
        "affected_age": age,
        "pattern": pattern,
        "signs": signs[:3],
        "asymmetry": asym,
        "severity": severity,
        "description": description,
        "likely_cause": cause,
        "confidence": confidence,
    }


def pick_crop(row: dict, cond) -> str:
    if row.get("crops"):
        c = normalize_crop(row["crops"][0])
        if c:
            return c
    if cond.id in CROP_BY_CONDITION:
        return CROP_BY_CONDITION[cond.id]
    specific = [c for c in cond.crops if c != "*"]
    if specific:
        return specific[0]
    return "unknown"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-class", type=int, default=900)
    ap.add_argument("--val-per-class", type=int, default=120)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    random.seed(args.seed)
    conds = kb.load_conditions()
    buckets: dict[str, list[dict]] = defaultdict(list)
    for line in MANIFEST.open():
        row = json.loads(line)
        if row["condition"] not in conds:
            continue
        buckets[row["condition"]].append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    train, val = [], []
    for cid, rows in buckets.items():
        cond = conds[cid]
        cap = args.per_class
        if cid in ("healthy", "phosphorus_deficiency"):
            cap = min(cap, 500)
        # Honour the group-aware split that ingest.py computed. Rows never cross
        # it, so the same leaf cannot sit in both train and val. The test split
        # is never touched here: it is what eval_zeroshot.py measures against,
        # and training on it would turn the benchmark into a memory test.
        for split, out, limit in (("train", train, cap), ("val", val, args.val_per_class)):
            pool = [r for r in rows if r.get("split") == split]
            random.shuffle(pool)
            for seen, row in enumerate(pool[:limit]):
                crop = pick_crop(row, cond)
                # Keep the target cause inside the model's allowed enum.
                base = [conds[i].name for i in kb.SHORTLIST.get(crop, kb.GENERIC_SHORTLIST) if i in conds]
                shortlist = [cond.name] + [n for n in base if n != cond.name]
                shortlist = shortlist[:11]
                target = target_for(cond, crop, row["source"], shortlist)
                out.append({
                    "id": f"{cid}-{split}-{seen:05d}",
                    "image": row["image"],
                    "crop": crop,
                    "condition": cid,
                    "source": row["source"],
                    "prompt": _prompt(crop if crop != "unknown" else None, shortlist),
                    "response": json.dumps(target, ensure_ascii=False, separators=(",", ":")),
                })
    random.shuffle(train)
    random.shuffle(val)
    for name, rows in (("train", train), ("val", val)):
        path = OUT / f"{name}.jsonl"
        with path.open("w") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(name, len(rows), "->", path)
    print("classes:", len(buckets))
    print("top:", Counter(r["condition"] for r in train).most_common(10))


if __name__ == "__main__":
    main()
