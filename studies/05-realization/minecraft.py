def board(row):
    return "\n".join(
        f'{c["color"]} at {" ".join(map(str,c["position"]))}, placed {row["current"]-c["event"]} units ago'
        for c in row["candidates"]
    )


def context(row):
    return (
        "Recent dialogue and physical moves:\n"
        + row["context"]
        + "\nCurrent candidate blocks:\n"
        + board(row)
    )


WRITER = (
    "You are the human Architect talking to the Builder in Minecraft. "
    "The Builder needs a brief correction that requests removing one or more existing blocks. "
    "Use only the conversation and visible board. You can mention coordinates to avoid confusion. "
    "If the location is unclear, ask a brief clarifying question. Return only your next message."
)

BUILDER = (
    "You are a Builder with a recorded Minecraft board. Read the Architect’s latest message. "
    "Decide which occupied blocks to remove in the current move. If unclear or no removal is requested, output NO_ACTION. "
    "Otherwise output only the coordinates in the format x y z; x y z, with one triple per block. "
    "Do not add, move, or recolor blocks. Do not copy every coordinate from the board."
)


def writer_input(row, plan=None):
    text = context(row)
    if plan is not None:
        if plan:
            coordinates = "; ".join(" ".join(map(str, p)) for p in sorted(plan))
            text += (
                "\nRepair plan. Ask the Builder to remove exactly these blocks: "
                + coordinates
            )
        else:
            text += "\nRepair plan. Evidence is insufficient. Ask the Builder to clarify and request no change."
    return text
