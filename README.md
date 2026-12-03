# Decision models for conversational user simulation

A simulator can write a reply directly or choose a user action first. We compare those choices with recorded behavior, check what the writer says, and measure what the assistant does next.

| Study | Main result |
|---|---|
| [1. Predicting the next move](studies/01-forecast/) | On MATCH, Jebadiah predicted 67% of replies correctly, Qwen 55%, and a supervised text classifier 77%. |
| [2. Expressing the choice](studies/02-realization/) | The reader recognized Jebadiah's choice in 194 of 240 replies. Only 154 matched the recorded human category. |
| [3. Finding likely rejections](studies/03-diagnosis/) | Complete replies helped Jebadiah at the smallest inspection budget and hurt at the largest. Adding its predictions did not help the supervised classifier on average. |
| [4. Remembering offers](studies/04-memory/) | Knowing who still backed an offer helped more than retaining its full history. |
| [5. Timing the last turn](studies/05-stopping/) | A classifier using the latest exchange missed 324 of 481 recorded endings. |

[6. Choosing what to say before writing it](studies/06-architecture/) shows how to test a cheaper alternative to drafting every reply.

The live stopping comparison could not establish conversational fidelity or total savings. Whether simulators help train assistants to clarify remains open.

## Run the analyses

Run `python3 summarize.py` with Python 3.9 or later to read the aggregate measurements. The [bargaining replay](studies/04-memory/) also runs from the original data. Dialogue records and model weights stay outside this repository.

The studies use different tasks and supervision. Compare methods within each study.
