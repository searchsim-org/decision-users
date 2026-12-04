# Jebadiah then Qwen

[A recorded rejection and four generated replies](../01-forecast/rejection.md)

[Four replies from the same writer](../01-forecast/examples/11.md#generating-a-reply) · [Generated user and assistant turns](exchange.md)

[Expressing a decision](README.md) · [All studies](../../README.md)

Use the top [Jebadiah prediction](../01-forecast/jebadiah.md). When both selectors chose the same action, the shared writer returned identical text on all 157 such turns. Jebadiah chose acceptance or confirmation 214 times and Qwen 152 times. The reader recognized 189 of those 214 choices but only two of the 11 objections Jebadiah selected.

**Reader agreement with selection / recorded reply** 80.8% / 64.2%

Use the same Qwen3-8B writer on 240 MATCH histories. Greedy decoding, 96 new tokens. Substitute an empty plan or “Intended response: ” followed by the selected label. An automatic reader assigns a reply class. Its 91.5% agreement on recorded labels need not transfer to generated text. [Counts](replies.json) · [Prompt builder](../01-forecast/match.py).

```text
Write only the next natural user reply. Preserve facts, allow changes supported by the conversation, and invent no private information. <plan>
<conversation JSON>
```
