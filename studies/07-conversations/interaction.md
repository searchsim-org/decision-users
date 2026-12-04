# What each model saw during a conversation

[How did the same task unfold with different users?](dialogues.md)

[Direct user](directuser.md) · [Jev](jev.md) · [Microsoft](microsoft.md) · [Strands](tuned.md) · [Fixed rate](fixed.md)

All five original users faced the same assistant on 60 MultiWOZ goals. The direct user received its task and up to eight public history entries. The released agenda used its own wording. Three other users shared an agenda and a Qwen writer. We changed who decided whether to request missing facts after an offer. The fixed rate is an additional control.

| Step | Input | Output |
|---|---|---|
| Select a request | Domain and up to four preceding public entries | Probability of asking |
| Apply the choice | Probability, a shared random draw and the remaining requested fields | Add or withhold requests for those fields |
| Write | Private task, up to eight history entries and selected acts | User text |
| Interpret | Up to eight public entries and user text | Domain, intent, slot and value |
| Respond | Interpreted acts, database and booking state | Assistant acts rendered as text |

The model pages link the decision and writer instructions. The shared reader received this instruction:

~~~text
Interpret only publicly expressed user behavior. Return zero or more user acts. Preserve requested field names and stated values. A goodbye means the person explicitly ends the conversation.
~~~

Jev selected a request 79 times. The reader recognized a request in the right domain 78 times. It identified a fact the user still needed 41 times. The assistant supplied a new required fact about the same offer 13 times. These counts cannot tell us whether the writer or reader lost the detail.

| User | Fulfilled | Ended with goal fulfilled | Interrupted |
|---|---:|---:|---:|
| Direct Qwen | **12** | 1 | 4 |
| Released agenda | **12** | **11** | 1 |
| Jev | 7 | 4 | 1 |
| Microsoft | 6 | 3 | 2 |
| Strands | 8 | 6 | 1 |
| [Fixed request rate](fixed.md) | 7 | 3 | — |

The dash means the interruption count is omitted. All assigned goals count, including incomplete conversations. Each denominator is 60. The direct user’s ending comes from the reader. Where a plan exists we also require agreement with the selected ending. The original live transcripts remain private. The [public generated exchange](../05-realization/exchange.md) comes from a separate replay.

## Inspect an archived episode locally

With access to an original episode file, run `python3 inspect_episode.py /path/to/episode.json --decisions`. This prints the saved simulated user turns and converts the assistant’s recorded acts to text with the original renderer. It leaves the last user turn unanswered when the file contains no assistant action. The optional flag also prints the plan, the reader’s interpretation and both ending signals. Keep this output private. This utility requires the original files and makes no model calls.
