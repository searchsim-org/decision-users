# Comparing assistant strategies

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

MATCH users heard one, two or four appointment options. The assistant confirmed details explicitly, implicitly or not at all. We asked how often users would object under each of these nine strategies. Follow each row for the inputs and scoring method.

| Source | One | Two | Four | Error in differences (points) |
|---|---:|---:|---:|---:|
| [Human users](strategy-human.md) | 35.9% | 9.5% | 0.0% | — |
| [Jebadiah 4B v2](strategy-decision.md) | 14.6% | 8.7% | 5.1% | 14.10 |
| [Qwen3-8B](strategy-llm.md) | 23.6% | 6.7% | 2.5% | 8.22 |
| [Binary text classifier](strategy-binary.md) | 37.2% | 11.0% | 1.5% | 2.36 |

Average the turns for each user under each strategy, then average the 43 complete users. The table combines the three confirmation strategies. For error, keep all nine strategies separate. Subtract the two objection rates in each of 36 pairs. Average the absolute distance from the observed difference. Include human ties for error and exclude them for direction. Intervals resample users together across methods 4,000 times with fitted predictions held fixed.

[Aggregate rates and intervals](strategy.json) · [Recalculate from those rates](strategy.py)

## When the assistant changes its strategy

Keep test users out of training. Train the binary classifier on one offer size and compare the six strategies using the other two sizes. Use the same fitted classifier for both sizes in each user fold. The frozen models receive the same test histories. Average the 15 pair errors within each rotation, then weight the two estimable rotations equally.

| Mean error in percentage points | All eligible offers | First eligible offer per conversation |
|---|---:|---:|
| Decision model | 10.80 | 28.10 |
| LLM | **7.12** | 30.12 |
| Binary classifier | 13.90 | **24.28** |

Training on four options alone supplied no positive class. The aggregate file retains the frozen predictions’ errors for that rotation separately. Rotation keys 0, 1 and 2 denote training on one, two and four options respectively.

All predictions use recorded histories. Lower objection rates can reflect the opportunity to choose among alternatives. They do not establish satisfaction. Comparing different live assistants against human ratings remains a separate question.

[Inspect all nine strategies before averaging over confirmation styles](rates.md).
