# Minecraft

[The builder acted on a request for clarification](block.md)

[Expressing a decision](README.md) · [All studies](../../README.md)

Compare selected removals with the subsequent simulated board change on 21 recorded corrections. The partner matched only one change even given the human instruction. [Method](evidence.md) · [Measurements](results.json).

## Strands Decider 2B

Score each candidate set of removals against the same dialogue, board and target. Prefix the candidate description with `Candidate requested removals: `.

```text
Predict the next actual move of the Architect in this collaborative building task. Given the earlier interaction, current board and the intended blueprint, would the Architect now request exactly the candidate removals? A locally sensible move need not repair everything at once.
```

## UserLM-2.0

Append the board state to this system instruction. Use up to eight lines of recent interaction, with the architect in the user role and the builder in the assistant role.

```text
You are the Architect directing a Builder. Help fix an earlier placement by requesting the appropriate removals, using the intended target beside each occupied location. Mention coordinates when the location needs to be communicated.
```

[Architect and Builder instructions](minecraft.py). Passing no plan lets the writer choose. Passing an empty plan asks for clarification. A nonempty plan supplies the exact coordinates.
