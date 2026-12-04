"""Read local MATCH run files in assignment order. Output counts only."""
import json, sys, math
from collections import Counter
from pathlib import Path

labels = [
    "Accept or confirm",
    "Reject or repair a misunderstanding",
    "Ask for help or clarification",
    "Other or mixed reply",
]


def audit(source, abstract, ground):
    counts = Counter()
    panels = {"all": [], "no_exact_copies": [], "all_four_copied": []}
    for a, b, c in zip(source, abstract, ground, strict=True):
        assert a["idx"] == b["idx"] == c["idx"]
        vals = {"four_class_classifier": a["text"][1]}
        for label, row in [("abstract", b["p"]), ("candidate", c.get("scores", {}))]:
            for k, orders in row.items():
                vals[label + "_" + k] = sum(o[1] for o in orders) / 2
        item = (a["fold"], a["y"] == 1, vals)
        panels["all"].append(item)
        if "scores" not in c:
            counts["unscored"] += 1
            continue
        n = sum(
            x["reply"].strip().casefold() == y.casefold()
            for x, y in zip(c["candidates"], labels, strict=True)
        )
        counts[str(n)] += 1
        if n in (0, 4):
            panels["no_exact_copies" if n == 0 else "all_four_copied"].append(item)
    result = {"copied_fields_per_set": dict(counts)}
    for name, rows in panels.items():
        out = result[name] = {
            "assigned": len(rows),
            "objections": sum(r[1] for r in rows),
        }
        for k in (
            "four_class_classifier",
            "abstract_lm",
            "abstract_dm",
            "candidate_lm",
            "candidate_dm",
        ):
            selected = []
            for f in range(5):
                group = [r for r in rows if r[0] == f]
                ranked = sorted((r for r in group if k in r[2]), key=lambda r: -r[2][k])
                selected.extend(ranked[: math.ceil(len(group) / 10)])
            out[k] = dict(inspected=len(selected), found=sum(r[1] for r in selected))
    return result


if __name__ == "__main__":
    with open(sys.argv[1]) as a, open(sys.argv[2]) as b, open(sys.argv[3]) as c:
        print(
            json.dumps(
                audit(json.load(a), map(json.loads, b), map(json.loads, c)), indent=2
            )
        )
