# Supervised objection score

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

Use the held-out objection probability from the [text classifier](../01-forecast/classifier.md). No generation.

**Cases found at 84 / 165 / 328 inspections** 58 / 109 / 184

MATCH has 329 rejections or repairs among 1,630 proposals. Within each held-out participant fold, rank by objection score and inspect the top 5%, 10% or 20%, rounding up. Keep the assigned budgets even when alternatives cannot be scored. [Aggregate results](results.json).
