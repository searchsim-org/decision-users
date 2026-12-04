# The same offer with two questions

[Examples](examples.md) · [Methods](README.md)

In one MultiWOZ exchange, Jev changed its forecast with one scoring method. Both methods saw the same history. We selected this case because the answers differed.

| Question | Noul | Choice |
| --- | --- | --- |
| Will the user ask for information about the offered option in their next turn? | 0.43 | 0.38 |
| Does the next user turn include a request for information about the option just offered? | 0.53 | 0.47 |

At .5, only Noul switched to yes. This measures sensitivity to wording. [Both request templates](wording.py) · [All 24 offers](wording.md).
