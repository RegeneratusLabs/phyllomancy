# Phyllomancy

> **φυλλομαντεία** — divination by leaves.

Offline leaf diagnosis. A 1B vision model reads *observation* tags off a photograph; a
deterministic knowledge base turns those tags, plus a few questions, into a ranked
differential that names the organism **and** the soil or biological cause behind it —
then speaks only in organic and regenerative corrections.

Sibling to [AUGURY](https://github.com/RegeneratusLabs/AUGURY), which reads weeds as
indicators of soil state. Same idea from the other end: AUGURY reads the community as a
sign of the soil, Phyllomancy reads the leaf as a sign of cause.

---

## The rule that shapes everything

> **A photograph shows a pattern; it does not show a cause.**

Every visual diagnosis this produces is a *hypothesis generator*. Confirmation needs at
least one of: a soil test, a tissue test, a hand lens, a moisture/pH/EC measurement, or
pathogen isolation. The engine is built to say "cannot be told from a photo" where that
is the truth, and to grade its own evidence rather than assert.

That constraint is not a disclaimer bolted on the end — it is why the architecture looks
the way it does:

| Layer | What it does | Why |
|---|---|---|
| Image gate | Rejects small, dark, blown-out or soft photos before inference | A bad photo produces a confident wrong answer, which is worse than a reshoot |
| Vision | Returns **tags only**, from a closed vocabulary, as constrained JSON | A 1B model is a usable observer and an unreliable narrator |
| Evidence | Weighs observations: vision `0.8`, user-confirmed `1.4`, test `2.2` | A human with a hand lens beats the model; a lab test beats both |
| Knowledge base | Scores 112 condition cards into a ranked differential | Deterministic, inspectable, auditable — and it carries the reasoning |
| Report | Markdown with hypotheses, alternatives, confidence and "do not" clauses | Advice without a contraindication is a liability |

## How a diagnosis runs

1. **Quality check** — resolution, mean brightness, contrast and edge sharpness. Fails
   with "steady the camera and refocus" instead of guessing.
2. **Vision pass** — `llama-server` on `127.0.0.1` runs MiniCPM-V 4.7 1B (Q4_K_M) with an
   f16 mmproj. The prompt demands the same constrained observation JSON every time, and a
   small repair pass catches the places where a 1B model colours outside the lines.
3. **Questionnaire** — leaf age (mobile vs immobile nutrient logic), pattern geometry,
   weather and soil context, any tests the grower already has.
4. **Differential** — observations, weighted by source, are scored against 112 condition
   cards covering pathogens, pests and nutrient disorders, with per-crop shortlists so
   unlikely candidates don't crowd the top.
5. **Report** — ranked hypotheses, the alternatives that remain, what would confirm or
   rule each out, and organic-only corrections with confidence grades.

No network access beyond `127.0.0.1`. The HTTP app is stdlib only, with no CDN, no
external fonts and no telemetry.

## Current state — honestly

`eval/zeroshot_results.json`, 40 images across 20 classes:

| | accuracy |
|---|---|
| model, asked directly | **20%** |
| model + knowledge base | **40%** |

The knowledge base doubles a 1B model's hit rate. That is the thesis, and also the
ceiling right now. This is a research prototype on CPU-only hardware, not a product, and
it should not be used to make a spraying decision.

## Layout

```
src/leafdx/          the engine
  vision.py            llama.cpp lifecycle, constrained JSON schema, repair pass
  kb.py                condition cards, evidence weighting, differential scoring
  service.py           image gate + orchestration, shared by CLI and web
  report.py            markdown rendering
  taxonomy.py          crops, nutrients, closed tag/type vocabulary, shortlists
  cli.py               analyze / conditions / check / serve
  server.py            stdlib HTTP API + single-page UI
web/                 the UI (vanilla JS, no build step) and two sample photos
data/knowledge/      112 condition cards + reference notes
data/cases/          five worked examples (input photo + full JSON payload)
docs/                DATASETS.md, RESEARCH_MINERAL_PESTS.md
  ├─ DATASETS.md       verified census of 33 open datasets, byte-exact, licence-checked
  └─ RESEARCH_MINERAL_PESTS.md   the agronomic evidence base: O/I/R statement types,
                                 S/M/L/A evidence grades, cited and fetch-verified
scripts/ingest.py    normalise open datasets into one content-addressed manifest
training/build_sft.py  build the SFT corpus from that manifest
eval/                zero-shot evaluation results
tests/               reserved (see tests/README.md for what the validator covers)
```

`docs/RESEARCH_MINERAL_PESTS.md` is the part worth reading even if you never run the
code. It grades a *mechanism* separately from a *field recommendation*, because knowing
that silicon deposits in the epidermis (strong) is not the same as knowing your product at
your rate will change your epidemic (thin).

## Running it

Python 3.12+. Runtime dependency is Pillow alone (`pyarrow` too, if you run the parquet
ingest path).

```bash
python -m venv .venv && . .venv/bin/activate
pip install pillow
```

You supply two things this repo deliberately does not commit:

**Model weights** — MiniCPM-V 4.7 1B (Apache-2.0, [openbmb/MiniCPM-V](https://github.com/openbmb/MiniCPM-V),
[weights on Hugging Face](https://huggingface.co/openbmb)):

```
models/minicpm-v-4.7-1b/MiniCPM-V-4_7-1B-Q4_K_M.gguf
models/minicpm-v-4.7-1b/mmproj-model-f16.gguf
```

**A llama.cpp build** with vision support, at `bin/llama.cpp/llama-server`.

Then, from the repository root:

```bash
export PYTHONPATH=src

# validate the knowledge base: tag vocabulary, types, per-crop shortlists
python -m leafdx.cli check

# what the engine can actually tell you about a crop
python -m leafdx.cli conditions --crop tomato

# one photo, with or without the model in the loop
python -m leafdx.cli analyze web/samples/tomato_late_blight.jpg --crop tomato --age old
python -m leafdx.cli analyze web/samples/tomato_late_blight.jpg --no-model --pattern interveinal

# the local web app
python -m leafdx.cli serve --open
```

`PYTHONPATH=src` rather than `pip install` is intentional: the engine resolves `web/`,
`data/` and `models/` relative to the checkout (`Path(__file__).parents[2]`), so it runs
from a checkout, not from site-packages.

### Rebuilding the data pipeline

Not needed to use the engine, but this is the path from open datasets to fine-tuning
corpus:

```bash
pip install pyarrow
python scripts/ingest.py          # datasets -> content-addressed images + manifest.jsonl
python training/build_sft.py      # manifest + condition cards -> train/val JSONL
```

`build_sft.py` reuses `leafdx.vision._prompt` verbatim, so the training prompt and the
inference prompt cannot drift apart silently. SFT data is ignored by git — it is derived,
and the raw datasets have to be fetched first anyway. See `docs/DATASETS.md` for which
ones, their licences, and exactly how each count was verified.

## Known gaps

- The package is still named `leafdx` and the web UI is branded "Leafwise"; the rename to
  Phyllomancy is pending.
- No packaging (`pyproject.toml`), because the checkout-relative root resolution above
  would need reworking first.
- `tests/` holds only a README. The KB validator (`leafdx.cli check`) is the only
  automated check.
- 40 evaluation images is a small sample; the per-class numbers in
  `eval/zeroshot_results.json` are two images per class.

## Licence and scope

Code Apache-2.0. Model weights Apache-2.0 (openbmb). Dataset licences vary — per-dataset,
verified in `docs/DATASETS.md`; check before redistributing anything derived from them.

The demo photographs in `web/samples/` are PlantVillage images, served via the
`geraldmc/plantvillage-full` mirror, which tags itself CC0-1.0. Provenance is recorded with
SHA-1 evidence in [`web/samples/README.md`](web/samples/README.md): both files hash onto
records already in the training manifest, so this is a checked claim rather than a
remembered one. The images sit **outside** this repository's Apache-2.0 grant — that
mirror's tag disagrees with the CC-BY-SA-3.0 the same corpus carries under another mirror,
and that note records the residual risk plus how to drop the images if you need a purely
Apache-2.0 repository.

No synthetic pesticide advice, and no home remedy presented as a cure. Regulatory
statements are US-centric (USDA National Organic Program) with the explicit warning that
other jurisdictions differ. This is agronomic decision support, not a prescription — and
not a substitute for a soil test, a tissue test, or an extension officer.
