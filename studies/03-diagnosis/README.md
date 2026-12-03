# Finding rejections and repairs

Among 1,630 appointment proposals in 419 MATCH dialogues, 329 led to rejection or repair. We rank proposals before seeing the human reply. The columns count cases found when inspecting roughly 5%, 10% or 20% of proposals. We round up within each of five held-out groups.

| Ranking method | 84 inspections | 165 inspections | 328 inspections |
|---|---:|---:|---:|
| Direct Qwen with a supervised reply reader | 28 | 56 | 131 |
| Qwen choosing an action | 44 | 75 | 108 |
| Qwen choosing a reply | 19 | 35 | 74 |
| Jebadiah choosing an action | 18 | 45 | 100 |
| Jebadiah choosing a reply | 29 | 47 | 88 |
| Classifier trained on human responses | 58 | 109 | 184 |

Random inspection would find about 33 cases in 165. At that budget Jebadiah gained two cases by choosing replies. The paired participant bootstrap interval spans 11 fewer to 14 more. The gain changes direction at the largest budget.

## What a complete reply costs

Qwen writes four possible replies, each with an excerpt from the conversation. We check that the replies differ and the excerpts occur in the history. Both selectors score both orders. We average the probabilities after matching options across orders.

We obtained complete sets for 1,471 proposals. Reversing the replies changed Jebadiah's choice in 530 cases (36%). Restricting evaluation to complete sets, Jebadiah found 42 cases with actions and 45 with replies in 151 inspections.

Writing and scoring the options took 9,271 seconds across the workload, including unsuccessful attempts. Direct generation took 731 seconds. The 12.7-fold difference excludes the reply reader and assistant. See [aggregate results](results.json) for coverage, timings and paired intervals.

## Does extra supervision help?

We trained a predictor on Jebadiah's probabilities from complete replies. We then added its score to a classifier trained on human responses. Each entry averages cases found in 165 inspections over ten matched training subsets.

| Approximate labeled examples | Human labels alone | With predictor |
|---:|---:|---:|
| 35 | 92.9 | 91.1 |
| 70 | 100.9 | 97.9 |
| 140 | 104.4 | 102.7 |

The predictor reduced average yield at all three budgets. Individual subsets varied. The [training budgets](label_budget.json) and [paired differences](transfer.json) use the number of training participant keys per fold. Study 1 asks a different question about four-way probability error.
