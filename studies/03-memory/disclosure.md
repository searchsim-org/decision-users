# Repeated requests

[The user had already given the travel day](day.md)

[Remembering preferences](README.md) · [All studies](../../README.md)

MultiWOZ. Count a same-field inform after a single request. Training counts are 834/1,068 before disclosure and 28/64 after disclosure. Development Brier loss is .1293 with disclosure history and .1289 with the field alone. Only eight development requests follow disclosure.

Run `python disclosure.py DATA --transfer`. Under DATA place MultiWOZ 2.1 split lists in `MultiWOZ_2.1/` and the 2.2 dialogue acts in `mw22_dialog_acts.json`. For each disclosure history, compare the forecasts on the first eligible development turn. True means the user supplied the requested field. The value may have changed. Counts include training and development. Loss covers development only.
