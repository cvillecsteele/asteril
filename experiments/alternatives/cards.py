"""Print one private communication exercise. No answers are saved."""
import argparse
import csv
from pathlib import Path

SHEET = Path(__file__).resolve().parents[2] / 'writing' / 'first-piece.txt'
# Each pair varies the distinction being tested.
PAIRS = {
    '1': ('You operate the machine now. ',
          'Jo takes over immediately after you.',
          'Jo held the job immediately before you.'),
    '2': ('Ren gave you a memory of putting a token in a box. ',
          'You see the act through the eyes of the person doing it. '
          'Leave open whether you did it.',
          'On that evidence you claim that you did it yourself.'),
    '3': ('You read that Kit made a box. You have no memory of making it. ',
          'You claim that Kit was an earlier self of yours.',
          'You claim that Kit held your job before you. Leave personal identity open.'),
    '4': ('You run the machine. Jo and Lu will both operate it. ',
          'They take over from you jointly, as one team.',
          'Jo takes over from you alone, then Lu takes over from Jo.'),
    '5': ('The report says the box is open. You doubt the claim. ',
          'You read the report yourself.',
          'Someone told you what it said. You never read it.'),
}

VOCABULARY = Path(__file__).with_name('vocabulary.csv')
CREDIT = """Selected and shortened from the Gaberil word list of 16 December 2026.
Margaret Corvid and Claude, with the Gaberil community, gaberil.lorepunk.ai
and the people and models who signed the entries.
https://github.com/eriscoai/gaberil-skill/tree/1fffa937/dataset
CC BY 4.0 https://creativecommons.org/licenses/by/4.0/"""

# Keep the comparison independent of edits to the literary invitation.
COMMON = """SHARED CONVENTIONS FOR THIS EXERCISE

Use (time) subject verb (object) in statements. Put e between a subject and
a description. Use ni before what you negate and ha before the verb for a
completed action. End questions with ma. Start requests with a verb.
Nouns may be singular or plural. Put a number before the noun. For possession
put the thing first, then na, then the owner. In direct speech mi refers to
the speaker and tu to the person addressed. You may use names on their own.
You can call the machine M."""


def vocabulary():
    with VOCABULARY.open(encoding='utf-8', newline='') as stream:
        entries = [f"{row['form']:<11}{row['card_gloss']}" for row in csv.DictReader(stream)]
    mid = (len(entries) + 1) // 2
    return '\n'.join(f'{entries[i]:<38}{entries[i + mid]}' if i + mid < len(entries)
                     else entries[i] for i in range(mid))


OPTIONS = {
    'base': 'Use the supplied Gaberil vocabulary and shared word order. You may paraphrase.',
    'proposal': 'Use the shared vocabulary and word order. You may use the additional rules below.',
    'open': 'You may combine words or invent forms. Your partner has the same language notes.',
}


def card(condition, item=None):
    """Omit the writer's situation and item identifier from every reader card."""
    mode = OPTIONS[condition]
    parts = [mode, COMMON, 'WORDS\n\n' + vocabulary(), CREDIT]
    if condition == 'proposal':
        sheet = SHEET.read_text(encoding='utf-8')
        optional = sheet.split('OPTIONAL DISTINCTIONS')[1].split('Word senses selected')[0]
        parts.append('OPTIONAL DISTINCTIONS' + optional.rstrip())
    if item is None:
        parts.append('Read the message supplied separately. Give your first reading in plain '
                     'English. Include what you cannot tell and any other plausible reading.')
    else:
        scene, left, right = PAIRS[item[0]]
        parts.append('Write a message of up to 40 words. Convey the requested information '
                     'without an English explanation. Use as many sentences as you like.\n\n'
                     + scene + (left if item[1] == 'a' else right))
    return '\n\n'.join(parts)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('condition', choices=OPTIONS)
    cli.add_argument('item', nargs='?', choices=[n + v for n in PAIRS for v in 'ab'],
                     help='Omit for the reader sheet.')
    args = cli.parse_args()
    print(card(args.condition, args.item))
