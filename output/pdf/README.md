# Two Windows & One Key

The [reading edition](two-windows-and-one-key.pdf) opens in page order. Pages 4 to 9 pair the three letters with their illustrations. The second story begins on page 12. The last two inside pages give short English readings of 54 words. The browser edition also includes the three personal names.

## Make a copy on five sheets

Use the [folded edition](watch-house-booklet.pdf). Each landscape page is already a pair of pages on US Letter paper.

1. Print the ten PDF pages in order on five sheets. Choose landscape, double-sided and **flip on the short edge**. Use one PDF page per side. Leave the printer’s own booklet mode off. Fit to the printable area if necessary.
2. The first sheet has the blue covers together on one side. The reverse has the opening note and the end of the word list. Check that both sides read upright before printing the rest.
3. Fold each sheet in the middle. Put the covers on the outside, then nest the other sheets in print order. *Who held the pen?* and *Pass it on* face each other in the middle. Staple or sew the fold if you like.

The folded file has no clickable links. For the annotated edition, [open the reader](../../reader/README.md).

## Typesetting

The [book program](../../tools/book.py) reads the two Markdown stories, vocabulary and four illustrations. On macOS it uses the supplemental Baskerville and Iowan Old Style collections. Building requires Pillow, ReportLab and pypdf. The published copies were made with Python 3.12, ReportLab 4.4.10 and pypdf 6.21.4. Reading or printing requires only a PDF viewer.

~~~sh
python3 -B tools/book.py
python3 -B tools/check_print.py
~~~

The [print check](../../tools/check_print.py) compares text, dimensions and every imposed half sheet against the reading edition. It uses pypdf, Pillow and Poppler’s pdftoppm. Check the proofs visually after a change. Different font files or package versions can shift line breaks.
