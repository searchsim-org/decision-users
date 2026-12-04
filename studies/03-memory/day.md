# The user had already given the travel day

[Examples](examples.md) · [Methods](README.md)

The assistant asked for the day of travel. The user supplied a day again. We [recomputed](disclosure.md) the first eligible development example with an earlier disclosure. The model that used the full disclosure history gave the observed action the lowest probability. The target only records whether the user supplied a day.

| Information available | Probability of supplying a day |
| --- | --- |
| Field alone | 0.8924 |
| Field and most recent turn | 0.65345 |
| Field and earlier disclosures | 0.44483 |
