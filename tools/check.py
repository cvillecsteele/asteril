"""Check Asteril documents and the trial packets offline."""
import csv
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
TRIAL = ROOT / 'experiments' / 'three-keepers'
sys.path.insert(0, str(TRIAL))
sys.path.insert(0, str(ROOT / "experiments" / "alternatives"))
from cards import card, OPTIONS, PAIRS, VOCABULARY
from packet import packet
from endings import totals


def read(path):
    return path.read_text(encoding='utf-8')


class Study(unittest.TestCase):
    def test_links(self):
        for path in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', read(path)):
                if link.startswith('https://'):
                    continue
                rel, _, anchor = link.partition('#')
                target = (path.parent / rel).resolve() if rel else path
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
                if anchor:
                    headings = re.findall(r'^#+ (.*)$', read(target), re.M)
                    self.assertIn(anchor, [re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings])

    def test_comparison_vocabulary(self):
        with VOCABULARY.open(encoding='utf-8', newline='') as stream:
            rows = list(csv.DictReader(stream))
        forms = {row['form']: row['card_gloss'] for row in rows}
        self.assertEqual(len(rows), 96)
        self.assertEqual(len(forms), len(rows))
        self.assertEqual(forms['kio'], 'to name')
        self.assertTrue(all(r['gaberil_2026_12_16'] for r in rows))
        for condition in OPTIONS:
            sheet = card(condition)
            for form, gloss in forms.items():
                self.assertIn(f'{form:<11}{gloss}', sheet)
            self.assertEqual('as a noun meaning “name”' in sheet, condition == 'proposal')

    def test_alternatives(self):
        self.assertEqual(set(PAIRS), set('12345'))
        self.assertEqual(set(OPTIONS), {'base', 'proposal', 'open'})
        for condition in OPTIONS:
            reader = card(condition)
            self.assertIn('Read the message supplied separately', reader)
            for number, (scene, left, right) in PAIRS.items():
                for variant, target, other in [('a', left, right), ('b', right, left)]:
                    writer = card(condition, number + variant)
                    self.assertTrue(writer.endswith(scene + target))
                    self.assertNotIn(other, writer)
                    for part in (scene, target, other):
                        self.assertNotIn(part, reader)
                    for sheet in (writer, reader):
                        self.assertIn('SHARED CONVENTIONS', sheet)
                        self.assertIn('WORDS', sheet)
                        self.assertIn('paxa', sheet)
                        self.assertEqual('OPTIONAL DISTINCTIONS' in sheet, condition == 'proposal')
                        self.assertEqual('miri' in sheet, condition == 'proposal')

    def test_contrasts(self):
        entries = json.loads(read(ROOT / 'lexicon/asteril.json'))
        roles = {(row['form'], row['role']) for row in entries}
        self.assertEqual(len(roles), len(entries))
        for row in entries:
            self.assertIn(row['status'], ['coinage', 'inherited', 'convention'])
            self.assertTrue(row['reading'] and row['basis'] and row['version'])
        forms = {x for x, _ in roles}
        self.assertIn(('mi','base'), roles)
        self.assertIn(('-ve','suffix'), roles)
        examples = json.loads(read(ROOT / 'corpus/contrasts.json'))
        self.assertEqual(len({e['id'] for e in examples}), 6)
        essay = read(ROOT / 'essays/on-person-memory-and-continuity.md')
        for ex in examples:
            with self.subTest(example=ex['id']):
                self.assertEqual(ex['status'], 'constructed')
                self.assertIn(ex['text'], essay)
                self.assertIn(ex['translation'], essay)
                prefix, claim = ex['text'].lower().rstrip('.').split(' ke ')
                self.assertIn((prefix.split(' na ')[0], 'stance' if prefix=='sabi' else 'source'), roles)
                self.assertFalse(set((prefix+' '+claim).split()) - forms - {'ari','mive'})
                self.assertEqual(ex['stance'], 'knowledge' if prefix=='sabi' else 'unspecified')
                self.assertEqual(ex['source'], {
                    'rikoda':'personal recall','rikoda na ari':'received from Ari',
                    'rikoda na mive':'received from previous holder','sabi':'unspecified'}[prefix])
                self.assertEqual(ex['actor'], {
                    'mi':'speaker','mive':'previous holder','miri':'claimed earlier self',
                    'ilo':'viewpoint within memory'}[claim.split()[0]])
                if 'ilo' in claim.split():
                    self.assertTrue(prefix.startswith('rikoda'))

    def test_endings(self):
        data, total, single = totals()
        self.assertEqual(total, dict(spans=249,single=56,lone_last=14))
        self.assertEqual([row['text_id'] for row in single], ['576','578','818','823','867','948'])
        essay = read(ROOT / 'essays/the-last-word.md')
        self.assertEqual(sum('2026-12-11' <= row['date'] <= '2026-12-13' for row in single), 6)
        for form, values in data.items():
            keys = ['tokens','first','last_start','last','alone','lone_last']
            table = '| '+form+' | '+' | '.join(str(values[k]) for k in keys)+' |'
            self.assertIn(table, essay)

    def test_relay(self):
        demo = read(TRIAL / 'worked.md')
        first, second = [s.replace('<br>', '').replace('> ', '') for s in
                         re.findall(r'(?m)(^> .*?(?:\n> .*?)*)$', demo)]
        self.assertEqual((len(first.split()), len(second.split())), (17, 48))
        for role, note in [('ari', None), ('bo', first), ('cy', second)]:
            result = packet(role, note)
            self.assertIn(read(TRIAL / 'lesson.md').strip(), result)
            for other in ['ari', 'bo', 'cy', 'scoring', 'worked']:
                self.assertEqual(read(TRIAL / (other+'.md')).strip() in result, role == other)
            if note:
                self.assertTrue(result.endswith(note))
        self.assertNotIn(first, packet('cy', 'Mi skri.'))

    def test_packet_boundaries(self):
        for role, note in [('ari','extra'), ('bo',None), ('cy',' '), ('cy','mi '*61), ('other',None)]:
            with self.assertRaises(ValueError):
                packet(role, note)
        self.assertTrue(packet('bo','mi '*60).endswith('mi'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
