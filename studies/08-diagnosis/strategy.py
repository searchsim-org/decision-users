"""Recompute the MATCH comparisons from public aggregate rates."""

from itertools import combinations
import json
from math import isclose
from pathlib import Path
from statistics import mean


def differences(rows):
    # Rows give offer sizes 1, 2 and 4. Columns give no, implicit and explicit confirmation.
    return [a - b for a, b in combinations(sum(rows, []), 2)]


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    reference = differences(data["human"]["rates"])
    for name in ("human", "dm", "lm", "binary"):
        record = data[name]
        predicted = differences(record["rates"])
        pairs = list(zip(reference, predicted, strict=True))
        error = mean(abs(a - b) for a, b in pairs)
        correct = sum(a * b > 0 and min(abs(a), abs(b)) > 1e-12 for a, b in pairs)
        ties = sum(abs(a) <= 1e-12 for a in reference)
        assert len(pairs) == 36 and ties == record["human_ties"]
        assert correct == record["right"] and isclose(error, record["error"][0])
        rates = [f"{mean(row):.1%}" for row in record["rates"]]
        print(name, *rates, f"{100 * error:.2f} points")
    for subset in ("all", "first"):
        for name in ("dm", "lm", "text"):
            errors = [data["transfer"][i][subset][name]["error"][0] for i in ("0", "1")]
            print(subset, name, f"{100 * mean(errors):.2f} points")


if __name__ == "__main__":
    main()
