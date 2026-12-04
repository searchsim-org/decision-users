# Which exchanges would we inspect?

[A recorded rejection and four generated replies](../01-forecast/rejection.md)

Sort the four public exchanges by the probability of rejection or repair. Click a turn to see what the user actually said. None of these four replies was labeled rejection or repair. They show how the scores differ. The [full evaluation](budget.md) ranks within each test fold. Its supervised detector learns rejection directly. We omit the four-class classifier here.

| Model | Turn | Predicted probability | Recorded reply type |
|---|---:|---:|---|
| Decision model | [5](../01-forecast/examples/5.md) | 10.890% | Other or mixed reply |
| Decision model | [15](../01-forecast/examples/15.md) | 6.757% | Accept or confirm |
| Decision model | [11](../01-forecast/examples/11.md) | 4.420% | Accept or confirm |
| Decision model | [2](../01-forecast/examples/2.md) | 2.870% | Accept or confirm |
| LLM | [5](../01-forecast/examples/5.md) | 1.476% | Other or mixed reply |
| LLM | [2](../01-forecast/examples/2.md) | 0.013% | Accept or confirm |
| LLM | [15](../01-forecast/examples/15.md) | 0.004% | Accept or confirm |
| LLM | [11](../01-forecast/examples/11.md) | 0.001% | Accept or confirm |

[Recalculate these scores](../01-forecast/inspect_scores.py). Each score averages the two option orders.
