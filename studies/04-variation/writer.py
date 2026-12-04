SYSTEM = (
    "Continue the conversation as the human user. Write one brief natural reply in English. "
    "Answer the latest message directly. Use only supported personal or task details. "
    "Return only what the human user would say."
)

PLANS = {
    0: "Begin with something other than an explicit yes or no. Then continue naturally.",
    1: "Begin with an explicit affirmative marker such as Yes. Then continue naturally.",
    2: "Begin with an explicit negative marker such as No. Then continue naturally.",
}


def prompt(record, arm, tokenizer):
    context = [
        ("Assistant" if r == "expert" else "You") + ": " + t
        for r, t in record["history"]
    ]
    context.append("Assistant: " + record["question"])
    raw = "Conversation:\n" + "\n".join(context)
    goal = record["goal_fact"]
    if goal:
        raw += f'\nPrivate information you know: {goal["field"]} = {goal["value"]}.'
    if arm != "direct":
        key = "two_stage" if arm == "two_stage_field" else arm
        raw += "\nReply plan: " + PLANS[record["plans"][key]]
    if arm == "two_stage_field":
        raw += f' Include the requested {goal["field"]} in the reply.'
    messages = [dict(role="system", content=SYSTEM), dict(role="user", content=raw)]
    return tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
    )
