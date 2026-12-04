# Finding rejections and repairs

[Generated candidates, copied labels and inspection results](alternatives.md)

Among 1,630 appointment proposals in 419 MATCH dialogues, 329 led to rejection or repair. We rank proposals before seeing the human reply. The columns count cases found when inspecting roughly 5%, 10% or 20% of proposals. We round up within each of five held-out groups.

| Ranking method | 84 inspections | 165 inspections | 328 inspections |
|---|---:|---:|---:|
| Direct Qwen with a supervised reply reader | 28 | 56 | 131 |
| Qwen choosing an action | 44 | 75 | 108 |
| Qwen scoring candidates | 19 | 35 | 74 |
| Jebadiah choosing an action | 18 | 45 | 100 |
| Jebadiah scoring candidates | 29 | 47 | 88 |
| Classifier trained on human responses | 58 | 109 | 184 |

Random inspection would find about 33 cases in 165. At that budget Jebadiah found two more cases with candidates. The paired participant bootstrap interval spans 11 fewer to 14 more. The gain changes direction at the largest budget.

Of the 1,471 scored sets, 562 contained the four category names in place of replies. The [candidate audit](alternatives.md) separates these cases.

## What generating candidates costs

We ask Qwen for four possible replies, each with an excerpt from the conversation. We check that the replies differ and the excerpts occur in the history. Both selectors score both orders. We average the probabilities after matching options across orders.

We scored candidate sets for 1,471 proposals. Reversing the candidates changed Jebadiah's choice in 530 cases (36%). Restricting evaluation to scored sets, Jebadiah found 42 cases with actions and 45 with candidates in 151 inspections.

Writing and scoring the options took 9,271 seconds across the workload, including unsuccessful attempts. Direct generation took 731 seconds. The 12.7-fold difference excludes the reply reader and assistant. See [aggregate results](results.json) for coverage, timings and paired intervals.

## Does extra supervision help?

We trained a predictor on Jebadiah's probabilities from complete replies. We then added its score to a classifier trained on human responses. Each entry averages cases found in 165 inspections over ten matched training subsets.

| Approximate labeled examples | Human labels alone | With predictor |
|---:|---:|---:|
| 35 | 92.9 | 91.1 |
| 70 | 100.9 | 97.9 |
| 140 | 104.4 | 102.7 |

The predictor reduced average yield at all three budgets. Individual subsets varied. The [training budgets](label_budget.json) and [paired differences](transfer.json) use the number of training participant keys per fold. Study 1 asks a different question about four-way probability error.
