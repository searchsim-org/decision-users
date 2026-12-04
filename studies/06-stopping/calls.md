# What changed in a live conversation?

[Examples](examples.md) · [Methods](README.md)

For each framework we selected the first scored task where switching the stop policy changed the assistant call count. Compare rows within a framework. The saved episode summaries record call counts and task reward. They do not contain the dialogue, so we cannot quote the turn that caused the difference.

| Framework | Stop policy | Reward | Writer calls | Assistant calls | Decision calls |
| --- | --- | --- | --- | --- | --- |
| τ-bench | Native | 0.0 | 4 | 7 | 0 |
| τ-bench | Trained 4B | 0.0 | 4 | 8 | 4 |
| ConvLab | Native | 0.0 | 4 | 7 | 0 |
| ConvLab | Trained 4B | 0.0 | 4 | 9 | 4 |

The assistant received zero reward under both stopping policies in each framework. [All assigned pairs](live.md).
