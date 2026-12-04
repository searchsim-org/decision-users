# Order sensitivity on MultiWOZ

[See what the writer did with the decision](../05-realization/exchange.md)

[Designing the choice](README.md) · [All studies](../../README.md)

128 turns. State contains conversation, field, previously_mentioned and assistant_mentioned. Use the same two scoring procedures as [MATCH](../01-forecast/qwen.md), with two letters.

```text
Will the user explicitly restate the earlier value next?
A. Explicitly restate the earlier value for this field
B. Respond without restating that value
```


**Changes, Qwen / Jebadiah** 121 / 2

Reverse the answers, map predictions back to the same labels and count changes in the top choice. [Counts](../01-forecast/order.json).
