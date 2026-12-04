# Strands 2B

[Did the models anticipate negative feedback?](feedback.md)

[Reviewing and training assistants](README.md) · [All studies](../../README.md)

Use the released choice head and rank by negative probability.

```text
Which reaction will the information seeker express in their next reply to the proposed answer?
{"negative": "Says the answer is incorrect, unhelpful or did not solve the problem.", "positive": "Explicitly affirms that the answer helped or solved the problem.", "other": "Any other next move, including a neutral follow-up or bare thanks."}
```


**Forum / assistant counts** 13 / 6 hits

Score the next reaction from preceding history. Inspect 60 of 293 MANtIS answers and 21 of 105 AI answers from LMSYS and WildChat. There are 61 and 22 positives. Forum negative feedback and user-reported assistant problems differ.
