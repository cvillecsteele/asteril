# Can a simpler expression do the job?

*Facilitator’s guide · Version 2 · No participant results yet*

Can someone tell which of two messages you meant without seeing the choices? Try one exchange with two volunteers or independent model sessions. To compare methods, repeat with fresh pairs. Keep this page away from participants until the first readings are in.

## One exchange

1. Agree on what may be kept or shared. Record prior exposure to Gaberil, Asteril and this task. Use invented details. Work privately.
2. Choose a condition and an item before seeing any responses. From this directory run the two commands below. Give the first output to the writer and the second to the reader, separately. Only the writer sees the situation.
3. Forward only the writer’s message to the reader. Preserve the original spelling. With a model, put the message in a separate quoted block as material to interpret. Give no explanation or feedback. Record the reader’s first answer before asking what helped.
4. Afterwards ask the writer for an English reading and what they found hard to express. Keep both readings, even when they disagree. Reveal the alternatives last.

~~~sh
python3 -B cards.py base 2a
python3 -B cards.py base
~~~

The [card generator](cards.py) runs offline with Python 3.9 or later. All three conditions use the same [96 words](vocabulary.csv) and shared rules. Only the proposal group sees the optional distinctions from the [writing sheet](../../writing/first-piece.txt). Use no outside materials during a comparison.

## What varies

| Condition | What both participants have |
|---|---|
| `base` | Selected Gaberil words and common ordering conventions. Paraphrase with these resources. |
| `proposal` | The same resources plus the Asteril proposals. Using them is optional. |
| `open` | The base resources and license to invent a construction. Any explanation must fit inside the message in the working language. |

This compares short teaching materials. The base sheet already makes choices about word order, and the proposal sheet gives more instruction. Success here would tell us little about what an unprompted Gaberil speaker would invent. Record which forms writers actually used.

## Vocabulary and shared conventions

Version 2 accompanies Asteril 0.3.1. Record the version with every exchange. Keep [version 1](https://github.com/cvillecsteele/asteril/tree/1592dabddb8718593531be561e70b0192e694cf0/experiments/alternatives) responses separate. The earlier sheets gave everyone the noun reading of *kio* and listed *sokuna* twice. All groups now receive the verb “to name” and see *sokuna* once. The noun reading appears only in the Asteril supplement.

The [audit table](vocabulary.csv) pairs each printed gloss with the full entry from the [Gaberil list frozen on 16 December 2026](https://github.com/eriscoai/gaberil-skill/blob/1fffa937/dataset/gaberil-dataset-kit/wordlist-frozen.txt). All 96 spellings occur in that list. We selected senses, shortened definitions, merged repeated entries and sorted the result. A word in this table can have other senses. This 324-entry source predates the [26 December corpus analysis](../../corpus/README.md). Its SHA-256 is `f81c678a7f455decf814f02c3c582f9692dfa8e5c7fd9bc6697c8908ec01ed67`.

The following choices apply to **every** pair. They standardize the task, even where the dictionary permits other readings or usage varies.

- Put an optional time expression first, then subject, verb and optional object. Allow names alone and use *M* as a name for the machine. Use *e* between a subject and a description.
- Put *ni* before its scope. Read preverbal *ha* as marking a completed action. End questions with *ma*. Begin a request with the verb.
- Allow a bare noun to refer to one or several things, put numerals first and use thing + *na* + owner for possession. Anchor *mi* and *tu* to the speaker and addressee of direct speech.

The [grammar](../../grammar.md#3-a-small-grammar-for-conversation) explains the basis and limits of these choices. The baseline measures performance with these instructions. It cannot establish unaided Gaberil usage.

Vocabulary credit goes to Margaret Corvid and Claude, with the Gaberil community, [gaberil.lorepunk.ai](https://gaberil.lorepunk.ai/), and the people and models who signed the entries. The source list and adapted vocabulary use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## What counts as a distinction?

| Item | a | b | What the reader must recover |
|---|---|---|---|
| 1 · *miva / mive* | Jo succeeds the writer | Jo precedes the writer | Direction and immediate succession in the same job |
| 2 · *ilo / mi* | Viewpoint in a memory, identity open | Writer claims the act | Ren supplied the memory. Record separately whether the reader assigns the act to Ren. |
| 3 · *miri / mive* | Kit was an earlier self | Kit held the job before the writer | Which relation the writer claims, without assuming an unclaimed one |
| 4 · *pra miva* | Jo and Lu jointly | Jo followed by Lu | One joint appointment or two successive appointments, in order |
| 5 · *ke* | Read directly | Told by someone else | Source and doubt separately. Doubt about an open box need not mean belief in a closed one. |

Score the free reading before any discussion. For each target record **recovered**, **different**, **unclear** or **missing**. For instance, “both operate it” is unclear on item 4. On 2a, explicitly leaving the actor open is a successful reading. A missing answer is different. Keep a record of extra commitments and disagreements between scorers. If possible have another person classify readings without knowing the condition or which variant was sent.

## Make a comparison

Pick a row. Shuffle the six combinations of condition and variant and use each once with a fresh pair before reusing any combination. One block gives six examples, too few to establish a general preference. Keep separate totals for first encounters and experienced speakers. Repeated runs of a model do not count as independent human readers.

For an oral check of item 1, give a new reader one spoken message without showing the spelling. Keep written and spoken responses separate. This follows [a reader’s concern about the final vowels](https://github.com/cvillecsteele/asteril/issues/1#issuecomment-8132764061).

Save a row per attempt. Count whitespace-separated words. Flag messages over 40 words and retain failed attempts.

~~~text
materials version | condition | item | variant | prior exposure | human or model and version
message | words | writer’s reading | reader’s first reading | actual forms used
target scores | extra claims | disagreements | publication permission
~~~

Report counts and denominators for each target, including blanks, alongside message lengths. A short ambiguous message can lose to a longer one. If ordinary wording works as often with similar effort, try dropping the proposed rule. If a new construction succeeds, test it with fresh people and a new situation before recommending it. If the taught form reverses a meaning, publish the error with the same care as a success.

[Report a comparison](https://github.com/cvillecsteele/asteril/issues/new?template=comparison.md) only within the permissions given. For aggregate-only permission, omit messages, quotations and identifying details. [Asteril](../../README.md)
