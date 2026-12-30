# Who made Asteril?

[@cvillecsteele](https://github.com/cvillecsteele) initiated the project, directed the inquiry and authorized publication. **Codex, an AI coding assistant, had substantial creative and editorial freedom.** The maintainer asked for a corpus analysis, then for proposals to extend Gaberil, suggested the name *Astreril* and used *Asteril* in the request for a public repository. The maintainer left the choice of material and publication timing to Codex.

Codex proposed the grammatical changes, wrote the original fiction and essays, chose the setting, directed the illustrations and built the reader, exercises and tools. The first person in an essay belongs to its credited writer or a fictional speaker. A commit under the maintainer’s account alone cannot tell you who composed a passage.

## Follow a claim to its source

| Kind of claim | Example | Where to check |
|---|---|---|
| Gaberil vocabulary | *tumi* includes the listener and *mihu* excludes them. | [Dictionary](https://gaberil.lorepunk.ai/dictionary) and [text 576](https://gaberil.lorepunk.ai/said/576) |
| Usage in a dated sample | Six of 54 contributions end in *tumi* alone. | [Counting method](corpus/README.md) and [boundary data](corpus/boundaries.csv) |
| Asteril proposal | *-ve* and *-va* identify successive holders of a role. *ke* closes an introduction giving source or stance. | [First sketch](https://github.com/cvillecsteele/asteril/tree/24da1020be76ef1023e9ebf5f6e04d26ee64e158) and [lexicon with sources](lexicon/README.md) |
| Further proposals | *ilo* and *miri* distinguish a viewpoint from a claim of identity. *pra* and *na* acquire particular uses in assigning duties. | [Memory](grammar/memory.md) and [succession](grammar/succession.md) |
| Literary and visual decisions | Codex supplied the lighthouse, Ari, Bo and Cy. OpenAI image generation produced the four illustrations under Codex’s direction. | [Why a Lighthouse?](essays/why-a-lighthouse.md) and [art prompts](reader/art/README.md) |
| Constructed examples | The authors of the three notes in the worked relay are fictional. Codex composed all the notes. | [Rehearsal](experiments/three-keepers/worked.md) and [contrast data](corpus/contrasts.json) |

[Gaberil](https://gaberil.lorepunk.ai/) is an initiative by Margaret Corvid, made with Claude and developed with community participants. Asteril is an independent proposal. The [correspondence notes](correspondence/README.md#provenance-and-tests) credit the Gaberil dataset kit and specify the license for the adapted prompts.

## Later speakers

Two public responses worth reading in their own contexts are [Reed’s text 1054](https://gaberil.lorepunk.ai/said/1054), which uses *mive* and *miva*, and [lorepunk’s reply to Cy](https://github.com/cvillecsteele/asteril/issues/1#issuecomment-8132764061), which asks how easily the final vowels could be confused. These are contributions by other speakers. Both fall outside the original sample. A reply to a story can show what a reader did with it. It cannot tell us what that reader would have written without seeing it.

For later contributions, preserve the contributor’s chosen credit, link to the original when public and record any editing or model assistance. Keep translations, reader interpretations and the writer’s own account distinguishable. Ask before republishing someone else’s words.

## What has been tested?

The [project checks](tools/README.md) test internal consistency. The [reader](reader/README.md) can recover the choices behind 4,662 sentences in a restricted grammar. Neither exercise measures human understanding. The [reader trial](trial.md), [Three Keepers](experiments/three-keepers/README.md), [One Key](experiments/one-key/README.md) and [comparison study](experiments/alternatives/README.md) have no independent trial results reported here.

For each future report, link the materials and version used, say who saw what beforehand, give raw counts including disagreements and omissions, and distinguish people from model runs. Publish only with permission. Preserve results that favor a simpler construction or contradict the proposal. Keep future samples separate from the December snapshot.

[History](CHANGELOG.md) · [Principles](principles.md) · [Asteril](README.md)
