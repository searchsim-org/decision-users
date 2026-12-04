# Would the simulator end the conversation?

[Examples](examples.md) · [Methods](README.md)

These are the first available continuation and ending with all three outputs in the τ-USI comparison. They need not come from the same conversation. UserLM-2.0 generated two continuations per opportunity. A zero means it did not emit its end token. The other columns give stop probabilities.

| Human choice | UserLM draws | Qwen3-8B | Strands |
| --- | --- | --- | --- |
| Continue | [0, 0] | 0.32082 | 0.04793 |
| Stop | [0, 0] | 0.06009 | 0.28163 |

UserLM continued both times at the observed ending. Two draws cannot establish that its stop probability was zero. [How we scored the draws](native.md) · [A complete sequence of decisions](example.md).
