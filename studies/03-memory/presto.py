"""Audit and score official English PRESTO turns with prefix-only inputs."""
import argparse
import collections
import hashlib
import json
import re
import time
import unicodedata
import zipfile
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.special import logit
from sklearn.feature_extraction import FeatureHasher
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, log_loss
from threadpoolctl import threadpool_limits


LABELS = {"correct-argument": 1, "correct-action": 2, "cancel-action": 3}
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*", re.UNICODE)
LITERAL = re.compile(r"\b(\w+)\s*«([^»]+)»")
RESTAURANT = re.compile(
    r"\b(?:restaurants?|takeout|take-away|food delivery|food order|order food|pizzerias?)\b"
)
REPAIR_CUE = re.compile(
    r"^(?:no\b|not\b|i said\b|i meant\b|that's wrong\b|that is wrong\b)"
)
ASSISTANT_ACTION = re.compile(
    r"^(calling|dialing|texting|messaging|setting|playing|adding|showing)\b"
)
CALL_TARGET = re.compile(
    r"^\s*Initiate_call\s*\(\s*callee\s+Personal_contact\s*\(\s*person\s*«([^»]+)»\s*\)\s*\)\s*$"
)


def tokens(text):
    return WORD.findall(
        unicodedata.normalize("NFKC", text).casefold().replace("’", "'")
    )


def phrase(words, needle):
    return bool(needle) and (" " + " ".join(needle) + " ") in (
        " " + " ".join(words) + " "
    )


def audit_target(record, earlier_user, latest_assistant, previous_user, counters):
    # Target fields are consumed only here. This function returns no model input.
    counters["tagged_corrections"] += 1
    current = tokens(record["inputs"])
    all_values = [
        (slot, tokens(value)) for slot, value in LITERAL.findall(record["targets"])
    ]
    explicit = [(slot, value) for slot, value in all_values if phrase(current, value)]
    prior = [(slot, value) for slot, value in explicit if phrase(earlier_user, value)]
    omitted = [
        (slot, value) for slot, value in prior if not phrase(latest_assistant, value)
    ]
    counters["one_explicit_gold_literal"] += len(explicit) == 1
    counters["one_literal_repeated_from_any_prior_user_turn"] += len(prior) == 1
    counters["one_repeated_literal_missing_from_latest_reply"] += len(omitted) == 1
    if len(omitted) == 1 and len(explicit) == 1:
        _, value = omitted[0]
        counters["strict_single_repeated_literal_missing_from_latest_reply"] += 1
        counters["retained_literal_explicit_rejection_cue"] += bool(
            REPAIR_CUE.match(" ".join(current))
        )
        last_pair = phrase(previous_user, value)
        counters["retained_literal_in_latest_user_turn"] += last_pair
        counters["retained_literal_only_in_older_user_turn"] += not last_pair
        counters["retained_literal_after_assistant_action_prefix"] += bool(
            ASSISTANT_ACTION.match(" ".join(latest_assistant))
        )


def audit_call(record, preceding_user, latest_assistant, label, counters):
    if latest_assistant[0] != "calling":
        return
    counters[f"calling_reply_followed_by_label_{label}"] += 1
    if label != 1:
        return
    match = CALL_TARGET.fullmatch(record["targets"])
    if match is None:
        return
    intended = tokens(match[1])
    if len(intended) < 2:
        return
    counters["tagged_call_with_single_multiword_person"] += 1
    if not phrase(tokens(record["inputs"]), intended):
        return
    counters["reference_states_expected_person"] += 1
    if not phrase(preceding_user, intended):
        return
    counters["expected_person_already_spoken"] += 1
    announced = latest_assistant[1:]
    counters["expected_person_and_distinct_announced_name"] += 2 <= len(
        announced
    ) <= 5 and not (set(announced) & set(intended))


def read_split(archive, split):
    rows, funnel, audit, call_audit = (
        [],
        collections.Counter(),
        collections.Counter(),
        collections.Counter(),
    )
    with archive.open(f"presto_{split}.jsonl") as source:
        for line in source:
            record = json.loads(line)
            meta = record["metadata"]
            funnel["all_source_rows"] += 1
            if meta["locale"] != "en-US":
                continue
            funnel["english"] += 1
            if meta["context"] != "human":
                funnel["synthetic_context_excluded"] += 1
                continue
            funnel["english_human"] += 1
            turns = [
                (tokens(turn["user_query"]), tokens(turn["response_text"]))
                for turn in meta["previous_turns"]
            ]
            if not turns or not all(user and assistant for user, assistant in turns):
                funnel["missing_or_incomplete_prefix"] += 1
                continue
            conversation = [
                (word, role)
                for user, assistant in turns
                for words, role in ((user, "user"), (assistant, "assistant"))
                for word in words
            ]
            if RESTAURANT.search(" ".join(word for word, _ in conversation)):
                funnel["restaurant_cue_excluded"] += 1
                continue
            marker = meta["linguistic_phenomena"]
            if marker not in {"", *LABELS}:
                funnel["other_human_tag_excluded"] += 1
                continue
            label = LABELS.get(marker, 0)
            earliest = hashlib.sha256(" ".join(turns[0][0]).encode()).hexdigest()
            previous_user, latest_assistant = turns[-1]
            latest = [*previous_user, *latest_assistant][-120:]
            recent = conversation[-120:]
            latest_user_set, latest_assistant_set = set(previous_user), set(
                latest_assistant
            )
            previous_words = {word for word, role in recent if role == "user"}
            earlier = {
                word for word, role in conversation[: -len(latest)] if role == "user"
            }
            features = {
                "earlier_exchange": float(len(turns) > 1),
                "last_assistant_len": min(len(latest_assistant), 60) / 60,
                "last_user_len": min(len(previous_user), 60) / 60,
                "last_pair_overlap": len(latest_user_set & latest_assistant_set)
                / len(latest_user_set),
                "recent_user_overlap": len(previous_words & latest_assistant_set)
                / max(len(previous_words), 1),
                "older_user_overlap": len(earlier & latest_assistant_set)
                / max(len(earlier), 1),
                "assistant_question": float(
                    turns and "?" in meta["previous_turns"][-1]["response_text"]
                ),
            }
            rows.append(
                (
                    earliest,
                    label,
                    " ".join(latest),
                    " ".join(word for word, _ in recent),
                    " ".join(f"{role}_{word}" for word, role in recent),
                    features,
                    len(turns),
                    latest_assistant[0] == "calling",
                )
            )
            separated_user = [word for user, _ in turns for word in [*user, "<turn>"]]
            if label == 1:
                # Search within individual user turns to avoid joining a span over a boundary.
                audit_target(
                    record, separated_user, latest_assistant, previous_user, audit
                )
            audit_call(record, separated_user, latest_assistant, label, call_audit)
    return rows, dict(funnel), dict(audit), dict(call_audit)


def fit(X, y):
    model = LogisticRegression(C=1.0, max_iter=300, tol=1e-5)
    model.fit(X, y)
    if np.max(model.n_iter_) >= model.max_iter:
        raise ValueError("selector did not converge")
    return model


def probability_heads(train, dev, test, y):
    p_binary = fit(train, y == 1)
    p_any = fit(train, y > 0)
    p_type = fit(train[y > 0], y[y > 0])
    p_joint = fit(train, y)
    return {
        "binary": [p_binary.predict_proba(X)[:, 1] for X in (dev, test)],
        "joint": [p_joint.predict_proba(X)[:, 1] for X in (dev, test)],
        "factorized": [
            p_any.predict_proba(X)[:, 1] * p_type.predict_proba(X)[:, 0]
            for X in (dev, test)
        ],
    }


def metrics(y, p):
    return {
        "average_precision": average_precision_score(y, p),
        "brier": brier_score_loss(y, p),
        "log_loss": log_loss(y, p),
        "mean_probability": np.mean(p),
        "precision_at_half": float(np.mean(y[p >= 0.5])) if (p >= 0.5).any() else None,
        "at_half": int((p >= 0.5).sum()),
        "true_at_half": int(y[p >= 0.5].sum()),
    }


def interval(y, first, second, group):
    loss = (first - y) ** 2 - (second - y) ** 2
    sums = np.bincount(group, weights=loss)
    sizes = np.bincount(group)
    rng = np.random.default_rng(744)
    sampled = [rng.integers(0, len(sums), len(sums)) for _ in range(2000)]
    comparisons = [sums[indices].sum() / sizes[indices].sum() for indices in sampled]
    return {
        "brier_difference": np.mean(loss),
        "grouped_interval_95": np.quantile(comparisons, [0.025, 0.975]).tolist(),
    }


def main(args):
    start = time.monotonic()
    archive = Path(args.archive)
    with archive.open("rb") as source:
        pin = hashlib.file_digest(source, "sha256").hexdigest()
    if pin != "1fc671692cceb31fbda17e351e47f2cc52ee8779042f92dc26674cc0cca2167f":
        raise ValueError("official source hash mismatch")
    result = {
        "source_zip_sha256": pin,
        "source_funnel": {},
        "literal_support": {},
        "call_audit": {},
        "splits": {},
        "scores": {},
        "local_cpu": True,
        "hosted_calls": 0,
        "gpu_allocations": 0,
    }
    seen = set()
    splits = {}
    for split in ("test", "dev", "train"):
        with zipfile.ZipFile(archive) as source:
            data, funnel, audit, call_audit = read_split(source, split)
        result["source_funnel"][split] = funnel
        # Test is loaded first and never trimmed based on its outcome or exposure to other splits.
        result["literal_support"][split] = audit
        result["call_audit"][split] = call_audit
        kept = [row for row in data if row[0] not in seen]
        groups = {row[0] for row in kept}
        seen |= groups
        splits[split] = kept
        result["splits"][split] = dict(
            assigned=len(kept),
            groups=len(groups),
            opening_overlap_excluded=len(data) - len(kept),
            class_counts=dict(
                sorted(collections.Counter(row[1] for row in kept).items())
            ),
        )
    train, dev, test = (splits[key] for key in ("train", "dev", "test"))
    y, ydev, ytest = (np.array([r[1] for r in rows]) for rows in (train, dev, test))
    result["scores"]["training_prevalence"] = metrics(
        ytest == 1, np.full(len(test), np.mean(y == 1))
    )
    group = np.unique([row[0] for row in test], return_inverse=True)[1]
    vectorizer = HashingVectorizer(
        tokenizer=str.split,
        token_pattern=None,
        lowercase=False,
        n_features=2**18,
        alternate_sign=False,
        ngram_range=(1, 2),
    )
    hasher = FeatureHasher(n_features=64, input_type="dict", alternate_sign=False)
    raw_binary = {}
    raw_joint = {}
    with threadpool_limits(limits=4):
        for name, col in [
            ("last_exchange", 2),
            ("flat_recent", 3),
            ("role_recent", 4),
            ("role_and_state", 4),
        ]:
            matrices = tuple(
                vectorizer.transform(row[col] for row in rows)
                for rows in (train, dev, test)
            )
            if name == "role_and_state":
                matrices = tuple(
                    sp.hstack(
                        [X, hasher.transform(row[5] for row in rows)], format="csr"
                    )
                    for X, rows in zip(matrices, (train, dev, test), strict=True)
                )
            result["scores"][name] = {}
            for head, (pdev, ptest) in probability_heads(*matrices, y).items():
                calibration = fit(
                    logit(np.clip(pdev, 1e-8, 1 - 1e-8))[:, None], ydev == 1
                )
                calibrated = calibration.predict_proba(
                    logit(np.clip(ptest, 1e-8, 1 - 1e-8))[:, None]
                )[:, 1]
                result["scores"][name][head] = {
                    "raw": metrics(ytest == 1, ptest),
                    "calibrated": metrics(ytest == 1, calibrated),
                }
                for label in (False, True):
                    i = int(np.flatnonzero((ytest == 1) == label)[0])
                    result.setdefault("examples", {}).setdefault(str(label), {})[
                        name + "_" + head
                    ] = dict(
                        correction=label,
                        raw=float(ptest[i]),
                        calibrated=float(calibrated[i]),
                    )
                if head == "binary":
                    raw_binary[name] = ptest
                if head == "joint":
                    raw_joint[name] = ptest
    result["paired_direct_brier"] = {
        "role_recent_minus_flat": interval(
            ytest == 1, raw_binary["role_recent"], raw_binary["flat_recent"], group
        ),
        "state_minus_role_recent": interval(
            ytest == 1, raw_binary["role_and_state"], raw_binary["role_recent"], group
        ),
    }
    subgroup_masks = {
        "single_preceding_exchange": np.array([row[6] == 1 for row in test]),
        "multiple_preceding_exchanges": np.array([row[6] > 1 for row in test]),
        "assistant_reply_begins_calling": np.array([row[7] for row in test]),
    }
    result["diagnostic_subgroups"] = {
        key: {
            "assigned": int(mask.sum()),
            "positives": int((ytest[mask] == 1).sum()),
            **{
                name: metrics(ytest[mask] == 1, p[mask])
                for name, p in raw_joint.items()
            },
        }
        for key, mask in subgroup_masks.items()
    }
    result["fit_software"] = {
        "scikit_learn": __import__("sklearn").__version__,
        "numpy": np.__version__,
    }
    result["wall_seconds"] = time.monotonic() - start
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("output", type=Path)
    main(p.parse_args())
