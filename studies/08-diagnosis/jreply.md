# Jebadiah scores candidates

[Generated candidates, copied labels and inspection results](alternatives.md)

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

Generate with Qwen. Score label, evidence and reply together using the [decision question](../01-forecast/jebadiah.md) in both orders. Reversal changed 530 of 1,471 top choices.

```text
Consider the actual appointment proposal and any expressed preferences. For each response category in the given order, propose one distinct short next user utterance referring to this proposal. Use only visible facts. Never invent a personal constraint. Copy a short exact substring from one visible message as evidence for each alternative. Return only a JSON array of four objects with string keys quote and reply. Categories: ["Accept or confirm", "Reject or repair a misunderstanding", "Ask for help or clarification", "Other or mixed reply"]
<conversation JSON>
```


**Cases found at 84 / 165 / 328 inspections** 29 / 47 / 88

MATCH has 329 rejections or repairs among 1,630 proposals. Within each held-out participant fold, rank by objection score and inspect the top 5%, 10% or 20%, rounding up. Keep the assigned budgets even when alternatives cannot be scored. [Aggregate results](results.json).

Among the 1,471 scored sets, callers began 244 replies with “no.” Only 54 of those sets offered that opening. This checks wording only. People can object in other words.
