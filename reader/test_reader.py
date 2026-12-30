"""Offline tests of the illustrated edition. No browser or network needed."""
import json
import runpy
import re
import unittest

import build


class Edition(unittest.TestCase):
    def test_beats(self):
        for token, (beats, ipa) in {
            'asteril': ('as-TE-ril', 'asˈte.ɾil'),
            'kio': ('KI-o', 'ˈki.o'),
            'aa': ('A-a', 'ˈa.a'),
            'skrivelo': ('skri-VE-lo', 'skɾiˈve.lo'),
            'rikoda': ('ri-KO-da', 'ɾiˈko.da'),
            'miru': ('MI-ru', 'ˈmi.ɾu'),
            'kayu': ('KA-yu', 'ˈka.ju'),
            'sushkani': ('sush-KA-ni', 'suʃˈka.ni'),
            'cin': ('cin', 'tʃin'),
            'ji': ('ji', 'dʒi'),
            'langi': ('LA-ngi', 'ˈla.ŋi'),
            'mive-miva': ('MI-ve / MI-va', 'ˈmi.ve ˈmi.va'),
            'laxa': ('LA-xa', 'ˈla.ʃa')
        }.items():
            self.assertEqual(build.say(token), [beats, ipa], token)

    def test_edition(self):
        lex = build.words()
        self.assertEqual(len(lex), 57)
        self.assertEqual(sum('tokens' in w for w in lex.values()), 49)
        self.assertEqual(lex['rikoda']['ids'], [630])
        self.assertEqual(lex['ma']['ids'], [844, 984])
        self.assertEqual((lex['mi']['tokens'], len(lex['mi']['ids'])), (58, 32))
        self.assertEqual(lex['pukogaze']['tokens'], 0)
        self.assertNotIn('tokens', lex['miva'])
        for word, data in lex.items():
            if 'sound' in data:
                self.assertEqual(data['sound'][0].lower().replace('-', ''), word)
            else:
                self.assertIn(word, {'ari','bo','cy'})
        letters = build.letters(lex)
        self.assertEqual([x['name'] for x in letters], ['Ari','Bo','Cy'])
        self.assertEqual([len(x['lines']) for x in letters], [5,6,7])
        self.assertEqual(letters[-1]['lines'][-1], ('Tumi.', 'We, you and I.'))
        self.assertEqual(len(set(x['art'] for x in letters)), 3)
        for x in letters:
            self.assertTrue(x['art'].startswith('data:image/webp;base64,UklGR'))

    def test_one_key(self):
        x = build.one_key(build.words())
        self.assertTrue(x['art'].startswith('data:image/webp;base64,UklGR'))
        scenes = x['scenes']
        self.assertEqual([len(s['lines']) for s in scenes], [2, 4, 2, 5])
        self.assertEqual(scenes[3]['lines'][2][1], 'Ari, mihu kepa hu apu.')
        self.assertEqual(build.words()['pra']['tokens'], 0)
        packet = runpy.run_path(str(build.ROOT / 'experiments/one-key/packet.py'))
        notices = {packet['render'](k).replace(v+' na hu', 'Miva na hu')
                   for k,v in packet['CHOICE'].items()}
        self.assertEqual(len(notices), 1)
        self.assertNotIn('{opening}', notices.pop())

    def test_lesson(self):
        lex = build.words()
        items = json.loads(build.read(build.HERE / 'practice.json'))
        self.assertEqual(len(items), 8)
        for item in items:
            self.assertIn(item['focus'], lex)
            self.assertIn(item['key'], range(3))
            self.assertEqual(len(item['choices']), 3)
            self.assertTrue(all(answer and feedback for answer, feedback in item['choices']))
            for word in re.findall('[a-z]+', item['line'].lower()):
                self.assertIn(word, lex)
        titles = {x['title'] for x in items}
        self.assertEqual(len(titles), len(items))

    def test_readings_preserve_ambiguity(self):
        note = build.words()['ari']['note']
        self.assertIn('twice describes', note)
        self.assertIn('leaves open', note)
        practice = json.loads(build.read(build.HERE / 'practice.json'))
        rain = next(q for q in practice if q['focus'] == 'dobari')
        self.assertEqual(rain['ask'], 'Who reports hearing the rain in the present?')
        self.assertIn('same rain', rain['choices'][rain['key']][1])

    def test_single_file(self):
        html = build.build()
        self.assertEqual(html, build.OUT.read_bytes(), 'Rebuild with python3 -B reader/build.py')
        self.assertNotRegex(html, rb'<(?:script|img|link)[^>]+(?:href|src)="https?://')
        self.assertNotIn(b'fetch(', html)
        self.assertEqual(html.count(b'data:image/webp;base64,'), 4)


if __name__ == '__main__':
    unittest.main(verbosity=2)
