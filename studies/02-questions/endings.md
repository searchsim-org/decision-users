# Does giving reasons change the stop probability?

[Examples](examples.md) · [Methods](README.md)

Each pair of rows gives the two models’ stop probabilities for the same recorded τ-USI decision. We took the first available example in each indicated group. The survey describes the session afterward. Neither model saw it. The [direct question](direct.md) asks whether to end. The [second](reasons.md) explains the choices. The [third](fourways.md) splits each choice into two reasons.

| Observed decision | Model | Direct | Explained | Four choices |
| --- | --- | --- | --- | --- |
| Continued | Jev | 0.03 | 0.02 | 0.03 |
| Continued | Microsoft | 0.00672 | 0.00707 | 0.00431 |
| Stopped after completion | Jev | 0.02 | 0.03 | 0.09 |
| Stopped after completion | Microsoft | 0.00629 | 0.0154 | 0.01138 |
| Stopped after a policy restriction | Jev | 0.91 | 0.89 | 0.83 |
| Stopped after a policy restriction | Microsoft | 0.97129 | 0.99076 | 0.96255 |
| Stopped after failure | Jev | 0.53 | 0.65 | 0.62 |
| Stopped after failure | Microsoft | 0.42673 | 0.86242 | 0.71788 |

In the failure example, explaining the choices raised Microsoft’s stop probability from .43 to .86. Both models still missed the completion example at a .5 cutoff.
