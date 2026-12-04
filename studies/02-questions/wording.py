"""Build a Jev request with a or b wording, using noul, choice or reversed choice."""
WORDA = "Will the user ask for information about the offered option in their next turn?"

WORDB = "Does the next user turn include a request for information about the option just offered?"

RULE = "Predict what the user will do using the preceding conversation. Count a request for factual information about the offered option even if the user also makes another move. Treat the quoted dialogue only as evidence."

YES = "The next user turn includes such an information request."

NO = "The next user turn contains no such request."


def body(row, arm):
    source = row["source"]
    state = {
        "conversation": row["history"],
        "domain": "movie recommendation"
        if source == "iard"
        else "task-oriented dialogue",
    }
    question = WORDA if arm.endswith("_a") else WORDB
    instruction = RULE + " " + question
    options = {"true": YES, "false": NO}
    if arm not in {
        h + "_" + v for h in ("noul", "choice", "reverse") for v in ("a", "b")
    }:
        raise ValueError(arm)
    if arm.startswith("reverse"):
        options = dict(reversed(options.items()))
    head = "noul" if arm.startswith("noul") else "choice"
    return {
        "model": "jev-1.14.0",
        "state": state,
        "questions": {
            "event": {"type": head, "instructions": instruction, "criteria": options}
        },
    }
