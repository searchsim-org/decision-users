# Frames

[A user returned to the third most recent trip](return.md)

[Remembering preferences](README.md) · [All studies](../../README.md)

Track the active trip over 9,038 turns in 1,369 conversations. Of 251 returns to earlier trips, 108 fall outside the two latest options. None of the fitted policies ranked the returning trip first. In a separate 40-turn comparison Qwen2.5-0.5B recovered five older returns with descriptions available and lost four other choices.

Run `python frames.py Frames-dataset.zip` with the original Frames archive. The first example shows a return to the third most recent option. Compare the probability each method assigns it. We use annotated past choices. In a live conversation the simulator would have to infer them.
