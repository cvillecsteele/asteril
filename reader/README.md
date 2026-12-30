# Reading the watch house stories

Download [Asteril.html](../Asteril.html) and open the saved file in a modern browser. The book carries its own illustrations, texts, word notes and exercises. External references open only when selected. Work stays in memory until the page reloads or closes.

- **Two Windows** follows three successive watches. Select a word, toggle English or turn on Beats. The arrow keys move between pages. Escape closes a note. Select an illustration to see the entire print on a narrow screen. At the end of Cy’s letter you can [take the next watch](https://github.com/cvillecsteele/asteril/issues/1) by leaving a public reply on GitHub. The reader sends no draft or answers along with you.
- **One Key** imagines another handover. Choose *Rewrite slip* to try a new division of work. In the last scene use *Change listener*. A reader who plans to try the [unseen exercise](../experiments/one-key/README.md) should take it before opening this story.
- **Sentence desk** lets you pin and compare two claims. Enter a statement or use the menus. On opening the desk, resetting it or switching back to received memory, choose the immediate donor. Select *wea* to say explicitly that the donor is unknown. A blank choice leaves the sentence unfinished. The desk handles seven action phrases and the sources, donors, judgments and subjects in its menus. Many possible Asteril sentences fall outside this exercise. Sometimes a well-formed combination describes an odd situation. Try explaining how you could hear somebody else hearing rain.
- **Wordbook** searches the spelling, gloss, notes and status of 57 entries. The [counts](../corpus/README.md) track whole spellings across meanings. Open *Where words fall* to see six spellings in context, with a line under the last span in each contribution.
- **Practice** offers eight questions about *Two Windows* and the earlier grammar. Read the feedback or try missed questions again. None of these clicks is a research result.

## Working on the edition

The portable file is generated. Edit [the letters](../literature/two-windows.md), [the second story](../literature/one-key.md), [word notes](words.json), [questions](practice.json), [examples](../corpus/contrasts.json), [counts](../corpus/word-counts.csv) or [art](art/README.md). The files [shell.html](shell.html), [style.css](style.css), [app.js](app.js) and [engine.js](engine.js) supply the interface. Use Python 3.9 or later for the build and Node 18 or later for the desk tests. Neither requires additional packages.

~~~sh
python3 -B reader/build.py
python3 -B reader/build.py --check
python3 -B reader/test_reader.py
node reader/test.js
~~~

The reader imports each story from Markdown. Keep one translated line for each line in bold in *Two Windows*. Each scene in *One Key* has an opening paragraph, a three-column table and a closing paragraph. The build checks every Asteril token against the wordbook. Treat all source files as trusted editorial material. Review changes to the generated HTML before distributing it.

## What round-trips

Six source choices outside memory each allow eight subjects. Personal memory and six donor choices each allow nine. Each combination takes six judgment choices and seven actions. This gives (6 × 8 + 7 × 9) × 6 × 7 = 4,662 different lines. Each must return the same five choices when read back. Removing a memory from a line with *ilo* leaves a gap until a person is selected. The desk cannot decide whose act it was.
