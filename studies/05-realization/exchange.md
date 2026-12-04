# What the assistant heard

[Restating a detail](repeatfact.md) · [Decision question](../02-questions/repeat.md)

In [MultiWOZ 2.2, MUL1881, turns 8–10](https://github.com/budzianowski/multiwoz/blob/master/data/MultiWOZ_2.2/dev/dialogues_001.json), the user changed plans when the assistant had no nightclub to suggest.

> **Recorded user**  Thanks, I need a place to go too. What about a nightclub in the west?
>
> **Recorded assistant**  there are no night clubs on the west sorry

We withheld the next human reply. Both simulations started here. Qwen3-8B wrote the user turn and, in a separate call, the assistant response.

### LLM alone

> **Simulated user**  There are no night clubs on the west sorry.
>
> **Assistant**  I'm sorry, there are no nightclubs in the west area. Would you like assistance with anything else?

### Decision model and the same writer

Jebadiah assigned 81.7% probability to responding without restating the earlier value. The writer received that instruction.

> **Simulated user**  there are no night clubs on the west sorry
>
> **Assistant**  I'm sorry, there are no nightclubs in the west area. Would you like me to suggest some other entertainment options in Norwich?

### Recorded reply

> **User**  Perhaps a college, then. Could you recommend one?

Both simulated replies repeated the assistant. Neither asked about a college. The annotated values here were “nightclub” and “night clubs.” That spelling difference illustrates why literal repetition alone cannot measure whether a user held on to a preference.

The assistant received the history plus the generated turn and this instruction:

~~~text
Write the next task assistant response using the visible conversation. Do not invent database results.
~~~

This is one generated exchange per condition, with the original wording preserved. See the [128-case results](restatement.json). Recorded excerpts are from [MultiWOZ](https://github.com/budzianowski/multiwoz).
