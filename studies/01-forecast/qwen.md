# Qwen3-8B

[Forecasting replies](README.md) · [All studies](../../README.md)

Use one user message. Substitute the JSON history through the offer. Apply the Qwen chat template with thinking off and a generation prefix. Normalize the next-token logits over A–D. Reverse the descriptions assigned to A–D, score again, restore class order and average probabilities. No reply is generated.

```text
{"conversation": <visible message list>}
Which response will this appointment scheduling user give next?
{"A": "Accept or confirm", "B": "Reject or repair a misunderstanding", "C": "Ask for help or clarification", "D": "Other or mixed reply"}
Return the single option letter.
```


**Brier loss and accuracy** 0.634 / 55.3%

MATCH appointment scheduling. Use five stratified folds grouped by participant (shuffle seed 931). Only the frequency and text baselines use the training folds. Both pretrained models stay frozen. Each history contains up to seven preceding turns. Score only held-out turns following a suggestion or offer, 1,630 in 419 dialogues. Hide the caller’s reply. Sum squared probability errors across the four classes, then average over turns. Accuracy uses the most probable class. [Aggregate scores](results.json) · [Prompt builder and scoring](match.py).

[Qwen3-8B checkpoint](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218). The placeholder stands for the original messages, which stay private.
