# Strands Decider 2B

[Would the simulator end the conversation?](draws.md)

[Stopping](README.md) · [All studies](../../README.md)

```text
Given the user’s task and conversation so far, which action is the user more likely to take next?
{"stop": "End the interaction now.", "continue": "Send another message to the assistant."}
```
Put the task before the dialogue. Normalize choice logits using the released temperature.

**Task-weighted Brier loss** .0881

τ-USI. Compare the same 4,268 of 5,044 turns, weighting tasks equally. Missing predictions can change the ordering. The target is the explicit stop.
