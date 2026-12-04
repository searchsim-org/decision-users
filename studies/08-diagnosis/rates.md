# How often did users object?

Each percentage averages the same 43 users. For each user we first averaged their eligible turns under that strategy. The model columns give predicted probabilities.

| Options | Confirmation | Observed | Decision model | LLM | Classifier |
|---:|---|---:|---:|---:|---:|
| 1 | None | 38.4% | 12.8% | 22.0% | 41.6% |
| 1 | Implicit | 30.7% | 13.9% | 22.6% | 32.7% |
| 1 | Explicit | 38.7% | 17.1% | 26.2% | 37.4% |
| 2 | None | 7.1% | 10.3% | 7.0% | 10.5% |
| 2 | Implicit | 12.5% | 8.9% | 7.5% | 10.1% |
| 2 | Explicit | 8.9% | 7.0% | 5.5% | 12.4% |
| 4 | None | 0.0% | 4.9% | 2.6% | 1.1% |
| 4 | Implicit | 0.0% | 5.4% | 3.2% | 1.2% |
| 4 | Explicit | 0.0% | 4.9% | 1.6% | 2.1% |

With no confirmation, offering two choices instead of one reduced observed objections by 31.3 percentage points. The decision model predicted a drop of about 2.5 points. [Compare all 36 differences](evaluate.md) or [recompute them](strategy.py).
