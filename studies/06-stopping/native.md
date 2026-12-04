# UserLM-2.0

[Would the simulator end the conversation?](draws.md)

[Stopping](README.md) · [All studies](../../README.md)

Use the task as the system message and the visible history as chat turns. Draw two continuations of at most 256 tokens. Identify the native end token. Estimate squared loss from independent draws.

**Task-weighted Brier loss** .0985

τ-USI. Compare the same 4,268 of 5,044 turns, weighting tasks equally. Missing predictions can change the ordering. The target is the explicit stop.

For independent sampled indicators a and b and the observed event y, estimate squared error with (a − y)(b − y). An unfinished sample is missing.
