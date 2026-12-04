# What the models saw and returned

[Forecasting replies](../README.md) · [Writing replies](../../05-realization/README.md) · [Checking candidates](../../08-diagnosis/alternatives.md)

Start with [the two exact Qwen prompts](11.md#exact-qwen-prompts). We asked for a letter and read its probability. In a separate experiment, we asked Qwen to write the reply. Each example shows both steps and the recorded human answer.

| Recorded exchange | What happened | Machine-readable record |
|---|---|---|
| [Choosing a time](11.md) | The direct writer repeated the question. With a selected action it gave the right time. | [JSON](11.json) |
| [Choosing a morning](2.md) | The models expected acceptance. None of the four replies gave the day the user chose. | [JSON](2.json) |
| [Changing the day](5.md) | The user wanted Friday. All four replies accepted Monday. | [JSON](5.json) |
| [Confirming a time](15.md) | The direct writer offered to book the appointment itself. | [JSON](15.json) |

These are the first four of the 240 writing cases that passed a vocabulary and privacy screen, differed across conditions and had at least one reply longer than 21 characters. Use the [full results](../evidence.md) for rates. Each conversation ends at the system turn that prompted the recorded reply. Generated alternatives share that history and do not follow each other.

The JSON contains both Qwen messages before and after chat formatting, the decision model inputs, aligned probabilities in both orders, classifier scores, writer inputs and saved decoded replies. The candidate study appears only where we include its output. The scores and replies came from the original runs. We reconstructed the inputs from the pinned public corpus and the run code. The two SHA-256 lists cover the message bodies and the rendered strings, respectively. The first choice is always acceptance in the stored probability vectors, including the reversed run.

## Inspect another turn locally

Download [MATCH annotations v1.0](https://groups.inf.ed.ac.uk/match/download/). From the parent directory run `python3 inspect_turn.py /path/to/match.zip 11`. Positions 1–1,630 follow the original deterministic ordering. The command reconstructs both prompts and shows the held-out answer separately. For the four examples it also checks the saved inputs and prints the actual outputs. It makes no inference calls.

Recorded turns and annotations belong to the University of Edinburgh MATCH corpus. The transcript excerpts and adaptations use [CC BY-NC-SA 2.5](https://creativecommons.org/licenses/by-nc-sa/2.5/).

The inspection command checks all 3,260 message bodies against a digest computed from the original ordered histories and prompt construction. It hashes the concatenated binary SHA-256 digests in case order, forward then reversed. This checks reconstruction before chat formatting. We did not retain a separate wire log.

Run `python3 verify_examples.py` from the parent directory to check the four published records without the corpus. With a recent Transformers release supporting Qwen3 installed, add `--tokenizer /path/to/Qwen3-8B` to check the rendered strings against the [pinned tokenizer](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218). The text files preserve the final newlines.
