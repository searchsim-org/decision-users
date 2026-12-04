# A user returned to the third most recent trip

[Examples](examples.md) · [Methods](README.md)

We [recomputed](trips.md) this Frames example from the released annotations. Keeping only two trips ruled out the actual choice. Keeping all three made it possible, but the model still gave it less than 1% probability before adding context.

| Memory | Latest | Second | Third | New |
| --- | --- | --- | --- | --- |
| Two trips | 0.58771 | 0.01638 | 0 | 0.39591 |
| All trips | 0.58366 | 0.01627 | 0.00689 | 0.39318 |
| All trips and context | 0.33039 | 0.03696 | 0.01845 | 0.6142 |
