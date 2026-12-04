# Live stopping

[What changed in a live conversation?](calls.md)

[Stopping](README.md) · [All studies](../../README.md)

Compare the tuned 4B decision with the original stop policy in τ-bench and ConvLab. Both use the same 30 airline and 30 retail tasks. Across 116 scored pairs, no reward changed. Across 120 assigned pairs the new policy added 47 assistant and 619 decision calls. In 34 cases the writer still signaled closure after a continue decision. The reward cannot distinguish all conversational endings. [Decision input](tuned4.md).
