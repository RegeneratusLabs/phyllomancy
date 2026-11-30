# Sample images

Two leaf photographs, used as demo inputs for the CLI and the web UI:

| File | Original label | PlantVillage class |
|---|---|---|
| `apple_scab.jpg` | `Apple___Apple_scab` | apple scab |
| `tomato_late_blight.jpg` | `Tomato___Late_blight` | tomato late blight |

## Provenance

Both are PlantVillage images, taken from the same corpus the engine is trained on and
served as **CC0-1.0** through the Hugging Face mirror
[`geraldmc/plantvillage-full`](https://huggingface.co/datasets/geraldmc/plantvillage-full)
(38 classes, 54,304 images, 855 MB).

This is verifiable rather than asserted. `scripts/ingest.py` names every ingested image by
the SHA-1 of its original bytes, and both demo files hash to entries already in the
training manifest:

| File | SHA-1 | Matching manifest record |
|---|---|---|
| `apple_scab.jpg` | `258b7910a6767db698…` | `data/processed/images/plantvillage/apple_scab/258b7910a6767db698.jpg`, label `Apple___Apple_scab` |
| `tomato_late_blight.jpg` | `bfd8e4b738c6ec11f7…` | `data/processed/images/plantvillage/late_blight/bfd8e4b738c6ec11f7.jpg`, label `Tomato___Late_blight` |

The five files in `data/cases/` are the same two images, saved back out by the case writer,
paired with the full JSON payload each produced.

## Licence

The two images are **not covered by the repository's Apache-2.0 grant**. They carry
whatever terms PlantVillage itself carries — and that is less settled than a CC0-1.0 tag
suggests, so the gap is recorded here rather than papered over:

- `geraldmc/plantvillage-full` is a third-party re-release that tags itself CC0-1.0.
- The same 54k-image corpus is recorded in [`docs/DATASETS.md`](../../docs/DATASETS.md)
  under a second mirror, `mohanty/PlantVillage`, as **CC-BY-SA-3.0** — a share-alike term.
- A re-uploader cannot relax the original rights-holder's terms. If the Mohanty
  designation is authoritative, these images are share-alike rather than public domain.

Nothing inside this repository can settle that; it needs the PlantVillage authors' own
statement. Treat the images as carrying PlantVillage's terms. **If you need a repository
that is cleanly Apache-2.0-only, delete the seven JPEGs** (`web/samples/*.jpg` and the five
copies in `data/cases/`): nothing depends on them, and `phyllomancy.cli analyze` works on any
leaf photo you supply.

PlantVillage is a separate scholarly resource; cite the original dataset if you use these
images in published work. See [`docs/DATASETS.md`](../../docs/DATASETS.md) for the full
verified census and per-dataset licence details.
