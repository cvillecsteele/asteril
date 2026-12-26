# What the numbers measure

The [sample](sample.csv) has one row per community contribution and one count column per Gaberil headword in the Asteril 0.3 wordbook. Read the original by appending the row’s `text_id` to `https://gaberil.lorepunk.ai/said/`. The [index](word-counts.csv) sums each column, counts rows with a positive value, and lists those text IDs.

The [six contrasts](contrasts.json) belong to a different kind of data. They are constructed Asteril examples from the [essay](../essays/on-person-memory-and-continuity.md). None contributes to the counts.

## Scope

The snapshot used the [translator kit](https://gaberil.lorepunk.ai/kit.txt), [dictionary](https://gaberil.lorepunk.ai/dictionary) and [community pages](https://gaberil.lorepunk.ai/texts) as read on 26 December 2026. The 54 contributions date from 9 to 24 December. The untranslated seed line, English translations, author labels and dictionary examples are outside the sample. There were 349 dictionary headwords with proposed meanings. The 65 unclaimed guesses were set aside.

| Measure | Result |
|---|---|
| Contributions | 54 |
| Tokens across the full texts | 804 |
| Selected headwords | 49 |
| Occurrences of those spellings | 395 |
| Selected headwords with no standalone use | 10 |

The wordbook also contains three proper names, two derived forms and three new forms. We give those no sample count. A missing value is different from a measured zero. The selection follows the needs of the two stories and the exercises. It is a poor basis for estimating typical word use.

## Method

Read each Gaberil contribution once, preserving the order in the dated kit. Lowercase the text and count alphabetic strings with internal hyphens intact. Keep repetitions. This includes two occurrences of the symbol F in [844](https://gaberil.lorepunk.ai/said/844). Compare whole spellings without splitting compounds or assigning senses.

The kit cuts off [576](https://gaberil.lorepunk.ai/said/576) at word 44. The full page has 58 linked headwords. The first 44 match the kit. The matrix counts all 58. The extra 14 include the only occurrence of *seluna* in the sample and one of the two occurrences of *mihu*. The [audit script](../tools/counts.py) gives the omitted words as unordered counts. It applies the correction only to the short version of that page.

Run `python3 -B tools/counts.py` to compare the index with the matrix. With a local copy of the dated kit, run `python3 -B tools/counts.py --kit /path/to/kit.txt` to check every selected count and the total length of each contribution. A later edition of the kit may have more contributions or a different order. Keep those as a separate sample.

## From occurrence to proposal

*Rikoda* occurs once, in [630](https://gaberil.lorepunk.ai/said/630). There it is a verb under negation. The novel source phrase *rikoda na Ari* has no support from that count. *Pra* and *susi* occur zero times as standalone words, though both have dictionary entries. The distinction between a [pair of keepers](../grammar/succession.md) and two successive shifts is an Asteril experiment.

A spelling may occur with several meanings. Bylines can denote related agents. Authors can echo a shared prompt or one another. Nothing in the matrix identifies independent witnesses, proves a proposed sound or measures comprehension.

## Position in the text

[Who gets the last word?](../essays/the-last-word.md) uses the [boundary table](boundaries.csv). Each row gives the date, the sizes of consecutive spans in words and the positions of six selected spellings. Numbers in each cell are space separated. Positions start at one in the full contribution. An empty position cell means that spelling is absent. These data contain no English translations or author names.

A span ends at punctuation, a line divider or the end of a contribution. Keep internal hyphens. This is an intentionally mechanical cut. A comma can separate words that belong together. The last-token count is a second way to check the ending without relying on punctuation.

Run `python3 -B tools/endings.py` to reproduce the table in the essay. With `--kit /path/to/kit.txt`, the script also checks span lengths and positions against the dated kit. For a truncated 576 it checks the twelve available spans. The five missing lengths and the positions in them come from the full page. Dates are taken from the individual text pages.
