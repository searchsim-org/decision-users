# Order sensitivity on MATCH

[Both option orders and their scores on the same exchange](../01-forecast/examples/2.md#predicting-the-reply)

[Designing the choice](README.md) · [All studies](../../README.md)

1,630 turns. [Exact instructions and options](../01-forecast/qwen.md).

**Changes, Qwen / Jebadiah** 393 / 232

Reverse the answers, map predictions back to the same labels and count changes in the top choice. [Counts](../01-forecast/order.json).

Within 159 conversations, pair each objection with each other kind of reply. Compare the predicted objection probabilities. Average across pairs within each conversation and then across conversations, giving equal scores a 50% chance of being right. Jebadiah ranked the actual objection higher 34.2% of the time, Qwen 41.2% and the four-class text predictor **76.9%**. The [strategy comparison](../08-diagnosis/evaluate.md) asks how well these differences carry over to assistant evaluation.
