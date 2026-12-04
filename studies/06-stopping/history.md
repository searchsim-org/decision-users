# Recent dialogue in pairs

[Separate 4B memory comparison](sessions.md)

[Stopping](README.md) · [All studies](../../README.md)

Supply recent conversation instead of just the last exchange.

**Correct pairs, Qwen / Strands** 20 / 26

One conversation per task. Compare the recorded ending against an earlier continuation in 32 sessions. Count how often the ending gets the higher score. This balanced sample does not estimate the natural stopping rate. Decision question:

```text
You are the customer with the task below. Given only the visible conversation and task, would you end the conversation now? Answer yes for an explicit decision to end, or no to continue. A customer can end when the task was completed or when useful progress is no longer possible.
```
