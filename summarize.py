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

    for task, row in read("01-forecast", "order").items():
        print(
            task, "order changes (Qwen, Jebadiah)", row["lm"], row["dm"], "of", row["n"]
        )
    for size, row in read("01-forecast", "supervision").items():
        print(
            size,
            "text, +Jebadiah, +Qwen",
            *[round(row[k]["brier"], 4) for k in ("text", "dm", "lm")],
        )
    replies = read("02-realization", "replies")
    print("\n2. Reader agreement with selection and human label, out of", replies["n"])
    for key, row in replies["methods"].items():
        print(
            key,
            row.get("reader_matches_selection", "n/a"),
            row["reader_matches_human_label"],
        )
    facts = read("02-realization", "restatement")
    print(
        "Restatements written when selected",
        facts["written_when_selected"],
        "/",
        facts["selected"],
    )
    moves = read("02-realization")
    print("\nExact plans and exact board updates")
    for key in ("latest_bundle", "fitted", "strands"):
        row = moves["interaction"][key]
        print(
            key,
            moves["plan_quality"][key]["exact"],
            row["exact_state_change"],
            "of",
            row["assigned"],
        )

    data = read("03-diagnosis")
    print("\n3. Rejections or repairs found per inspection budget")
    print(
        "Expected random hits in 165 inspections",
        round(data["assigned"]["expected_random_hits"], 2),
    )
    print("Jebadiah order changes", data["dm_order_flips"], "of", data["valid"])
    for key in ("direct_reader", "lm", "dm", "ground_lm", "ground_dm", "student_human"):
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
    budgets = read("03-diagnosis", "label_budget")
    print("Mean labeled examples, human-only hits, hits with predictor")
    for row in read("03-diagnosis", "transfer"):
        examples, baseline = budgets[str(row["groups"])]["mean"]
        if abs(baseline - row["means"][0]) > 1e-8:
            raise ValueError("Training subsets disagree")
        print(round(examples), *row["means"])
    offers = read("04-memory")
    print("\n4. Exact proposal selections")
    for key, row in offers["outcomes"].items():
        print(key, row["exact_offer_id"], "/", offers["offers"])

    stops = read("05-stopping")
    print("\n5. Stop probability error, averaged over tasks")
    for key, row in stops["metrics"].items():
        print(key, round(row["task_macro_brier"], 4))


if __name__ == "__main__":
    main()
