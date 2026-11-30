# Tests

Reserved, and currently empty. The only automated check in the repository is the knowledge
base validator, which ships as a CLI subcommand rather than a test:

```bash
export PYTHONPATH=src
python -m leafdx.cli check
```

It asserts three things, and exits non-zero if any fails:

- every condition card's tags exist in the closed `TAGS` vocabulary and its `type` is one
  of the known `TYPES` (`src/leafdx/taxonomy.py`);
- every per-crop shortlist id resolves to a real condition card;
- the model weights are present at the expected path (reported, not enforced).

What is missing, and what a real suite would cover: the evidence-weighting and scoring
behaviour in `src/leafdx/kb.py`, the image quality gate in `src/leafdx/service.py`, the
JSON repair path in `src/leafdx/vision.py` (which is where a 1B model most often breaks the
contract), and a regression set pinned to `eval/zeroshot_results.json`.
