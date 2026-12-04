# Twelve training callers

[How much did four training participants tell us?](limited.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

Train only on offer responses. Average loss over five participant subsets.

**Brier loss, text / plus Jebadiah / plus Qwen** .3278 / .3283 / .3250

Compare the text predictor alone and with each frozen forecast on held-out participants. Lower is better. [Full estimates](supervision.json) · [Qwen input](qwen.md) · [Decision input](jebadiah.md).

Append four class probabilities per model separately. Use the same participant ordering as [four callers](four.md).
