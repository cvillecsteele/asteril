"""Audit the spelling counts using the checked-in matrix or a local dated kit."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re

CORPUS = Path(__file__).resolve().parents[1] / 'corpus'
# Unordered counts from the 14-token ending on the full page for text 576.
ENDING = Counter('e hu ji kepa li mihu ni seluna si skrivelo tu tu tumi veni'.split())


def load_rows(filename):
    with (CORPUS / filename).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def audit(source=None):
    rows = load_rows('sample.csv')
    forms = list(rows[0])[2:]
    if len(rows) != 54 or len({r['text_id'] for r in rows}) != 54:
        raise ValueError('Expected 54 different texts')
    if sum(int(r['total_tokens']) for r in rows) != 804:
        raise ValueError('Expected 804 tokens, including two occurrences of F')
    for row in rows:
        values = [int(row[k]) for k in forms]
        if min(values) < 0 or sum(values) > int(row['total_tokens']):
            raise ValueError('Check text ' + row['text_id'])
    generated = []
    for word in forms:
        ids = [r['text_id'] for r in rows if int(r[word])]
        total = sum(int(r[word]) for r in rows)
        generated.append(dict(form=word,tokens=str(total),texts=str(len(ids)),text_ids=' '.join(ids)))
    if generated != load_rows('word-counts.csv'):
        raise ValueError('Word counts differ from per-text matrix')
    print(f'{len(forms)} spellings checked in {len(rows)} texts. '
          f'{sum(int(r["tokens"]) for r in generated)} tokens in these columns.')
    if source is None:
        return
    lines = source.read_text(encoding='utf-8').splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith('SAID SO FAR ('))
    texts = [lines[i-1] for i in range(start, len(lines)) if lines[i].startswith('  =')]
    if len(texts) != len(rows):
        raise ValueError('Expected the 54-text kit from 26 December 2026')
    for row, text in zip(rows, texts):
        counts = Counter(re.findall('[a-z-]+', text.lower()))
        if row['text_id'] == '576' and sum(counts.values()) == 44:
            counts.update(ENDING)
        if (sum(counts.values()) != int(row['total_tokens'])
                or any(counts[k] != int(row[k]) for k in forms)):
            raise ValueError('Kit mismatch at text ' + row['text_id'])
    print('Dated kit matches the selected spellings and total text lengths.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kit', type=Path, help='Local copy of the 26 December 2026 translator kit')
    audit(parser.parse_args().kit)
