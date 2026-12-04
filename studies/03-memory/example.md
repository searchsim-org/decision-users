# Which offer did the player choose?

[Study](support.md) · [Public data and replay](evidence.md)

In one recorded bargaining round, player 1 could choose between two offers. The numbers are points for players 1, 2 and 3, respectively.

| Offer | Points | Other players currently supporting it |
|---|---|---:|
| Earlier | 40, 30, 30 | 1 |
| Latest | 30, 40, 30 | 0 |

Player 1 chose the earlier offer. It also paid that player more, so this example alone cannot tell us why. Across 925 choices, including current support raised correct predictions from 518 to **674**.

This study uses recorded selections. There is no generated dialogue or LLM prompt. To inspect this case in the [replay](replay.py), load the pinned files, call `replay(events, finals, folds)` and inspect `rows[16]`. The menu is chronological. Column 7 of the zero-indexed feature matrix counts other coalition members currently supporting each offer.
