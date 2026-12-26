"""Compare story text, page sizes and actual rendered booklet order."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'reader'))
import build

OUT = ROOT / 'output/pdf'
BOOK = OUT / 'two-windows-and-one-key.pdf'
FOLDED = OUT / 'watch-house-booklet.pdf'


def plain(text):
    return re.sub(r'\s+', '', text)


def render(source, prefix):
    subprocess.run(['pdftoppm','-r','72','-png',source,prefix],check=True)
    return sorted(prefix.parent.glob(prefix.name+'-*.png'))


def check():
    book = PdfReader(BOOK)
    folded = PdfReader(FOLDED)
    for reader, n, width in [(book,20,396),(folded,10,792)]:
        if len(reader.pages)!=n:
            raise ValueError('Page count')
        for p in reader.pages:
            if (p.mediabox.width,p.mediabox.height)!=(width,612):
                raise ValueError('Paper size')
    lex = build.words()
    content = {p+1:plain(page.extract_text()) for p,page in enumerate(book.pages)}
    for page, letter in zip([5,7,9],build.letters(lex)):
        for original, translation in letter['lines']:
            if not all(plain(s) in content[page] for s in [original,translation]):
                raise ValueError('Check letter on page '+str(page))
    for page, scene in enumerate(build.one_key(lex)['scenes'],13):
        pieces = [s for row in scene['lines'] for s in row[1:]]
        for s in [scene['before'],*pieces,scene['after']]:
            if plain(s) not in content[page]:
                raise ValueError('Check story on page '+str(page)+': '+s)
    with tempfile.TemporaryDirectory() as d:
        pages = render(BOOK,Path(d)/'page')
        sheets = render(FOLDED,Path(d)/'sheet')
        # Read the left and right faces as a folded stack, outside to center.
        order=[]
        for n in range(10):
            order.extend([20-n,n+1] if n%2==0 else [n+1,20-n])
        for index, pn in enumerate(order):
            x=(index%2)*396
            with Image.open(sheets[index//2]) as sheet, Image.open(pages[pn-1]) as leaf:
                actual=sheet.crop((x,0,x+396,612))
                delta=ImageChops.difference(leaf,actual)
                # PDF engines can anti-alias edges slightly differently after translation.
                errors=sum(delta.convert('L').histogram()[32:])
                if errors>leaf.width*leaf.height*.001:
                    raise ValueError(f'Check sheet face {index//2+1}, page {pn}: {errors} pixels differ')
    print('Both stories, 20 reading pages and all 10 imposed sides verified.')


if __name__ == '__main__':
    check()
