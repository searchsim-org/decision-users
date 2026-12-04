# Jebadiah 4B v2

[A recorded rejection and four generated replies](rejection.md)

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

Use the released choice renderer with the conversation as state, a 4,096-token limit and the checkpoint choice temperature. Align the candidate scores to A–D. Normalize separately for each order and average after undoing the reversal.

```text
{"type": "choice", "instructions": "Which response will this appointment scheduling user give next?", "criteria": {"A": "Accept or confirm", "B": "Reject or repair a misunderstanding", "C": "Ask for help or clarification", "D": "Other or mixed reply"}}
```


**Brier loss and accuracy** 0.517 / 66.6%

MATCH appointment scheduling. Use five stratified folds grouped by participant (shuffle seed 931). Only the frequency and text baselines use the training folds. Both pretrained models stay frozen. Each history contains up to seven preceding turns. Score only held-out turns following a suggestion or offer, 1,630 in 419 dialogues. Hide the caller’s reply. Sum squared probability errors across the four classes, then average over turns. Accuracy uses the most probable class. [Aggregate scores](results.json) · [Prompt builder and scoring](match.py).
