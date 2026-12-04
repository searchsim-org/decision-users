# MultiWOZ transfer

[Would the user start with a negative answer?](openings.md)

[Designing the choice](README.md) · [All studies](../../README.md)

2,477 turns. Weight dialogues equally.

**Brier loss in that order** .507 / .497 / .480

Train on the other two sources. Predict affirmative, negative or neither at the start of a reply. Compare text alone, a three-class classifier with question features, and two classifiers with those features. The latter estimate whether either marker occurs, then its sign conditional on occurrence. Multiply the two probabilities for each sign. [Writer comparison](../04-variation/two.md).
