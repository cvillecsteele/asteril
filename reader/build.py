"""Pack the reader into a portable, network-independent HTML document."""
import argparse
import base64
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / 'Asteril.html'
VOWELS = set('aeiou')
ONS = {'skr', 'tr', 'kr', 'pl', 'pr', 'sp'}
IPA = {'c': 'tʃ', 'j': 'dʒ', 'ng': 'ŋ', 'r': 'ɾ', 'sh': 'ʃ',
       'x': 'ʃ', 'y': 'j', 'g': 'ɡ'}


def read(path):
    return path.read_text(encoding='utf-8')


def say(form):
    """Apply grammar/pronunciation.md. Each hyphen starts a fresh stress domain."""
    if '-' in form:
        pieces = [say(part) for part in form.split('-')]
        return [' / '.join(p[0] for p in pieces), ' '.join(p[1] for p in pieces)]
    units = re.findall('ng|sh|.', form)
    nuclei = [i for i, x in enumerate(units) if x in VOWELS]
    if not nuclei:
        raise ValueError(form)
    breaks = [0]
    for prev, cur in zip(nuclei, nuclei[1:]):
        cut = cur
        for i in range(prev + 1, cur):
            if cur - i == 1 or ''.join(units[i:cur]) in ONS:
                cut = i
                break
        breaks.append(cut)
    breaks.append(len(units))
    beats, ipa = [], ''
    for i, (start, end) in enumerate(zip(breaks, breaks[1:])):
        syllable = units[start:end]
        text = ''.join(syllable)
        stress = i == len(nuclei) - 2
        beats.append(text.upper() if stress else text)
        ipa += 'ˈ' if stress else '.' if i else ''
        ipa += ''.join(IPA.get(x, x) for x in syllable)
    return ['-'.join(beats), ipa]


def words():
    lex = json.loads(read(HERE / 'words.json'))
    with (ROOT / 'corpus/word-counts.csv').open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream):
            ids = [int(i) for i in row['text_ids'].split()]
            tokens = int(row['tokens'])
            if len(ids) != int(row['texts']) or len(set(ids)) != len(ids) or tokens < len(ids):
                raise ValueError(row)
            entry = lex[row['form']]
            entry.update(tokens=tokens, ids=ids)
    for form, entry in lex.items():
        if ('tokens' in entry) != (entry['kind'] in {'Dictionary', 'New use'}):
            raise ValueError('Check corpus coverage for ' + form)
        if entry['kind'] != 'Story name':
            entry['sound'] = say(form)
    return lex


def letters(lex):
    source = read(ROOT / 'literature/two-windows.md').split('\n---')[0]
    sections = source.split('\n## ')[1:]
    result = []
    for section in sections:
        heading, body = section.strip().split('\n', 1)
        name = heading.split(' · ')[1]
        asteril = re.findall(r'^> \*\*(.+?)\*\*', body, re.M)
        english = [line.replace('<br>', '') for line in body.splitlines()
                   if line.strip() and not line.startswith('>')]
        if not asteril or len(asteril) != len(english):
            raise ValueError('Unaligned letter from ' + name)
        for line in asteril:
            for token in re.findall('[a-z]+', line.lower()):
                if token not in lex:
                    raise ValueError('No word note for ' + token)
        data = (HERE / 'art' / (name.lower() + '.webp')).read_bytes()
        result.append(dict(name=name, lines=list(zip(asteril, english)),
                           art='data:image/webp;base64,' + base64.b64encode(data).decode()))
    return result



def one_key(lex):
    source = read(ROOT / 'literature/one-key.md').split('\n---')[0]
    scenes = []
    for section in source.split('\n## ')[1:]:
        heading, before, lines, after = section.strip().split('\n\n')
        rows = []
        for row in lines.splitlines()[2:]:
            name, text, translation = [c.strip() for c in row.strip('|').split('|')]
            for word in re.findall('[a-z]+', text.lower()):
                if word not in lex:
                    raise ValueError('Missing word ' + word)
            rows.append([name, text, translation])
        scenes.append(dict(title=heading.split(' · ')[1], before=before, lines=rows, after=after))
    data = (HERE / 'art/key.webp').read_bytes()
    return dict(scenes=scenes, art='data:image/webp;base64,' + base64.b64encode(data).decode())


def build():
    lex = words()
    with (ROOT / 'corpus/boundaries.csv').open(encoding='utf-8') as stream:
        boundaries = list(csv.DictReader(stream))
    payload = dict(words=lex, boundaries=boundaries, letters=letters(lex), keyStory=one_key(lex),
                   practice=json.loads(read(HERE / 'practice.json')),
                   contrasts=json.loads(read(ROOT / 'corpus/contrasts.json')))
    data = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    page = read(HERE / 'shell.html')
    for key, value in [('STYLE', read(HERE / 'style.css')), ('ENGINE', read(HERE / 'engine.js')),
                       ('SCRIPT', read(HERE / 'app.js')), ('DATA', data)]:
        tag = '<!--' + key + '-->'
        if page.count(tag) != 1:
            raise ValueError(tag)
        page = page.replace(tag, value.rstrip())
    return page.encode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check the committed edition')
    if parser.parse_args().check:
        if not OUT.exists() or build() != OUT.read_bytes():
            raise SystemExit('Stale Asteril.html. Run python3 -B reader/build.py')
        print('Asteril.html matches the sources.')
    else:
        OUT.write_bytes(build())
        print(f'Wrote {OUT.name} ({OUT.stat().st_size:,} bytes)')
