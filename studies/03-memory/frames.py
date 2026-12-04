"""Participant-held-out baseline experiment on the licensed Frames archive."""
from collections import Counter, defaultdict
import hashlib
import io
import json
import math
from pathlib import Path
import random
import sys
from zipfile import ZipFile

CLASSES = (
    "retain",
    "return_rank_2",
    "return_rank_3",
    "return_rank_4_plus",
    "first_activation",
)
ARMS = (
    "last_active",
    "last_user_active",
    "two_option_prior",
    "full_memory_prior",
    "full_memory_context",
)
FLOOR = 1e-9
NEW = -1


def require(value, code):
    if not value:
        raise ValueError(code)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load():
    raw = Path(sys.argv[1]).read_bytes()
    require(
        sha(raw) == "23b9bcc614a61744de41789b133ef789fcff46978ac363627102bf1194a1f069",
        "ARCHIVE_PIN",
    )
    with ZipFile(io.BytesIO(raw)) as z:
        members = [
            m
            for m in z.infolist()
            if Path(m.filename).suffix.casefold() == ".json"
            and not m.filename.startswith("__MACOSX/")
        ]
        require(sum(m.file_size for m in members) < 180_000_000, "ARCHIVE_SIZE")
        data = []
        for m in members:
            candidate = json.loads(z.read(m))
            if (
                isinstance(candidate, list)
                and candidate
                and isinstance(candidate[0], dict)
                and {"turns", "user_id"} <= candidate[0].keys()
            ):
                data.append(candidate)
    require(len(data) == 1 and len(data[0]) == 1369, "CORPUS_CARDINALITY")
    return data[0]


def category(candidate, rank):
    if candidate == NEW:
        return "first_activation"
    return ("retain", "return_rank_2", "return_rank_3", "return_rank_4_plus")[
        min(rank, 3)
    ]


def parse(dialogues):
    rows = []
    cold = 0
    for d in dialogues:
        memory = []
        prior = None
        latest_user = None
        user_history = set()
        turns = d["turns"]
        for i, t in enumerate(turns):
            current = t["labels"]["active_frame"]
            require(type(current) is int and current >= 0, "FRAME_ID")
            if t["author"] == "user":
                if not memory:
                    cold += 1
                else:
                    target = current if current in memory else NEW
                    observed = category(
                        target, memory.index(target) if target != NEW else 0
                    )
                    flags = (
                        "offer"
                        if prior["author"] == "wizard"
                        and any(
                            a["name"] in ("offer", "suggest")
                            for a in prior["labels"]["acts"]
                        )
                        else "no_offer",
                        len(user_history) > 1,
                        min(len(memory), 3),
                    )
                    upcoming = (
                        turns[i + 1]
                        if i + 1 < len(turns) and turns[i + 1]["author"] == "wizard"
                        else None
                    )
                    rows.append(
                        (
                            d["user_id"],
                            tuple(memory),
                            latest_user,
                            target,
                            observed,
                            flags,
                            None
                            if upcoming is None
                            else upcoming["labels"]["active_frame"] == current,
                        )
                    )
                latest_user = current
                user_history.add(current)
            memory = [current] + [frame for frame in memory if frame != current]
            prior = t
    return rows, cold


def distribution(memory, counts):
    options = defaultdict(list)
    for rank, candidate in enumerate(memory):
        options[category(candidate, rank)].append((candidate, 1.0 / (rank + 1)))
    options["first_activation"].append((NEW, 1.0))
    mass = math.fsum(counts[key] for key in options)
    return {
        candidate: counts[key] * weight / (mass * math.fsum(x[1] for x in vals))
        for key, vals in options.items()
        for candidate, weight in vals
    }


def avg(values):
    return math.fsum(values) / len(values) if values else None


def add(stats, dist, target):
    ordered = sorted(dist, key=dist.get, reverse=True)
    stats["assigned"] += 1
    stats["candidate_supported"] += target in dist
    stats["correct"] += bool(ordered and ordered[0] == target)
    if target in dist:
        stats["reciprocal_rank_sum"] += 1 / (1 + ordered.index(target))
    stats["log_loss_sum"] -= math.log(max(FLOOR, dist.get(target, 0.0)))


def emit(s):
    n = s["assigned"]
    return {
        **s,
        "accuracy": s["correct"] / n,
        "candidate_coverage": s["candidate_supported"] / n,
        "mean_reciprocal_rank": s["reciprocal_rank_sum"] / n,
        "mean_clipped_log_loss": s["log_loss_sum"] / n,
    }


def interval(values):
    n = len(values)
    rng = random.Random(20261123)
    draws = sorted(avg([rng.choice(values) for _ in range(n)]) for _ in range(2000))
    return {
        "mean": avg(values),
        "percentile_95": [draws[49], draws[1949]],
        "participants_improved": sum(v > 0 for v in values),
        "participants_worsened": sum(v < 0 for v in values),
    }


def run():
    rows, cold = parse(load())
    groups = list(dict.fromkeys(row[0] for row in rows))
    require(len(rows) + cold == 10407 and len(groups) == 11, "SOURCE_PARITY")
    totals = defaultdict(Counter)
    participants = defaultdict(dict)
    consequences = defaultdict(Counter)
    example = None
    for group in groups:
        train = [r for r in rows if r[0] != group]
        test = [r for r in rows if r[0] == group]
        frequency = Counter(r[4] for r in train)
        prior = {key: frequency[key] + 1 for key in CLASSES}
        context_counts = defaultdict(Counter)
        for r in train:
            context_counts[r[5]][r[4]] += 1
        by_participant = defaultdict(Counter)
        for _, memory, last_user, target, observed, flags, next_reply in test:
            cp = {
                key: context_counts[flags][key] + 30 * prior[key] / sum(prior.values())
                for key in CLASSES
            }
            predictions = (
                {memory[0]: 1.0},
                {last_user if last_user is not None else memory[0]: 1.0},
                distribution(memory[:2], prior),
                distribution(memory, prior),
                distribution(memory, cp),
            )
            if example is None and observed == "return_rank_3" and len(memory) == 3:
                example = dict(
                    observed=observed,
                    order="latest, second, third, new",
                    probabilities={
                        a: [d.get(k, 0) for k in [*memory, NEW]]
                        for a, d in zip(ARMS, predictions)
                    },
                )
            strata = (
                ("all", observed, "return_any")
                if observed.startswith("return_")
                else ("all", observed)
            )
            for s in strata:
                for arm, pred in zip(ARMS, predictions):
                    if arm in ARMS[2:]:
                        require(
                            abs(math.fsum(pred.values()) - 1.0) < 1e-8,
                            "PROBABILITY_MASS",
                        )
                    add(totals[arm, s], pred, target)
                    add(by_participant[arm, s], pred, target)
                c = consequences[s]
                c["assigned"] += 1
                c["next_wizard_turn"] += next_reply is not None
                c["active_frame_retained_on_next_wizard_turn"] += next_reply is True
        for key, stats in by_participant.items():
            participants[key][group] = emit(stats)
    results = {}
    for (arm, stratum), s in totals.items():
        by_group = participants[arm, stratum]
        out = emit(s)
        if arm in ARMS[:2]:
            out.pop("log_loss_sum")
            out.pop("mean_clipped_log_loss")
        out.update(
            {
                "participants": len(by_group),
                "participant_macro_accuracy": avg(
                    [v["accuracy"] for v in by_group.values()]
                ),
                "participant_macro_coverage": avg(
                    [v["candidate_coverage"] for v in by_group.values()]
                ),
            }
        )
        results.setdefault(arm, {})[stratum] = out
    paired = {}
    for a, b in (
        ("full_memory_prior", "two_option_prior"),
        ("full_memory_context", "full_memory_prior"),
    ):
        by_stratum = {}
        for s in ("all", "return_any", "retain", "first_activation"):
            left, right = participants[a, s], participants[b, s]
            require(left.keys() == right.keys(), "PAIRED_PARTICIPANTS")
            by_stratum[s] = {
                metric: interval([left[g][metric] - right[g][metric] for g in left])
                for metric in (
                    "accuracy",
                    "candidate_coverage",
                    "mean_reciprocal_rank",
                    "mean_clipped_log_loss",
                )
            }
        paired[a + "_minus_" + b] = by_stratum
    return dict(
        example=example,
        scored=len(rows),
        cold_start=cold,
        results=results,
        paired=paired,
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))
