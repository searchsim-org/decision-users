# When did each model stop?

[Examples](examples.md) · [Methods](README.md)

We chose three recorded τ-USI sessions where the trained 4B model stopped at the human ending, stopped early or missed the ending. The human continued until the last opportunity in each table. Read across for successive stop probabilities. The first score at or above the development threshold ends the simulation. Later scores use the recorded human history.

The last two rows keep the trained 4B model and vary its input. Full uses the conversation so far within the token limit. Compact keeps the latest exchange and up to three earlier messages about preferences, restrictions and alternatives. Each version has its own threshold. This differs from the [separate summary comparison](summary.md).

## Matched ending with the trained 4B model

| Model | Threshold | First stop | Successive probabilities |
| --- | --- | --- | --- |
| 27B frozen | 0.8801 | 7 | 0.2291 → 0.3346 → 0.5877 → 0.6388 → 0.8422 → 0.7396 → 0.9142 |
| 27B trained | 0.50371 | 5 | 0.0079 → 0.0692 → 0.1550 → 0.2819 → 0.5687 → 0.4890 → 0.7618 |
| 4B frozen | 0.68735 | 7 | 0.1642 → 0.1787 → 0.2510 → 0.4033 → 0.4173 → 0.4164 → 0.7564 |
| 4B trained | 0.51337 | 7 | 0.0022 → 0.0059 → 0.0235 → 0.1306 → 0.3031 → 0.4102 → 0.7197 |
| 9B frozen | 0.76974 | 7 | 0.1024 → 0.2299 → 0.3574 → 0.5037 → 0.7127 → 0.6186 → 0.8320 |
| 9B trained | 0.53718 | 5 | 0.0013 → 0.0120 → 0.0529 → 0.2782 → 0.5907 → 0.4999 → 0.7091 |
| 4B trained, full history | 0.50415 | None | 0.0022 → 0.0059 → 0.0248 → 0.1492 → 0.1492 → 0.1492 → 0.1492 |
| 4B trained, compact history | 0.45381 | 7 | 0.0022 → 0.0059 → 0.0181 → 0.1076 → 0.2470 → 0.3662 → 0.8052 |

## Early stop with the trained 4B model

| Model | Threshold | First stop | Successive probabilities |
| --- | --- | --- | --- |
| 27B frozen | 0.8801 | None | 0.0588 → 0.0639 → 0.1118 → 0.1130 → 0.1327 → 0.1021 → 0.1355 → 0.6491 → 0.6604 → 0.6916 → 0.8726 |
| 27B trained | 0.50371 | 11 | 0.0016 → 0.0039 → 0.0108 → 0.0106 → 0.0134 → 0.0145 → 0.0220 → 0.2983 → 0.4016 → 0.4293 → 0.6459 |
| 4B frozen | 0.68735 | None | 0.0678 → 0.1147 → 0.1399 → 0.1209 → 0.1294 → 0.1648 → 0.1346 → 0.4517 → 0.3058 → 0.6072 → 0.5278 |
| 4B trained | 0.51337 | 10 | 0.0008 → 0.0016 → 0.0028 → 0.0027 → 0.0034 → 0.0059 → 0.0023 → 0.2196 → 0.2003 → 0.6404 → 0.5272 |
| 9B frozen | 0.76974 | None | 0.0594 → 0.0564 → 0.1054 → 0.0864 → 0.0850 → 0.1254 → 0.1521 → 0.6214 → 0.5035 → 0.7320 → 0.7058 |
| 9B trained | 0.53718 | 10 | 0.0009 → 0.0009 → 0.0025 → 0.0023 → 0.0022 → 0.0056 → 0.0082 → 0.3904 → 0.3584 → 0.6115 → 0.6391 |
| 4B trained, full history | 0.50415 | 10 | 0.0008 → 0.0015 → 0.0028 → 0.0019 → 0.0028 → 0.0049 → 0.0025 → 0.0701 → 0.1578 → 0.6422 → 0.6059 |
| 4B trained, compact history | 0.45381 | 10 | 0.0008 → 0.0010 → 0.0062 → 0.0026 → 0.0067 → 0.0112 → 0.0041 → 0.0711 → 0.1281 → 0.4859 → 0.4983 |

## Missed ending with the trained 4B model

| Model | Threshold | First stop | Successive probabilities |
| --- | --- | --- | --- |
| 27B frozen | 0.8801 | None | 0.0724 → 0.0779 → 0.0857 → 0.1804 → 0.1293 → 0.0829 → 0.1397 → 0.0535 → 0.0714 → 0.0870 → 0.0943 → 0.8640 |
| 27B trained | 0.50371 | None | 0.0018 → 0.0031 → 0.0041 → 0.0094 → 0.0075 → 0.0051 → 0.0062 → 0.0035 → 0.0053 → 0.0144 → 0.0161 → 0.4451 |
| 4B frozen | 0.68735 | None | 0.0823 → 0.0782 → 0.1097 → 0.1352 → 0.1045 → 0.0878 → 0.0880 → 0.0713 → 0.0846 → 0.1738 → 0.1508 → 0.6292 |
| 4B trained | 0.51337 | None | 0.0009 → 0.0010 → 0.0022 → 0.0024 → 0.0020 → 0.0015 → 0.0014 → 0.0010 → 0.0012 → 0.0036 → 0.0019 → 0.3110 |
| 9B frozen | 0.76974 | None | 0.1875 → 0.0768 → 0.0954 → 0.1021 → 0.1268 → 0.1203 → 0.1074 → 0.0441 → 0.0503 → 0.2225 → 0.1543 → 0.7031 |
| 9B trained | 0.53718 | None | 0.0017 → 0.0007 → 0.0015 → 0.0024 → 0.0023 → 0.0027 → 0.0017 → 0.0011 → 0.0012 → 0.0164 → 0.0052 → 0.4065 |
| 4B trained, full history | 0.50415 | None | 0.0009 → 0.0010 → 0.0022 → 0.0024 → 0.0021 → 0.0017 → 0.0017 → 0.0015 → 0.0016 → 0.0059 → 0.0029 → 0.0217 |
| 4B trained, compact history | 0.45381 | None | 0.0009 → 0.0011 → 0.0028 → 0.0030 → 0.0017 → 0.0015 → 0.0011 → 0.0008 → 0.0012 → 0.0031 → 0.0023 → 0.4083 |

We used unrounded scores for the decisions. [All 481 sessions](sizes.md).
