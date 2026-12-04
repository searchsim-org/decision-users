# What changed after calibration?

[Examples](examples.md) · [Methods](README.md)

Each table shows one held-out turn. Observed is 1 when the human reply carried that label. Each row is a separate yes-or-no forecast. Several labels can apply. The adjustment was fitted on earlier data.

## [CoSQL](database.md)

| Label | Observed | Jev | Adjusted Jev | Qwen | Training rate |
| --- | --- | --- | --- | --- | --- |
| AFFIRM | 0 | 0.21 | 0.0675 | 0.05 | 0.0775 |
| AMBIGUOUS | 0 | 0.34 | 0.12303 | 0.02 | 0.08474 |
| CANNOT_ANSWER | 0 | 0.18 | 0.05641 | 0.01 | 0.02443 |
| CANNOT_UNDERSTAND | 0 | 0.14 | 0.04245 | 0.01 | 0.00754 |
| GOOD_BYE | 0 | 0.12 | 0.0358 | 0.15 | 0.01357 |
| GREETING | 0 | 0.1 | 0.02937 | 0.01 | 0.0009 |
| INFER_SQL | 0 | 0.39 | 0.14829 | 0.05 | 0.04252 |
| INFORM_SQL | 1 | 0.5 | 0.21403 | 0.55 | 0.55097 |
| NEGATE | 0 | 0.19 | 0.06004 | 0.05 | 0.00392 |
| NOT_RELATED | 0 | 0.19 | 0.06004 | 0.05 | 0.00694 |
| THANK_YOU | 0 | 0.36 | 0.13283 | 0.1 | 0.22407 |

## [IARD](movies.md)

| Label | Observed | Jev | Adjusted Jev | Qwen | Training rate |
| --- | --- | --- | --- | --- | --- |
| ACC | 0 | 0.08 | 0.01386 | 0.05 | 0.16581 |
| ANS | 0 | 0.72 | 0.29354 | 0.15 | 0.05226 |
| ASK | 0 | 0.27 | 0.05639 | 0.05 | 0.02387 |
| CON | 0 | 0.42 | 0.10475 | 0.1 | 0.03806 |
| CRI-A | 0 | 0.49 | 0.13438 | 0.25 | 0.05484 |
| CRI-C | 0 | 0.19 | 0.03652 | 0.05 | 0.02387 |
| CRI-F | 0 | 0.06 | 0.01021 | 0.02 | 0.07032 |
| INQ | 0 | 0.38 | 0.09011 | 0.05 | 0.0729 |
| IQU | 1 | 0.64 | 0.22316 | 0.3 | 0.1129 |
| NRE | 0 | 0.32 | 0.07067 | 0.05 | 0.06645 |
| OTH | 0 | 0.35 | 0.08004 | 0.1 | 0.30516 |
| PRO | 0 | 0.64 | 0.22316 | 0.2 | 0.14258 |
| REF | 0 | 0.31 | 0.06768 | 0.05 | 0.01355 |
| REJ | 0 | 0.07 | 0.01202 | 0.02 | 0.13097 |
| SEE | 0 | 0.12 | 0.02156 | 0.05 | 0.23161 |
| STO | 0 | 0.66 | 0.23877 | 0.05 | 0.01097 |
