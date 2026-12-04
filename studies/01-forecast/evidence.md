# Forecasting a user’s next move

[Exact Qwen prompts](examples/11.md#exact-qwen-prompts) · [Conversation, scores and generated replies](examples/11.md) · [Inspect any of the 1,630 inputs](examples/README.md)

MATCH has 1,630 appointment proposals in 419 dialogues. We split by participant key. The four outcomes are acceptance, rejection or repair, clarification, and other or mixed replies. The released annotations are partly automatic. Lower four-class Brier scores mean less probability error. In the results, `prior` uses training frequencies, `text` uses supervised logistic regression, `lm` is Qwen3-8B and `dm` is Jebadiah 4B v2. We average both option orders after aligning labels.

| Predictor | Brier loss | Correct |
|---|---:|---:|
| Qwen | .634 | 55.3% |
| Jebadiah | .517 | 66.6% |
| Training frequencies | .420 | 73.6% |
| Text classifier | .316 | 77.4% |

The classifier used the wider training set. In [the smaller training sets](supervision.json), all methods train on appointment proposals alone. With four training participant keys, the text classifier scored .3470. Adding Jebadiah probabilities gave .3472 and adding Qwen gave .3435. Each difference lists the estimate and its participant bootstrap limits.

[Reversing the options](order.json) changed 393 Qwen decisions and 232 Jebadiah decisions on MATCH. On the binary MultiWOZ task, the counts were 121 and two out of 128. These comparisons apply to the tested prompts and readouts.
