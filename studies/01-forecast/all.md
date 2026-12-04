# All training callers

[How much did four training participants tell us?](limited.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

Use every available training participant, restricting training to offer responses.

**Brier loss, text / plus Jebadiah / plus Qwen** .3119 / .3126 / .3104

Compare the text predictor alone and with each frozen forecast on held-out participants. Lower is better. [Full estimates](supervision.json) · [Qwen input](qwen.md) · [Decision input](jebadiah.md).

Append all four probabilities from one model at a time to the text features.
