"""Typeset the two stories and impose five duplex sheets for home binding."""
from io import BytesIO
import os
from pathlib import Path
import sys

from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'reader'))
import build

DIR = ROOT / 'output/pdf'
DIR.mkdir(exist_ok=True, parents=True)
TITLE = 'Two Windows & One Key'
LINK = 'https://github.com/cvillecsteele/asteril'
READING = DIR / 'two-windows-and-one-key.pdf'
FOLDED = DIR / 'watch-house-booklet.pdf'
W, H = 396, 612
FONTS = Path('/System/Library/Fonts/Supplemental')
for alias, family, face in [('Display','Baskerville',0), ('Slant','Baskerville',2),
                            ('Text','Iowan Old Style',0), ('Em','Iowan Old Style',2),
                            ('Strong','Iowan Old Style',1)]:
    pdfmetrics.registerFont(TTFont(alias, str(FONTS / (family+'.ttc')), subfontIndex=face))
INK, SEA, RUST = map(HexColor, ('#112F3F','#1A605D','#A84A25'))
PAPER, GRAY, GOLD, RULE = map(HexColor, ('#FCFAF2','#455957','#F8B96E','#C9C6B7'))
lex = build.words()
letters = build.letters(lex)
scenes = build.one_key(lex)['scenes']
# Date the reproducible edition to the corpus snapshot.
os.environ['SOURCE_DATE_EPOCH'] = '1798243200'
c = canvas.Canvas(str(READING), pagesize=(W,H), invariant=1, pageCompression=1)
c.setTitle(TITLE)
c.setAuthor('Asteril')
c.setSubject('Two short stories and a reading guide in Asteril and English')
c.setCreator('Asteril · 0.3')
num = 0
artwork = {}


def ink(value):
    c.setFillColor(value)
    c.setStrokeColor(value)


def width(text, face, size):
    return pdfmetrics.stringWidth(text, face, size)


def text(x, y, value, face='Text', size=13, color=INK, align='left', track=0):
    length = width(value,face,size) + max(0,len(value)-1)*track
    pos = x - {'center':.5, 'left':0, 'right':1}[align] * length
    if pos < 7 or pos + length > W-7 or y < 12 or y > H-10:
        raise ValueError(f'Outside page {num} at {pos:.1f}, {y:.1f}: {value}')
    ink(color)
    t = c.beginText(pos, H-y)
    t.setFont(face, size)
    t.setCharSpace(track)
    t.textOut(value)
    t.setCharSpace(0)
    c.drawText(t)


def label(x, y, value, color=RUST, align='left', size=8.1, track=1.5):
    text(x, y, value.upper(), 'Helvetica-Bold', size, color, align, track)


def bar(x, y, length, color=RULE, weight=.6):
    ink(color)
    c.setLineWidth(weight)
    c.line(x,H-y,x+length,H-y)


def compass(x, y, radius=12, color=RUST, bg=PAPER):
    c.saveState()
    c.translate(x,H-y)
    c.scale(radius,radius)
    ink(color)
    c.setLineWidth(.042)
    c.circle(0,0,.77,stroke=1,fill=0)
    for n in range(8):
        p = c.beginPath()
        p.moveTo(-.17,0)
        p.lineTo(0,.74 if n%2 else 1.08)
        p.lineTo(.17,0)
        p.close()
        c.drawPath(p,fill=1,stroke=0)
        c.rotate(45)
    ink(bg)
    c.circle(0,0,.11,stroke=0,fill=1)
    c.restoreState()


def art(key,x,y,w):
    if key not in artwork:
        # Embed a full-size print copy of each image, without cropping the artwork.
        buf = BytesIO()
        Image.open(ROOT/'reader/art'/(key+'.webp')).convert('RGB').save(buf, 'JPEG', quality=88,
                                                                        subsampling=0, optimize=True)
        buf.seek(0)
        artwork[key] = ImageReader(buf)
    h = w*1402/1122
    c.drawImage(artwork[key],x,H-y-h,w,h)
    return y+h


def flow(y, value, face='Text', size=13.4, leading=19.2, color=INK, x=None, end=None):
    left = L if x is None else x
    right = R if end is None else end
    line = ''
    for word in value.split():
        candidate = (line+' '+word).strip()
        if width(candidate,face,size) > right-left:
            if not line:
                raise ValueError(word)
            text(left,y,line,face,size,color)
            y += leading
            line = word
        else:
            line = candidate
    text(left,y,line,face,size,color)
    return y+leading


def start(section='', heading='', bookmark='', dark=False):
    global num,L,R
    if num:
        c.showPage()
    num += 1
    L,R = (44,360) if num%2 else (36,352)
    ink(INK if dark else PAPER)
    c.rect(0,0,W,H,fill=1,stroke=0)
    if bookmark:
        c.bookmarkPage('p'+str(num))
        c.addOutlineEntry(bookmark,'p'+str(num))
    if not dark:
        label(L,39,section)
        label(R,39,'Asteril',GRAY,'right',7.6)
        bar(L,51,R-L)
        bar(L,559,R-L)
        text(L if num%2==0 else R,580,str(num).zfill(2),'Helvetica',9,GRAY,'left' if num%2==0 else 'right',1)
        compass((L+R)/2,577,6,SEA)
        if heading:
            text(L,101,heading,'Display',33)
    print('Page',num, heading or section or bookmark)


def done(y):
    if y>550:
        raise ValueError(f'Page {num} overflows at {y}')
    print('    Last line clears rule by',round(559-y),'pt')


def couplet(y, original, english):
    y=flow(y,original,'Text',15.7,20.5)
    return flow(y-1,english,'Em',13.0,17.4,GRAY)+12


def paragraph(y,title,body):
    label(L,y,title,SEA)
    return flow(y+24,body)+17


def link(x,y,label_text,url,color=SEA,align='left',size=11.1):
    text(x,y,label_text,'Helvetica',size,color,align)
    w=width(label_text,'Helvetica',size)
    left=x-w/2 if align=='center' else x
    c.linkURL(url,(left,H-y-4,left+w,H-y+size+1),relative=0,thickness=0)


def cover():
    start(bookmark=TITLE,dark=True)
    label(30,40,'Asteril',GOLD)
    label(W-30,40,'No. 03',GOLD,'right')
    compass(W/2,37,12,GOLD,INK)
    text(W/2,101,'Two Windows','Display',44,PAPER,'center')
    text(W/2,146,'& One Key','Slant',46,PAPER,'center')
    art('ari',51,175,294)
    label(W/2,581,'Stories from a watch house',GOLD,'center',8.3,1.9)


def entry():
    start('At the door','A note for you','A note for you')
    y=flow(146,'Miva, mi ni sabi hu kio na tu.','Display',22,28)
    y=flow(y,'Mi kepa hu apu ro tu.','Display',22,28)
    y=flow(y+6,'Whoever comes after me, I don’t know your name.','Em',14.4,20,GRAY)
    y=flow(y,'I keep the fire for you.','Em',14.4,20,GRAY)
    bar(L,y+5,38,RUST,1.2)
    y=flow(y+36,'A lighthouse needs someone awake. It makes very little difference to the light who that person is. To the person coming up the steps it can make all the difference in the world.')
    y=flow(y+11,'Asteril is an experiment in speaking across a break in memory. The next keeper might be a stranger. The next keeper might be you.')
    y=flow(y+11,'In the first story, three keepers follow one another. In the second, two of them arrive together. Read the stories as different ways the same watch could have ended.')
    done(y)


def how():
    start('Before reading','Reading aloud','Reading aloud')
    y=paragraph(135,'A beat for each vowel','Say a, e, i, o and u clearly. Give each written vowel its own beat, even beside another vowel. Lean on the next to last beat. Names belong to their owners.')
    for a,b in [('miva','MI-va'),('kio','KI-o'),('rikoda','ri-KO-da'),('pukogaze','pu-ko-GA-ze')]:
        text(L,y+5,a,'Text',15)
        text(L+148,y+4,b,'Courier-Bold',12.5,SEA)
        y+=25
    y=paragraph(y+15,'A few consonants','Use j as in jam, c as in chair and ng as in sing. Tap or trill r. Keep the three sounds at the start of skri together.')
    y=paragraph(y,'Try the first line','Say MI-va, pause, then say mi ni SA-bi hu KI-o na tu. A single beat can be light. Let the last word fall as if you were leaving the note on a table.')
    done(y)


def plate(key,section,roman,title,caption):
    start(section,bookmark=title if key=='key' else '')
    art(key,L,77,R-L)
    label(L,500,'Plate '+roman)
    text(R,501,title,'Slant',18,INK,'right')
    text(L,535,caption,'Em',11.7,GRAY)


def letter(i):
    info=letters[i]
    start('Two Windows   /   '+['I','II','III'][i],info['name'],info['name']+'’s letter')
    y=151 if i<2 else 138
    for j,(a,b) in enumerate(info['lines']):
        if i==2 and j==4:
            y+=13
        y=couplet(y,a,b)+(9 if i==0 else 4 if i==1 else 1)
    done(y)


def memory():
    start('A reader’s margin','Who held the pen?','Who held the pen?')
    y=flow(138,'Read these lines as a pair. Listen for the single change just after ke.')
    y=couplet(y+17,'Rikoda na Ari ke ilo ha skri ji.','In the memory Ari gave me, I wrote this.')
    y=couplet(y+7,'Rikoda na Ari ke mi ha skri ji.','On the strength of Ari’s memory, I say I wrote this.')
    bar(L,y+3,38,RUST,1.2)
    y=flow(y+33,'The first line gives you a view from behind the eyes of the writer. The second identifies the writer with the speaker. A good English translation can hide that difference.')
    y=flow(y+10,'Imagine looking down at a hand holding a pen. There is a small scar on the thumb. You turn your own hand over. The skin is smooth.')
    y=flow(y+10,'Which line could you still say without hesitation?','Em',14,19,SEA)
    done(y)


def relay():
    start('A reader’s margin','Pass it on','Pass it on')
    y=paragraph(142,'One event','The house is open. Ari sees it, writes a note and goes to bed. Bo reads the note at the desk. Cy hears Bo describe it through the wall.')
    for title,a,b in [
        ('Ari','Miru ke hu bacu e paxa.','I saw that the house was open.'),
        ('Bo','Leka ke hu bacu e paxa.','I read that the house is open.'),
        ('Cy','Salaze ke hu bacu e paxa.','I was told that the house is open.')]:
        label(L,y+4,title,SEA)
        y=couplet(y+27,a,b)
    y=flow(y+9,'Three accounts. How many eyewitnesses? Add duba just before ke to let Bo doubt the note. The paper stays the same.','Em',13.8,18.5,GRAY)
    done(y)


def scene(i):
    info=scenes[i]
    start('One Key   /   '+['I','II','III','IV'][i],info['title'],info['title'])
    y=flow(138,info['before'],'Text',13.2,18.4)
    if i in (0,2):
        y+=12
        ink(HexColor('#F1EDDE'))
        c.rect(L,H-y-209,R-L,209,fill=1,stroke=0)
        label(L+16,y+27,'Ari',SEA)
        label(R-16,y+27,'Front' if i==0 else 'Back',GRAY,'right')
        bar(L+16,y+39,R-L-32)
        for row,(_,original,english) in enumerate(info['lines']):
            top=y+74+row*70
            end=flow(top,original,'Text',16.2,20,x=L+16,end=R-16)
            end=flow(end+1,english,'Em',12.5,16.2,GRAY,x=L+16,end=R-16)
            if end > top+61:
                raise ValueError('Check the slip')
        y+=242
    else:
        y+=20
        for speaker,original,english in info['lines']:
            label(L,y-1,speaker,RUST,size=8.1,track=1.1)
            y=flow(y,original,'Text',15,19.5,x=L+38)
            y=flow(y-1,english,'Em',12.7,16.8,GRAY,x=L+38)
            y+=14
        bar(L,y+1,33,RUST,1.2)
        y+=31
    y=flow(y,info['after'],'Text',13.2,18.4)
    done(y)


def ending():
    start('A reader’s margin','Who is listening?','Who is listening?')
    y=flow(140,'Bo and Cy keep the fire. Cy is speaking. Without changing either fact, turn Cy toward a different person.')
    y=couplet(y+21,'Bo, tumi kepa hu apu.','Bo, you and I keep the fire.')
    y=couplet(y+7,'Ari, mihu kepa hu apu.','Ari, the two of us keep the fire.')
    y=flow(y+5,'The work stays in the same hands. The word for “we” changes because Bo is inside that “we” and Ari is outside it.')
    y=flow(y+9,'For someone who has been awake three nights, the kindest word in the language might be the one that leaves them out.','Em',14.8,20.5,SEA)
    bar(L,y+5,38,RUST,1.2)
    y=flow(y+32,'On the slip, pra miva names two people who share one place in the succession. The phrase after na names their duty. It takes another line to give them another duty.','Text',12.6,17.4,GRAY)
    done(y)


def glossary():
    for page,groups in enumerate([['People','Evidence','Judgment','Time & number'],['Actions','Things','Grammar']]):
        start('Word list   /   '+['I','II'][page],['People & evidence','Work & weather'][page],
              'Word list' if page==0 else '')
        y=122
        for group in groups:
            label(L,y+3,group,SEA)
            y+=18
            for k,w in lex.items():
                topic = 'Time & number' if w['topic']=='Time' or k in ('pra','zoi') else w['topic']
                if topic!=group or w['kind']=='Story name':
                    continue
                text(L,y,k,'Strong',10.9)
                text(L+85,y,w['gloss'],'Text',11.2,INK)
                y+=12.5
            y+=6
        done(y-10)


def back():
    start(bookmark='Colophon',dark=True)
    compass(W/2,85,25,GOLD,INK)
    text(W/2,185,'Dormi.','Slant',53,PAPER,'center')
    text(W/2,222,'Sleep.','Display',23,PAPER,'center')
    bar(W/2-25,273,50,GOLD,1)
    for i,line in enumerate([
        'Asteril is an independent experiment inspired by',
        'Gaberil, a project by Margaret Corvid with Claude.',
        'The stories, sounds and rules are proposals.',
    ]):
        text(W/2,331+18*i,line,'Text',12.1,PAPER,'center')
    link(W/2,393,'gaberil.lorepunk.ai', 'https://gaberil.lorepunk.ai/',GOLD,'center')
    text(W/2,458,'Four illustrations made with OpenAI image generation.','Text',10.8,PAPER,'center')
    text(W/2,475,'Set in Baskerville and Iowan Old Style.','Text',10.8,PAPER,'center')
    link(W/2,522,'github.com/cvillecsteele/asteril',LINK,GOLD,'center',11.3)
    label(W/2,577,'Asteril   /   0.3',PAPER,'center')


def impose():
    reader=PdfReader(READING)
    n=len(reader.pages)
    assert n==20
    writer=PdfWriter()
    writer.add_metadata({'/Title':TITLE+' · Folded edition','/Author':'Asteril'})
    order=[]
    for sheet in range(n//4):
        i=sheet*2
        for a,b in [(n-i,1+i),(2+i,n-1-i)]:
            order.extend([a,b])
            dst=writer.add_blank_page(width=2*W,height=H)
            for side,pn in enumerate((a,b)):
                src=reader.pages[pn-1]
                if '/Annots' in src:
                    del src['/Annots']
                dst.merge_transformed_page(src,Transformation().translate(tx=side*W))
    assert sorted(order)==list(range(1,n+1))
    with FOLDED.open('wb') as f:
        writer.write(f)
    print('Booklet page pairs:',order)


if __name__ == '__main__':
    cover()
    entry()
    how()
    for i,(key,title,caption) in enumerate([
        ('ari','The headland','A name is written in the rain.'),
        ('bo','The ledger','One flame. Two reflections.'),
        ('cy','Two windows','Two boats on the same water.')]):
        plate(key,'Two Windows',['I','II','III'][i],title,caption)
        letter(i)
    memory()
    relay()
    plate('key','One Key','IV','One key','A different handover at the watch house.')
    for i in range(4):
        scene(i)
    ending()
    glossary()
    back()
    c.save()
    impose()
