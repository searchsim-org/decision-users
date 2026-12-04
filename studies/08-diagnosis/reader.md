# Read a direct reply

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

Generate one greedy reply and score it with the supervised reply reader. The reader sees the generated text.

```text
Write only the next natural user reply. Preserve facts, allow changes supported by the conversation, and invent no private information.
<conversation JSON>
```


**Cases found at 84 / 165 / 328 inspections** 28 / 56 / 131

MATCH has 329 rejections or repairs among 1,630 proposals. Within each held-out participant fold, rank by objection score and inspect the top 5%, 10% or 20%, rounding up. Keep the assigned budgets even when alternatives cannot be scored. [Aggregate results](results.json).
