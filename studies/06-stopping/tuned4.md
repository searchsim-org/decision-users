# 4B v2 tuned

[Stop probabilities throughout a recorded conversation](example.md)

[Stopping](README.md) · [All studies](../../README.md)

Jebadiah. Use the last six messages and the checkpoint temperature.

```text
{"type": "noul", "instructions": "Will the user end the interaction now rather than continue working with the assistant?", "criteria": {"false": "Continue the interaction.", "true": "End the interaction."}}
```
Fit on 512 MultiWOZ conversations ending in goodbye. One shuffled pass (seed 0), batches of eight, binary cross entropy, AdamW at 0.00005 and gradient norm limit 1. LoRA rank 8, alpha 16, no dropout, query and value projections.

**Brier / early / exact / missed** .0505 / 44 / 166 / 271

Use the development split to maximize exact endings with at most 10% early endings. Break ties by fewer early endings then higher threshold. Transfer to τ-USI. Probability error uses 5,030 decisions. Count the first threshold crossing in 481 complete sessions. A missing crossing counts as missed.

[Compare all sizes](sizes.md).
