# How did the forecasts change after training?

[When did each model stop?](sessions.md)

We stopped at the first turn that met the model’s development threshold. Across 481 recorded sessions, training helped every size recognize more endings. Each also stopped early more often.

| Model | Brier loss | Early | Exact | Missed |
|---|---:|---:|---:|---:|
| [4B v2 released](base4.md) | .0699 | **22** | 124 | 335 |
| [4B v2 tuned](tuned4.md) | .0505 | 44 | 166 | 271 |
| [9B v2.1 released](base9.md) | .0909 | 45 | 136 | 300 |
| [9B v2.1 tuned](tuned9.md) | **.0497** | 61 | 177 | 243 |
| [27B v2.1 released](base27.md) | .1123 | 72 | 148 | 261 |
| [27B v2.1 tuned](tuned27.md) | .0517 | 92 | **182** | **207** |

[Follow one session](example.md) to see why ranking the last turn highest can still miss the ending. [Live results](live.md) measure what happens when the simulator can actually end a conversation.
