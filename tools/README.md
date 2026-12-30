# Project checks

From the repository root, run `python3 -B tools/check.py` with Python 3.9 or later. It requires no packages or network connection.

The checks cover relative document links, the lexicon, the six authored contrast examples, the isolation and length limits of the Three Keepers packets, and the separation of writer and reader information in the [comparison cards](../experiments/alternatives/README.md). They test internal consistency. They cannot establish that a reader understands an example, that its translation is unique or that a proposed form belongs to community Gaberil.

The [contrast set](../corpus/contrasts.json) is original Asteril material. Each entry records an intended source of evidence, actor and stance for the English interpretation. The value *unspecified* leaves a dimension open. Keep trial responses separate from these constructed examples.

## Correspondence

Run `python3 -I correspondence/test_relay.py` to test [correspondence play](../correspondence/README.md). The tests use temporary folders and invented lines. If Git is installed they also pass turns between two local checkouts, entirely offline.

## Illustrated edition

The [reader notes](../reader/README.md) explain the build. For the full offline check, run the following from the repository root.

~~~sh
python3 -B tools/check.py
python3 -B tools/counts.py
python3 -B tools/endings.py
python3 -B reader/build.py --check
python3 -B reader/test_reader.py
node reader/test.js
~~~

The first five commands use the Python standard library. The final command uses Node 18 or later. The [corpus notes](../corpus/README.md) explain how to check against a dated copy of the kit. The optional [print checks](../output/pdf/README.md) have their own dependencies.
