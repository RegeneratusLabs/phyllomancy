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
| `apple_scab.jpg` | `258b7910a6767db698…` | `images/plantvillage/apple_scab/258b7910a6767db698.jpg`, label `Apple___Apple_scab` |
| `tomato_late_blight.jpg` | `bfd8e4b738c6ec11f7…` | `images/plantvillage/late_blight/bfd8e4b738c6ec11f7.jpg`, label `Tomato___Late_blight` |

The five files in `data/cases/` are the same two images, saved back out by the case writer,
paired with the full JSON payload each produced.

## Licence

CC0-1.0 is a public-domain dedication: no attribution is legally required, and the images
carry no share-alike obligation that would reach the surrounding Apache-2.0 code. The note
is here for provenance, not compliance.

PlantVillage itself is a separate scholarly resource; cite the original dataset if you use
these images in published work. See [`docs/DATASETS.md`](../../docs/DATASETS.md) for the
full verified census and per-dataset licence details.
