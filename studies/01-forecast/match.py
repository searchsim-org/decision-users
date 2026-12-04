"""MATCH input builders and scoring. Supply an actual history ending at the offer."""
import json
import math
from statistics import mean

QUESTION = "Which response will this appointment scheduling user give next?"
OPTIONS = (
    "Accept or confirm",
    "Reject or repair a misunderstanding",
    "Ask for help or clarification",
    "Other or mixed reply",
)


def inputs(history, reverse=False):
    """Return Qwen chat messages, Jebadiah state and Jebadiah choice specification."""
    if not history or history[-1]["role"] != "assistant":
        raise ValueError("End the visible history at the assistant offer")
    state = {"conversation": history}
    labels = dict(zip("ABCD", OPTIONS[::-1] if reverse else OPTIONS))
    text = "\n".join(
        (
            json.dumps(state),
            QUESTION,
            json.dumps(labels),
            "Return the single option letter.",
        )
    )
    return (
        [{"role": "user", "content": text}],
        state,
        {
            "type": "choice",
            "instructions": QUESTION,
            "criteria": labels,
        },
    )


def probabilities(logits, temperature=1.0):
    """Supply A through D logits only. Qwen uses 1, Jebadiah its choice temperature."""
    if (
        len(logits) != 4
        or not all(map(math.isfinite, logits))
        or not (0 < temperature < math.inf)
    ):
        raise ValueError(
            "Expected four finite scores and a positive finite temperature"
        )
    peak = max(logits)
    weights = [math.exp((v - peak) / temperature) for v in logits]
    total = sum(weights)
    return [v / total for v in weights]


def combine(forward, reverse):
    """Align two probability distributions in canonical category order."""
    for p in (forward, reverse):
        if (
            len(p) != 4
            or not all(0 <= x <= 1 for x in p)
            or not math.isclose(sum(p), 1, abs_tol=1e-6)
        ):
            raise ValueError("Expected four probabilities summing to one")
    return [(a + b) / 2 for a, b in zip(forward, reversed(reverse))]


def score(rows):
    """Each row is (zero-based observed category, aligned probabilities)."""
    losses, correct = [], []
    for y, p in rows:
        if (
            y not in range(4)
            or len(p) != 4
            or not all(0 <= x <= 1 for x in p)
            or not math.isclose(sum(p), 1, abs_tol=1e-6)
        ):
            raise ValueError("Invalid observation or probability distribution")
        losses.append(sum((v - int(i == y)) ** 2 for i, v in enumerate(p)))
        correct.append(max(range(4), key=p.__getitem__) == y)
    return {"n": len(losses), "brier": mean(losses), "accuracy": mean(correct)}


def prior(labels):
    counts = [1] * 4
    for y in labels:
        if y not in range(4):
            raise ValueError("Unknown category")
        counts[y] += 1
    return [v / sum(counts) for v in counts]


def fit_text(train, test):
    """Rows contain question, history and (training only) y. Split by caller before fitting."""
    from scipy.sparse import hstack
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression

    def text(r):
        earlier = " ".join(t["role"] + " " + t["content"] for t in r["history"][:-1])
        return r["question"] + " [EARLIER] " + earlier

    a, b = [], []
    for analyzer, ngram in (("word", (1, 2)), ("char_wb", (3, 5))):
        v = TfidfVectorizer(
            min_df=2,
            max_features=16000,
            sublinear_tf=True,
            analyzer=analyzer,
            ngram_range=ngram,
        )
        a.append(v.fit_transform(map(text, train)))
        b.append(v.transform(map(text, test)))
    model = LogisticRegression(C=2, max_iter=400).fit(
        hstack(a, format="csr"), [r["y"] for r in train]
    )
    return model.classes_, model.predict_proba(hstack(b, format="csr"))


def writer_input(history, choice=None):
    """Use a zero-based canonical choice, or None for direct generation."""
    plan = "" if choice is None else "Intended response: " + OPTIONS[choice]
    text = (
        "Write only the next natural user reply. Preserve facts, allow changes "
        "supported by the conversation, and invent no private information. "
        + plan + "\n" + json.dumps({"conversation": history})
    )
    return [{"role": "user", "content": text}]
