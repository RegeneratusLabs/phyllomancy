# Open Dataset Census — Leaf Pest, Disease & Nutrient Deficiency

Target system: local, offline, CPU-only MiniCPM-V-class 1B VLM for plant leaf diagnosis.
Census date: 2026-11-28. Companion machine-readable file: `data/processed/dataset_candidates.json` (33 records).

---

## 0. How this census was verified

Nothing below is copied from a survey paper or a blog. Each claim was checked against a live API in this session:

| Evidence type | Used for | Endpoint |
|---|---|---|
| Row/image counts, columns, per-class frequencies | HuggingFace datasets | `datasets-server.huggingface.co/{size,info,statistics,first-rows}` |
| Repo size, file tree, license field | HuggingFace datasets | `huggingface.co/api/datasets/<id>` |
| File inventory, byte sizes, license, description | Zenodo | `zenodo.org/api/records/<id>` |
| File zip members, image counts, real pixels | Zenodo **and** HF | remote ZIP central directory read with HTTP `Range`, then inflate a single member and probe with PIL |
| Record metadata, license, per-class zips | Dryad | `datadryad.org/api/v2/datasets/...` |

The `Range`-on-ZIP trick is the load-bearing one: it let me enumerate 18,540 PlantWild JPEGs, 20,892 MPLD images, 3,386 KhetLeaf images and 162,916 PlantVillage images **without downloading the archives**, and then pull exactly one member to confirm real 256×256 / 224×224 RGB JPEG pixels. Total bytes downloaded for this entire census: under 0.5 MB (one 10 KB `.xlsx`, three sample JPEGs, a few JSONs).

Three things are explicitly **not** verified and are marked so in the JSON `unverified` arrays:

- **Kaggle** — `/api/v1/datasets/list` and `/api/v1/datasets/view` return HTTP 404 without credentials, and dataset pages serve only a JS shell. Kaggle-hosted sets are therefore only counted where a HuggingFace mirror could be checked.
- **Roboflow Universe** — HTTP 403 on both the page and `/api/search`. Downloads require an account/API key. Only Roboflow-derived sets *re-hosted on HF* are in the verified list.
- **Mendeley Data** — `api.datasearch.elsevier.com` and `data.mendeley.com/public-api` both failed from this host. Two Mendeley DOIs surface in the `daiv05` provenance table (`10.17632/34gb2gr7p2.1` maize nutrient deficiency, 340 images, CC-BY-4.0; `10.17632/6w6gsvghfw.1` maize crop disease, 5,816 images, CC-BY-4.0) — **treat as unverified leads, not confirmed datasets.**
- Papers-with-Code is retired: `paperswithcode.com/datasets?q=plant` now 302s to `huggingface.co/papers/trending`.

---

## 1. Summary table

Sizes are byte-exact from API/file listings; `~` marks a size known only to the API's rounded MB.

### 1a. Trainable under a permissive license (CC0 / CC-BY / MIT / Apache)

| id | Crops | Imgs | Classes | Scene | License | Size | Role |
|---|---|---|---|---|---|---|---|
| `geraldmc/plantvillage-full` | 14 | 54,304 | 38 | lab | **CC0-1.0** | 855 MB | **train** |
| `mohanty/PlantVillage` (data.zip) | 14 | 162,916 (54,305 color) | 38 | lab | CC-BY-SA-3.0 | 2.18 GB | train (redundant w/ above) |
| `DigiGreen/Crop_Disease_Images` | 74 | 1,026 | 145 | field | **CC-BY-4.0** | 181 MB | **train** |
| `KhetLeaf` (Zenodo) | 6 | 3,386 | 17 | field | **CC-BY-4.0** | ~344 MB | **train** |
| `MPLD` (Zenodo) | 1 (maize) | 20,892 | 3 (P levels) | lab | **CC-BY-4.0** | ~290 MB | **train** |
| `OLID I` (Zenodo) | 8 | 4,749 | 52 crop-class | field | **CC-BY-4.0** | ~14.5 GB | train (per-crop) |
| `Project-AgML/rice_leaf_..._india` | 1 (rice) | 5,932 | 4 | field | **CC-BY-4.0** | 208 MB | **train** |
| `bf369/BeejX-Crop-Disease` | 9 | 40,894 | 49 | mixed | MIT | 3.19 GB | train-conditional (augmented) |
| `Project-AgML/banana_leaf_nutrient` | 1 | 12,747 | ? | ? | CC-BY-4.0 | 377 MB | train-conditional (labels unverified) |
| `Project-AgML/corn_leaf_pest` | 1 | 13,080 | ? | ? | CC-BY-4.0 | 7.62 GB | train-conditional (labels unverified) |
| `timm/plant-pathology-2021` | 1 (apple) | 18,632 | 6 (multi-label) | field | Apache-2.0 *claim* | 16.1 GB | eval-only |

### 1b. Eval-only, or license-encumbered

| id | Crops | Imgs | Classes | Scene | License | Size | Role |
|---|---|---|---|---|---|---|---|
| `geraldmc/plantdoc-full` | 13 | 2,578 | 28 | **field** | CC-BY-4.0 | 991 MB | **eval-only** |
| `agyaatcoder/PlantDoc` (+bbox) | 13 | 2,578 | 28 | field | CC-BY-4.0 | 992 MB | eval-only (same images) |
| `KeenForgeAI/PlantDoc-corrected` | 13 | 2,764 | 28 | field | CC-BY-4.0 | 992 MB | eval-only (same images) |
| `uqtwei2/PlantWild` v1 | ~60 crops | **18,542** | **89** | **in-the-wild** | CC-BY-NC-**ND**-4.0 | 2.71 GB | **eval-only, no derivatives** |
| `Voxel51/PlantWild` (v1+v2) | — | 30,030 | 89 / 115 | in-the-wild | CC-BY-NC-ND-4.0 | 3.51 GB | eval-only |
| `Engineer101/cassava-...` | cassava | **21,397** | 5 | **field** | MIT *claim, unverified* | 5.12 GB | eval-only |
| `CitrusUAT` (Zenodo) | citrus | 953 | **12** | field | CC-BY-4.0 | ~1.89 GB | **eval-only (micronutrients)** |
| `ASDID` soybean (Dryad) | soybean | **9,981** | 8 (incl. K def.) | **field** | **CC0-1.0** | 43.4 GB | eval-only (large) |
| `Maize Leaf Herbivory` (Zenodo) | maize | **14,642** | 4 species × instar | lab/scan | CC-BY-4.0 | ~2.33 GB | **eval-only (arthropod)** |
| `DiaMOS Plant` (Zenodo) | pear | 3,505 | 4 × 4 severity | field | CC-BY-4.0 | ~13.1 GB | eval-only |
| `PyriCane` (Zenodo) | sugarcane | 8,218 | 5 | field | CC-BY-4.0 | ~22.5 GB | eval-only |
| `Pineapple PLDD` (Zenodo) | pineapple | 4,476 | 4 | field | CC-BY-4.0 | ~15.8 GB | eval-only |
| `Agarwood` (Zenodo) | agarwood | 5,472 | 14 | field | CC-BY-4.0 | ~25.9 GB | eval-only |
| `NWRD` (Zenodo) | wheat | **200** | 2 (segmentation) | field | CC-BY-4.0 | ~609 MB | eval-only (tiny) |
| `FRDI` (Zenodo) | wheat | ? | 2 (segmentation) | field | CC-BY-4.0 | ~820 MB | eval-only |
| `MangoLeafBD` | mango | 4,000 | 8 | field | CC-BY-NC-3.0 | 141 MB | eval-only (NC) |
| `Project-AgML/plantcity_...` | 86 | 52,273 | ? | field | CC-BY-4.0 | 7.31 GB | **excluded from train** (PV lineage) |
| `daiv05/corn-...` | maize | 33,429 | 9 | mixed | **per-source, 31% NC-SA** | 19.24 GB | train-conditional (contains PV/PlantDoc) |
| `LibreYOLO/cotton-plant-disease` | cotton | ~2,048 | 1 (`dc`) | field | CC-BY-4.0 | 91 MB | eval-only (useless: binary) |

### 1c. Excluded — verified and rejected

| id | Why |
|---|---|
| `adR6x/pest_detection_dataset` (MIT, 52k, 8.3 GB) | **Indoor structural pests** — mouse, rat, cockroach, synthetic kitchen surveillance video. Surfaced by a "pest detection" keyword search. Zero agricultural value. |
| `ayberkgezer/Nutrient-Deficiency-Lettuce` | Repository is **empty**: `usedStorage = 0`, only `.gitattributes` + `README.md`. |
| `Voxel51/PlantWild` as a *training* source | NC-**ND**: derivatives (including model weights trained on it in a redistributed form) are legally fraught. Eval only. |
| `Project-AgML/plantcity_leaf_disease_classification` | PlantCity is web-scraped and known to contain PlantVillage-derived images; unacceptable for clean training. |

---

## 2. Coverage of the four requested gaps

Legend: ✅ verified clearly present · ◐ partial / combined label · ✗ absent

### (a) Nutrient deficiency / toxicity on leaves

| Element | Dataset(s) that actually label it | Notes |
|---|---|---|
| **N** | DigiGreen (`Nitrogen Deficiency` 15) ✅ · OLID (`Nitrogen Deficiency`, +N/K, N/Mg combos) ✅ · CitrusUAT ✅ · `daiv05` corn (846) ✅ · ASDID ◐ (soybean, via `healthy` vs K) | Well covered |
| **P** | MPLD (20,892, three P levels) ✅ · DigiGreen (`Phosphorus Deficiency` 5) · `daiv05` (938) | MPLD is the only *deep* P source |
| **K** | OLID ✅ · DigiGreen (7) · ASDID (`potassium_deficiency`) ✅ · `daiv05` (621) ✅ | Well covered |
| **Ca** | DigiGreen (`Calcium Deficiency` 3) ◐ | **3 images only** |
| **Mg** | CitrusUAT ✅ · OLID (`K and Mg`, `N and Mg` combos) ◐ · DigiGreen (1) | Mg never appears alone except CitrusUAT |
| **Fe** | CitrusUAT ✅ | single source |
| **Mn** | CitrusUAT ✅ | single source |
| **Zn** | CitrusUAT ✅ | single source |
| **B** | DigiGreen (`Boron Deficiency` 4) ◐ | **4 images only** |
| **S** | — | ✗ **no image dataset found** |
| **toxicity** (any element) | — | ✗ **nothing found**; only deficiency is labelled anywhere |

Verdict: deficiency coverage is **N/P/K + Fe/Mg/Mn/Zn only**, and the micronutrients hang off exactly one 953-image dataset (CitrusUAT). Ca and B exist as 3–4 images each; **S and all toxicity are uncovered**. The Zenodo "nutrient deficiency guide" records (`5915000` Silphium, `5914997` intermediate wheatgrass) are **PDFs, not image datasets** — they document N/P/K/Ca/Fe/B/S/Mg/Zn symptoms and are useful as *label definitions*, not as training data.

### (b) Arthropod pest damage on leaves

| Taxon | Where | Notes |
|---|---|---|
| **mites** | CitrusUAT (`Texas citrus mite`) ✅ · DigiGreen (`Mites` 32, `Spider Mites`) ✅ · OLID (`Mite`, `Jassid and Mite`, `Mite and Epilachna`) ✅ · PlantVillage (`Tomato___Spider_mites`) ✅ · agarwood (`Spider and Webs`) ✅ | Best-served taxon |
| **thrips** | DigiGreen (`Thrips` 44 + 8 combos) ✅ | only source |
| **aphids** | DigiGreen (`Aphids` 46, `Banana Aphid`) ✅ · KhetLeaf (`Brinjal_Aphids` 100) ✅ | |
| **leafminers** | CitrusUAT (`Citrus leafminer`) ✅ · DigiGreen (`Leaf Miner` 16) ✅ · OLID (`Leaf Miner`, tomato 207) ✅ | |
| **caterpillars** | **Maize Herbivory** (14,642; 4 species × 6 instars) ✅ · KhetLeaf (`Okra_Cutworm` 225, `*_Cutworms` 93+33) ✅ · OLID (`Pumpkin Caterpillar`, `Pumpkin Leaf Eating Insect`) ✅ · DigiGreen (`Fall Armyworm` 47, `Cutworms`, `Bollworm`, `Cabbage Looper`, `Tobacco Caterpillar`) ✅ · `daiv05` (`fall_armyworm` 4,853) ✅ | Well covered |
| **whitefly** | DigiGreen (`Whiteflies` 4 + combos) ◐ | **4 images**; `Project-AgML/Cassava_whitefly_detection` (3,000 rows) exists but its license field is empty — unverified |
| **scale** | CitrusUAT (`Red scale`, `Red scale sequelae`) ✅ · DigiGreen (`Scale Insects` 4) ◐ · agarwood (`Scale Insects`) | |
| **other** | jassid/leafhopper, flea beetle, epilachna, mealybug, mango hopper, citrus psyllid, rice bug, squash bug, fruit fly, diamondback moth, stem/shoot borer, Pyrilla (PyriCane) | all in DigiGreen / OLID / KhetLeaf / agarwood |

Verdict: pest *damage* coverage is good in aggregate but extremely thin per class outside DigiGreen (1–4 images for several taxa) and Maize Herbivory (caterpillars only, lab-scanned leaves). **No dataset combines broad arthropod taxonomy with field photography at scale** — that is the single biggest hole in the open landscape.

### (c) In-field (not lab) leaf disease images

Verified field capture: **PlantDoc** (2,578, web-scraped field), **PlantWild** (18,542, in-the-wild), **Cassava** (21,397), **KhetLeaf** (3,386, farmers' fields), **ASDID** (9,981, 3 Alabama field sites), **DiaMOS** (3,505, pear orchard), **CitrusUAT** (953, qPCR-confirmed), **Plant Pathology 2021** (18,632, apple orchards), **PyriCane** (8,218), **PLDD** (4,476), **Agarwood** (5,472), **PlantCity** (52,273, noisy), **`daiv05`** potato/mango subsets. This gap is **well covered** — but only PlantDoc, PlantWild and Cassava have both field capture *and* a disease taxonomy broad enough to test generalization.

### (d) Multiple crops

| Dataset | Crop count |
|---|---|
| DigiGreen | **74 crops** (long tail: 52 crops have ≤10 images, 45 have ≤5) |
| PlantCity | 86 crops |
| PlantWild | ~60 crop/species folders |
| PlantVillage | 14 |
| PlantDoc | 13 |
| BeejX | 9 |
| OLID | 8 |
| KhetLeaf | 6 |
| `daiv05` | 1 (maize) |

Verdict: well covered, but multi-crop **and** clean **and** permissively licensed narrows to **DigiGreen + KhetLeaf + OLID + PlantVillage**.

---

## 3. Full class inventories (core sets)

### 3.1 PlantVillage — 38 classes, 54,304 images (CC0)
Verified via `datasets-server/statistics`; counts are exact.

```
Orange___Haunglongbing_(Citrus_greening)            5507
Tomato___Tomato_Yellow_Leaf_Curl_Virus              5357
Soybean___healthy                                   5090
Peach___Bacterial_spot                              2297
Tomato___Bacterial_spot                             2127
Tomato___Late_blight                                1909
Squash___Powdery_mildew                             1835
Tomato___Septoria_leaf_spot                         1771
Tomato___Spider_mites Two-spotted_spider_mite       1676
Apple___healthy                                     1645
Tomato___healthy                                    1591
Blueberry___healthy                                 1502
Pepper,_bell___healthy                              1477
Tomato___Target_Spot                                1404
Grape___Esca_(Black_Measles)                        1383
Corn_(maize)___Common_rust_                         1192
Grape___Black_rot                                   1180
Corn_(maize)___healthy                              1162
Strawberry___Leaf_scorch                            1109
Grape___Leaf_blight_(Isariopsis_Leaf_Spot)          1076
Cherry_(including_sour)___Powdery_mildew            1052
Potato___Late_blight                                1000
Potato___Early_blight                               1000
Tomato___Early_blight                               1000
Pepper,_bell___Bacterial_spot                        997
Corn_(maize)___Northern_Leaf_Blight                  985
Tomato___Leaf_Mold                                   952
Cherry_(including_sour)___healthy                    854
Apple___Apple_scab                                   630
Apple___Black_rot                                    621
Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot   513
Strawberry___healthy                                 456
Grape___healthy                                      423
Tomato___Tomato_mosaic_virus                         373
Raspberry___healthy                                  371
Peach___healthy                                      360
Apple___Cedar_apple_rust                             275
Potato___healthy                                     152
```
Structure per card: `host`, `disease`, `split` (43,356 train / 10,948 test, **leaf-grouped**), `leaf_id`, `leaf_grouped`. `Tomato___Target_Spot`'s leafmap lookups all miss upstream, so its `leaf_grouped` flag is unreliable.

### 3.2 PlantDoc — 28 classes, 13 hosts, 2,578 images (CC-BY-4.0)
```
Apple Scab Leaf            Bell_pepper leaf spot      Tomato leaf late blight
Apple leaf                 Blueberry leaf             Tomato leaf mosaic virus
Apple rust leaf            Cherry leaf                Tomato leaf yellow virus
Bell_pepper leaf           Corn Gray leaf spot        Tomato mold leaf
Corn leaf blight           Corn rust leaf             Tomato two spotted spider mites leaf
Peach leaf                 Potato leaf early blight   grape leaf
Potato leaf late blight    Raspberry leaf             grape leaf black rot
Soyabean leaf              Squash Powdery mildew leaf Strawberry leaf
Tomato Early blight leaf   Tomato Septoria leaf spot  Tomato leaf
Tomato leaf bacterial spot
```
**Exact mapping to PlantVillage: 18 of 28 labels are disease-level counterparts; the other 10 are species-only "healthy" proxies** (`Apple leaf`, `Bell_pepper leaf`, `Blueberry leaf`, `Cherry leaf`, `Peach leaf`, `Raspberry leaf`, `Soyabean leaf`, `Strawberry leaf`, `Tomato leaf`, `grape leaf`). Split as shipped: 2,342 train / 236 test — ignore that split, hold the whole set out.

### 3.3 KhetLeaf — 17 classes, 6 crops, 3,386 images (CC-BY-4.0, 256×256)
Exact per-folder counts from the ZIP central directory:
```
Okra_Fungus                     417    Castor_Bean_Alternaria_Blight   129
Long_Bean_Healthy               408    Brinjal_Aphids                  100
Indian_Flat_Beans_Yellow_Virus  403    Castor_Bean_Cutworms             93
Indian_Flat_Beans_Healthy       378    Cotton_Leaf_Reddening            86
Cotton_Alternaria_Leaf_Spot     341    Okra_Virus                       56
Cotton_Healthy                  261    Brinjal_Healthy                  47
Castor_Bean_Healthy             246    Indian_Flat_Beans_Cutworms       33
Okra_Cutworm                    225    Brinjal_Cercospora_Leaf_Spot     22
Okra_Healthy                    141
```
Note `Cotton_Leaf_Reddening` — an **abiotic** class, valuable for disease-vs-disorder confusion testing.

### 3.4 OLID I — 8 crops, 52 crop-class rows, 4,749 images (CC-BY-4.0)
Per-crop totals from the author's `class_distribution.xlsx` (they sum to exactly 4,749, matching the record):
```
Ash gourd     7 classes   997      Eggplant      9 classes   685
Bitter gourd  9 classes   785      Ridge gourd   7 classes   434
Bottle gourd  9 classes   345      Snake gourd   5 classes   456
Cucumber      4 classes   249      Tomato        7 classes   798
```
Class vocabulary (union; some crops use a subset):
`Healthy`, `Downy Mildew`, `Leaf Spot`, `Powdery Mildew`, `Potassium Deficiency`, `Potassium and Magnesium Deficiency`, `Nitrogen Deficiency`, `Nitrogen and Potassium Deficiency`, `Nitrogen and Magnesium Deficiency`, `Jassid`, `Jassid and Mite`, `Mite`, `Mite and Epilachna Beetle`, `Epilachna Beetle`, `Flea Beetle`, `Leaf Miner`, `Pumpkin Caterpillar`, `Pumpkin Leaf Eating Insect`, `Pumpkin Leaf Eating Insect and Insect Egg Mass`, `Pumpkin Leaf Eating Insect and Mite`.
Cucumber (verified from `cucumber.zip`): `N` 89, `N_K` 76, `K` 50, `healthy` 34 = 249. **Two-thirds of this dataset is nutrient deficiency, not disease** — unique.

### 3.5 CitrusUAT — 12 classes, 953 images (CC-BY-4.0)
```
Healthy                 Nitrogen deficiency      Texas citrus mite
Huanglongbing (HLB)     Zinc deficiency          Red scale
Greasy spot             Magnesium deficiency     Red scale sequelae
                        Manganese deficiency     Citrus leafminer
Iron deficiency
```
4 macronutrient/micronutrient deficiencies + 3 arthropods + HLB (qPCR-confirmed). The single highest-value eval asset for this project.

### 3.6 DigiGreen — 145 diagnoses over 74 crops, 1,026 images (CC-BY-4.0)
Long tail: 303 `Healthy`, then a steep drop. Nutrient labels: `Nitrogen Deficiency` 15, `Potassium Deficiency` 7, `Phosphorus Deficiency` 5, `Boron Deficiency` 4, `Calcium Deficiency` 3, `Magnesium Deficiency` 1. Arthropod labels: `Fall Armyworm` 47, `Aphids` 46, `Thrips` 44, `Mites` 32, `Leaf Miner` 16, `Mealybugs` 7, `Whiteflies` 4, `Scale Insects` 4, `Cutworms` 4, `Jassids` 3, `Diamondback Moth` 3, `Bollworm`, `Cabbage Looper`, `Squash Bug`, `Leaf Hopper`, `Rice Bug`, `Fruit Fly`, `Citrus Psyllid` 4, `Mango Hopper` 7, `Banana Weevil`, `Potato Tuber Moth`, `Bark Eating Caterpillar`, `Red Pumpkin Beetle`, `Cucumber Beetle`, `Shoot and Fruit Borer` 28, `Stem Borer` 6, `Pod Borer` 2.
**33 labels are multi-pest combinations** joined with `;` (e.g. `Leaf Curl Virus; Thrips; Mites`). Gold for compositional diagnosis; useless for per-class training at n=1.

### 3.7 PlantWild v1 — 89 classes, 18,542 images (CC-BY-NC-ND-4.0, eval only)
59 disease classes + **30 species-only classes** (`basil leaf`, `cabbage leaf`, `apple leaf`, `squash leaf`, `cucumber leaf`, `plum leaf`, `maple leaf`, `cherry leaf`, `blueberry leaf`, `bean leaf`, `rice leaf`, `potato leaf`, `lettuce leaf`, `banana leaf`, `soybean leaf`, `bell pepper leaf`, `eggplant leaf`, `tomato leaf`, `celery leaf`, `grape leaf`, `strawberry leaf`, `cauliflower leaf`, `raspberry leaf`, `peach leaf`, `corn leaf`, `coffee leaf`, `garlic leaf`, `ginger leaf`, `broccoli leaf`, `tobacco leaf`).
Top disease classes: `citrus canker` 535, `grape downy mildew` 395, `tomato early blight` 346, `apple rust` 308, `tomato late blight` 295, `corn smut` 293, `apple scab` 292. Smallest: `celery anthracnose` 44, `celery early blight` 55, `broccoli downy mildew` 65.
**Report the 59 disease classes (10,702 images) and the 30 species-only classes (7,840 images) as two separate protocols** — mixing them makes accuracy meaningless.

### 3.8 Others
- **Apple Plant Pathology 2021**: `complex`, `frog_eye_leaf_spot`, `healthy`, `powdery_mildew`, `rust`, `scab` — **multi-label**, 16,768/1,864.
- **Cassava**: `CBB`, `CBSD`, `CGM`, `CMD`, `Healthy`.
- **ASDID soybean**: `healthy`, `bacterial blight`, `cercospora leaf blight`, `downy mildew`, `frogeye leaf spot`, `soybean rust`, `target spot`, `potassium deficiency`.
- **MPLD**: `_C` (control), `-P` (deficient), `-P50` (half P) × 5 capture devices (`Smartphone_1/2`, `Reflex`, `Compact_scientific`, `Digital`).
- **Maize Herbivory**: `frugiperda`, `litura`, `separata`, `ipsilon`, each × instar 1–6 × days-post-hatching.
- **`daiv05` corn**: `healthy` 8,740, `northern_corn_leaf_blight` 6,830, `lethal_necrosis` 6,415, `fall_armyworm` 4,853, `common_rust` 2,256, `gray_leaf_spot` 1,930, `phosphorus_deficiency` 938, `nitrogen_deficiency` 846, `potassium_deficiency` 621.

---

## 4. License tiers

| Tier | Datasets |
|---|---|
| **CC0-1.0** (best) | `geraldmc/plantvillage-full`, **ASDID** |
| **CC-BY-4.0** (fine to train + redistribute with attribution) | KhetLeaf, OLID I, DigiGreen, MPLD, Maize Herbivory, CitrusUAT, DiaMOS, PyriCane, PLDD, Agarwood, NWRD, FRDI, PlantDoc (all mirrors), `Project-AgML/*`, `daiv05` (per-source), LibreYOLO |
| **MIT** | BeejX, `Engineer101/cassava` *(claim unverified)*, adR6x *(excluded anyway)* |
| **CC-BY-SA** (share-alike propagates to derivatives) | `mohanty/PlantVillage` (3.0), `Project-AgML/plant_doc_classification` (4.0 — conflicts with upstream CC-BY-4.0) |
| **NC** (no commercial use) | PlantWild (also **ND**), MangoLeafBD (NC-3.0), `Saon110/bd-crop-*` (NC-SA-4.0), `MuzammilMax/Plant_Doc_Extended` (NC-SA-4.0) |
| **Mixed / per-image** | `daiv05/corn-*` — 10,403 of 33,429 images (31%) are CC-BY-NC-SA-4.0; `metadata.csv` carries a per-row `license` column. Must be filtered row-wise before training. |
| **Unverified claims** | `Engineer101/cassava` (README is just `license: mit`, no provenance — upstream is the Kaggle iCassava competition), `timm/plant-pathology-2021` (asserts Apache-2.0; FGVC8 Kaggle terms are not Apache) |

Two active license **conflicts** to resolve before publishing anything: PlantVillage is CC0 on one mirror and CC-BY-SA-3.0 on the canonical one; PlantDoc is CC-BY-4.0 upstream but CC-BY-SA-4.0 on the Project-AgML repack. Assume the *more restrictive* reading in both cases.

---

## 5. Leakage map

### 5.1 PlantVillage has ~15 mirrors — pick exactly one
Verified mirrors of the same 54k images: `mohanty/PlantVillage`, `geraldmc/plantvillage-full`, `Omarrs11/PlantVillage-Original`, `BrandonFors/Plant-Diseases-PlantVillage-Dataset`, `DScomp380/plant_village`, `GVJahnavi/PlantVillage_dataset`, `Rajakannan09/PlantVillage`, `aditigawade/PlantVillage`, `Abhayyyyyy/PlantVillage`, `gholamrosul/PlantVillage`, `leoho36/plant_village_dataset`, `sdmlai/plantvillage`, `dpdl-benchmark/plant_village`, `LamTNguyen/PlantVillage`, `Project-AgML/plant_village_classification`, plus `geraldmc/plantvillage-tiny`. **Use `geraldmc/plantvillage-full` only.**

### 5.2 PlantDoc has 4+ mirrors of the same 2.5k images
`geraldmc/plantdoc-full` (2,578), `agyaatcoder/PlantDoc` (2,578), `KeenForgeAI/PlantDoc-corrected` (2,764), `Project-AgML/plant_doc_classification` (2,569), `MuzammilMax/Plant_Doc_Extended`. All are the **same source imagery**. Putting any two on opposite sides of a split is a leak.

### 5.3 Datasets that *contain* PlantVillage/PlantDoc inside them
- **`daiv05/corn-...`** — its own provenance table lists `cropdg-unified-multidomain` (2,562 images: PlantVillage + CCMT + PlantDoc). Training on the whole corpus contaminates a PlantDoc eval.
- **`Project-AgML/plantcity_leaf_disease_classification`** — PlantCity is web-scraped.
- **`bf369/BeejX`** — per-source provenance is undocumented; the potato sub-tree is plausibly a public set.
- **`DigiGreen`** — crowd/extension-sourced, could contain reposts. Low but non-zero risk.
- **`PlantWild`** — in-the-wild web images; several classes are visually PlantVillage-like.

### 5.4 Augmentation leakage
- **BeejX** mango classes are exactly 1,000 each with suffixes `_bright`, `_flipped`, `_zoomed`, `_shifted`, `_noisy` — i.e. one base image → ~5 near-duplicates. A random split leaks ~80%. Group by base filename before splitting.
- **PLDD pineapple** — ≥20 photos per specimen, 50 specimens/class. Group by specimen.
- **`Project-AgML/banana_leaf_nutrient`, `corn_leaf_pest`, `plantcity`, `rice_...`** — each ships a `raw/` and an `augmented/` split. Never use both.
- **Maize Herbivory** — multiple instars of the *same leaf*; use the `leaf_id` column (present for 13,167 of 14,642).

### 5.5 Duplicate keys available per dataset
`PlantVillage` → `leaf_id`; `Maize Herbivory` → `leaf_id`; `PLDD` → specimen metadata CSV; `KhetLeaf`/`OLID` → `crop__class` folder + filename; `Cassava` → image_id only (no grouping available — a known weakness); BeejX → filename prefix before `_`.

---

## 6. Recommended corpus and held-out evaluation design

Constraint: CPU-only 1B VLM, offline. Budget ~2 GB of new downloads. Everything below assumes the model is fine-tuned on ≤64 k images at 224–384 px.

### 6.1 TRAIN (permissive only)

| Source | Imgs used | Purpose |
|---|---|---|
PlantVillage-full (CC0) | 43,356 (its own `split=train`, leaf-grouped) | core disease vocabulary, 38 classes |
KhetLeaf (CC-BY) | 2,709 (stratified 80%) | field texture, 17 classes, aphids/cutworm |
DigiGreen (CC-BY) | 1,026 | deficiency + arthropod vocabulary, 74 crops |
MPLD (CC-BY) | 6,000 (cap: 2,000/device × 3 levels) | P-deficiency depth + camera-shift robustness |
Rice India (CC-BY) | 5,932 | 4 more field classes, non-vegetable crop |
**Total** | **≈59,000** | |

Optional if you accept the extra bytes and the filtering work: `daiv05` N/P/K + `fall_armyworm` rows **after** dropping `source_id = cropdg-unified-multidomain` and every row whose `license` is NC-SA.

Do **not** train on: any PlantDoc mirror, PlantWild, PlantCity, Cassava, BeejX (until de-augmented), ASDID, CitrusUAT, Maize Herbivory.

### 6.2 VAL (in-distribution, source-matched — for early stopping only)
- PlantVillage `split=test` → 10,948 images (leaf-grouped, so no leaf appears in train).
- KhetLeaf 20% → 677 images.
Never report these as generalization numbers; they measure fit, not field performance.

### 6.3 HELD-OUT EVAL — six source-disjoint buckets

| # | Bucket | Source | n | What it tests | License status |
|---|---|---|---|---|---|
E1 | **Field disease, familiar taxa** | PlantDoc | 2,578 | lab→field shift on 18 disease counterparts + 10 species proxies | CC-BY-4.0, held out entirely |
E2 | **In-the-wild, long tail** | PlantWild v1 (59 disease classes only) | 10,702 of 18,542 | web imagery, 59 classes, 44–535 per class | NC-ND → **eval only, no weights redistributed** |
E3 | **Unseen crop, unseen family** | Cassava | 21,397 | 5 classes, zero overlap with PlantVillage crops | MIT claim unverified → local eval only |
E4 | **Micronutrient + arthropod on one crop** | CitrusUAT | 953 | Fe/Mg/Mn/Zn/N deficiency, mite, scale, leafminer — **none of these labels seen in training except N/Mg** | CC-BY-4.0 |
E5 | **Arthropod damage, grouped** | Maize Herbivory | 14,642 | caterpillar species × instar; split by `leaf_id` | CC-BY-4.0 |
E6 | **Abiotic vs biotic confusion** | ASDID soybean (per-class zips) | 9,981 | K deficiency sitting next to 7 diseases in the same field campaign | CC0-1.0 |

Minimum viable eval if you only download two more archives: **E1 (991 MB) + NWRD (609 MB)**. Then E4 (1.89 GB) — it is the most diagnostic of the six for this project.

### 6.4 Anti-leakage protocol (must be automated, not manual)

1. **Single-source rule.** One PlantVillage mirror, one PlantDoc mirror; the mirrors in §5.1–5.2 are blacklisted from training by repo id.
2. **pHash every image** entering either side. 64-bit dHash, Hamming ≤ 6 → collision. On collision, drop the **eval** copy (keeps eval clean and conservative, and the dropped count is itself a leakage metric worth reporting).
3. **Group-aware splitting** using `leaf_id` (PlantVillage, Maize Herbivory), specimen id (PLDD), base-name (BeejX), folder+filename (KhetLeaf, OLID). Never `train_test_split` on a flat file list.
4. **Source-stratified reporting.** Report per-bucket top-1 / macro-F1. Never pool E1–E6 into one "field accuracy" — the crops and class vocabularies differ.
5. **Freeze the eval manifest**: hash the sorted file list; any change is a new benchmark version.
6. **Report the abstain rate.** A 1B VLM that says "not sure" on `celery anthracnose` is behaving correctly; force-choice accuracy hides that.

### 6.5 Prompt/label design implications

The class vocabularies do not line up: PlantVillage encodes `crop___disease`, PlantDoc uses `Tomato leaf late blight`, DigiGreen uses `Late Blight` with a separate `crop` column, PlantWild uses lowercase `tomato late blight`, OLID uses abbreviations (`N_K`, `PLEI`). Normalise to a triple:

```
{"crop": "<common name>", "condition": "<disease|deficiency|pest|healthy>",
 "condition_name": "<canonical>", "severity": "<none|mild|moderate|severe>", "evidence": "<short visual justification>"}
```

Keep a `label → canonical` map per source in `data/processed/`, and score on `(crop, condition_name)`. Cross-source canonicalisation is where most of the real engineering effort will go — OLID's `PLEI_MIT` and DigiGreen's `Leaf Curl Virus; Thrips; Mites` need explicit rules, not a regex.

---

## 7. Recommended acquisition plan

### Stage A — training core, 1.88 GB (fits the budget)

```bash
mkdir -p data/raw && cd data/raw
pip install -U "huggingface_hub[cli]"

# 1. PlantVillage full, 855 MB, CC0-1.0  (43,356/10,948 leaf-grouped split in-column)
hf download geraldmc/plantvillage-full --repo-type dataset \
  --local-dir plantvillage_full

# 2. DigiGreen, 181 MB, CC-BY-4.0 (1,026 imgs, 74 crops, 145 diagnoses)
hf download DigiGreen/Crop_Disease_Images --repo-type dataset \
  --local-dir digigreen

# 3. KhetLeaf, ~344 MB, CC-BY-4.0 (3,386 imgs, 17 classes, field)
curl -L -o khetleaf.zip \
  "https://zenodo.org/api/records/22937994/files/KhetLeaf-v1.0.zip/content"
unzip -q khetleaf.zip -d khetleaf

# 4. MPLD, ~290 MB, CC-BY-4.0 (20,892 imgs, P deficiency x 5 devices)
curl -L -o mpld.zip \
  "https://zenodo.org/api/records/10041514/files/MPLD_databse.zip/content"
unzip -q mpld.zip -d mpld

# 5. Rice leaf (India), 208 MB, CC-BY-4.0 (5,932 imgs, 4 classes)
hf download Project-AgML/rice_leaf_disease_classification_india \
  --repo-type dataset --local-dir rice_india
```

Budget check: 855 + 181 + 344 + 290 + 208 = **1,878 MB**.

### Stage B — held-out eval, minimum viable (1.60 GB)

```bash
# E1. PlantDoc, 991 MB, CC-BY-4.0 — hold out ENTIRELY, do not train
hf download geraldmc/plantdoc-full --repo-type dataset --local-dir plantdoc
#    (alternates, same images: agyaatcoder/PlantDoc for bboxes,
#     KeenForgeAI/PlantDoc-corrected for XML annotations — pick ONE)

# E6-lite. NWRD wheat rust, 609 MB, CC-BY-4.0 (200 imgs, 3456x4608 field)
curl -L -o nwrd.zip "https://zenodo.org/api/records/21672928/files/NWRD.zip/content"
unzip -q nwrd.zip -d nwrd
```

### Stage C — the high-value eval assets, in priority order

```bash
# E4. CitrusUAT, 1.89 GB, CC-BY-4.0 — Fe/Mg/Mn/Zn/N + mite/scale/leafminer.
#     The single most diagnostic eval set for this project.
curl -L -o citrusuat.zip \
  "https://zenodo.org/api/records/8294078/files/CitrusUAT_dataset.zip/content"
unzip -q citrusuat.zip -d citrusuat

# E2. PlantWild v1, 2.71 GB, CC-BY-NC-ND-4.0 — EVAL ONLY, no derivatives.
hf download uqtwei2/PlantWild --repo-type dataset --include "plantwild.zip" \
  --local-dir plantwild && unzip -q plantwild/plantwild.zip -d plantwild

# E5. Maize herbivory, curated set only (~101 MB, not the 2.3 GB of raw scans),
#     CC-BY-4.0. Split by leaf_id.
curl -L -o maize_herb.zip \
  "https://zenodo.org/api/records/22821600/files/Maize_Leaf_Herbivory_Dataset.zip/content"
unzip -q maize_herb.zip -d maize_herb

# E3. Cassava, 5.12 GB, MIT claim unverified — local eval only.
hf download Engineer101/cassava-leaf-disease-classification \
  --repo-type dataset --local-dir cassava

# E6. ASDID soybean, CC0-1.0, 43.4 GB total — download per class instead:
#     https://datadryad.org/dataset/doi:10.5061/dryad.41ns1rnj3
#     potassium_deficiency.zip ~3.4 GB is the interesting one (abiotic vs biotic).
```

### Stage D — optional, per-crop only

```bash
# OLID I: never take all 14.5 GB. Smallest useful slice = bottle gourd part 1 (187 MB)
# or cucumber (731 MB, 4 classes, 249 imgs, two-thirds deficiency).
curl -L -o olid_cucumber.zip \
  "https://zenodo.org/api/records/8105154/files/cucumber.zip/content"
curl -L -o olid_class_dist.xlsx \
  "https://zenodo.org/api/records/8105154/files/class_distribution.xlsx/content"   # 10 KB

# PyriCane 22.5 GB / PLDD 15.8 GB / Agarwood 25.9 GB / DiaMOS 13.1 GB:
# all exceed budget. Per-class zips exist for PyriCane and PLDD if you need one class.
```

### Verify what you got (no full download required)

```bash
# Confirm image counts / class folders inside any remote zip via Range requests
python3 - <<'EOF'
import sys; sys.path.insert(0,'scripts')   # or inline the helper
from zipmember import cd
ents = cd("https://zenodo.org/api/records/22937994/files/KhetLeaf-v1.0.zip/content", 344200000)
print(len([e for e in ents if e["name"].lower().endswith(".jpg")]))   # 3386
EOF
```

---

## 8. What this census could not establish

1. **Sulphur deficiency and nutrient toxicity** — no labelled image dataset found anywhere. If the product must answer these, it has to be prompt/definition-driven (the Silphium and intermediate-wheatgrass PDFs at Zenodo `5915000` / `5914997` are good symptom references), not learned.
2. **A broad-spectrum field arthropod dataset** — nothing combines many pest taxa with field photography. DigiGreen is broad but n=1–4 per taxon; Maize Herbivory is deep but caterpillars-only and lab-scanned.
3. **Kaggle-only sets** (`Paddy Doctor` ~16 k rice, `Citrus Leaves` nutrient deficiency, `Maize in Field`) — could not be verified without credentials. Several have HF mirrors that were not audited here (`anthony2261/paddy-disease-classification`, `Project-AgML/paddy_disease_classification`, `notnova/Rice_Leaf_Dataset`). **Verify a mirror before trusting any count.**
4. **Mendeley Data** — API unreachable; the two promising maize nutrient/crop records are second-hand claims.
5. **Per-class counts** for CitrusUAT, DiaMOS, PyriCane, PLDD, Agarwood, FRDI, `daiv05`, Cassava, rice — the class *names* are verified, the per-class *counts* are not (Zenodo zips not enumerated for those).
6. **`timm/plant-pathology-2021` and `Engineer101/cassava` licenses** — both are uploader assertions without provenance. Do not redistribute either.
7. **Image dimensions** for every dataset except PlantVillage (256×256), KhetLeaf (256×256), MPLD (224×224), NWRD (3456×4608), DigiGreen (probe 461×1000). Others are marked "variable" because I did not sample them.

Every one of these gaps is recorded per-dataset in the `unverified` array of `data/processed/dataset_candidates.json`.
