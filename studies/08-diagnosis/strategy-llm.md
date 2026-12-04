# Qwen3-8B on MATCH

[Compare strategies](evaluate.md) · [All studies](../../README.md)

Use the [exact prompt and scoring settings](../01-forecast/qwen.md). Normalize the four letter scores in each order, align the labels and average the two probabilities of rejection or repair. This measures the LLM as a predictor. It does not generate a reply.

| One appointment | Two | Four |
|---:|---:|---:|
| 23.6% | 6.7% | 2.5% |

Each rate gives equal weight to 43 users and three confirmation strategies across 1,519 offers.

The predictor ranked 31 of 33 non-tied pairs in the observed direction. Its mean absolute error across all 36 differences was 8.22 percentage points (95% user bootstrap interval 6.82–10.03).

[All nine rates](strategy.json) · [Recalculate the comparisons](strategy.py)
