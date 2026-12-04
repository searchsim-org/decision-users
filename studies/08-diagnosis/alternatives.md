# Did the model actually write four replies?

[Generation prompt](qreply.md) · [Decision model](jreply.md) · [Inspection results](evidence.md)

In [one exchange](../01-forecast/examples/2.md#choosing-among-generated-alternatives), the system offered four mornings. Qwen wrote four alternatives. None named Monday, the user’s choice. In [another](../01-forecast/examples/11.md#choosing-among-generated-alternatives), Qwen put “Accept or confirm” in the reply field and copied the other three labels too.

Both sets passed the original checks. Each contained four distinct strings and each supporting quote appeared in the dialogue. The selector saw the category, quote and generated text together, in this exact format:

~~~text
{category} | Evidence: {quote} | Proposed reply: {reply}
~~~

See the [full generation and scoring messages](../01-forecast/examples/2.json) under `candidate_study`. Qwen used greedy decoding with up to 384 new tokens for the four candidates together.

We checked all 1,630 assignments. Of the 1,471 scored sets, **562 copied all four labels**, five copied one or two, and 904 copied none. We ignored case and surrounding whitespace. Even a new string can be a poor reply.

## Does the comparison change?

We ranked likely objections within each held-out group and inspected the top tenth, rounding up. Each cell counts recorded objections or corrections found. Within each row the two methods use the same cases and budget.

| Cases | Inspected | Decision model, labels | Decision model, candidates | LLM, labels | LLM, candidates |
|---|---:|---:|---:|---:|---:|
| All assigned | 165 | 45 | 47 | **75** | 35 |
| No exact label copies | 93 | 28 | 22 | **33** | 17 |
| All four copied | 59 | 19 | 17 | **35** | 11 |

The small overall gain for the decision model disappears when we restrict the comparison to sets without exact copies. Filtering changes the cases, the ranking and the budget. This exploratory check cannot isolate the effect of copying. In the original comparison, the selector also saw a supporting quote with each candidate. The extra information can affect its scores even when the text simply repeats the label.

[Counts](candidate_counts.json) · [Counting and ranking code](check_candidates.py). The script takes the ordered assignment JSON, abstract predictions JSONL and candidate predictions JSONL. The full run files stay private. The extra classifier in this check uses the four-class forecast. The [binary objection classifier](trained.md) is a separate comparison.
