# How much did four training participants tell us?

[Examples](examples.md) · [Methods](README.md)

The user [chose 11 a.m.](examples/11.md) We recomputed the probability of acceptance or confirmation for this exchange with the first training sample (seed 0). The classifier saw replies from other participants. The last two columns add the decision model’s or LLM’s forecasts to its text features.

| Training participants | Classifier | With decision model | With LLM |
| --- | --- | --- | --- |
| 4 | 0.90994 | 0.91555 | 0.90673 |
| 12 | 0.9451 | 0.94514 | 0.94959 |
| All available | 0.85496 | 0.85335 | 0.85165 |

All three variants favored the recorded response type. The [study averages](supervision.json) use all four probabilities across held-out turns.
