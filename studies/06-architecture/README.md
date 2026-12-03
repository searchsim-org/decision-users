# Choosing what to say before writing it

Writing every option was costly in [appointment scheduling](../03-diagnosis/). Giving the writer only an action label sometimes lost the relevant value in [MultiWOZ](../02-realization/). The design below puts the facts in each option and writes one reply. The full loop has yet to be evaluated.

```mermaid
flowchart TD
    A[User goal and visible history] --> B[Identify feasible moves and their facts]
    B --> C[Decision model scores and selects a move]
    C -->|End| D([Stop])
    C -->|Continue| E[Write one reply using the selected facts]
    E --> F{Does the reply preserve the move and facts?}
    F -->|No| G[Count a failed realization]
    F -->|Yes| H[Assistant responds]
    H --> A
    style C fill:#e9f2ef,stroke:#1f6f63,color:#1a1a1a
```

Compare against direct generation on identical tasks. Count failed replies, premature stops, missed endings, task outcomes and the cost of both speakers.

A separate question is whether simulated replies help assistants learn when to clarify. That test needs independent human outcomes for comparable cases where the assistant asked or made an offer.
