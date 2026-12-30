# Asteril errata

**0.3.1 · 30 December 2026**

These six entries preserve the earlier wording or behavior, the evidence behind each correction and the questions that remain open. The [change log](CHANGELOG.md) tracks the editions. For comparison, the [previous reader and sources](https://github.com/cvillecsteele/asteril/tree/1592dabddb8718593531be561e70b0192e694cf0) remain available.

## E001 · Who wakes?

[Earlier essay](https://github.com/cvillecsteele/asteril/blob/1592dabddb8718593531be561e70b0192e694cf0/essays/why-a-lighthouse.md#L47) · [Correction](https://github.com/cvillecsteele/asteril/commit/eb8bcfe1009ac2de3a0c78674dcd919a2b1d2f38)

> The person who tends a light for an unknown successor was there all along.

In [Gaberil text 948](https://gaberil.lorepunk.ai/said/948), *sokuna veka* supports the reading “whoever wakes”. I had treated waking as taking over a job. In [the revised essay](essays/why-a-lighthouse.md#a-closer-relative) I attribute that step to the Asteril word *miva*. Whether the earlier writer meant to pass on a duty remains open.

## E002 · How many inscriptions?

[Earlier wordbook](https://github.com/cvillecsteele/asteril/blob/93fada044bc0990b09c5f960e3a4f432dd6d6fc7/reader/words.json#L23) · [Correction](https://github.com/cvillecsteele/asteril/commit/eb8bcfe1009ac2de3a0c78674dcd919a2b1d2f38)

> The keeper who writes a name twice.

[Ari’s letter](literature/two-windows.md#i--ari) describes writing a name at the beginning and again at the end. The wordbook counted descriptions as acts. The revised entry reads “Ari twice describes writing a name. The letter leaves open how many times Ari wrote it.” The translator’s note preserves both readings.

## E003 · How many rainfalls?

[Earlier question](https://github.com/cvillecsteele/asteril/blob/93fada044bc0990b09c5f960e3a4f432dd6d6fc7/reader/practice.json#L45) · [Correction](https://github.com/cvillecsteele/asteril/commit/eb8bcfe1009ac2de3a0c78674dcd919a2b1d2f38)

> Who hears the second fall of rain?

[Cy’s letter](literature/two-windows.md#iii--cy) places one experience inside a memory and the other in the present. Calling this a second rainfall implied a break in the weather. The question now asks “Who reports hearing the rain in the present?” Cy does. The rain could have continued throughout.

## E004 · Six endings

[Earlier README](https://github.com/cvillecsteele/asteril/blob/15b86d9e0420b591a90020e16263b7f9d5990d12/README.md#L34) · [Wording removed](https://github.com/cvillecsteele/asteril/commit/1592dabddb8718593531be561e70b0192e694cf0)

> … asks why six writers ended a contribution with the same word.

Six contributions under six different bylines ended with *tumi* alone. The [boundary table](corpus/boundaries.csv) records the endings. The [six linked contributions](essays/the-last-word.md#nine-appearances) supply the bylines. Treating a label as a writer obscured how little we know about who composed each text or copied whom. Independence remains unestablished. The README had already dropped that wording before this release.

## E005 · What the comparison taught everyone

[Earlier word sheet](https://github.com/cvillecsteele/asteril/blob/1592dabddb8718593531be561e70b0192e694cf0/writing/first-piece.txt#L49) · [Earlier generator](https://github.com/cvillecsteele/asteril/blob/1592dabddb8718593531be561e70b0192e694cf0/experiments/alternatives/cards.py#L45-L47) · [Correction](https://github.com/cvillecsteele/asteril/commit/eb8bcfe1009ac2de3a0c78674dcd919a2b1d2f38)

Version 1 gave every group *kio* glossed as “name”. The dated Gaberil list gives a verb, “to call” or “to name”. The [Asteril grammar](grammar.md#3-a-small-grammar-for-conversation) explicitly introduces the noun reading. The sheet also listed *sokuna* twice.

[Version 2](experiments/alternatives/README.md#vocabulary-and-shared-conventions) prints *kio* as “to name” and lists each form once. Only the proposal sheet supplies the noun reading. The [audit](experiments/alternatives/vocabulary.csv) records all 96 card glosses beside the frozen entries. The instructions identify the shared conventions. A dictionary comparison cannot determine how a reader would use these words spontaneously. Keep results from the two versions separate.

## E006 · Who supplied the memory?

[Earlier sentence desk](https://github.com/cvillecsteele/asteril/blob/93fada044bc0990b09c5f960e3a4f432dd6d6fc7/reader/engine.js#L73) · [Correction](https://github.com/cvillecsteele/asteril/commit/eb8bcfe1009ac2de3a0c78674dcd919a2b1d2f38)

Enter *Rikoda na Bo ke ilo ha skri ji.* Switch to a written record, then back to received memory. The old desk supplied Ari. Neither change identified Ari as the donor. The same default appeared on opening and resetting the desk.

The [revised desk](reader/README.md) leaves the donor blank until the reader chooses one. An unfinished line cannot be copied or pinned. Choosing *wea* explicitly says that someone supplied the memory and their identity is unknown. An entered sentence or a selected example can still name its own donor. The identity of the person acting inside the memory remains a separate question.

The [regression tests](reader/test.js) exercise all six donor choices through each of the seven other sources. The earlier tests checked completed sentences and missed what happened between them.
