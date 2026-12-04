# Binary text classifier on MATCH

[Compare strategies](evaluate.md) · [All studies](../../README.md)

Fit logistic regression directly to rejection or repair versus all other replies. Use the [text features](../01-forecast/classifier.md) and [user splits](../01-forecast/replay.py) of the four-class study. Fit both vocabularies on training users only. Use C = 2 and at most 400 iterations. Score each offer with the probability of the positive class. The latest question and earlier dialogue are visible. The reply and strategy label are withheld.

| One appointment | Two | Four |
|---:|---:|---:|
| 37.2% | 11.0% | 1.5% |

Each rate gives equal weight to 43 users and three confirmation strategies across 1,519 offers.

The predictor ranked 30 of 33 non-tied pairs in the observed direction. Its mean absolute error across all 36 differences was 2.36 percentage points (95% user bootstrap interval 1.81–4.93).

[All nine rates](strategy.json) · [Recalculate the comparisons](strategy.py)
