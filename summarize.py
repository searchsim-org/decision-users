"""Read the study aggregates with Python 3.9 or later."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent / "studies"


def read(study, name="results"):
    return json.loads((root / study / (name + ".json")).read_text())


def main():
    forecasts = read("01-forecast")
    print("1. Four-class probability error (lower is better)")
    for key in ("prior", "text", "lm", "dm"):
        print(key, round(forecasts[key]["brier"], 3))

    offers = read("02-memory")
    print("\n2. Exact proposal selections")
    for key, row in offers["outcomes"].items():
        print(key, row["exact_offer_id"], "/", offers["offers"])

    moves = read("03-realization")
    print("\n3. Exact plans and exact board updates")
    for key in ("latest_bundle", "fitted", "strands"):
        row = moves["interaction"][key]
        print(
            key,
            moves["plan_quality"][key]["exact"],
            row["exact_state_change"],
            "of",
            row["assigned"],
        )

    stops = read("04-stopping")
    print("\n4. Stop probability error, averaged over tasks")
    for key, row in stops["metrics"].items():
        print(key, round(row["task_macro_brier"], 4))

    data = read("05-diagnosis")
    print("\n5. Rejections or repairs found per inspection budget")
    for key in ("lm", "dm", "ground_lm", "ground_dm", "student_human"):
        hits = []
        for rate in ("0.05", "0.1", "0.2"):
            slots, found = data["assigned"][key][rate]
            hits.append(f"{found}/{slots}")
        print(key, *hits)
    seconds = data["generation_seconds"]
    ratio = (seconds["construction_cost"] + data["dm_score_seconds"]) / seconds[
        "direct_cost"
    ]
    print(
        f"Candidate construction and selection / direct generation time: {ratio:.1f}x"
    )
    print("\n6. Assistant training is prospective.")


if __name__ == "__main__":
    main()
