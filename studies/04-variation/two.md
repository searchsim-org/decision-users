# Two successive choices

[The same question with three generated replies](example.md)

[Variation across replies](README.md) · [All studies](../../README.md)

Sample whether to use a marker and, if so, its sign. Append the corresponding instruction. [Training comparison](../02-questions/cosql.md).

**Counts** 13 / 6 / 82

Qwen3.5-2B writes one reply per turn. Provide visible history, the latest question and any available private goal fact. Compare 119 of 120 sampled turns across CoSQL, MultiWOZ and τ-USI. Humans used 13 negative openings. Count the generated negatives, their overlap with the human negatives and all matching opening classes.

```text
Continue the conversation as the human user. Write one brief natural reply in English. Answer the latest message directly. Use only supported personal or task details. Return only what the human user would say.

```

We appended exactly one of these lines to the conversation in the user message. The classifier chose which one.

```text
Reply plan: Begin with something other than an explicit yes or no. Then continue naturally.
Reply plan: Begin with an explicit affirmative marker such as Yes. Then continue naturally.
Reply plan: Begin with an explicit negative marker such as No. Then continue naturally.
```
