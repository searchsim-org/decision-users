# Prompts and model inputs

[Examples and available outputs for every question](examples.md)

[All studies](README.md) · [Recorded and generated examples](studies/01-forecast/examples/)

The MATCH examples include complete messages, both option orders and saved outputs. Elsewhere the linked instructions describe what was sent with each conversation. A template omits the case-specific data. Classifiers and rules have no language prompt.

## 1. [Forecasting replies](studies/01-forecast/README.md)

[Full Qwen input](studies/01-forecast/examples/11-forward.txt) · [Reverse order](studies/01-forecast/examples/11-reverse.txt) · [Decision model inputs and scores](studies/01-forecast/examples/11.json) · [All 1,630 histories](studies/01-forecast/inspect_turn.py)

- [Jebadiah 4B v2](studies/01-forecast/jebadiah.md)
- [Qwen3-8B](studies/01-forecast/qwen.md)

## 2. [Designing the choice](studies/02-questions/README.md)

[Compare both orders](studies/01-forecast/examples/2.md#predicting-the-reply). The commercial stopping questions below use the same recorded histories.

- [CoSQL calibration](studies/02-questions/database.md)
- [Direct stopping question](studies/02-questions/direct.md)
- [Four reasons](studies/02-questions/fourways.md)
- [IARD calibration](studies/02-questions/movies.md)
- [Binary choice with reasons](studies/02-questions/reasons.md)
- [Order sensitivity on MultiWOZ](studies/02-questions/repeat.md)

## 3. [Remembering preferences](studies/03-memory/README.md)

[Bargaining features and replay](studies/03-memory/replay.py) · [Recorded selection](studies/03-memory/example.md). [Memory examples and replay scripts](studies/03-memory/examples.md).

## 4. [Variation across replies](studies/04-variation/README.md)

[Generated replies with and without an opening instruction](studies/04-variation/example.md)

- [When the opening changes the answer](studies/04-variation/example.md)
- [Free reply](studies/04-variation/free.md)
- [One sampled choice](studies/04-variation/one.md)
- [Two successive choices](studies/04-variation/two.md)

## 5. [Expressing a decision](studies/05-realization/README.md)

[Exact writer messages](studies/01-forecast/examples/5.json) · [User and assistant continuations](studies/05-realization/exchange.md)

- [Opening only](studies/05-realization/begin.md)
- [Minecraft](studies/05-realization/blocks.md)
- [Qwen without a plan](studies/05-realization/directanswer.md)
- [What the assistant heard](studies/05-realization/exchange.md)
- [Opening and field](studies/05-realization/field.md)
- [Direct Qwen](studies/05-realization/freewriter.md)
- [Explicit answer and opening](studies/05-realization/joint.md)
- [Jebadiah then Qwen](studies/05-realization/jwriter.md)
- [Qwen then Qwen](studies/05-realization/qwriter.md)
- [Classifier then Qwen](studies/05-realization/textwriter.md)
- [Explicit answer](studies/05-realization/value.md)

## 6. [Stopping](studies/06-stopping/README.md)

[How a score becomes a stop](studies/06-stopping/example.md). The recorded replay ends at the human stop.

- [27B v2.1 released](studies/06-stopping/base27.md)
- [4B v2 released](studies/06-stopping/base4.md)
- [9B v2.1 released](studies/06-stopping/base9.md)
- [Closing expressions](studies/06-stopping/closing.md)
- [Recent dialogue in pairs](studies/06-stopping/history.md)
- [Latest exchange in pairs](studies/06-stopping/pair.md)
- [Qwen3-8B](studies/06-stopping/qstop.md)
- [Strands Decider 2B](studies/06-stopping/strands.md)
- [Summary plus latest exchange](studies/06-stopping/summary.md)
- [27B v2.1 tuned](studies/06-stopping/tuned27.md)
- [4B v2 tuned](studies/06-stopping/tuned4.md)
- [9B v2.1 tuned](studies/06-stopping/tuned9.md)

## 7. [Task outcomes and cost](studies/07-conversations/README.md)

[What each component sees](studies/07-conversations/interaction.md). [Screened exchanges](studies/07-conversations/dialogues.md) · [Recovery instructions](studies/07-conversations/recovery.md).

- [Direct DeepSeek](studies/07-conversations/deepseek.md)
- [Direct Qwen](studies/07-conversations/directuser.md)
- [Jev throughout](studies/07-conversations/every.md)
- [Constant request rate](studies/07-conversations/fixed.md)
- [Direct Haiku](studies/07-conversations/haiku.md)
- [DeepSeek with rules](studies/07-conversations/hybriddeep.md)
- [Haiku with rules](studies/07-conversations/hybridhaiku.md)
- [Jev with rules](studies/07-conversations/hybridjev.md)
- [What each model saw during a conversation](studies/07-conversations/interaction.md)
- [Jev 1.14.0](studies/07-conversations/jev.md)
- [Microsoft Decision-1.1](studies/07-conversations/microsoft.md)
- [Strands Decider 2B](studies/07-conversations/tuned.md)

## 8. [Reviewing and training assistants](studies/08-diagnosis/README.md)

[Exact candidate generation and scoring messages](studies/01-forecast/examples/2.json) · [What passed the original checks](studies/08-diagnosis/alternatives.md)

- [Did the model actually write four replies?](studies/08-diagnosis/alternatives.md)
- [Qwen3.5-4B](studies/08-diagnosis/forumq.md)
- [Strands 2B](studies/08-diagnosis/forums.md)
- [Jebadiah scores candidates](studies/08-diagnosis/jreply.md)
- [Qwen scores candidates](studies/08-diagnosis/qreply.md)
- [Read a direct reply](studies/08-diagnosis/reader.md)
