# Expressing a decision

[Examples by question](examples.md)

[Four replies from the same writer](../01-forecast/examples/11.md#generating-a-reply) · [Generated user and assistant turns](exchange.md)

[All studies](../../README.md)

Separate the intended action, the words produced and the partner’s response.

[Aggregate analysis](evidence.md)

- [Direct Qwen](freewriter.md)
- [Classifier then Qwen](textwriter.md)
- [Qwen then Qwen](qwriter.md)
- [Jebadiah then Qwen](jwriter.md)
- [Recorded response](human.md)
- [UserLM-2.0](userlm.md)
- [Qwen without a plan](directanswer.md)
- [Opening only](begin.md)
- [Opening and field](field.md)
- [Explicit answer](value.md)
- [Explicit answer and opening](joint.md)
- [Rare replies](objections.md)
- [Repeating an earlier value](repeatfact.md)
- [Request specificity](detail.md)
- [Minecraft](blocks.md)
- [Choosing facts before writing](design.md)

## MATCH prediction and recognition

The [text selector](../01-forecast/classifier.md) sees the conversation up to the offer and predicts the next reply type. The reader sees only the reply and assigns a type after generation. Both use word and character TF-IDF features and train on other callers. The [writer instructions](freewriter.md) and [input builders](../01-forecast/match.py) show how to supply the selected action or leave it unspecified.
