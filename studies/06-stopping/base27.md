# 27B v2.1 released

[Stopping](README.md) · [All studies](../../README.md)

Jebadiah. Use the last six messages and the checkpoint temperature.

```text
{"type": "noul", "instructions": "Will the user end the interaction now rather than continue working with the assistant?", "criteria": {"false": "Continue the interaction.", "true": "End the interaction."}}
```
Use the released parameters without adaptation.

**Brier / early / exact / missed** .1123 / 72 / 148 / 261

Use the development split to maximize exact endings with at most 10% early endings. Break ties by fewer early endings then higher threshold. Transfer to τ-USI. Probability error uses 5,030 decisions. Count the first threshold crossing in 481 complete sessions. A missing crossing counts as missed.

[Compare all sizes](sizes.md).
