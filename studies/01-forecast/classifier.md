# Text classifier

[A recorded rejection and four generated replies](rejection.md)

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

No prompt. Predict from the latest question followed by [EARLIER] and the preceding speaker-tagged text. Fit word unigrams and bigrams and within-word character 3–5 grams separately. Each TF–IDF vocabulary uses sublinear counts, minimum document frequency 2 and at most 16,000 features. Concatenate and fit logistic regression (C=2, maximum 400 iterations).

**Brier loss and accuracy** 0.316 / 77.4%

MATCH appointment scheduling. Use five stratified folds grouped by participant (shuffle seed 931). Only the frequency and text baselines use the training folds. Both pretrained models stay frozen. Each history contains up to seven preceding turns. Score only held-out turns following a suggestion or offer, 1,630 in 419 dialogues. Hide the caller’s reply. Sum squared probability errors across the four classes, then average over turns. Accuracy uses the most probable class. [Aggregate scores](results.json) · [Prompt builder and scoring](match.py).

[Recompute this baseline](README.md#recompute-the-two-supervised-baselines) · [Fold construction](replay.py)
