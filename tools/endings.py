"""Compare positions, without taking punctuation as a syntactic analysis."""
import argparse
from collections import Counter
from itertools import accumulate
from pathlib import Path
import re

from counts import load_rows, audit


def spans(kit):
    data = kit.read_text(encoding='utf-8').splitlines()
    i = next(n for n,s in enumerate(data) if s.startswith('SAID SO FAR ('))
    for n in range(i+1,len(data)):
        if data[n].startswith('  ='):
            yield [x.split() for x in re.split('[^a-z -]+',data[n-1].lower()) if x.strip()]


def check_kit(row, units, forms):
    tokens = [word for unit in units for word in unit]
    # A short 576 allows a prefix comparison only. The full page supplies the rest.
    short = row['text_id']=='576' and len(tokens)==44
    lengths = list(map(int,row['lengths'].split()))
    if [len(u) for u in units] != (lengths[:12] if short else lengths):
        raise ValueError('Segmentation mismatch in ' + row['text_id'])
    for form in forms:
        expected = [int(n) for n in row[form].split() if int(n)<=len(tokens)]
        if [j for j,word in enumerate(tokens,1) if word==form] != expected:
            raise ValueError('Position mismatch for ' + form + ' in ' + row['text_id'])


def totals(kit=None):
    rows = load_rows('boundaries.csv')
    sample = load_rows('sample.csv')
    if [r['text_id'] for r in rows] != [r['text_id'] for r in sample]:
        raise ValueError('Contribution order or number changed')
    forms = list(rows[0])[3:]
    data = {w: Counter() for w in forms}
    grand = Counter()
    singles = []
    if kit:
        audit(kit)
        for row, units in zip(rows, spans(kit)):
            check_kit(row, units, forms)
    for row, ref in zip(rows,sample):
        lengths = [int(i) for i in row['lengths'].split()]
        n = int(ref['total_tokens'])
        if sum(lengths)!=n or min(lengths)<1:
            raise ValueError('Invalid lengths in '+row['text_id'])
        starts = list(accumulate([1]+lengths[:-1]))
        single = {x for x,y in zip(starts,lengths) if y==1}
        grand.update(spans=len(starts),single=len(single),lone_last=int(n in single))
        seen=set()
        for w in forms:
            positions = list(map(int,row[w].split()))
            if len(positions)!=int(ref[w]) or not all(1<=p<=n for p in positions):
                raise ValueError('Check positions in '+row['text_id'])
            for p in positions:
                if p in seen:
                    raise ValueError('Overlapping tokens')
                seen.add(p)
                data[w].update(tokens=1, first=int(p in starts),last_start=int(p==starts[-1]),
                               last=int(p==n),alone=int(p in single),lone_last=int(p==n and p in single))
                if w=='tumi' and p==n and p in single:
                    singles.append(row)
    return data, grand, singles


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kit',type=Path)
    data,grand,singles = totals(parser.parse_args().kit)
    columns=['tokens','first','last_start','last','alone','lone_last']
    print('form', *columns)
    for word,counts in data.items():
        print(word, *(counts[k] for k in columns))
    print(dict(grand))
    print('Text IDs ending with tumi on its own:', *(row['text_id'] for row in singles))
    print('Dates of those texts:', *(row['date'] for row in singles))
