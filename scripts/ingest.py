#!/usr/bin/env python3
"""Normalise the open datasets into one image folder + manifest.

Every image is content-addressed and every record keeps its source, original
label and group, so train/eval splits can be audited and leakage avoided.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import pyarrow.parquet as pq
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
IMG = OUT / "images"
MANIFEST = OUT / "manifest.jsonl"

PV_MAP = {
    "Apple___Apple_scab": "apple_scab",
    "Apple___Black_rot": "apple_black_rot",
    "Apple___Cedar_apple_rust": "cedar_apple_rust",
    "Apple___healthy": "healthy",
    "Blueberry___healthy": "healthy",
    "Cherry___Powdery_mildew": "powdery_mildew",
    "Cherry___healthy": "healthy",
    "Corn___Cercospora_leaf_spot Gray_leaf_spot": "gray_leaf_spot",
    "Corn___Common_rust": "common_rust",
    "Corn___Northern_Leaf_Blight": "northern_corn_leaf_blight",
    "Corn___healthy": "healthy",
    "Grape___Black_rot": "grape_black_rot",
    "Grape___Esca_(Black_Measles)": "grape_esca",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "grape_leaf_blight",
    "Grape___healthy": "healthy",
    "Orange___Haunglongbing_(Citrus_greening)": "citrus_hlb",
    "Peach___Bacterial_spot": "peach_bacterial_spot",
    "Peach___healthy": "healthy",
    "Pepper,_bell___Bacterial_spot": "bacterial_spot",
    "Pepper,_bell___healthy": "healthy",
    "Potato___Early_blight": "early_blight",
    "Potato___Late_blight": "late_blight",
    "Potato___healthy": "healthy",
    "Raspberry___healthy": "healthy",
    "Soybean___healthy": "healthy",
    "Squash___Powdery_mildew": "powdery_mildew",
    "Strawberry___Leaf_scorch": "strawberry_leaf_scorch",
    "Strawberry___healthy": "healthy",
    "Tomato___Bacterial_spot": "bacterial_spot",
    "Tomato___Early_blight": "early_blight",
    "Tomato___Late_blight": "late_blight",
    "Tomato___Leaf_Mold": "leaf_mold",
    "Tomato___Septoria_leaf_spot": "septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite": "spider_mites",
    "Tomato___Target_Spot": "tomato_target_spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "tylcv",
    "Tomato___Tomato_mosaic_virus": "virus_mosaic",
    "Tomato___healthy": "healthy",
}

PLANTDOC_MAP = {
    "Apple Scab Leaf": "apple_scab",
    "Apple leaf": "healthy",
    "Apple rust leaf": "cedar_apple_rust",
    "Bell_pepper leaf": "healthy",
    "Bell_pepper leaf spot": "bacterial_spot",
    "Blueberry leaf": "healthy",
    "Cherry leaf": "healthy",
    "Corn Gray leaf spot": "gray_leaf_spot",
    "Corn leaf blight": "northern_corn_leaf_blight",
    "Corn rust leaf": "common_rust",
    "Peach leaf": "healthy",
    "Potato leaf early blight": "early_blight",
    "Potato leaf late blight": "late_blight",
    "Raspberry leaf": "healthy",
    "Soyabean leaf": "healthy",
    "Squash Powdery mildew leaf": "powdery_mildew",
    "Strawberry leaf": "healthy",
    "Tomato Early blight leaf": "early_blight",
    "Tomato Septoria leaf spot": "septoria_leaf_spot",
    "Tomato leaf": "healthy",
    "Tomato leaf bacterial spot": "bacterial_spot",
    "Tomato leaf late blight": "late_blight",
    "Tomato leaf mosaic virus": "virus_mosaic",
    "Tomato leaf yellow virus": "tylcv",
    "Tomato mold leaf": "leaf_mold",
    "Tomato two spotted spider mites leaf": "spider_mites",
    "grape leaf": "healthy",
    "grape leaf black rot": "grape_black_rot",
}

RICE_MAP = {0: "bacterial_leaf_blight", 1: "rice_blast", 2: "rice_brown_spot", 3: "rice_tungro"}

KHET_MAP = {
    "Brinjal_Aphids": "aphids",
    "Brinjal_Cercospora_Leaf_Spot": "cercospora_leaf_spot",
    "Brinjal_Healthy": "healthy",
    "Castor_Bean_Alternaria_Blight": "alternaria_leaf_spot",
    "Castor_Bean_Cutworms": "caterpillars",
    "Castor_Bean_Healthy": "healthy",
    "Cotton_Alternaria_Leaf_Spot": "alternaria_leaf_spot",
    "Cotton_Healthy": "healthy",
    "Cotton_Leaf_Reddening": "cotton_leaf_reddening",
    "Indian_Flat_Beans_Cutworms": "caterpillars",
    "Indian_Flat_Beans_Healthy": "healthy",
    "Indian_Flat_Beans_Yellow_Virus": "virus_mosaic",
    "Long_Bean_Healthy": "healthy",
    "Okra_Cutworm": "caterpillars",
    "Okra_Fungus": "alternaria_leaf_spot",
    "Okra_Healthy": "healthy",
    "Okra_Virus": "okra_yellow_vein_mosaic",
}

DIGI_RULES = [
    ("yellow vein mosaic", "okra_yellow_vein_mosaic"),
    ("nitrogen deficiency", "nitrogen_deficiency"),
    ("potassium deficiency", "potassium_deficiency"),
    ("phosphorus deficiency", "phosphorus_deficiency"),
    ("calcium deficiency", "calcium_deficiency"),
    ("magnesium deficiency", "magnesium_deficiency"),
    ("boron deficiency", "boron_deficiency"),
    ("zinc deficiency", "zinc_deficiency"),
    ("iron deficiency", "iron_deficiency"),
    ("sulphur deficiency", "sulfur_deficiency"),
    ("sulfur deficiency", "sulfur_deficiency"),
    ("spider mites", "spider_mites"),
    ("mites", "spider_mites"),
    ("thrips", "thrips"),
    ("aphids", "aphids"),
    ("whiteflies", "whitefly"),
    ("whitefly", "whitefly"),
    ("leaf miner", "leafminer"),
    ("fall armyworm", "fall_armyworm"),
    ("cutworm", "caterpillars"),
    ("caterpillar", "caterpillars"),
    ("mealybug", "mealybugs"),
    ("scale insect", "scale_insects"),
    ("jassid", "leafhoppers"),
    ("leaf hopper", "leafhoppers"),
    ("powdery mildew", "powdery_mildew"),
    ("downy mildew", "downy_mildew"),
    ("anthracnose", "anthracnose"),
    ("rust", "rust_generic"),
    ("bacterial", "bacterial_soft_rot"),
    ("blight", "alternaria_leaf_spot"),
    ("leaf spot", "alternaria_leaf_spot"),
    ("leaf curl virus", "virus_mosaic"),
    ("mosaic", "virus_mosaic"),
    ("yellow virus", "virus_mosaic"),
    ("borer", "borers"),
    ("beetle", "beetles_epilachna"),
    ("wilt", "fusarium_wilt"),
    ("reddening", "cotton_leaf_reddening"),
    ("mildew", "powdery_mildew"),
    ("healthy", "healthy"),
]


def digest(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def save_image(data: bytes, source: str, condition: str, ext: str = ".jpg") -> Path:
    h = digest(data)
    d = IMG / source / condition
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"{h[:18]}{ext}"
    if not path.exists():
        path.write_bytes(data)
    return path


def split_for(group: str) -> str:
    v = int(hashlib.sha1(group.encode()).hexdigest()[:8], 16) % 100
    if v < 80:
        return "train"
    if v < 90:
        return "val"
    return "test"


def add(manifest, path: Path, source: str, condition: str, original: str, group: str,
        split: str, scene: str, crops: list[str] | None = None) -> None:
    manifest.write(json.dumps({
        "image": str(path.relative_to(ROOT)),
        "source": source,
        "condition": condition,
        "original_label": original,
        "group": group,
        "split": split,
        "scene": scene,
        "crops": crops or [],
    }) + "\n")


def ingest_plantvillage(manifest, limit: int | None = None) -> int:
    n = 0
    for f in sorted((RAW / "parquet").glob("train-*.parquet")):
        pf = pq.ParquetFile(f)
        for batch in pf.iter_batches(batch_size=256, columns=["image", "class_label", "leaf_id"]):
            for img, label, leaf in zip(batch.column("image").to_pylist(), batch.column("class_label").to_pylist(), batch.column("leaf_id").to_pylist()):
                if label not in PV_MAP:
                    continue
                data = img["bytes"] if isinstance(img, dict) else img
                if not data:
                    continue
                cond = PV_MAP[label]
                crop = label.split("___")[0].split(",")[0].replace("_", " ").lower()
                p = save_image(data, "plantvillage", cond)
                add(manifest, p, "plantvillage", cond, label, leaf or digest(data), split_for(leaf or digest(data)), "lab", [crop])
                n += 1
                if limit and n >= limit:
                    return n
    return n


def ingest_parquet(manifest, files: list[Path], source: str, mapping: dict, scene: str,
                   split_name: str = "eval_field", limit: int | None = None) -> int:
    n = 0
    for f in files:
        pf = pq.ParquetFile(f)
        for batch in pf.iter_batches(batch_size=256, columns=["image", "label"]):
            imgs = batch.column("image").to_pylist()
            labels = batch.column("label").to_pylist()
            for img, label in zip(imgs, labels):
                cond = mapping.get(label)
                if not cond:
                    continue
                data = img["bytes"] if isinstance(img, dict) else img
                if not data:
                    continue
                p = save_image(data, source, cond)
                h = digest(data)
                split = split_name if split_name else split_for(h)
                add(manifest, p, source, cond, str(label), h, split, scene)
                n += 1
                if limit and n >= limit:
                    return n
    return n


def ingest_khetleaf(manifest) -> int:
    z = RAW / "archives" / "KhetLeaf.zip"
    if not z.exists():
        return 0
    n = 0
    with zipfile.ZipFile(z) as zf:
        for info in zf.infolist():
            if not info.filename.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            parts = info.filename.split("/")
            if len(parts) < 4:
                continue
            cls = parts[-2]
            if cls not in KHET_MAP:
                continue
            data = zf.read(info)
            cond = KHET_MAP[cls]
            p = save_image(data, "khetleaf", cond)
            h = digest(data)
            add(manifest, p, "khetleaf", cond, cls, h, split_for(h), "field")
            n += 1
    return n


def ingest_mpld(manifest) -> int:
    z = RAW / "archives" / "MPLD.zip"
    if not z.exists():
        return 0
    n = 0
    with zipfile.ZipFile(z) as zf:
        for info in zf.infolist():
            if not info.filename.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            low = info.filename.lower()
            if "/-p/" in low or "/-p50/" in low:
                cond = "phosphorus_deficiency"
            elif "/_c/" in low or "/c/" in low:
                cond = "healthy"
            else:
                continue
            data = zf.read(info)
            p = save_image(data, "mpld", cond)
            h = digest(data)
            add(manifest, p, "mpld", cond, info.filename.split("/")[-2], h, split_for(h), "lab", ["corn"])
            n += 1
    return n


def ingest_digigreen(manifest) -> int:
    import csv
    ann = RAW / "digigreen" / "annotations.csv"
    if not ann.exists():
        return 0
    rows = list(csv.DictReader(ann.open()))
    n = 0
    for row in rows:
        img = RAW / "digigreen" / row["image_file"]
        if not img.exists():
            continue
        diag = (row.get("diagnosis") or "").lower()
        conds = []
        for key, cid in DIGI_RULES:
            if key in diag and cid not in conds:
                conds.append(cid)
        if not conds:
            continue
        data = img.read_bytes()
        h = digest(data)
        for cond in conds[:2]:
            p = save_image(data, "digigreen", cond)
            add(manifest, p, "digigreen", cond, row.get("diagnosis", ""), h, split_for(h), "field", [row.get("crop", "").lower()])
            n += 1
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--clean", action="store_true")
    args = ap.parse_args()
    if args.clean and IMG.exists():
        shutil.rmtree(IMG)
    IMG.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w") as m:
        print("plantvillage", ingest_plantvillage(m, args.limit))
        print("plantdoc", ingest_parquet(m, sorted((RAW / "parquet").glob("plantdoc-*.parquet")), "plantdoc", PLANTDOC_MAP, "field", "eval_field"))
        print("rice", ingest_parquet(m, [RAW / "parquet" / "rice.parquet"], "rice", RICE_MAP, "field", ""))
        print("khetleaf", ingest_khetleaf(m))
        print("mpld", ingest_mpld(m))
        print("digigreen", ingest_digigreen(m))
    counts = Counter()
    splits = Counter()
    for line in MANIFEST.open():
        r = json.loads(line)
        counts[r["condition"]] += 1
        splits[r["split"]] += 1
    print("\nconditions:", len(counts))
    print("splits:", dict(splits))
    print("top:", counts.most_common(15))


if __name__ == "__main__":
    main()
