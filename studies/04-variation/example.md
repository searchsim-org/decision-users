# When the opening changes the answer

[Direct reply](free.md) · [One choice](one.md) · [Two choices](two.md)

In this CoSQL exchange the assistant asked “Thank you, would you like to know anything else?” The recorded reply began with neither yes nor no. These are separate Qwen3.5-2B outputs from the same history.

> **Without an instruction about the opening**  Yes, please show me the list sorted by age with the oldest visitor first.

Both classifiers selected a negative opening. Both runs returned the same text.

> **With the selected opening**  No, I don't think you need to know anything else.

The instruction changed whether the simulated user wanted anything else. Across 119 shared turns, both classifiers reproduced the number of negative openings (13). They agreed with users on which turns called for one only seven and six times, respectively.

The writer received the system instruction on the [direct reply page](free.md). Its user message began with “Conversation:” followed by the history, labeled “Assistant” and “You,” and the latest question. When available, the message included a private task detail. Only the guided conditions appended an opening instruction. Here it was:

~~~text
Reply plan: Begin with an explicit negative marker such as No. Then continue naturally.
~~~

[Exact writer instructions and message order](writer.py). The direct condition omits the plan. The other conditions use the same history and question.
