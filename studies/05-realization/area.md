# Did the reply give the requested area?

[Examples](examples.md) · [Methods](README.md)

The assistant asked which part of town the user wanted in a MultiWOZ conversation. Every simulator received the same value, **north**. These are the generated replies.

| Method | Reply |
| --- | --- |
| LLM alone | How about a cozy spot in the North side? |
| Opening instruction | That sounds like a solid middle ground for the area. Are there any specific neighborhoods in the north that come to mind? |
| Opening and field | That sounds like a solid middle ground for the area. |
| Explicit value | You can stay in the north. |
| Opening and value | The area you are looking for is north. |
| UserLM-2.0 | I'm in the user's area, which is north. |

Naming the field in the instruction did not guarantee that the writer included the value. Here it omitted north. The [full comparison](field.md) checks which database matches the assistant recovered.
