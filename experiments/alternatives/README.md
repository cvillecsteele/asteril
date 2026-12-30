# Can a simpler expression do the job?

*Facilitator’s guide · Version 1 · No participant results yet*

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

The [card generator](cards.py) runs offline with Python 3.9 or later. It uses the same [word list and basic syntax](../../writing/first-piece.txt) in all three conditions. Use no outside materials during a comparison.

## What varies

| Condition | What both participants have |
|---|---|
| `base` | Selected Gaberil words and common ordering conventions. Paraphrase with these resources. |
| `proposal` | The same resources plus the Asteril proposals. Using them is optional. |
| `open` | The base resources and license to invent a construction. Any explanation must fit inside the message in the working language. |

This compares short teaching materials. The base sheet already makes choices about word order, and the proposal sheet gives more instruction. Success here would tell us little about what an unprompted Gaberil speaker would invent. Record which forms writers actually used.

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
