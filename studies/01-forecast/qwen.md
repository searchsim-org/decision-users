# Qwen3-8B

[A recorded rejection and four generated replies](rejection.md)

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

[Forecasting replies](README.md) · [All studies](../../README.md)

We asked Qwen3-8B which reply to expect. Below is the reconstructed first input for [one recorded appointment exchange](examples/11.md), including the checkpoint’s chat formatting. We then reversed the options and scored the same conversation again. The empty thinking block comes from disabling thinking.

~~~text
<|im_start|>user
{"conversation": [{"role": "assistant", "content": "You would like to see the diabetes nurse. Is that correct?"}, {"role": "user", "content": "Yes please."}, {"role": "assistant", "content": "On which day would you like to come, Tuesday morning or Wednesday afternoon?"}, {"role": "user", "content": "Uh Tuesday morning would be okay."}, {"role": "assistant", "content": "You would like to make an appointment on Tuesday morning. Is that correct?"}, {"role": "user", "content": "Yes."}, {"role": "assistant", "content": "At what time would you like to make an appointment, 11:00 a.m or 11:30 a.m?"}]}
Which response will this appointment scheduling user give next?
{"A": "Accept or confirm", "B": "Reject or repair a misunderstanding", "C": "Ask for help or clarification", "D": "Other or mixed reply"}
Return the single option letter.<|im_end|>
<|im_start|>assistant
<think>

</think>

~~~

[First input as text](examples/11-forward.txt) · [Reversed input as text](examples/11-reverse.txt) · [Saved probabilities and writer outputs](examples/11.json)

For this exchange, Qwen assigned 99.99% to acceptance or confirmation after averaging. The user chose 11 a.m. Predicting acceptance alone does not tell us which time the user would choose.

We read the next-token logits for A through D, applied softmax over those four letters, aligned the reversed scores by meaning and averaged. Qwen did not generate a sentence in this test. In the [writing study](examples/11.md#generating-a-reply), it did.

**Brier loss and accuracy** 0.634 / 55.3%

MATCH appointment scheduling. Use five stratified folds grouped by participant (shuffle seed 931). Only the frequency and text baselines use the training folds. Both pretrained models stay frozen. Each history contains up to seven preceding turns. Score only held-out turns following a suggestion or offer, 1,630 in 419 dialogues. Hide the caller’s reply. Sum squared probability errors across the four classes, then average over turns. Accuracy uses the most probable class. [Aggregate scores](results.json) · [Prompt builder and scoring](match.py).

[Qwen3-8B checkpoint](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218).

Recorded turns and annotations come from the University of Edinburgh [MATCH corpus, v1.0](https://groups.inf.ed.ac.uk/match/download/). These selected transcripts and adaptations are shared under [CC BY-NC-SA 2.5](https://creativecommons.org/licenses/by-nc-sa/2.5/). We joined transcript segments by turn and assigned speaker roles. Qwen3-8B generated the simulated replies.
