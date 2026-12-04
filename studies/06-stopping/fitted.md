# Supervised text model

[Stopping](README.md) · [All studies](../../README.md)

Fit a text classifier on the same source conversations. No model prompt.

**Brier / early / exact / missed** .0874 / 3 / 15 / 463

Use the development split to maximize exact endings with at most 10% early endings. Break ties by fewer early endings then higher threshold. Transfer to τ-USI. Probability error uses 5,030 decisions. Count the first threshold crossing in 481 complete sessions. A missing crossing counts as missed.

Use speaker labels and the last six turns. Fit word unigram and bigram TF-IDF with sublinear counts and a minimum document frequency of two. Fit logistic regression with up to 500 iterations and seed 0.
