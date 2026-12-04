# Would the user start with a negative answer?

[Examples](examples.md) · [Methods](README.md)

We fitted the classifiers again. For each dataset we took the first negative opening in the evaluation split. Training used the other two datasets. Each number is the probability of a negative opening.

| Held out | Text | Two decisions | Text and question features | Two decisions with features |
| --- | --- | --- | --- | --- |
| CoSQL | 0.21358 | 0.22047 | 0.21729 | 0.21106 |
| MultiWOZ | 0.06461 | 0.12224 | 0.06168 | 0.11791 |
| τ-USI | 0.08269 | 0.08089 | 0.07874 | 0.10658 |

The two decisions are whether the user gives a yes-or-no answer and, if so, whether it is negative. On the MultiWOZ turn, splitting the decision almost doubled the probability of the observed opening. Every classifier still ranked another opening first. See the full results for [CoSQL](cosql.md), [MultiWOZ](multiwoz.md) and [τ-USI](tau.md).
