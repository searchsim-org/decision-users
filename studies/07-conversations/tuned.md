# Strands Decider 2B

[How did the same task unfold with different users?](dialogues.md)

[Inputs, instructions and outcomes for the 60-goal comparison](interaction.md)

[Task outcomes and cost](README.md) · [All studies](../../README.md)

Tune on 256 dialogues, calibrate on 35. Sample the request from the adjusted probability given the domain and recent dialogue.

Writer instruction:

```text
Write only the next brief natural user utterance. Express every selected user act and value, including the requested fields. The agenda may combine questioning with another act. Do not add extra requirements or end unless an ending is selected.
```


**Fulfilled / also ended** 8 / 6

One conversation per policy on each of 60 MultiWOZ goals. Include interrupted tasks. Require an eligible offer, requested facts and any required booking. The second count also requires a recognized goodbye and agreement with an explicit stop if selected. The four modular policies share the writer and other behavior rules.

**Selector question**

> Will the next user turn request factual information about the option just offered? Count the request even if it accompanies another intention.

- No request for factual information about the offered option.
- A request for factual information about the offered option.
