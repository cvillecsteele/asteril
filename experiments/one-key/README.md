# Who takes the next watch?

*A proposed reading exercise · 0.3 · No participant results*

A reader sees a notice with two names. Do they imagine a team taking over together, two people following each other, or two appointments to separate jobs? Does the little word *pra* help?

## Run it

Find readers who have not seen the [story](../../literature/one-key.md), the [rule](../../grammar/succession.md), the reader or the key. Ask if they want to try a short invented language exercise. Prior exposure is useful to record separately. Do not treat different runs of one model as different human readers.

1. Rotate the versions **pair**, **number**, **bare** in that order as readers arrive. Give each reader only their copy. The command below prints it as plain text. Do not send them this page.
2. Ask for first answers without hints. Keep what they actually wrote, including uncertainty. Ask what gave them the idea only after they have answered all items.
3. If they wish, show them the rule and let them try a fresh notice with new names. Keep those later responses apart from first readings. Do not publish anyone’s answers without permission.

~~~sh
python3 -B experiments/one-key/packet.py pair
~~~

Substitute `number` or `bare` for `pair` when needed. The vocabulary is the same on all three copies. Everyone sees the ordinary dictionary meanings of *pra* and *zoi*. Nobody sees a worked plural handover. To inspect a copy without a computer, read [the template](notice.txt) and replace each brace expression with *Pra miva*, *Zoi miva* or *Miva*.

## What varies

The test sentence changes only at the start. The *bare* version tries two coordinated names against a singular role. This is a diagnostic alternative outside the current posting convention. All three notices are fictional.

| Version | Notice C |
|---|---|
| pair | *Pra miva na hu apu e Jo an Lu.* |
| number | *Zoi miva na hu apu e Jo an Lu.* |
| bare | *Miva na hu apu e Jo an Lu.* |

Item C is the primary question. D asks whether a different job can belong to one member of a pair. A and B check ordinary reading and the distinction between holding an object and holding a role. Using a different job in D checks whether a reader simply copies the same answer into both spaces.

## Record the interpretation before scoring

For each duty in each notice, copy the reader’s words. Then assign one of these descriptions. Preserve any plausible reading the list fails to cover.

| Code | Reader’s interpretation |
|---|---|
| J | Jo alone takes the duty next |
| L | Lu alone takes it next |
| P | Jo and Lu share the next position |
| S | One succeeds the other, in either order |
| D | Both named, with no view on whether they share the position |
| O | No appointment specified |
| U | Unsure, contradictory, no answer or another reading |

“Both” by itself gets D. Reserve P for a clear joint reading. Do not turn an uncertain answer into O. Record a separate flag if a reader says the words are ill formed. A second person can code the responses without knowing which version they came from.

## Intended readings

| Notice | Fire | Ledger | Key |
|---|---|---|---|
| A | L | J | Unspecified |
| B | O | O | Jo holds it |
| C | P | O | Unspecified |
| D | J | P | Unspecified |

C and D give the target meaning for the proposed *pair* version. For the alternatives, compare interpretations with the target as a design question. A different answer is useful evidence about the notice.

Count the first C responses in each category for each version. Give raw counts, including missing responses and disagreements between coders. Do not filter out readers who miss A or B. Inspect those answers for confusion about the setup. If readers supply P just as readily without *pra*, try dropping the special rule. If even the *pair* readers supply S, try spelling out the work with *telo* “together”.

This test asks whether the paired reading is available after a short vocabulary lesson. It cannot show spontaneous usage, naturalness, or what an arbitrary Gaberil speaker would understand. For a production test, show a new schedule and ask the reader to write their own notice before showing any of ours.
