# The builder acted on a request for clarification

[Examples](examples.md) · [Methods](README.md)

In this Minecraft exchange, the recorded correction removed the blue block at [2, 1, 0]. Strands selected no blocks. The [writer instruction](minecraft.py) then asked for clarification.

> Can you clarify the exact coordinates of the block you want to remove? Is it the blue block at 2 1 0, or is there another one nearby?

The simulated builder returned `2 1 0`. With the most recent block as the plan, the writer said

> Builder: remove blue 2 1 0

The builder returned the same coordinates. Both matched the recorded edit. Only the second instruction explicitly requested removal. [Instructions](minecraft.py) · [All corrections](blocks.md).
