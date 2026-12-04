# Classifier then Qwen

[A recorded rejection and four generated replies](../01-forecast/rejection.md)

[Four replies from the same writer](../01-forecast/examples/11.md#generating-a-reply) · [Generated user and assistant turns](exchange.md)

[Expressing a decision](README.md) · [All studies](../../README.md)

Use the top [text prediction](../01-forecast/classifier.md).

**Reader agreement with selection / recorded reply** 70.4% / 64.6%

Use the same Qwen3-8B writer on 240 MATCH histories. Greedy decoding, 96 new tokens. Substitute an empty plan or “Intended response: ” followed by the selected label. An automatic reader assigns a reply class. Its 91.5% agreement on recorded labels need not transfer to generated text. [Counts](replies.json) · [Prompt builder](../01-forecast/match.py).

```text
Write only the next natural user reply. Preserve facts, allow changes supported by the conversation, and invent no private information. <plan>
<conversation JSON>
```
