# Deciding when to stop

[Stop probabilities throughout a recorded conversation](example.md)

The [human study](https://arxiv.org/abs/2603.11245) separates explicit stops from reported task outcomes. We score 4,932 choices in 481 eligible sessions. The same fitted classifier uses different views of the conversation. We separate tasks for fitting, threshold selection and evaluation. The Brier scores give each task equal weight.

| History | Early | Exact | No stop by the recorded end |
|---|---:|---:|---:|
| Latest exchange | 45 | 112 | 324 |
| Recent history, up to 160 words | 41 | 95 | 345 |

[Live comparison across two simulator frameworks](live.md)
