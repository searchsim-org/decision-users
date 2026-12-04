"""Inspect a real MATCH forecast without running a model."""
import argparse, hashlib, json
from pathlib import Path
from corpus import load
from match import inputs, OPTIONS, writer_input, combine


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive")
    cli.add_argument("position", type=int)
    args = cli.parse_args()
    rows, _ = load(args.archive)
    ids = sorted(
        (
            i
            for i, r in enumerate(rows)
            if any(v == "offer" or v.startswith("suggest") for v in r["wizard_acts"])
        ),
        key=lambda i: sha("proposal-v1/" + str(i)),
    )
    if len(ids) != 1630 or not 1 <= args.position <= len(ids):
        cli.error("Expected the released panel and a position from 1 to 1630")
    checksum = hashlib.sha256()
    for i in ids:
        for rev in (False, True):
            content = inputs(rows[i]["history"], rev)[0][0]["content"]
            checksum.update(hashlib.sha256(content.encode()).digest())
    if (
        checksum.hexdigest()
        != "3cde75c604e6203afbdec28b415e32ba2e42389bacee29d2ef931c72d2f89ea4"
    ):
        raise ValueError("The 3,260 messages differ from the original study inputs")
    r = rows[ids[args.position - 1]]
    h = r["history"]
    cases = [inputs(h, reverse=b) for b in (False, True)]
    messages = [x[0] for x in cases]
    result = dict(
        qwen_messages=messages,
        decision_inputs=[dict(state=x[1], question=x[2]) for x in cases],
        observed=r["reference_reply"],
        category=OPTIONS[r["y"]],
    )
    path = Path(__file__).with_name("examples") / f"{args.position}.json"
    if path.exists():
        saved = json.loads(path.read_text())
        if any(saved[k] != v for k, v in result.items()) or saved["message_sha256"] != [
            sha(m[0]["content"]) for m in messages
        ]:
            raise ValueError("Recorded case differs")
        probs = {
            k: combine(a, b[::-1])
            for k, (a, b) in saved["aligned_probabilities"].items()
        }
        probs["text"] = saved["classifier"]
        for key, row in saved["generation"].items():
            choice = None if key == "direct" else probs[key].index(max(probs[key]))
            if writer_input(h, choice) != row["messages"]:
                raise ValueError("Writer input differs")
        result = saved
    # Fixed single-user, thinking-disabled branch of the pinned Qwen3 template.
    rendered = [
        "<|im_start|>user\n"
        + m[0]["content"]
        + "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
        for m in messages
    ]
    if "rendered_qwen" in result and result["rendered_qwen"] != rendered:
        raise ValueError("Chat formatting differs")
    result["rendered_qwen"] = rendered
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
