"""Recompute the two supervised MATCH baselines from the original corpus."""
import argparse
import json

from corpus import load
from match import fit_text, prior, score


def main():
    from sklearn.model_selection import StratifiedGroupKFold

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "archive", help="Path to the original MATCH zip outside the repository"
    )
    rows, _ = load(cli.parse_args().archive)
    labels = [r["y"] for r in rows]
    groups = [r["group"] for r in rows]
    splits = StratifiedGroupKFold(5, shuffle=True, random_state=931)
    counts, linear = [], []
    for train, test in splits.split(rows, labels, groups):
        tr = [rows[i] for i in train]
        te = [
            rows[i]
            for i in test
            if any(
                a.startswith("suggest") or a == "offer" for a in rows[i]["wizard_acts"]
            )
        ]
        if {r["group"] for r in tr} & {r["group"] for r in te}:
            raise ValueError("Caller overlap")
        prior_p = prior([r["y"] for r in tr])
        classes, p = fit_text(tr, te)
        if list(classes) != list(range(4)):
            raise ValueError("Incomplete training classes")
        for row, pred in zip(te, p, strict=True):
            counts.append((row["y"], prior_p))
            linear.append((row["y"], pred))
    if len(counts) != 1630:
        raise ValueError("Unexpected number of scored replies")
    print(json.dumps({"prior": score(counts), "text": score(linear)}, indent=2))


if __name__ == "__main__":
    main()
