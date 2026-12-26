# Project checks

From the repository root, run `python3 -B tools/check.py` with Python 3.9 or later. It requires no packages or network connection.

The checks cover relative document links, the lexicon, the six authored contrast examples, and the isolation and length limits of the Three Keepers packets. They test internal consistency. They cannot establish that a reader understands an example, that its translation is unique or that a proposed form belongs to community Gaberil.

The [contrast set](../corpus/contrasts.json) is original Asteril material. Each entry records an intended source of evidence, actor and stance for the English interpretation. The value *unspecified* leaves a dimension open. Keep trial responses separate from these constructed examples.
