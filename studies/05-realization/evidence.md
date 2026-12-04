# What the writer conveys

[Four replies from the same writer](../01-forecast/examples/11.md#generating-a-reply) · [Generated user and assistant turns](exchange.md)

## Reply category

On [240 MATCH turns](replies.json), Qwen wrote every reply. An automatic reader matched 1,492 of 1,630 labels on recorded human replies. Its accuracy on generated text is unknown.

| Selector | Reader agreed with selector | Reader agreed with human label |
|---|---:|---:|
| Direct generation | No separate choice | 158 |
| Text classifier | 169 | 155 |
| Qwen | 152 | 146 |
| Jebadiah | 194 | 154 |

The selectors choose different mixes of actions. Agreement with the selector alone cannot establish human fidelity.

## Specific facts

In [128 MultiWOZ cases](restatement.json), Jebadiah chose to repeat an earlier value 12 times. The writer repeated it in three of those cases and in 14 others. Even with the recorded human reply, the simulated assistant repeated the value in only 17 of the 29 cases where the original assistant did.

## Actions

The [Minecraft corpus](https://aclanthology.org/2024.lrec-main.444/) records block removals. In [21 corrections](results.json), targeting the latest placement matched 15 removal plans. Only three board updates matched after the simulated partner read the instruction.
