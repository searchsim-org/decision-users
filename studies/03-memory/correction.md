# Which turn contained a correction?

[Examples](examples.md) · [Methods](README.md)

We [recomputed](presto.md) the first test example of each kind in PRESTO. Each entry is the probability of correction before calibration. The same two turns appear throughout. Here every method assigned the higher probability to the wrong turn.

| History and classifier | Actual correction | No correction |
| --- | --- | --- |
| last exchange binary | 0.36256 | 0.61475 |
| last exchange joint | 0.42032 | 0.67909 |
| last exchange factorized | 0.39855 | 0.59582 |
| flat recent binary | 0.40272 | 0.61485 |
| flat recent joint | 0.4569 | 0.70383 |
| flat recent factorized | 0.43631 | 0.65558 |
| role recent binary | 0.37939 | 0.70642 |
| role recent joint | 0.42041 | 0.77891 |
| role recent factorized | 0.39043 | 0.71905 |
| role and state binary | 0.38364 | 0.87547 |
| role and state joint | 0.4278 | 0.92786 |
| role and state factorized | 0.40204 | 0.83442 |
