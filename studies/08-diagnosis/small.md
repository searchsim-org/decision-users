# About 35 labels

[Which replies would we inspect with fewer labels?](budgetcase.md)

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

One labeled participant per fold for training.

**Human labels alone / with student** 92.9 / 91.1

Within each fold fit a student on available [decision probabilities](jreply.md) by weighting positive and negative copies of each training row. Add its logit to a binary text classifier. Average hits at 165 inspections over ten participant subsets. [Mean results](transfer.json) · [Training budgets](label_budget.json).
