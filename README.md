# Decision models for conversational user simulation

[Examples and available outputs for every question](examples.md)

Where does a separate decision model help a simulated user? Choose a study below for its inputs, comparisons and measurements.

[Browse prompts by study](prompts.md) · [Exact Qwen prompts](studies/01-forecast/qwen.md) · [Generated conversations](studies/07-conversations/dialogues.md) · [Browse by purpose](comparisons.md) · [Browse by dataset](datasets.md) · [Browse by model](models.md)

## Inspect the runs

| Study | What you can inspect |
|---|---|
| 1. Predict the next move | [Recorded exchange, both prompts, scores and withheld reply](studies/01-forecast/examples/11.md) · [Reconstruct any input](studies/01-forecast/examples/) |
| 2. Change the question | [Scores before and after reversing the options](studies/01-forecast/examples/2.md#predicting-the-reply) |
| 3. Track earlier choices | [Two competing offers and the recorded selection](studies/03-memory/example.md) |
| 4. Vary the reply | [Three answers to the same question](studies/04-variation/example.md) |
| 5. Write the reply | [The writer accepted after the classifier chose rejection](studies/01-forecast/rejection.md) · [The effect of naming a missing detail](studies/05-realization/phone.md) · [What the assistant said next](studies/05-realization/exchange.md) |
| 6. Decide when to stop | [When each model stopped](studies/06-stopping/sessions.md) · [Calls and rewards in two frameworks](studies/06-stopping/calls.md) |
| 7. Compare complete conversations | [Matched conversations](studies/07-conversations/dialogues.md) · [Six generated responses to a failed search](studies/07-conversations/college.md) |
| 8. Find likely objections | [What the candidate generator actually returned](studies/08-diagnosis/alternatives.md) |

The examples illustrate individual decisions. The study pages below give the full counts.

## Reproducing human behavior

- [1. Forecasting replies](studies/01-forecast/) — Predict the next reply from the dialogue through an appointment suggestion. Compare probability error and top choices.
- [2. Designing the choice](studies/02-questions/) — Vary the question, label order and calibration. Keep the observed history fixed within each comparison.
- [3. Remembering preferences](studies/03-memory/) — Test whether past choices, current support or earlier disclosures help predict the next action.
- [4. Variation across replies](studies/04-variation/) — Compare how often a reply occurs with whether it occurs on the same turns as in human conversations.

## Improving conversations

- [5. Expressing a decision](studies/05-realization/) — Separate the intended action, the words produced and the partner’s response.
- [6. Stopping](studies/06-stopping/) — Compare forecasts at recorded turns, then give the model control in live conversations.
- [7. Task outcomes and cost](studies/07-conversations/) — Track fulfillment, endings and costs on shared tasks. The ten recovery tasks and the larger travel sample use different success criteria.

## Using simulated conversations

- [8. Reviewing and training assistants](studies/08-diagnosis/) — Find objections and [compare assistant strategies](studies/08-diagnosis/evaluate.md). Ranking different assistants and teaching clarification remain research questions.

## Working with the results

Run `python3 summarize.py` to inspect the released aggregates. The [MATCH utilities](studies/01-forecast/match.py) build the model inputs and score probabilities. The [bargaining replay](studies/03-memory/evidence.md) recomputes choices from the original release.

Study pages document individual comparisons. Only the analyses with linked code can be run here. Obtain source data and model weights separately from their publishers. Selected public corpus excerpts carry their own attribution and terms. Full histories and private run files stay outside this repository.
