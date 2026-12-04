# The classifier predicted a rejection. What did the writer say?

> **Assistant** Good morning, this is your appointment scheduling system. Would you like to see the diabetes nurse?
>
> **Recorded user** No thank you. I'd like to see the physiotherapist.

We chose this exchange because the writer contradicted the selected action. All four users saw the same question. None saw the recorded reply.

| Who chose the action? | Probability of rejection or repair | Instruction to the writer | Generated reply |
|---|---:|---|---|
| LLM alone | — | None | No, I would like to see the cardiologist instead. |
| Decision model | 10.2407% | Accept or confirm | Yes, I would like to see the diabetes nurse. |
| LLM before writing | 0.0112% | Accept or confirm | Yes, I would like to see the diabetes nurse. |
| Four-class classifier | 58.3060% | Reject or repair a misunderstanding | I'm looking for the diabetes nurse. |

The classifier favored rejection. The writer still asked for the diabetes nurse. Left to choose on its own, the writer rejected the suggestion but asked for a different specialist than the user did.

[Both option orders, scores and writer messages](rejection.json) · [How often the writer followed the choice](../05-realization/evidence.md). The messages come from the original prompt builders. The probabilities and generated text come from the saved run. The separate [binary classifier](../08-diagnosis/trained.md) only predicts objections.

Recorded exchange from the University of Edinburgh [MATCH corpus v1.0](https://groups.inf.ed.ac.uk/match/download/). We joined transcript segments by turn and labeled the speakers. The exchange and adaptations are shared under [CC BY-NC-SA 2.5](https://creativecommons.org/licenses/by-nc-sa/2.5/). Qwen3-8B generated the simulated replies.
