# Finding exchanges worth inspecting

At 165 inspections, Jebadiah found 45 rejections or repairs using category names and 47 using complete replies. Qwen found 75 and 35. The supervised binary classifier found 109. Generating and scoring all options with Jebadiah took 12.7 times direct generation time. This excludes assistant turns.

We rank the same MATCH proposals as in study 1. Each budget entry gives inspections and observed rejections or repairs found. Round up within each held-out fold. The assigned analysis retains every proposal. The common analysis uses the 1,471 complete candidate sets. There were 329 positives overall.

The prefix `ground` denotes concrete replies with supporting excerpts. The prefix `student` denotes a text predictor trained on other participants using the indicated supervision. Reader scores use generated language. The paired intervals resample participant keys conditional on the forecasts. Times measure components in seconds.

In label_budget.json each mean gives training examples and hits. In transfer.json each mean compares human supervision alone with the added simulator feature. Differences use the latter minus the former across ten matched subsets.
In the concrete reply comparison, Qwen writes one reply per category with a supporting excerpt. We require four distinct replies and verify each excerpt against the visible history. Both selectors score the options in both orders. We average the aligned probabilities before ranking.
