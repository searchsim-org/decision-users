"""Display one saved episode locally, using the original assistant renderer."""
import argparse, json
from pathlib import Path


def assistant_text(acts):
    out = []
    for label, pairs in acts.items():
        d, a = label.split("-", 1)
        if a == "recommend":
            out.append(
                f"I can offer this {d}: " + ", ".join(str(v) for k, v in pairs) + "."
            )
        elif a == "inform":
            out.extend(f"The {d} {k} is {v}." for k, v in pairs)
        elif a == "book":
            out.extend(
                f"The {d} booking is confirmed. The {k} is {v}." for k, v in pairs
            )
        elif a == "request":
            out.extend(f"What {k} do you want for the {d}?" for k, v in pairs)
        elif a == "nobook":
            out.append(f"I could not book that {d} with those details.")
        elif a == "nooffer":
            out.append(f"I could not find a matching {d}.")
        elif label == "general-reqmore":
            out.append("What else do you need?")
    assert out
    return " ".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    parser.add_argument("--decisions", action="store_true")
    args = parser.parse_args()
    for i, t in enumerate(json.loads(args.episode.read_text())["trace"], 1):
        if args.decisions:
            print(
                json.dumps(
                    {
                        k: t[k]
                        for k in (
                            "plan",
                            "raw_reader",
                            "merged_reader",
                            "sender_end",
                            "receiver_end",
                        )
                    },
                    ensure_ascii=False,
                )
            )
        print(f"{i}. User: {t['text']}")
        if "assistant" in t:
            print("   Assistant:", assistant_text(t["assistant"]))


if __name__ == "__main__":
    main()
