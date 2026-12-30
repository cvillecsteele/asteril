/* Exhaustive surface-form checks for the sentence desk. Run with Node 18+. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const d = require('./engine');
const words = require('./words.json');
const pairs = require('../corpus/contrasts.json');
const invalid = [
  'Ilo ha skri ji.', 'Sabi ke ilo ha faki ji.', 'Rikoda na ke ilo ha faki ji.',
  'Rikoda na ilo ke mi ha skri ji.', 'Leka ke ilo ha skri ji.',
  'Rikoda na Ari na Cy ke ilo ha skri ji.', 'Duba leka ke mi ha skri ji.',
  'Leka duba duba ke mi ha skri ji.', 'Ke mi ha skri ji.', 'Mi ke ha skri ji.',
  'Rikoda rikoda ke mi ha skri ji.', 'Rikoda na Ari mi ha skri ji.',
  'Rikoda na Ari ke ke mi ha skri ji.', 'Ari ha skri ji. Bo ha skri ji.',
  'Ari ha skri ji?', 'constructor ha skri ji.', 'Mi constructor.', ''
];
for (const line of invalid) assert.throws(() => d.read(line), Error, line);
const names = new Set();
for (const source of Object.keys(d.sources)) {
  const donors = source === d.incoming ? Object.keys(d.donors) : [''];
  for (const donor of donors) {
    for (const stance of Object.keys(d.stances)) {
      for (const actor of Object.keys(d.actors)) {
        for (const event of Object.keys(d.events)) {
          const settings = {source, donor, stance, actor, event};
          if (actor === 'ilo' && !['rikoda','rikoda na'].includes(source)) {
            assert.throws(() => d.write(settings), /memory/);
            continue;
          }
          const {text, english, identity} = d.explain(settings);
          assert(!names.has(text), 'Duplicate ' + text);
          names.add(text);
          assert(english && identity && !/undefined|null|  /.test(english));
          assert.deepEqual(d.read(text), settings);
          assert.equal(text.toLowerCase().split(' ke ').length, source || stance ? 2 : 1);
          for (const token of text.slice(0,-1).toLowerCase().split(' ')) {
            assert(Object.hasOwn(words, token), token);
          }
        }
      }
    }
  }
}
assert.equal(names.size, (6*8 + 7*9) * 6 * 7);
const expected = [
  ['rikoda','','','mi'], ['rikoda','','','mive'], ['rikoda na','mive','','ilo'],
  ['','','sabi','miri'], ['rikoda na','Ari','','ilo'], ['rikoda na','Ari','','mi']
];
pairs.forEach(({text}, i) => {
  const {source, donor, stance, actor} = d.read(text);
  assert.deepEqual([source, donor, stance, actor], expected[i]);
  assert.equal(d.write(d.read(text)), text);
});
assert.equal(d.write(d.read('  riKoda  NA aRi   KE  ilo ha skri ji ')), pairs[4].text);
assert.equal(d.explain(d.read('Mi skri hu kio na tu.')).english, 'I write your name.');
assert.equal(d.explain(d.read('Tu skri hu kio na mi.')).english, 'You write my name.');
assert.equal(d.explain(d.read('Rikoda na Bo duba ke ilo kika hu ula.')).english,
  'I received this memory from Bo. I doubt that the person at the center of the memory hears the rain.');
const changed = d.change(d.start(), 'source', 'leka');
assert.equal(changed.actor, '');
assert.equal(changed.donor, '');
assert.throws(() => d.write(changed), /person/);
assert.equal(d.write(d.change(changed, 'actor', 'miri')), 'Leka ke miri ha skri ji.');
assert.equal(d.write(d.change(changed, 'source', 'rikoda')), 'Rikoda ke ilo ha skri ji.');
assert.throws(() => d.change(changed, 'actor', 'ilo'), /memory/);
assert.throws(() => d.write({...d.start(), source:'rikoda', donor:'Bo'}), /donor/);
assert.equal(d.missing(changed), 'actor');
assert.equal(d.missing(d.start()), 'donor');
assert.throws(() => d.explain(d.start()), /donor/);
for (const donor of Object.keys(d.donors)) {
  const original = d.change(d.start(), 'donor', donor);
  assert.equal(d.missing(original), '');
  assert.equal(d.write(original), `Rikoda na ${donor} ke ilo ha skri ji.`);
  assert.equal(d.change(original, 'stance', 'duba').donor, donor);
  for (const source of Object.keys(d.sources).filter(s => s !== d.incoming)) {
    const away = d.change(original, 'source', source);
    assert.equal(away.donor, '');
    const back = d.change(away, 'source', d.incoming);
    assert.equal(d.missing(back), 'donor');
    assert.throws(() => d.write(back), /donor/);
    const edited = d.change(back, 'actor', 'mi');
    assert.equal(d.missing(edited), 'donor');
    assert.equal(d.write(d.change(edited, 'donor', 'wea')), 'Rikoda na wea ke mi ha skri ji.');
    assert.deepEqual(d.change(back, 'donor', donor), original);
  }
}
assert.equal(d.missing(d.change(d.read(pairs[4].text), 'donor', '')), 'donor');
// Check the exact inline program the portable file will run, without evaluating it.
const html = fs.readFileSync(path.join(__dirname, '../Asteril.html'), 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new vm.Script(script);
console.log(`${names.size} distinct sentences round-trip. All six contrasts and ${invalid.length} rejected inputs checked.`);
