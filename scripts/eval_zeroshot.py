#!/usr/bin/env python3
"""Zero-shot evaluation of the local VLM on held-out PlantVillage test images.

One image per condition (up to N) is sampled from the grouped test split. The
model sees the crop and the same shortlist used at runtime.
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from phyllomancy import kb
from phyllomancy.vision import VisionClient

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "processed" / "manifest.jsonl"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-class", type=int, default=2)
    ap.add_argument("--port", type=int, default=8099)
    ap.add_argument("--out", default="eval/zeroshot_results.json")
    ap.add_argument("--seed", type=int, default=11)
    args = ap.parse_args()
    random.seed(args.seed)
    conds = kb.load_conditions()
    buckets: dict[str, list[dict]] = defaultdict(list)
    for line in MANIFEST.open():
        row = json.loads(line)
        if row["source"] == "plantvillage" and row["split"] == "test" and row["condition"] in conds:
            buckets[row["condition"]].append(row)
    selected = []
    for cid, rows in sorted(buckets.items()):
        random.shuffle(rows)
        selected.extend(rows[: args.per_class])
    print(f"{len(selected)} images across {len(buckets)} conditions")
    client = VisionClient(f"http://127.0.0.1:{args.port}", timeout=300)
    results = []
    correct_direct = 0
    correct_engine = 0
    for i, row in enumerate(selected, 1):
        cond = conds[row["condition"]]
        crop = row["crops"][0] if row["crops"] else None
        shortlist = kb.shortlist_for(crop)
        obs = client.analyze(ROOT / row["image"], crop=crop, shortlist=shortlist)
        pred = obs.likely_cause
        pred_id = next((c.id for c in conds.values() if c.name == pred), None)
        payload = kb.report_payload(crop, obs.as_dict(), {})
        engine_id = payload["hypotheses"][0]["id"] if payload["hypotheses"] else None
        direct_ok = pred_id == cond.id
        engine_ok = engine_id == cond.id
        correct_direct += direct_ok
        correct_engine += engine_ok
        results.append({
            "image": row["image"], "true": cond.id, "crop": crop,
            "vision_cause": pred, "vision_id": pred_id, "vision_ok": direct_ok,
            "engine_id": engine_id, "engine_ok": engine_ok,
            "obs": obs.as_dict(), "error": obs.error,
        })
        print(f"{i:3d}/{len(selected)} {'OK ' if engine_ok else 'ERR'} true={cond.id:<28} vlm={str(pred_id):<28} eng={engine_id}", flush=True)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    summary = {
        "n": len(results),
        "direct_accuracy": round(correct_direct / max(1, len(results)), 4),
        "engine_accuracy": round(correct_engine / max(1, len(results)), 4),
        "conditions": len(buckets),
        "per_class": {},
    }
    pc = defaultdict(lambda: [0, 0, 0])
    for r in results:
        pc[r["true"]][0] += 1
        pc[r["true"]][1] += r["vision_ok"]
        pc[r["true"]][2] += r["engine_ok"]
    summary["per_class"] = {k: {"n": v[0], "direct": v[1], "engine": v[2]} for k, v in sorted(pc.items())}
    out.write_text(json.dumps({"summary": summary, "results": results}, indent=1))
    print("\nSUMMARY", json.dumps(summary, indent=1)[:1200])
    print("wrote", out)


if __name__ == "__main__":
    main()
