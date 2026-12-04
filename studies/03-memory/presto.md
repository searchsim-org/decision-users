# PRESTO corrections

[Which turn contained a correction?](correction.md)

[Remembering preferences](README.md) · [All studies](../../README.md)

Use 7,800 English turns with preceding context. There are 922 corrections. Brier loss falls from .0810 for the last exchange to .0760 with speaker-tagged history and .0748 when fitting four reply classes together. Nine of 25 traceable repeated values require older context.

Run `python presto.py presto_v1.zip scores.json` with the [released archive](https://storage.googleapis.com/gresearch/presto/presto_v1.zip), Python 3.11+, NumPy, SciPy, scikit-learn and threadpoolctl. This fits the classifiers again. Under `examples`, compare the first correction and first noncorrection in the test split before and after calibration.
