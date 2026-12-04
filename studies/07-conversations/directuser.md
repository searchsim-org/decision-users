# Direct Qwen

[How did the same task unfold with different users?](dialogues.md)

[Inputs, instructions and outcomes for the 60-goal comparison](interaction.md)

[Task outcomes and cost](README.md) · [All studies](../../README.md)

Give the model its task and public history without a selected action.

```text
You are the user. Pursue the assigned task through conversation. Use the stated initial constraints and any permitted revisions. Output only the next natural user utterance. Express the selected behavior if supplied.
```


**Fulfilled / also ended** 12 / 1

One conversation per policy on each of 60 MultiWOZ goals. Include interrupted tasks. Require an eligible offer, requested facts and any required booking. The second count also requires a recognized goodbye and agreement with an explicit stop if selected. The four modular policies share the writer and other behavior rules.
