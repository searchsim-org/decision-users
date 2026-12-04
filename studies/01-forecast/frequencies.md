# Class frequencies

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

No prompt. In each training fold, add one count per class. Divide by the number of training turns plus four. Use that distribution for every held-out turn.

**Brier loss and accuracy** 0.420 / 73.6%

MATCH appointment scheduling. Use five stratified folds grouped by participant (shuffle seed 931). Only the frequency and text baselines use the training folds. Both pretrained models stay frozen. Each history contains up to seven preceding turns. Score only held-out turns following a suggestion or offer, 1,630 in 419 dialogues. Hide the caller’s reply. Sum squared probability errors across the four classes, then average over turns. Accuracy uses the most probable class. [Aggregate scores](results.json) · [Prompt builder and scoring](match.py).

[Recompute this baseline](README.md#recompute-the-two-supervised-baselines) · [Fold construction](replay.py)
