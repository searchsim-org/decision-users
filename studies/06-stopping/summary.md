# Summary plus latest exchange

[Separate 4B memory comparison](sessions.md)

[Stopping](README.md) · [All studies](../../README.md)

Qwen3.5-2B summarizes the older turns. Keep the latest exchange separately. The recent-history fitted classifier ranks 31 pairs correctly. Summary instruction:

```text
Summarize the older part of a customer support conversation in plain English in at most 55 words. Preserve the unresolved issue, proposals, meaningful user changes and any action or restriction actually stated. Do not predict what the customer does next. Return only the summary.
```


**Correct pairs, Qwen / Strands** 24 / 30

One conversation per task. Compare the recorded ending against an earlier continuation in 32 sessions. Count how often the ending gets the higher score. This balanced sample does not estimate the natural stopping rate. Decision question:

```text
You are the customer with the task below. Given only the visible conversation and task, would you end the conversation now? Answer yes for an explicit decision to end, or no to continue. A customer can end when the task was completed or when useful progress is no longer possible.
```
