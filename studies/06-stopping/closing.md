# Closing expressions

[Stopping](README.md) · [All studies](../../README.md)

Use closing language in the visible exchange. No generative prompt.

**Task-weighted Brier loss** .1049

τ-USI. Compare the same 4,268 of 5,044 turns, weighting tasks equally. Missing predictions can change the ordering. The target is the explicit stop.

Apply this case-insensitive expression to the last visible assistant message. A match predicts stop.

```text
\b(anything else|anything more|anything further|happy to help|glad (?:i|we) could help|have a (?:great|nice|good) day|you(?:'re| are) welcome)\b
```
