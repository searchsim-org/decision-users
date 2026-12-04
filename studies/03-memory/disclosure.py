"""Real, non-restaurant MultiWOZ dev. Return aggregate counts and paired response forecasts."""
import hashlib, json, random, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

base = Path(sys.argv[1])


def load(name, sha):
    b = (base / name).read_bytes()
    assert hashlib.sha256(b).hexdigest() == sha
    return b


ids = (
    load(
        "MultiWOZ_2.1/valListFile.txt",
        "8e19240b90576c3ed83a0d44ef5e7ca8916e47356662ed4621e6b39d8c327d80",
    )
    .decode()
    .split()
)
acts = json.loads(
    load(
        "mw22_dialog_acts.json",
        "328f392165e7826db9f827731b14b5cc04e79e9e3c6332bfb192a1ea17f8e9b6",
    )
)
development = set(ids)
training_mode = "--training" in sys.argv
transfer = "--transfer" in sys.argv
if training_mode or transfer:
    heldout = set((base / "MultiWOZ_2.1/testListFile.txt").read_text().split())
    ids = sorted(set(acts) - development - heldout)
    assert not set(ids) & (development | heldout)
if transfer:
    ids += sorted(development)
allowed = {
    "hotel": {"area", "price", "stars", "internet", "parking", "type"},
    "attraction": {"area", "type"},
    "train": {"depart", "dest", "day", "arrive", "leave"},
}


def values(da, kind):
    out = defaultdict(set)
    for act, pairs in da.items():
        d, _, k = act.lower().partition("-")
        if k != kind:
            continue
        for slot, v in pairs:
            slot = slot.lower()
            v = " ".join(str(v).lower().split())
            if slot in allowed.get(d, set()) and (
                kind == "request" or v not in ("", "?", "none", "not mentioned")
            ):
                out[d, slot].add(v)
    return out


rows = []
counts = Counter()
categories = defaultdict(Counter)
domains = defaultdict(Counter)
lags = []
for did in ids:
    if did not in acts:
        counts["missing_dialogue"] += 1
        continue
    turns = {int(t): d.get("dialog_act", {}) for t, d in acts[did].items()}
    if any(k.lower().startswith("restaurant-") for da in turns.values() for k in da):
        counts["excluded_restaurant"] += 1
        continue
    seen = defaultdict(list)
    for t in sorted(turns):
        da = turns[t]
        if t % 2 == 0:
            for f, v in values(da, "inform").items():
                seen[f].append((t, v))
            continue
        asks = values(da, "request")
        if len(asks) != 1 or len(da) != 1:
            continue
        field = next(iter(asks))
        past = seen[field]
        new = values(turns.get(t + 1, {}), "inform").get(field, set())
        if t + 1 not in turns:
            counts["missing_following_turn"] += 1
            continue
        tag = "unseen"
        if past:
            tag = (
                "changed_values"
                if len(set.union(*(v for _, v in past))) > 1
                else "one_value"
            )
            lags.append((t - 1 - past[-1][0]) // 2)
        outcome = (
            "no_inform"
            if not new
            else (
                "first_disclosure"
                if not past
                else ("same" if new == past[-1][1] else "different")
            )
        )
        categories[tag][outcome] += 1
        domains[field[0]][tag] += 1
        rows.append((did, field, tag, bool(new), bool(past and past[-1][0] == t - 1)))
counts["included_dialogues"] = len({x[0] for x in rows})
counts["prior_beyond_last_user_turn"] = sum(v > 0 for v in lags)
# Compare smoothed conditional frequencies with deterministic dialogue-disjoint folds.
fold = lambda d: int(hashlib.sha256(d.encode()).hexdigest(), 16) % 5
features = {
    "field": lambda r: r[1],
    "field_recent": lambda r: (r[1], r[4]),
    "field_history": lambda r: (r[1], r[2]),
}
examples = {}
loss = defaultdict(lambda: defaultdict(list))
for i in range(1 if transfer else 5):
    train = [r for r in rows if fold(r[0]) != i]
    test = [r for r in rows if fold(r[0]) == i]
    if transfer:
        train = [r for r in rows if r[0] not in development]
        test = [r for r in rows if r[0] in development]
    for name, feat in features.items():
        freq = defaultdict(list)
        basefreq = defaultdict(list)
        for r in train:
            freq[feat(r)].append(r[3])
            basefreq[r[1]].append(r[3])
        for r in test:
            v = freq[feat(r)]
            b = basefreq[r[1]]
            prior = (sum(b) + 1) / (len(b) + 2)
            p = (sum(v) + 5 * prior) / (len(v) + 5)
            examples.setdefault(r[2], {}).setdefault(
                name, dict(field=r[1], probability=p, observed=r[3])
            )
            loss[name][r[0]].append((p - r[3]) ** 2)
macro = {k: {d: statistics.mean(v) for d, v in ds.items()} for k, ds in loss.items()}


def paired(k):
    delta = [v - macro["field"][d] for d, v in macro[k].items()]
    rng = random.Random(621)
    boot = sorted(
        statistics.mean(rng.choices(delta, k=len(delta))) for _ in range(2000)
    )
    return [statistics.mean(delta), boot[49], boot[1949]]


print(
    json.dumps(
        dict(
            examples=examples,
            scored_dialogues=len(macro["field"]),
            counts=counts,
            n=len(rows),
            by_prior=categories,
            domains=domains,
            macro_brier={k: statistics.mean(v.values()) for k, v in macro.items()},
            paired_vs_field={k: paired(k) for k in macro},
        ),
        indent=2,
    )
)
