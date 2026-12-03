"""Reconstruct prior-visible proposal choices from the pinned human bargaining release."""
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
import hashlib
from itertools import groupby
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize


def paired_interval(delta):
    rng = np.random.default_rng(20261202)
    boot = np.array(
        [rng.choice(delta, size=delta.size, replace=True).mean() for _ in range(4000)]
    )
    return np.quantile(boot, [0.025, 0.975]).tolist()


PINS = {
    "live_data": "3fdfe1d2f0638e6916eb9ae20c5b31701ba379d4c609e40a049d500c73fd3cd6",
    "bargaining_data": "6a7f861be1b4bb4bca15983269069e0952f587b3859330400add8854bb927218",
}
ROLES = (1, 2, 3)


@dataclass
class Proposal:
    oid: int
    created: float
    proposer: int
    terms: tuple
    members: tuple


def source(path, kind):
    file = path / f"{kind}.csv"
    assert hashlib.sha256(file.read_bytes()).hexdigest() == PINS[kind]
    with file.open() as f:
        yield from csv.DictReader(f)


def load(path):
    users = {}
    finals = defaultdict(dict)
    for r in source(path, "bargaining_data"):
        if r["session.is_demo"] != "0":
            continue
        session = r["session.code"]
        rd = int(r["subsession.round_number"])
        group = int(r["group.id_in_subsession"])
        role = int(r["player.id_in_group"])
        p = r["participant.code"]
        assert r["participant._is_bot"] == "0"
        users[session, rd, p] = (session, rd, group)
        finals[session, rd, group][role] = (
            p,
            int(r["player.accepted_offer"]),
            float(r["player.payoff_this_round"]),
        )
    assert len(users) == 864 and all(set(x) == set(ROLES) for x in finals.values())

    # Union participants who ever bargained against one another, by session.
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    for group in finals:
        session = group[0]
        participants = [(session, v[0]) for v in finals[group].values()]
        for participant in participants[1:]:
            a, b = find(participants[0]), find(participant)
            if a != b:
                parent[b] = a
    folds = {g: find((g[0], r[1][0])) for g, r in finals.items()}

    events = defaultdict(list)
    crosswalk = defaultdict(set)
    dropped = Counter()
    for r in source(path, "live_data"):
        session = r["session_code"]
        rd = int(r["round_number"])
        match = users.get((session, rd, r["participant_code"]))
        if match is None:
            dropped["nonstudy_or_unjoined_events"] += 1
            continue
        role = int(float(r["id_in_group"]))
        assert finals[match][role][0] == r["participant_code"]
        crosswalk[session, rd, r["group_id"]].add(match)
        if r["event_type"] not in {"proposal", "acceptance"}:
            dropped["page_load_not_used_as_behavior"] += 1
            continue
        events[match].append((float(r["timestamp"]), role, r))
    assert all(len(s) == 1 for s in crosswalk.values())
    return events, finals, folds, dropped


def view(p, role, t, snapshot, endorsement, last_same_coalition, ordered):
    age = max(0.0, t - p.created)
    other = [i for i in p.members if i != role]
    points = p.terms[role - 1]
    divide = [p.terms[i - 1] for i in p.members]
    basic = [
        points / 100.0,
        min(divide) / 100.0,
        (max(divide) - min(divide)) / 100.0,
        len(divide),
        np.log1p(age),
        int(p.oid == ordered[-1].oid),
        int(p.proposer == role),
    ]
    visible = [
        sum(snapshot[i] == p.oid for i in other),
        sum(snapshot[i] == p.oid for i in ROLES if i not in p.members),
        int(snapshot[role] == p.oid),
    ]
    h = endorsement[p.oid]
    last = last_same_coalition[p.members]
    history = [
        sum(h[i] for i in other),
        len(h),
        int(p.oid == last.oid),
        (points - last.terms[role - 1]) / 100.0,
        sum(q.members == p.members and q.oid > p.oid for q in ordered),
    ]
    return basic + visible + history


def replay(events, finals, folds):
    coverage = Counter()
    rows = []
    for group, final in finals.items():
        events_in = sorted(events.get(group, []), key=lambda d: d[0])
        offers = {}
        current = {i: 0 for i in ROLES}
        endorsement = defaultdict(Counter)
        accepted_actions = []
        recorded_seen = set()
        for stamp, batch in groupby(events_in, key=lambda d: d[0]):
            at = list(batch)
            if len(at) > 1:
                coverage["events_in_same_timestamp_batches"] += len(at)
            for _, role, r in at:
                if r["event_type"] != "acceptance":
                    continue
                chosen = int(float(r["accepted_offer"]))
                if chosen == current[role]:
                    coverage["same_selection_repeated"] += 1
                    continue
                if chosen == 0:
                    coverage["explicit_clears"] += 1
                    continue
                if len(at) > 1 or chosen not in offers:
                    coverage["selection_without_unique_earlier_offer"] += 1
                    continue
                p = offers[chosen]
                if role not in p.members:
                    coverage["selected_offer_excluding_actor"] += 1
                    continue
                eligible = sorted(
                    [p for p in offers.values() if role in p.members],
                    key=lambda p: (p.created, p.oid),
                )
                by_members = {p.members: p for p in eligible}
                if len(eligible) < 2:
                    coverage["eligible_selection_without_competing_offer"] += 1
                else:
                    values = [
                        view(p, role, stamp, current, endorsement, by_members, eligible)
                        for p in eligible
                    ]
                    correct = next(i for i, p in enumerate(eligible) if p.oid == chosen)
                    latest = eligible[-1]
                    rows.append(
                        {
                            "block": folds[group],
                            "group": group,
                            "x": np.array(values),
                            "y": correct,
                            "menu": eligible,
                            "role": role,
                            "older": chosen != latest.oid,
                            "different_from_latest": (p.members, p.terms)
                            != (latest.members, latest.terms),
                            "competing_same_coalition": any(
                                q.members == p.members and q.terms != p.terms
                                for q in eligible
                            ),
                            "other_party": p.proposer != role,
                            "final_choice": final[role][1] == chosen,
                            "before_changed_selection": current[role] > 0,
                        }
                    )
                    coverage["matched_choices"] += 1
                recorded_seen.add(role)
                accepted_actions.append((role, chosen))
            for _, role, r in at:
                if r["event_type"] == "proposal":
                    oid = int(float(r["offer_id"]))
                    assert oid > 0 and oid not in offers
                    terms = tuple(int(float(r[f"allocation_{i}"])) for i in ROLES)
                    members = tuple(i for i in ROLES if int(float(r[f"member_{i}"])))
                    assert all(terms[i - 1] == 0 for i in ROLES if i not in members)
                    offers[oid] = Proposal(oid, stamp, role, terms, members)
                    coverage["proposals"] += 1
                else:
                    chosen = int(float(r["accepted_offer"]))
                    current[role] = chosen
                    if chosen:
                        endorsement[chosen][role] += 1
        coverage["round_groups"] += 1
        coverage["all_logged_selections_match_final_snapshot"] += all(
            current[i] == final[i][1] for i in ROLES
        )
        final_id = final[1][1]
        decisive = offers.get(final_id)
        coalition = (
            decisive is not None
            and 1 in decisive.members
            and all(final[i][1] == final_id for i in decisive.members)
        )
        observed = tuple(final[i][2] for i in ROLES)
        if coalition:
            coverage["final_choice_with_agreeing_coalition"] += 1
            coverage["payoff_matches_agreed_allocation"] += decisive.terms == observed
            if decisive.oid != max(offers):
                coverage["final_coalition_agrees_to_nonlatest_offer"] += 1
        else:
            coverage["no_final_coalition_or_offer"] += 1
            coverage["no_coalition_nonzero_observed_payoff"] += any(observed)
    return rows, coverage


def choose_matrix(rows, columns):
    features = np.concatenate([r["x"][:, columns] for r in rows])
    sizes = np.array([len(r["x"]) for r in rows])
    start = np.r_[0, np.cumsum(sizes)[:-1]]
    labels = start + np.array([r["y"] for r in rows])
    return features, sizes, start, labels


def fit(train, test, columns):
    data, sizes, start, truth = choose_matrix(train, columns)
    tests, tsizes, tstart, _ = choose_matrix(test, columns)
    mean = data.mean(axis=0)
    scale = np.maximum(data.std(axis=0), 0.15)
    data = (data - mean) / scale
    tests = (tests - mean) / scale
    targets = data[truth].mean(axis=0)

    def soft(logits, sizes, start):
        maximum = np.maximum.reduceat(logits, start)
        ez = np.exp(logits - np.repeat(maximum, sizes))
        totals = np.add.reduceat(ez, start)
        return ez / np.repeat(totals, sizes), maximum + np.log(totals)

    def loss(w):
        logits = data @ w
        p, z = soft(logits, sizes, start)
        nll = (z - logits[truth]).mean() + 0.04 / 2 * (w @ w)
        gradient = data.T @ p / len(truth) - targets + 0.04 * w
        return float(nll), gradient

    opt = minimize(loss, np.zeros(data.shape[1]), method="L-BFGS-B", jac=True)
    assert opt.success
    return np.split(soft(tests @ opt.x, tsizes, tstart)[0], tstart[1:])


def predictions(rows):
    specs = {
        "recency_only_probabilities": [4, 5],
        "terms_and_recency": list(range(7)),
        "current_endorsements": list(range(10)),
        "past_versions_and_endorsements": list(range(15)),
    }
    p = {name: [None] * len(rows) for name in specs}
    blocks = {r["block"] for r in rows}
    assert len(blocks) >= 8
    for block in sorted(blocks):
        test = [i for i, r in enumerate(rows) if r["block"] == block]
        train = [r for r in rows if r["block"] != block]
        for name, cols in specs.items():
            for i, prob in zip(
                test, fit(train, [rows[i] for i in test], cols), strict=True
            ):
                p[name][i] = prob
    assert all(v is not None for vals in p.values() for v in vals)
    return p


def means(values, rows):
    groups = defaultdict(list)
    for row, v in zip(rows, values, strict=True):
        groups[row["block"]].append(v)
    return np.array([np.mean(x) for x in groups.values()])


def summary(rows, p):
    y = [r["y"] for r in rows]
    top = {
        "latest_offer": [len(r["menu"]) - 1 for r in rows],
        "highest_own_allocation": [
            max(
                range(len(r["menu"])),
                key=lambda j: (r["menu"][j].terms[r["role"] - 1], j),
            )
            for r in rows
        ],
    }
    top.update({name: [int(q.argmax()) for q in ps] for name, ps in p.items()})
    outcomes = {}
    for name, pred in top.items():
        correct = np.array([q == label for q, label in zip(pred, y, strict=True)])
        equivalent = sum(
            (r["menu"][k].members, r["menu"][k].terms)
            == (r["menu"][r["y"]].members, r["menu"][r["y"]].terms)
            for k, r in zip(pred, rows, strict=True)
        )
        outcomes[name] = {
            "exact_offer_id": int(correct.sum()),
            "exact_coalition_and_terms": equivalent,
            "block_macro_accuracy": float(means(correct, rows).mean()),
        }
        if name in p:
            probabilities = p[name]
            brier = [
                float(np.sum((q - np.eye(len(q))[z]) ** 2))
                for q, z in zip(probabilities, y, strict=True)
            ]
            nll = [
                float(-np.log(max(q[z], 1e-10)))
                for q, z in zip(probabilities, y, strict=True)
            ]
            outcomes[name].update(
                brier=float(means(brier, rows).mean()),
                log_loss=float(means(nll, rows).mean()),
            )
    baseline = p["terms_and_recency"]
    for name in ("current_endorsements", "past_versions_and_endorsements"):
        differences = [
            -np.log(max(a[z], 1e-10)) + np.log(max(b[z], 1e-10))
            for a, b, z in zip(p[name], baseline, y, strict=True)
        ]
        d = means(differences, rows)
        outcomes[name]["log_loss_delta_vs_terms"] = float(d.mean())
        outcomes[name]["paired_block_bootstrap_95"] = (
            paired_interval(d) if len(d) > 1 else None
        )
    return {
        "offers": len(rows),
        "groups": len({r["group"] for r in rows}),
        "independent_blocks": len({r["block"] for r in rows}),
        "nonlatest": sum(r["older"] for r in rows),
        "nonlatest_with_changed_terms": sum(
            r["older"] and r["different_from_latest"] for r in rows
        ),
        "chosen_offer_remained_selected_at_end": sum(r["final_choice"] for r in rows),
        "outcomes": outcomes,
    }


def main(path):
    events, finals, folds, excluded = load(path)
    rows, coverage = replay(events, finals, folds)
    p = predictions(rows)
    print(json.dumps(summary(rows, p), indent=2, allow_nan=False))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
