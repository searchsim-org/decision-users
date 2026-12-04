# When would the model stop?

[Released 4B model](base4.md) · [After training](tuned4.md) · [Live comparison](live.md)

At each recorded opportunity we showed Jebadiah up to six messages and asked the [same binary question](base4.md). These are the saved probabilities for one complete τ-USI session. The user stopped at the fourth opportunity.

| Opportunity | Human choice | Released | After training |
|---|---|---:|---:|
| 1 | Continue | .06921 | .00069 |
| 2 | Continue | .09851 | .00128 |
| 3 | Continue | .14818 | .00324 |
| 4 | Stop | .51178 | .31817 |
| Threshold learned on development dialogues | | .68735 | .51337 |

Both models gave the final turn their highest score. Neither reached its threshold. Both missed the ending. A comparison that only asked which turn ranked highest would count both as correct.

Across 481 complete sessions, training raised exact matches from 124 to **166** and early stops from 22 to 44. This replay produced probabilities at recorded turns. The separate live study let the model end conversations.
