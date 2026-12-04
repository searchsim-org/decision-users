# Stopping

[Examples by question](examples.md)

[Stop probabilities throughout a recorded conversation](example.md)

[All studies](../../README.md)

Compare forecasts at recorded turns, then give the model control in live conversations.

[Aggregate analysis](evidence.md)

- [Strands Decider 2B](strands.md)
- [UserLM-2.0](native.md)
- [Always continue](always.md)
- [Closing expressions](closing.md)
- [Qwen3-8B](qstop.md)
- [4B v2 released](base4.md)
- [4B v2 tuned](tuned4.md)
- [9B v2.1 released](base9.md)
- [9B v2.1 tuned](tuned9.md)
- [27B v2.1 released](base27.md)
- [27B v2.1 tuned](tuned27.md)
- [Supervised text model](fitted.md)
- [Latest exchange](latest.md)
- [Recent history](recent.md)
- [Latest exchange in pairs](pair.md)
- [Recent dialogue in pairs](history.md)
- [Summary plus latest exchange](summary.md)
- [Live stopping](live.md)

## Training and threshold selection

The three Jebadiah sizes share 2,903 decisions from 512 MultiWOZ dialogues with explicit goodbyes. Each input includes up to six messages. The supervised text baseline uses the same examples. A separate 128 dialogues (802 decisions) supply the calibration and stopping threshold. The 10% early-stop limit applies only when selecting the threshold on that split. Evaluate the resulting policy unchanged on τ-USI.
