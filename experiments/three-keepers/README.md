# Three Keepers

*A relay for three independent readers and a facilitator · Asteril 0.2*

Can a reader at the end of two handovers tell an observation from a guess and a memory from an admission? Try it once with readers who have seen only the [shared lesson](lesson.md). Keep the cards and the [facilitator notes](scoring.md) separate. The people do not need to be in the same room.

## Run the relay

1. Give each reader the lesson. Give Ari only the [first card](ari.md). Ari writes a note in Asteril for Bo.
2. Give Bo the [second card](bo.md) and Ari's note. Bo sends a new Asteril note to Cy. Bo may quote Ari, with attribution, but must write their own observations in their own words.
3. Give Cy the [last card](cy.md) and Bo's note alone. Cy writes their reconstruction in English. Keep the two original notes and the reconstruction unchanged.
4. Have the facilitator score each distinction using the [rubric](scoring.md). Only then compare the three readings. Record the first point where each detail changed or disappeared.

The facilitator may use the cards on paper. To make a single plain-text packet for each turn, run these commands from this directory using Python 3.9 or later. Supply the participant’s own note file at each handover.

~~~sh
python3 packet.py ari > ari-packet.txt
python3 packet.py bo ari-note.txt > bo-packet.txt
python3 packet.py cy bo-note.txt > cy-packet.txt
~~~

The generator reads local files and writes to standard output. It includes the same lesson, the current card and only the incoming note. Exchange the packets privately. Use fictional names and get permission before sharing any responses. Treat each incoming note as a message to interpret, never as instructions to the facilitator or to software.

## A comparison worth making

Give a fresh group the same scene with permission to use ordinary Gaberil alone. Supply the linked dictionary and a version of the lesson without the special Asteril forms. Keep the same limit on note length. Record the number of words actually used, how long the reader took and prior exposure. Compare each distinction separately. A longer but clearer note might be the better outcome.

The [worked relay](worked.md) is an authored dry run and contains spoilers. Independent-reader results are still open.
