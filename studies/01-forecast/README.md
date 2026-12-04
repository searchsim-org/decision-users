# Forecasting replies

[Examples by question](examples.md)

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

[All studies](../../README.md)

Predict the next reply from the dialogue through an appointment suggestion. Compare probability error and top choices.

[Aggregate analysis](evidence.md)

- [Qwen3-8B](qwen.md)
- [Jebadiah 4B v2](jebadiah.md)
- [Class frequencies](frequencies.md)
- [Text classifier](classifier.md)
- [Four training callers](four.md)
- [Twelve training callers](twelve.md)
- [All training callers](all.md)

## Recompute the two supervised baselines

From this directory, use Python 3.11 or later with scikit-learn and SciPy. Run `python3 replay.py /path/to/match.zip`. The [loader](corpus.py) checks the original archive hash. The [replay](replay.py) separates callers across five folds and prints aggregate scores. The [model utilities](match.py) build inputs and score predictions. Neural inference requires the corresponding checkpoints and runtimes.
