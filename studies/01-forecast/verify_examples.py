"""Check the released examples offline. Optionally verify the actual chat template."""
import argparse, hashlib, json, math
from pathlib import Path
from match import inputs, combine, OPTIONS, writer_input


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--tokenizer", help="Local copy of the pinned Qwen3-8B tokenizer")
    args = cli.parse_args()
    if args.tokenizer:
        from transformers import AutoTokenizer

        tok = AutoTokenizer.from_pretrained(args.tokenizer, local_files_only=True)
    root = Path(__file__).with_name("examples")
    files = sorted(root.glob("*.json"))
    assert len(files) == 4
    for path in files:
        d = json.loads(path.read_text())
        h = d["history"]
        for i, name in enumerate(("forward", "reverse")):
            m, state, q = inputs(h, bool(i))
            assert d["qwen_messages"][i] == m and d["decision_inputs"][i] == dict(
                state=state, question=q
            )
            assert sha(m[0]["content"]) == d["message_sha256"][i]
            text = d["rendered_qwen"][i]
            assert sha(text) == d["rendered_sha256"][i] and m[0]["content"] in text
            if d["position"] == 11:
                assert text == (root / f"11-{name}.txt").read_text()
            if args.tokenizer:
                assert text == tok.apply_chat_template(
                    m, tokenize=False, enable_thinking=False, add_generation_prompt=True
                )
        p = {k: combine(a, b[::-1]) for k, (a, b) in d["aligned_probabilities"].items()}
        p["text"] = d["classifier"]
        for k, v in d["generation"].items():
            assert v["output"].strip()
            assert v["messages"] == writer_input(
                h, None if k == "direct" else p[k].index(max(p[k]))
            )
        c = d["candidate_study"]
        if c:
            assert len(c["options"]) == 4
            for v in c["options"]:
                assert any(v["quote"].strip() in m["content"] for m in h)
            for v in c["scores"].values():
                assert math.isclose(sum(combine(v[0], v[1][::-1])), 1, abs_tol=1e-6)
        md = path.with_suffix(".md").read_text()
        for j, o in enumerate(OPTIONS):
            vals = [
                *d["aligned_probabilities"]["lm"],
                p["lm"],
                p["dm"],
                p["text"],
                d["training_frequency"],
            ]
            assert (
                "| " + o + " | " + " | ".join(f"{v[j]*100:.2f}%" for v in vals) + " |"
                in md
            )
        print(path.name, "OK")


if __name__ == "__main__":
    main()
