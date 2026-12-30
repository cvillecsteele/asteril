/* This is a small, closed fragment of the Asteril grammar.
   The desk writes a line and can recover the same choices from a line. */
const Desk = (() => {
  'use strict';
  const sources = {
    '': 'Unspecified',
    rikoda: 'Personal memory',
    'rikoda na': 'Received memory',
    leka: 'Written record',
    salaze: 'Someone’s report',
    soca: 'Inference',
    miru: 'Direct sight',
    kika: 'Direct hearing'
  };
  const donors = {
    Ari: 'Ari', Bo: 'Bo', Cy: 'Cy', tu: 'you', mive: 'my predecessor', wea: 'someone unknown'
  };
  const stances = {
    '': 'Unspecified', kredi: 'I believe', duba: 'I doubt',
    meimei: 'I think it possible', sobavi: 'My hunch is', sabi: 'I know'
  };
  const actors = {
    ilo: 'the person at the center of the memory', mi: 'I', miri: 'an earlier self of mine',
    mive: 'my predecessor', miva: 'my successor', tu: 'you', Ari: 'Ari', Bo: 'Bo', Cy: 'Cy'
  };
  const events = {
    'ha skri ji': ['wrote this', 'wrote this'],
    'ha faki ji': ['did this', 'did this'],
    'kika hu ula': ['hear the rain', 'hears the rain'],
    'kepa hu apu': ['keep the fire', 'keeps the fire'],
    'leka hu seluna': ['read the ledger', 'reads the ledger'],
    'skri hu kio na mi': ['write my name', 'writes my name'],
    'skri hu kio na tu': ['write your name', 'writes your name']
  };
  const asSubject = {
    ilo: 'The action belongs to the viewpoint inside the scene. The speaker leaves its identity open.',
    mi: 'The current speaker takes the action as their own.',
    miri: 'The speaker explicitly identifies with an earlier person. They need no memory of the event to make that claim.',
    mive: 'The previous holder of the speaker’s role acts. It could be the same individual on an earlier shift.',
    miva: 'The next holder acts. A successor can do something before taking over.',
    tu: 'The speaker addresses the person who acts.'
  };
  const grounds = {
    '': '', rikoda: 'I remember this myself.', leka: 'I read this in a record.',
    salaze: 'Someone told me this.', soca: 'I inferred this from the signs.',
    miru: 'I saw the event myself.', kika: 'I heard the event myself.'
  };
  const incoming = 'rikoda na';
  const memory = source => source === incoming || source === 'rikoda';
  const first = s => s[0].toUpperCase() + s.slice(1);
  const has = (dict, key) => Object.prototype.hasOwnProperty.call(dict, key);
  const start = () => ({
    source: incoming, donor: '', stance: '', actor: 'ilo', event: 'ha skri ji'
  });

  // A blank field is an unfinished edit. Only a chosen wea asserts an unknown donor.
  function missing(s) {
    if (s.source === incoming && s.donor === '') return 'donor';
    if (s.actor === '') return 'actor';
    return '';
  }

  function check(s) {
    if (!has(sources, s.source)) throw Error('Choose one source.');
    if (s.source === incoming && !has(donors, s.donor)) {
      throw Error('After rikoda na, name one donor. Try Ari, Bo, Cy, tu, mive or wea.');
    }
    if (s.source !== incoming && s.donor) throw Error('Only rikoda na takes a donor.');
    if (!has(stances, s.stance)) throw Error('Choose one judgment.');
    if (!has(actors, s.actor)) throw Error('Choose one person to do the action.');
    if (!memory(s.source) && s.actor === 'ilo') {
      throw Error('Ilo needs a memory. Open with rikoda ke or rikoda na Ari ke, or choose another person.');
    }
    if (!has(events, s.event)) throw Error('Choose one action from the desk.');
  }

  function change(current, key, value) {
    const next = {...current, [key]: value};
    if (key === 'source') {
      if (value !== incoming) next.donor = '';
      // Choosing a different source must never silently claim the act as one's own.
      if (!memory(value) && next.actor === 'ilo') next.actor = '';
      if (memory(value) && !next.actor) next.actor = 'ilo';
    }
    if (!missing(next)) check(next);
    return next;
  }

  function write(s) {
    check(s);
    const {source, donor, stance, actor, event} = s;
    const opening = [source, donor, stance, (source || stance) && 'ke'].filter(Boolean);
    return first([...opening, actor, event].join(' ')) + '.';
  }

  function read(line) {
    const text = line.trim().toLowerCase().replace(/\.$/, '').trim();
    if (!text) throw Error('Enter one Asteril sentence.');
    if (/[^a-z\s]/.test(text)) throw Error('Try one statement with a single full stop at the end.');
    const parts = text.split(/\s+/);
    const edge = parts.indexOf('ke');
    if (edge === 0) throw Error('Ke needs a source or a judgment before it.');
    if (edge !== parts.lastIndexOf('ke')) throw Error('Use one ke per statement on this desk.');
    let source = '', donor = '', stance = '';
    const find = (map, word) => Object.keys(map).find(k => k && k.toLowerCase() === word);
    if (edge > 0) {
      const left = parts.splice(0, edge + 1);
      left.pop();
      if (find(sources, left[0])) source = left.shift();
      if (source === 'rikoda' && left[0] === 'na') {
        source = incoming;
        left.shift();
        donor = find(donors, left.shift()) || '';
        if (!donor) throw Error('Rikoda na needs a donor. Try Ari, Bo, Cy, tu, mive or wea.');
      }
      if (find(stances, left[0])) stance = left.shift();
      if (left.length) throw Error('Before ke, try a source, then a judgment. Either can stand alone.');
    } else if (find(sources, parts[0]) || find(stances, parts[0])) {
      throw Error('Add ke between the opening and the person. For example, Leka ke mi ha skri ji.');
    }
    const actor = find(actors, parts.shift());
    if (!actor) throw Error('Begin the claim with one person. Try mi, tu, mive, miva, miri, a keeper’s name or ilo in a memory.');
    const event = parts.join(' ');
    if (!has(events, event)) throw Error('That action is outside this exercise. Try ha skri ji, or pick an action from the menu.');
    const s = {source, donor, stance, actor, event};
    check(s);
    return s;
  }

  function explain(s) {
    const text = write(s);
    const {source, donor, stance, actor, event} = s;
    const evidence = source === incoming ? 'I received this memory from ' + donors[donor] + '.' : grounds[source];
    const verb = events[event][['mi','tu'].includes(actor) ? 0 : 1];
    const claim = actors[actor] + ' ' + verb;
    const statement = (stance ? stances[stance] + ' that ' + claim : first(claim)) + '.';
    const identity = asSubject[actor] || actor + ' is named as the person acting.';
    const caution = source === incoming && donor !== actor
      ? 'The memory came through ' + donors[donor] + '. That alone cannot tell us whose hands or eyes were in the scene.'
      : source === incoming
        ? 'The same word names the donor and the actor. We know both roles because the sentence names each separately.'
        : !source ? 'How the speaker learned this stays open.' : '';
    return {text, english: [evidence, statement].filter(Boolean).join(' '), identity, caution};
  }
  return {sources, donors, stances, actors, events, incoming, memory, start, missing, change, read, write, explain};
})();
if (typeof module !== 'undefined' && module.exports) module.exports = Desk;
