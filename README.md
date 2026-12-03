# Decision models for conversational user simulation

When does it help to let a separate model choose what a simulated user does next? We compare its choices with recorded behavior and follow those choices through to the assistant. The preferred model can depend on the use. In appointment scheduling, the model with the better of two frozen forecasts found fewer rejections under a fixed inspection budget.

1. [Forecasting a user’s next move](studies/01-forecast/)
2. [Remembering what still matters](studies/02-memory/)
3. [Expressing a decision](studies/03-realization/)
4. [Deciding when to stop](studies/04-stopping/)
5. [Finding exchanges worth inspecting](studies/05-diagnosis/)
6. [Learning when to ask for clarification](studies/06-learning/) (proposed)

The studies are exploratory. Each uses the observations needed for its question. Scores across datasets measure different things.

Run `python3 summarize.py` to read the released aggregate results. Study 2 also includes a replay from the original data. The other summaries start from aggregate measurements. Conversation records and model weights are outside this release.
