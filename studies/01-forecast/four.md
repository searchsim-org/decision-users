# Four training callers

[How much did four training participants tell us?](limited.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

Train only on offer responses. Average loss over five participant subsets.

**Brier loss, text / plus Jebadiah / plus Qwen** .3470 / .3472 / .3435

Compare the text predictor alone and with each frozen forecast on held-out participants. Lower is better. [Full estimates](supervision.json) · [Qwen input](qwen.md) · [Decision input](jebadiah.md).

Append four class probabilities to the text features, one model at a time. Sample participants by sorting SHA-256 of seed/participant within the training folds, seeds 0–4.
