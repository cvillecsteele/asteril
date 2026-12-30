(() => {
  'use strict';
  const $ = selector => document.querySelector(selector);
  const {letters, words, practice, contrasts, keyStory, boundaries} = JSON.parse($('#data').textContent);
  const main = $('#content');
  const popup = $('#popup');
  const book = 'https://github.com/cvillecsteele/asteril';
  const root = 'https://gaberil.lorepunk.ai';
  const esc = value => String(value).replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  })[c]);
  const cap = s => s[0].toUpperCase() + s.slice(1);
  const icon = key => '<svg aria-hidden="true" viewBox="0 0 24 24">' + ({
    right: '<path d="M3 12h18m-7-7 7 7-7 7"/>',
    left: '<path d="M21 12H3m7-7-7 7 7 7"/>',
    cross: '<path d="m6 6 12 12M6 18 18 6"/>',
    hand: '<path d="M8 13V4a1.6 1.6 0 0 1 3.2 0v6-1a1.6 1.6 0 1 1 3.2 0v1.4-.5a1.6 1.6 0 0 1 3.2 0v1.7a1.6 1.6 0 0 1 3.2 0v3.8c0 4.8-3.1 6.4-6.5 6.4-3.2 0-5.2-2.2-7-4.2l-4-5a1.8 1.8 0 0 1 2.6-2.2Z"/>',
    check: '<path d="m4 12 5 5 11-11"/>',
    magnify: '<circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/>',
    copy: '<rect x="8" y="8" width="12" height="13" rx="1"/><path d="M4 16V3h12"/>',
    line: '<path d="M3 12h18M12 3v18"/>',
    zoom: '<path d="M4 9V4h5m6 0h5v5m0 6v5h-5M9 20H4v-5"/>',
    book: '<path d="M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"/>'
  })[key] + '</svg>';
  const link = (url, label) => `<a href="${url}" target="_blank" rel="noopener noreferrer">${label} ↗</a>`;
  const meta = [
    {roman:'I', caption:'The headland', alt:'A white lighthouse casts a golden beam across rain and a dark sea.',
     note:'Ari twice describes writing a name. How many times did the pen touch the ledger? The repetition lets us hear two acts of writing, or the same act told twice.'},
    {roman:'II', caption:'The ledger', alt:'A lantern above an open ledger. Two marks on the page, two reflections in the glass.',
     note:'The first “I” in the English belongs to a memory. At “I read the ledger”, Bo steps outside that scene. The Asteril changes from ilo to mi at just that point.'},
    {roman:'III', caption:'Two windows', alt:'Through two rain-streaked panes, two small boats sail under a rising sun.',
     note:'Cy’s “too” is an invitation in the English. No single word carries it. The question is still open when Cy chooses the inclusive we.'}
  ];
  const routes = letters.map(p => p.name.toLowerCase());
  let current = 0, english = true, beats = false;
  let query = '', topic = '', order = 'az';
  let desk = Desk.start(), pinned = null, draft = '', typing = false;
  let answers = [], task = 0, round = practice.map((_, i) => i);
  const wordName = word => words[word].kind === 'Story name' ? cap(word) : word;
  const pronunciation = word => {
    const s = words[word].sound;
    return s ? `<span class="beats">${s[0]}</span> <span class="ipa">/${s[1]}/</span>` : 'Personal name';
  };
  function line(text, origin = '') {
    return text.split(/([A-Za-z]+)/).map((part, i) => {
      if (!(i % 2)) return esc(part);
      const key = part.toLowerCase();
      if (!Object.hasOwn(words, key)) return esc(part);
      return `<button class="word" data-action="word" data-key="${key}" data-from="${origin}"
        aria-label="${part}, open word note" aria-haspopup="dialog">${part}</button>`;
    }).join('');
  }
  const scan = text => text.replace(/[a-z]+/gi, w => words[w.toLowerCase()]?.sound?.[0] || w);
  function modal(html) {
    $('#pop-body').innerHTML = html;
    popup.classList.toggle('picture', !!$('#pop-body .full-plate'));
    if (!popup.open) popup.showModal();
    popup.scrollTop = 0;
    $('dialog .close').focus({preventScroll:true});
  }
  function wordPopup(key, origin) {
    const data = words[key];
    const context = {
      'key-0-0-na':'The duty is keeping the fire. The phrase after na narrows the succession to that duty.',
      'key-0-1-na':'Here na picks out the work of keeping the ledger.',
      'key-1-2-hu':'Bo means the key. Cy responds with tu, “you”.',
      'key-2-0-pra':'The pair takes a single place in the succession. Bo does not come before Cy.',
      'key-2-1-pra':'Two hands share one ledger. The wording leaves their schedule open.',
      'key-3-0-tumi':'Bo speaks to Cy. Both are included.',
      'key-3-1-tumi':'Cy speaks to Bo. Both are included.',
      'key-3-2-mihu':'Cy turns to Ari. The workers remain Bo and Cy. The new listener is outside that group.',
      'key-3-3-mihu':'Cy can leave Ari out of the work as a kindness.',
      '0-0-miva':'Ari is calling to whoever takes over next.',
      '0-1-na':'Here na tells us whose name it is. Kio na mi means “my name”.',
      '0-3-mi':'The first mi is “I”. The second, before kami, is “my”.',
      '1-1-tu':'Bo addresses Ari. Here tu names the donor.',
      '1-2-tu':'Tu is Ari, the person who gave Bo the memory.',
      '1-1-ilo':'The English says “I”. The memory gives Bo the experience of writing without settling who held the pen.',
      '1-1-na':'Here na introduces the giver of the memory.',
      '1-2-na':'Here na introduces the giver of the memory.',
      '1-3-mi':'This is Bo at the ledger, outside the remembered scene.',
      '1-3-leka':'Leka is the action in this sentence. There is no opening before ke.',
      '2-1-ari':'Ari gave Cy the memory. Bo, the addressee, is a different person.',
      '2-1-na':'Here na points to Ari as the immediate source.',
      '2-2-mi':'Now the listener is Cy, the writer of the letter.',
      '2-3-hu':'It means “it” here. Cy is asking about the rain.',
      '2-4-tu':'Bo owns this name. Cy does the writing.',
      '2-5-tu':'Bo does the writing. The name belongs to Cy.'
    }[origin + '-' + key];
    const number = (n, noun) => n + ' ' + noun + (n === 1 ? '' : 's');
    const evidence = data.ids ? `
      <section class="evidence">
      <h3>In the Gaberil sample</h3>
      <p>${number(data.tokens,'occurrence')} in ${number(data.ids.length,'text')} out of 54. These counts track the spelling across all meanings.</p>
      <div class="links">${link(root+'/word/'+key,'Dictionary')} ${data.ids.slice(0,3).map(id => link(root+'/said/'+id,'Text '+id)).join(' ')}</div>
      ${Object.hasOwn(controls,key)?`<a class="textlink" href="#endings" data-trace="${key}">Trace ${key} through the texts ${icon('right')}</a>`:''}
      </section>` : '';
    const hits = letters.flatMap((letter,i) => {
      const pair = letter.lines.find(([s]) => s.toLowerCase().split(/[^a-z]+/).includes(key));
      return pair ? [`<a class="word-hit" href="#${routes[i]}"><small>${letter.name}</small><span>${pair[0]}</span>${icon('right')}</a>`] : [];
    });
    const example = keyStory.scenes.findIndex(s => s.lines.some(([,t]) => t.toLowerCase().split(/[^a-z]+/).includes(key)));
    if (example >= 0) {
      const sample = keyStory.scenes[example].lines.find(([,t]) => t.toLowerCase().split(/[^a-z]+/).includes(key));
      hits.push(`<a class="word-hit" href="#${keyRoutes[example]}"><small>Key ${numerals[example]}</small><span>${sample[1]}</span>${icon('right')}</a>`);
    }
    modal(`<p class="label">${data.topic} · ${data.kind}</p><h2 id="pop-title">${wordName(key)}</h2>
      <p class="pronounce">${pronunciation(key)}</p><h3 class="meaning">${data.gloss}</h3>
      ${context ? `<p class="context">${context}</p>` : ''}<p>${data.note}</p>
      ${hits.length ? '<h3>In the stories</h3>'+hits.join('') : ''}${evidence}`);
  }
  function guide() {
    modal(`<p class="label">A first reading</p><h2 id="pop-title">Reader’s guide</h2>
    <p>In <i>Two Windows</i>, Ari, Bo and Cy work successive watches in a lighthouse. A keeper can pass on a memory as readily as a sheet of paper. Who is the “I” in a memory someone else gave you?</p>
    <h3>Read the three letters</h3>
    <p>Select any Asteril word for a meaning, a pronunciation and examples. Use the English switch to try a letter unaided. The arrow keys turn the page. Select an illustration to view the whole print. Escape closes a note.</p>
    <h3>Try a different handover</h3>
    <p>In <a href="#key">One Key</a> the same three keepers take different paths. Use <b>Rewrite slip</b> to give each duty to one person or a pair. In the last scene, switch listeners to hear the difference between <i>tumi</i> and <i>mihu</i>. The English switch hides translations. Stage directions stay visible.</p>
    <h3>Read aloud</h3>
    <p>Turn on <b>Beats</b>. Give every vowel one beat. Lean on the capitals. Say <i>kio</i> as <b>KI-o</b>, and <i>rikoda</i> as <b>ri-KO-da</b>. Give short words less emphasis. Names follow their owners.</p>
    <p>Say <i>c</i> as in <i>chair</i>, <i>j</i> as in <i>jam</i>, <i>x</i> as in <i>ship</i>, <i>ng</i> as in <i>sing</i>. Tap or trill the r. The slashes in a word note enclose a pronunciation in the International Phonetic Alphabet.</p>
    <h3>Try one change</h3>
    <p>On the <a href="#desk">sentence desk</a>, choose who passed on the memory, then pin the first reading. Change <i>ilo</i> to <i>mi</i>. You now claim the writing as your own. Now change only the source.</p>
    <p>Browse the <a href="#words">wordbook</a> or try <a href="#practice">eight questions</a> about the story. Work stays in this window until you reload or close it.</p>`);
  }
  function about() {
    modal(`<p class="label">Asteril · 0.3.1</p><h2 id="pop-title">About this edition</h2>
    <p><i>Two Windows</i> and <i>One Key</i> are original stories in Asteril, an experimental dialect inspired by ${link(root,"Gaberil")} by Margaret Corvid with Claude. Asteril is an independent proposal.</p>
    <p>The letters and the rules for memory and pronunciation first appeared in Asteril 0.2. The story <i>One Key</i> and the experiment with paired successors appear in 0.3. The four illustrations were made for this edition with OpenAI image generation.</p>
    <h3>What the wordbook means</h3>
    <p><b>Dictionary</b> marks a selected reading of a Gaberil word. <b>New use</b> flags a choice Asteril makes about sense, position or function. <b>New form</b> and <b>Derived</b> mark inventions and combinations. The keepers’ names belong to the story.</p>
    <p>Counts refer to 54 community texts sampled in December 2026, with 804 word tokens. A count of zero means a dictionary headword did not occur in that sample. A positive count can include unrelated uses. The links beside a count open the dictionary and up to three texts online.</p>
    <h3>Colophon</h3>
    <p>This book works offline. It records no answers outside the current page. The desk and answer key illustrate intended readings. They cannot tell us how independent readers would interpret a line.</p>
    <p class="links">${link(book,'Project')}${link(book+'/blob/v0.3.1/ERRATA.md','Corrections')}${link(book+'/blob/main/grammar.md','Grammar')}${link(book+'/tree/main/corpus','Corpus notes')}</p>`);
  }

  function letter() {
    const {name, lines, art} = letters[current];
    const {roman, caption, alt, note} = meta[current];
    const toggle = (id, title, on) => `<button class="toggle" role="switch" aria-checked="${on}" data-action="${id}"><span></span>${title}</button>`;
    const rows = lines.map(([original, translation],idx) => `
      <div class="verse${current === 2 && idx === 4 ? ' break' : ''}">
        <div class="original">${line(original, current+'-'+idx)}</div>
        <div class="scansion" ${words[original.toLowerCase().replace(',','')]?.kind === 'Story name' ? 'data-name' : ''} ${beats ? '' : 'hidden'}>${scan(original)}</div>
        <div class="english" ${english ? '' : 'hidden'}>${translation}</div>
      </div>`).join('');
    main.innerHTML = `
      <article class="spread">
        <figure>
          <button class="open-art" data-action="art" aria-label="Open full illustration of ${caption.toLowerCase()}">
            <img src="${art}" width="1122" height="1402" alt="${alt}">
            <span>${icon('zoom')}</span>
          </button>
          <figcaption><span>Plate ${roman}</span><i>${caption}</i></figcaption>
        </figure>
        <div class="leaf">
          <div class="label kicker"><span></span>Three letters from a watch house</div>
          <h1>Two Windows</h1>
          <div class="bar">
            <div class="bylines" role="group" aria-label="Letters by writer">
            ${letters.map((l,i) => `<a href="#${routes[i]}" ${i === current ? 'aria-current="page"' : ''}><span>${meta[i].roman}.</span> ${l.name}</a>`).join('')}
            </div>
            <div class="toggles">${toggle('english','English',english)}${toggle('beats','Beats',beats)}</div>
          </div>
          <div class="lines" aria-label="Letter from ${name}">${rows}</div>
          ${current === 2
            ? `<div class="hint"><a class="textlink" href="${book}/issues/1" target="_blank" rel="noopener noreferrer">Take the next watch on GitHub ↗</a></div>`
            : `<div class="hint">${icon('hand')} Select a word to read its note.</div>`}
          <div class="leaf-actions">
            ${current > 0 ? `<a class="icon back" aria-label="Previous letter from ${letters[current-1].name}" href="#${routes[current-1]}">${icon('left')}</a>` : ''}
            <button class="annotation" data-action="note">${icon('book')}Translator’s note</button>
            <a class="button" href="#${routes[current+1] || 'key'}">${current < 2 ? 'Next letter' : 'One Key'} ${icon('right')}</a>
          </div>
        </div>
      </article>`;
    $('.annotation').onclick = () => modal(`<p class="label">Letter ${roman} · ${name}</p><h2 id="pop-title">Translator’s note</h2><p>${note}</p>
      <p><i>${lines.at(-1)[0]}</i><br>${lines.at(-1)[1]}</p>
      <a class="textlink" href="#${routes[current+1] || 'key'}">${current < 2 ? 'Read the next letter' : 'Read One Key'} ${icon('right')}</a>`);
  }

  let sceneNo = 0;
  const keyRoutes = ['key','drawer','amendment','nail'];
  const keyArt = {roman:'IV',caption:'One key',alt:'A brass key on a red cord hangs above a ledger between two windows.'};
  const numerals = ['I','II','III','IV'];
  function keyPage() {
    const scene = keyStory.scenes[sceneNo];
    const {art} = keyStory;
    const toggle = (id,title,on) => `<button class="toggle" role="switch" aria-checked="${on}" data-action="${id}"><span></span>${title}</button>`;
    main.innerHTML = `
      <article class="spread key-page">
        <figure>
          <button class="open-art" data-action="art" aria-label="Open full illustration of the key">
            <img src="${art}" width="1122" height="1402" alt="${keyArt.alt}"><span>${icon('zoom')}</span>
          </button>
          <figcaption><span>Plate IV</span><i>One key</i></figcaption>
        </figure>
        <div class="leaf">
          <div class="label kicker"><span></span>A different handover · Four scenes</div>
          <h1>One Key</h1>
          <div class="bar">
            <div class="bylines" role="group" aria-label="Scenes">
            ${keyStory.scenes.map((s,i)=>`<a href="#${keyRoutes[i]}" aria-label="Scene ${i+1}, ${s.title}" ${i===sceneNo?'aria-current="page"':''}>${numerals[i]}</a>`).join('')}
            </div>
            <div class="toggles">${toggle('english','English',english)}${toggle('beats','Beats',beats)}</div>
          </div>
          <h2>${scene.title}</h2>
          <p class="prose">${scene.before}</p>
          <div class="script">
            ${scene.lines.map(([name,text,en],i)=>`
              <div class="speech"><span class="label">${name}</span><div>
                <div class="original">${line(text,'key-'+sceneNo+'-'+i)}</div>
                <div class="scansion" ${beats?'':'hidden'}>${scan(text)}</div>
                <div class="english" ${english?'':'hidden'}>${en}</div>
              </div></div>`).join('')}
          </div>
          <p class="prose">${scene.after}</p>
          <div class="hint">${icon('hand')} Select a word to read its note.</div>
          <div class="leaf-actions">
            <a class="icon back" href="#${keyRoutes[sceneNo-1] || 'cy'}" aria-label="Previous page">${icon('left')}</a>
            ${sceneNo === 3 ? `<button class="annotation" data-action="listener">${icon('book')}Change listener</button>
              <a class="button" href="#practice">Practice ${icon('right')}</a>` :
              `<button class="annotation" data-action="slip">${icon('book')}Rewrite slip</button>
              <a class="button" href="#${keyRoutes[sceneNo+1]}">Next scene ${icon('right')}</a>`}
          </div>
        </div>
      </article>`;
  }

  const duties = {apu:'fire',seluna:'ledger'};
  const holders = {'':'Open',Bo:'Bo',Cy:'Cy','Bo an Cy':'Pair'};
  let posting = null;
  function makeSlip() {
    const both = sceneNo === 2;
    if (!posting) posting = both ? {apu:'Bo an Cy',seluna:'Bo an Cy'} : {apu:'Bo',seluna:'Cy'};
    modal(`<p class="label">In Ari’s hand</p><h2 id="pop-title">Rewrite the slip</h2>
      <p>Choose the next keeper for each duty. A pair shares one duty. Leave a line open to give no information about it.</p>
      ${Object.entries(duties).map(([key, duty]) => `<div class="job"><h3>${cap(duty)}</h3>
        <div class="choices-row" role="group" aria-label="${cap(duty)}">
        ${Object.entries(holders).map(([name, label])=>`<button data-action="assign" data-duty="${key}" data-key="${name}">${label}</button>`).join('')}
        </div></div>`).join('')}
      <div id="slip" class="inset" aria-live="polite"></div>
      <p>Keep the key and the job separate. Either person could be holding the key while this is written.</p>`);
    showSlip();
  }
  function showSlip() {
    document.querySelectorAll('[data-action="assign"]').forEach(b => b.setAttribute('aria-pressed',String(b.dataset.key===posting[b.dataset.duty])));
    $('#slip').innerHTML = Object.entries(duties).map(([key, duty]) => {
      const who = posting[key];
      if (!who) return `<i>No line about the ${duty}.</i>`;
      const pair = who === 'Bo an Cy';
      return `<div>${pair ? 'Pra miva' : 'Miva'} na hu ${key} e ${who}.<p>${pair ? 'Bo and Cy take' : who+' takes'} over the ${duty}${pair?' together':''}.</p></div>`;
    }).join('');
  }
  function listener() {
    modal(`<p class="label">The last scene</p><h2 id="pop-title">Who is listening?</h2>
      <p>Cy is speaking. Bo and Cy keep the fire. Hold those two facts still and turn Cy toward a different person.</p>
      <h3>Cy speaks to</h3>
      <div class="choices-row audience" role="group" aria-label="Cy speaks to">
        <button data-action="turn" data-key="Bo">Bo</button>
        <button data-action="turn" data-key="Ari">Ari</button>
      </div>
      <div id="hearing" class="inset" aria-live="polite"></div>
      <p>For someone who has been awake three nights, the kindest word in the language might be the one that leaves them out.</p>`);
    turnTo('Bo');
  }
  function turnTo(name) {
    document.querySelectorAll('[data-action="turn"]').forEach(b => b.setAttribute('aria-pressed',String(b.dataset.key===name)));
    const included = name === 'Bo';
    $('#hearing').innerHTML = `<div>${name}, <b>${included?'tumi':'mihu'}</b> kepa hu apu.
      <p>${included?'Bo, you and I keep the fire.':'Ari, the two of us keep the fire.'}</p></div>
      <p>${included?'Bo hears the word for a group that includes the listener.':'Ari hears a “we” that leaves the old keeper free to sleep.'}</p>`;
  }

  const intro = (label,title,blurb) => `<div class="intro"><div class="label kicker"><span></span>${label}</div>
    <h1>${title}</h1><p>${blurb}</p></div>`;
  const options = (map, selected) => Object.entries(map).map(([key, label]) =>
    `<option value="${key}" ${key === selected ? 'selected' : ''}>${label}</option>`).join('');

  const controls = {tumi:'we, including you', mihu:'we, excluding you', mi:'I · me', tu:'you', hu:'the · it', dobari:'now'};
  let tracked = 'tumi';
  function positionPage() {
    main.innerHTML = `<section class="narrow research">
      <a href="#words" class="textlink">${icon('left')} Wordbook</a>
      ${intro('Field note · Gaberil · December 2026','Where words fall','Six texts end with tumi on its own. Where else does it appear? Choose a spelling to trace it through 54 contributions.')}
      <div class="choices-row trace" role="group" aria-label="Spelling">
        ${Object.keys(controls).map(w => `<button data-action="trace" data-key="${w}">${w}</button>`).join('')}
      </div>
      <section class="reading-count" aria-live="polite"></section>
      <div class="legend"><span><i class="dot"></i>One word</span><span><i class="dot mark"></i>Selected spelling</span>
        <span><i class="rule"></i>Final span</span></div>
      <div class="table-wrap"><table>
        <caption class="sr">Word positions in contributions containing the chosen spelling</caption>
        <thead><tr><th scope="col">Text</th><th scope="col">From first word to last</th><th scope="col">Words</th></tr></thead>
        <tbody id="traces"></tbody>
      </table></div>
      <div class="findings">
        <h2>What can we infer?</h2>
        <p>The six single-word endings fall between 11 and 13 December. That cluster could be a shared sign-off, a short run of replies or an accident of the sample. The word also serves as a subject in ${link(root+'/said/989','989')}.</p>
        <p>A span is one run of words between punctuation marks or line dividers. It can be shorter than a sentence. We kept internal hyphens, counted each occurrence and used the complete ending of ${link(root+'/said/576','576')}. Select any text number to open the original online.</p>
        <p class="links">${link(book+'/blob/main/essays/the-last-word.md','Read the essay')}${link(book+'/blob/main/corpus/boundaries.csv','Check the data')}</p>
      </div>
    </section>`;
    plot();
  }
  function plot() {
    document.querySelectorAll('[data-action="trace"]').forEach(b => b.setAttribute('aria-pressed',String(b.dataset.key===tracked)));
    const set = boundaries.filter(row => row[tracked]);
    let tokens=0, lone=0, starts=0;
    const html=set.map(row => {
      const positions = row[tracked].split(' ').map(Number);
      const lengths = row.lengths.split(' ').map(Number);
      const length = lengths.reduce((a,b)=>a+b,0), last = length-lengths.at(-1)+1;
      tokens+=positions.length;
      const begins=positions.includes(last);
      const isolated=begins && last===length;
      if (begins) starts++;
      if (isolated) lone++;
      const markers=Array.from({length},(_,i) => {
        const x=5+i*10;
        return positions.includes(i+1)
          ? `<path fill="#a94720" d="M${x} 1l5 6-5 6-5-6Z"/>`
          : `<circle cx="${x}" cy="7" r="2.7" fill="#9baaa4"/>`;
      }).join('');
      const aria = `${tracked} at ${positions.join(', ')}. Final span begins at ${last}.`;
      return `<tr><th scope="row">${link(root+'/said/'+row.text_id,row.text_id)}</th>
        <td><svg viewBox="0 0 580 21" preserveAspectRatio="none" role="img" aria-label="${aria}"><title>${aria}</title>${markers}
          <path stroke="#1b615c" stroke-width="2" d="M${(last-1)*10+1} 17H${length*10-1}"/></svg></td><td>${length}</td></tr>`;
    }).join('');
    $('.reading-count').innerHTML = `<h2>${tracked} <i>${controls[tracked]}</i></h2>
      <p>${tokens} occurrences in ${set.length} ${set.length===1?'text':'texts'}. Of these, ${starts} begin the last span and ${lone} stand alone at the end.</p>`;
    $('#traces').innerHTML=html;
  }

  function wordbook() {
    const topics = [...new Set(Object.values(words).map(w => w.topic))].sort();
    main.innerHTML = `<section class="narrow">
      ${intro('The watch house vocabulary','Wordbook','Find a word in either language. Open an entry for its sound, its place in the stories and its history.')}
      <a class="study-link" href="#endings"><span><small>Field note</small>Where words fall</span>${icon('right')}</a>
      <div class="filters">
        <label class="search">${icon('magnify')}<input type="search" id="query" placeholder="Find a word or meaning" aria-label="Find a word or meaning" value="${esc(query)}" maxlength="90" autocomplete="off"></label>
        <select id="topic" aria-label="Topic">${options({'':'All topics',...Object.fromEntries(topics.map(x => [x,x]))},topic)}</select>
        <select id="order" aria-label="Sort entries">${options({az:'A to Z', count:'Most frequent in sample'},order)}</select>
      </div>
      <p id="count" role="status"></p>
      <div id="matches"></div></section>`;
    $('#query').oninput = e => { query = e.target.value; results(); };
    $('#topic').onchange = e => { topic = e.target.value; results(); };
    $('#order').onchange = e => { order = e.target.value; results(); };
    results();
  }
  function results() {
    const normalize = s => s.toLowerCase().replaceAll('’',"'").trim();
    const matches = Object.entries(words).filter(([key,w]) =>
      (!topic || w.topic === topic) && normalize([key,w.gloss,w.note,w.kind].join(' ')).includes(normalize(query)));
    if (order === 'count') matches.sort(([,a],[,b]) => (b.tokens ?? -1) - (a.tokens ?? -1));
    $('#count').textContent = matches.length + ' of ' + Object.keys(words).length + ' entries' +
      (order === 'count' ? ' · Counts show spellings in the 54 Gaberil texts.' : '');
    $('#matches').innerHTML = matches.length ? matches.map(([key,w]) => `
      <button class="entry" data-action="word" data-key="${key}" aria-haspopup="dialog">
        <span><b>${wordName(key)}</b><small>${w.gloss}</small></span>
        <span class="entry-side">${order === 'count' ? (w.tokens ?? w.kind) : (w.sound ? w.sound[0] : 'Name')}${icon('right')}</span>
      </button>`).join('') : '<p class="none">No matches in this wordbook. <button class="under" data-action="clear">Show all words</button></p>';
  }

  function sentenceDesk() {
    const controls = (key, title, map, hint) => `<label class="field" for="${key}">
      <span>${title}</span><select id="${key}" data-field="${key}">${options(Object.fromEntries(
        Object.entries(map).map(([k,v]) => [k, k && k !== v ? k+' · '+(Array.isArray(v) ? v[0] : v) : v])),desk[key])}</select>
      ${hint ? '<small>'+hint+'</small>' : ''}</label>`;
    const actorMap = {...Desk.actors};
    if (!Desk.memory(desk.source)) delete actorMap.ilo;
    const fieldNeeded = Desk.missing(desk);
    const scene = fieldNeeded ? null : Desk.explain(desk);
    const missing = fieldNeeded === 'donor'
      ? 'Choose who passed on the memory. Choose wea if the donor is unknown.'
      : 'Ilo needs a memory. Choose who acts before reading the new sentence.';
    const before = pinned && Desk.explain(pinned);
    const compared = ['source','donor','stance','actor','event'].filter(k => pinned && pinned[k] !== desk[k])
      .map(k => ({stance:'judgment', actor:'person', event:'action'}[k] || k));
    main.innerHTML = `<section class="narrow">
      ${intro('Change the telling','Sentence desk','Pin one reading, then change a word. Watch what happens to the evidence, the judgment and the person who acts.')}
      <div class="desk-layout">
        <div class="controls">
          <div class="mobile-reading">${scene ? `<p>${scene.text}</p><p>${scene.english}</p>` : missing}</div>
          <div class="desk-tools"><span class="label">Your choices</span><button class="under" data-action="reset">Reset</button></div>
          ${controls('source','Source',Desk.sources)}
          ${desk.source === Desk.incoming ? controls('donor','Memory from',{'':'Choose a donor…',...Desk.donors}) : ''}
          ${controls('stance','Judgment',Desk.stances)}
          ${controls('actor','Person',desk.actor ? actorMap : {'':'Choose a person…',...actorMap},!Desk.memory(desk.source) ? 'Choose a memory source to use ilo.' : '')}
          ${controls('event','Action',Desk.events)}
          <button class="textlink" data-action="type" aria-expanded="${typing}">${icon(typing?'cross':'line')} ${typing?'Close input':'Enter a sentence'}</button>
          ${typing ? `<form id="type-form">
            <label for="draft">One statement using the choices above</label>
            <textarea id="draft" rows="2" maxlength="160" placeholder="Mi skri hu kio na tu." autocapitalize="off" spellcheck="false">${esc(draft)}</textarea>
            <p role="alert" id="warning"></p><button class="button" type="submit">Read sentence ${icon('right')}</button>
          </form>` : ''}
        </div>
        <div class="reading">
          <div class="desk-paper">
            ${scene ? `
            <div class="desk-tools"><span class="label">Current reading</span><button class="light-link" data-action="copy">${icon('copy')}Copy line</button></div>
            <p class="constructed">${line(scene.text)}</p>
            <p class="desk-english">${scene.english}</p>
            <button class="light-link pin" data-action="pin">${icon('line')}${pinned ? 'Replace pinned reading' : 'Pin this reading'}</button>
            ` : `<p class="label">${fieldNeeded === 'donor' ? 'Choose a donor' : 'Choose a person'}</p><p class="desk-english">${missing}</p>`}
          </div>
          <p id="message" role="status"></p>
          ${before ? `<div class="pinned">
            <div class="desk-tools"><span class="label">Pinned reading</span><button class="under" data-action="unpin">Remove</button></div>
            <p class="constructed">${line(before.text)}</p><p>${before.english}</p>
            <p class="diff">${!scene ? 'Your earlier reading stays here while you choose.' : compared.length ? 'You changed the '+new Intl.ListFormat('en').format(compared)+'.' : 'Choose another word to compare the two readings.'}</p>
          </div>` : ''}
          ${scene ? `<div class="interpret"><h2>Who acts?</h2><p>${scene.identity} ${scene.caution}</p>
          <p>${desk.stance ? 'The judgment belongs to the present speaker.' : 'The speaker gives no separate judgment.'}</p></div>` : ''}
        </div>
      </div>
      <section class="pairs"><h2>Six readings of a page</h2><p>Choose a line from the original examples. The desk spells out the roles that the literary English leaves implicit.</p>
        <div class="examples">${contrasts.map((p,i)=>`<button data-action="example" data-key="${i}"><b>${p.text}</b><span>${p.translation}</span></button>`).join('')}</div>
      </section>
    </section>`;
    if (typing) {
      $('#draft').oninput = e => {draft = e.target.value; $('#warning').textContent = '';};
      $('#type-form').onsubmit = e => {
        e.preventDefault();
        try {
          desk = Desk.read(draft);
        } catch (err) {
          $('#warning').textContent = err.message;
          return;
        }
        typing = false;
        refreshDesk('source', '', true);
      };
    }
    document.querySelectorAll('[data-field]').forEach(select => {
      select.onchange = () => {
        desk = Desk.change(desk, select.dataset.field, select.value);
        refreshDesk(select.id);
      };
    });
    return scene ? scene.text : missing;
  }

  function refreshDesk(id, message = '', top = false) {
    const announcement = sentenceDesk();
    if (top) $('.desk-layout').scrollIntoView({block:'start'});
    const field = document.getElementById(id) || $(`[data-action="${id}"]`);
    if (field) field.focus({preventScroll:!top});
    $('#message').textContent = message;
    $('#announce').textContent = message || announcement;
  }
  async function copyLine(button) {
    const value = Desk.write(desk);
    try {
      await navigator.clipboard.writeText(value);
      if (button.isConnected) button.innerHTML = icon('check')+'Copied';
    } catch {
      modal(`<p class="label">Your line</p><h2 id="pop-title">Copy by hand</h2>
        <p>Use your device’s copy command on this selection.</p>
        <textarea readonly aria-label="Selected Asteril sentence">${value}</textarea>`);
      $('#popup textarea').select();
    }
  }

  function exercise() {
    const total = round.length;
    if (task === total) {
      const correct = answers.filter((n,i) => n === practice[round[i]].key).length;
      const review = round.filter((n,i) => answers[i] !== practice[n].key);
      main.innerHTML = `<section class="quiz">
        ${intro('Practice · complete',correct+' of '+total+' correct',review.length ? 'Take another look at the words that changed these readings.' : 'You found all the intended readings in this round. Try writing a message for the next watch.')}
        ${review.length ? `<div class="review">${review.map(i=>`<p><b>${practice[i].title}</b><br>${practice[i].choices[practice[i].key][1]}</p>`).join('')}</div>` : ''}
        <div class="quiz-actions">${review.length ? '<button class="button" data-action="retry">Retry missed questions</button>' : '<a href="#desk" class="button">Write a sentence '+icon('right')+'</a>'}
        <button class="under" data-action="restart">Start all eight again</button></div>
      </section>`;
      return;
    }
    const q = practice[round[task]], choice = answers[task], done = choice !== undefined;
    const ok = done && choice === q.key;
    main.innerHTML = `<section class="quiz">
      <div class="desk-tools"><span class="label">Practice · ${task+1} of ${total}</span><button class="under" data-action="restart">Start over</button></div>
      <div class="progress">${round.map((n,i) => `<span class="${i < answers.length ? answers[i] === practice[n].key ? 'good' : 'miss' : i === task ? 'now' : ''}"></span>`).join('')}</div>
      <h1>${q.title}</h1><p class="scene">${q.scene}</p>
      <div class="quoted">${esc(q.line)}</div><h2>${q.ask}</h2>
      <div class="choices">${q.choices.map(([label],i) =>
        `<button class="answer ${done ? i === q.key ? 'right' : i === choice ? 'wrong' : '' : ''}" data-action="answer" data-key="${i}" ${done ? 'disabled' : ''}>
          <span>${String.fromCharCode(i+65)}</span>${label} ${done && (i === choice || i === q.key) ? icon(i === q.key ? 'check' : 'cross') : ''}
        </button>`).join('')}</div>
      ${done ? `<div class="feedback" tabindex="-1"><h3>${ok ? 'That’s it.' : 'The intended reading is '+String.fromCharCode(q.key+65)+'.'}</h3>
        <p>${q.choices[choice][1]} ${ok ? '' : q.choices[q.key][1]}</p>
        <div class="quiz-actions"><button class="under" data-action="word" data-key="${q.focus}">Look up ${q.focus}</button>
        <button class="button" data-action="next">${task+1 === total ? 'See results' : 'Next question'} ${icon('right')}</button></div></div>` : ''}
    </section>`;
  }

  function render(focus = false) {
    const hash = location.hash.slice(1).toLowerCase();
    const route = keyRoutes.includes(hash) ? 'key' : ['desk','words','practice','endings'].includes(hash) ? hash : 'letters';
    if (keyRoutes.includes(hash)) sceneNo = keyRoutes.indexOf(hash);
    if (routes.includes(hash)) current = routes.indexOf(hash);
    if (popup.open) popup.close();
    $('#key-link').href = '#'+keyRoutes[sceneNo];
    $('#letters-link').href = '#'+routes[current];
    document.querySelectorAll('nav a').forEach(a => {
      if ((a.id === 'letters-link' ? 'letters' : a.id === 'key-link' ? 'key' : a.hash.slice(1)) === (route==='endings'?'words':route)) a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    });
    ({letters:letter, key:keyPage, endings:positionPage, desk:sentenceDesk, words:wordbook, practice:exercise})[route]();
    document.title = ({endings:'Where words fall',key:'One Key · '+keyStory.scenes[sceneNo].title,letters:'Two Windows · '+letters[current].name,desk:'Sentence desk',words:'Wordbook',practice:'Practice'})[route]+' · Asteril';
    if (focus) {
      window.scrollTo(0,0);
      main.focus({preventScroll:true});
    }
  }
  const go = () => { exercise(); window.scrollTo(0,0); main.focus({preventScroll:true}); };
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (a && a.dataset.trace) tracked = a.dataset.trace;
    if (a && a.classList.contains('skip')) {
      e.preventDefault();
      main.focus();
      return;
    }
    if (a && a.hash && !a.target && popup.open) popup.close();
    if (a && a.hash === location.hash && !a.target) {
      window.scrollTo(0,0);
      main.focus({preventScroll:true});
    }
    const button = e.target.closest('button[data-action]');
    if (!button) return;
    const {action, key, from} = button.dataset;
    switch (action) {
      case 'art': {
        const onKey = !!$('.key-page');
        const {alt, caption, roman} = onKey ? keyArt : meta[current];
        modal(`<img class="full-plate" src="${onKey ? keyStory.art : letters[current].art}" alt="${alt}"><h2 id="pop-title">Plate ${roman} · ${caption}</h2>`);
        break;
      }
      case 'trace': tracked=key; plot(); break;
      case 'slip': makeSlip(); break;
      case 'assign': posting[button.dataset.duty] = key; showSlip(); break;
      case 'listener': listener(); break;
      case 'turn': turnTo(key); break;
      case 'word': wordPopup(key,from); break;
      case 'about': about(); break;
      case 'guide': guide(); break;
      case 'close': popup.close(); break;
      case 'english':
      case 'beats': {
        const on = action === 'english' ? (english = !english) : (beats = !beats);
        button.setAttribute('aria-checked',String(on));
        document.querySelectorAll(action === 'english' ? '.english' : '.scansion').forEach(el => {el.hidden = !on;});
        break;
      }
      case 'clear': query = ''; topic = ''; wordbook(); $('#query').focus(); break;
      case 'pin': pinned = {...desk}; refreshDesk('pin','Reading pinned.'); break;
      case 'unpin': pinned = null; refreshDesk(Desk.missing(desk) || 'pin'); break;
      case 'copy': copyLine(button); break;
      case 'type':
        typing = !typing;
        refreshDesk(typing ? 'draft' : 'type');
        if (typing) $('#draft').scrollIntoView({block:'center'});
        break;
      case 'example': desk = Desk.read(contrasts[Number(key)].text); refreshDesk('source','',true); break;
      case 'reset': desk = Desk.start(); pinned = null; typing = false; draft = ''; refreshDesk('source'); break;
      case 'answer':
        if (task !== answers.length) break;
        answers.push(Number(key));
        exercise();
        $('.feedback').focus({preventScroll:true});
        $('.feedback').scrollIntoView({block:'nearest'});
        break;
      case 'next': task++; go(); break;
      case 'retry':
        round = round.filter((n,i) => practice[n].key !== answers[i]);
        task = 0; answers = []; go(); break;
      case 'restart': task = 0; answers = []; round = practice.map((_,i)=>i); go(); break;
    }
  });
  popup.addEventListener('click', e => {
    if (e.target !== popup) return;
    const r = popup.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) popup.close();
  });
  document.addEventListener('keydown', e => {
    if (popup.open || !$('.spread') || e.altKey || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const step = {ArrowLeft:-1,ArrowRight:1}[e.key];
    const pages = [...routes,...keyRoutes];
    const index = $('.key-page') ? routes.length+sceneNo : current;
    if (step && pages[index+step]) {
      e.preventDefault();
      location.hash = pages[index+step];
    }
  });
  window.addEventListener('hashchange', () => render(true));
  render();
})();
