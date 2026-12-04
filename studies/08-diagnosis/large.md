# About 140 labels

[Which replies would we inspect with fewer labels?](budgetcase.md)

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

Four labeled participants per fold for training.

**Human labels alone / with student** 104.4 / 102.7

Within each fold fit a student on available [decision probabilities](jreply.md) by weighting positive and negative copies of each training row. Add its logit to a binary text classifier. Average hits at 165 inspections over ten participant subsets. [Mean results](transfer.json) · [Training budgets](label_budget.json).
