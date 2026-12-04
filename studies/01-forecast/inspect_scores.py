"""Recalculate scores from the four released MATCH turns. No model calls."""
import json
from pathlib import Path
from statistics import mean

LABELS = [
    "Accept or confirm",
    "Reject or repair a misunderstanding",
    "Ask for help or clarification",
    "Other or mixed reply",
]


def examples():
    for path in sorted(Path(__file__).with_name("examples").glob("*.json")):
        x = json.loads(path.read_text())
        y = LABELS.index(x["category"])
        scores = {
            name: list(map(mean, zip(*orders, strict=True)))
            for name, orders in x["aligned_probabilities"].items()
        }
        scores.update(frequency=x["training_frequency"], classifier=x["classifier"])
        for name, p in scores.items():
            assert len(p) == 4 and abs(sum(p) - 1) < 1e-5
            yield dict(
                turn=x["position"],
                method=name,
                observed=LABELS[y],
                predicted=LABELS[p.index(max(p))],
                objection=p[1],
                brier=sum((v - (i == y)) ** 2 for i, v in enumerate(p)),
            )


if __name__ == "__main__":
    print(json.dumps(list(examples()), indent=2))
