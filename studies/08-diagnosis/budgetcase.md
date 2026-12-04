# Which replies would we inspect with fewer labels?

[Examples](examples.md) · [Methods](README.md)

We recomputed the rank of [one accepted appointment](../01-forecast/examples/11.md) using the first participant sample (seed 0). Rank 1 means the highest objection score. We would inspect the first 30 of 297 offers in this fold.

| Training participants | Rank with human labels | Rank with added decision supervision |
| --- | --- | --- |
| 1 | 253 | 280 |
| 2 | 256 | 275 |
| 4 | 270 | 283 |

Neither method selected this exchange. The user accepted, so skipping it was appropriate. [Results across training samples](label_budget.json).
