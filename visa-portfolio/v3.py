# Portfolio PDF v3, in the site's visual language. Pages are HTML blocks; images live in IMG.
import os
IMG = os.environ.get('IMG', '/tmp/pdf/v3/')
EMAIL = 'oz.editt@gmail.com'
def I(n, ext='jpg'): return f'file://{IMG}{n}.{ext}'

_eye_n = [0]
def eye():
    _eye_n[0] += 1
    k = _eye_n[0]
    return (f'<svg class="eye" viewBox="0 0 100 100"><ellipse class="ring" cx="50" cy="50" rx="43.5" ry="43.5"/>'
            f'<circle class="white" cx="50" cy="50" r="38.5"/>'
            f'<g><image href="{I("iris","png")}" x="23" y="23" width="54" height="54"/><circle class="glint" cx="55.5" cy="44.5" r="3.6"/></g>'
            f'<circle class="rim" cx="50" cy="50" r="36.6"/></svg>')

def name(cls=''):
    return f'<div class="name {cls}"><span>INBAL</span> <span>{eye()}Z</span></div>'

def foot(num, label):
    return f'<div class="foot"><span>Inbal Oz</span><span>{label}</span><span>{num}</span></div>'

def info(rows):
    return '<dl class="info">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'

pages = []

# 01 cover: the site hero
pages.append(f'''<section class="pg cover">
<img class="bg" src="{I('reel-1')}">
<img class="sig" src="{I('signature','png')}">
<div class="tr">Portfolio 2026</div>
{name()}
<div class="strip"><p>Designer, illustrator, animator.<br>From the first idea to the real thing.</p><span>{EMAIL}</span></div>
</section>''')

# 02 about
pages.append(f'''<section class="pg coal about">
<div class="lbl">About</div>
<h2>Designer, illustrator, animator. From the first idea to the real thing.</h2>
<div class="bio">
<p>I mix whatever tools the work needs: a brush or ink, the Adobe apps and AI, and I make it work wherever it is needed: print, a wall, packaging, a vehicle, a billboard. I work with businesses, with couples, and on drawings of my own.</p>
<p>I trained in visual arts at Thelma Yellin and in classical animation at IAC, and I teach art. I work digitally, from anywhere, with people in Israel and around the world.</p>
</div>
<div class="facts">
<div><b>Disciplines</b>Illustration, graphic design, print, large format</div>
<div><b>Tools</b>Photoshop, Illustrator, InDesign, After Effects, Premiere · watercolor, ink, gouache, acrylic</div>
<div><b>Languages</b>Hebrew, English</div>
</div>
<img class="me" src="{I('about-cat','png')}">
{foot('02','About')}
</section>''')

# 03 contents + process
idx = [('01','Vehicle wrap','Large format','2025'),
       ('02','Koral &amp; Barak','Wedding stationery','2025'),
       ('03','Sunflowers','Book illustration','2023'),
       ('04','Friday June','Exhibition invitation','2024'),
       ('05','Yarden &amp; Shahaf','Watercolor invitation','2018'),
       ('06','Illustration','Digital and hand-drawn',''),
       ('07','Drawings &amp; paintings','Personal work','2018–26')]
rows = ''.join(f'<div class="ir"><span class="n">{a}</span><span class="t">{b}</span><span class="c">{c}</span><span class="y">{d}</span></div>' for a,b,c,d in idx)
steps = [('Conversation','What it is for, who will see it, and what you already have.'),
         ('Sketches','A few quick directions on paper, before anything is polished.'),
         ('Design','The chosen direction, drawn and built properly.'),
         ('Production','Files ready for print, screen or wall, with the printer if needed.'),
         ('Handover','Everything organised, with the sources.')]
st = ''.join(f'<div class="st"><b>{i+1:02d}</b><strong>{a}</strong><span>{b}</span></div>' for i,(a,b) in enumerate(steps))
pages.append(f'''<section class="pg stone index">
<div class="lbl">Selected work</div>
<div class="irs">{rows}</div>
<div class="lbl l2">How I work</div>
<div class="steps">{st}</div>
{foot('03','Contents')}
</section>''')

# 04-06 car
pages.append(f'''<section class="pg coal bleed">
<img class="full" src="{I('car-wrap-fixed','png')}" style="object-position:50% 60%">
<div class="ovl"><div class="pn">01</div><h1>Vehicle wrap</h1><p>Chevrolet Traverse · full wrap · 2025</p></div>
{foot('04','Vehicle wrap')}
</section>''')
pages.append(f'''<section class="pg coal car2">
<div class="side"><div class="lbl">01 — Vehicle wrap</div><h2>From template to road</h2>
<p>Measure first, then draw. The design is built on an exact template of the car, so every line lands on the doors and the wheel arches. The yellow lines carry on from side to side.</p>
{info([('Vehicle','Chevrolet Traverse, 5,189 mm'),('Scope','Both sides, front, back, bonnet'),('Delivered','Print-ready wrap files')])}</div>
<figure class="f1"><img src="{I('car-wrap-template')}"><figcaption>The template</figcaption></figure>
<figure class="f2"><img src="{I('car-wrap-side')}"><figcaption>The design</figcaption></figure>
{foot('05','Vehicle wrap')}
</section>''')
pages.append(f'''<section class="pg coal car3">
<img class="s1" src="{I('car-turn-sideL')}"><img class="s2" src="{I('car-turn-sideR')}">
<img class="s3" src="{I('car-turn-front')}"><img class="s4" src="{I('car-turn-back')}">
<div class="cap"><div class="lbl">01 — Vehicle wrap</div><h2>Every view</h2></div>
{foot('06','Vehicle wrap')}
</section>''')

# 07-08 Koral & Barak
pages.append(f'''<section class="pg rose split">
<img class="half" src="{I('kb-hero')}" style="object-position:38% 50%">
<div class="txt"><div class="pn">02</div><h1>Koral &amp;<br>Barak</h1>
<p class="lead">A wedding stationery suite built around a hand-drawn portrait of the couple.</p>
<p>One drawing carries the whole day: the invitation, a floral menu, a welcome sign printed on glass, monogram wax seals and the envelopes they close.</p>
{info([('Year','2025'),('Scope','Illustration, invitation, menu, signage, seals'),('Printing','Paper, glass, wax')])}</div>
{foot('07','Koral &amp; Barak')}
</section>''')
pages.append(f'''<section class="pg rose kb2">
<img class="a" src="{I('kb-08')}" style="object-position:50% 45%">
<img class="b" src="{I('kb-09')}" style="object-position:50% 40%">
<img class="c" src="{I('kb-13')}" style="object-position:50% 55%">
<img class="d" src="{I('kb-14')}">
<img class="e" src="{I('kb-15')}">
{foot('08','Koral &amp; Barak')}
</section>''')

# 09-11 Sunflowers
pages.append(f'''<section class="pg olive split r">
<img class="half" src="{I('chen-cover')}" style="object-position:50% 40%">
<div class="txt"><div class="pn">03</div><h1>Sunflowers</h1>
<p class="lead">Cover and illustrations for “Hamaniyot”, a book by Chen Shalev.</p>
<p>Sunflowers drawn in a loose, quiet line and finished with gold foil, so the flowers catch the light on the shelf. The same drawing became the invitation for the launch evening.</p>
{info([('Year','2023'),('Scope','Cover, foil artwork, interior illustrations, launch invitation')])}</div>
{foot('09','Sunflowers')}
</section>''')
pages.append(f'''<section class="pg olive sun2">
<img class="a" src="{I('photo-gold-1')}">
<figure class="b"><img src="{I('chen-15')}"><figcaption>Cover artwork, before the gold foil</figcaption></figure>
{foot('10','Sunflowers')}
</section>''')
pages.append(f'''<section class="pg coal sun3">
<div class="hd"><div class="lbl">03 — Sunflowers</div><h2>Inside the book</h2><p>Pencil and digital illustrations for the chapters.</p></div>
<img class="a" src="{I('chen-40')}"><img class="b" src="{I('chen-41')}"><img class="c" src="{I('chen-42')}">
<img class="d" src="{I('chen-32')}"><img class="e" src="{I('chen-28')}"><img class="f" src="{I('chen-19')}">
{foot('11','Sunflowers')}
</section>''')

# 12 Friday June
pages.append(f'''<section class="pg coal fj">
<img class="poster" src="{I('friday-june')}">
<div class="txt"><div class="pn">04</div><h1>Friday June</h1>
<p class="lead">Invitation poster for an exhibition opening at an art salon in Jaffa.</p>
<p>Two voices for one date: a heavy grotesque in white and a thin italic script running through it, over a warm gradient that reads from across the room and on a phone.</p>
{info([('Year','2024'),('Scope','Poster, digital invitation'),('Type','Hebrew and Latin')])}</div>
{foot('12','Friday June')}
</section>''')

# 13 Yarden & Shahaf
pages.append(f'''<section class="pg stone ys">
<div class="txt"><div class="pn">05</div><h1>Yarden &amp;<br>Shahaf</h1>
<p class="lead">A watercolor invitation with portraits of the couple.</p>
<p>Painted by hand, scanned and set into the printed invitation: the couple on the front, the day’s schedule drawn as small icons on the back.</p>
{info([('Year','2018'),('Medium','Watercolor, print')])}</div>
<img class="a" src="{I('yarden-shahaf-invitation-3')}">
<img class="b" src="{I('yarden-shahaf-invitation-1')}" style="object-position:50% 40%">
{foot('13','Yarden &amp; Shahaf')}
</section>''')

# 14 Illustration
pages.append(f'''<section class="pg blue ill">
<img class="a" src="{I('digital-illustration')}">
<img class="b" src="{I('tik-08')}">
<img class="c" src="{I('tik-36')}">
<div class="cap"><div class="pn">06</div><h2>Illustration</h2></div>
{foot('14','Illustration')}
</section>''')

# 15 One face, fourteen hands
frames = ''.join(f'<img src="{I(f"f{i:02d}")}">' for i in range(14))
pages.append(f'''<section class="pg paper faces">
<div class="fr"><div class="hd"><div class="pn">07</div><h2>One face, fourteen hands</h2><p>A selfie, redrawn in fourteen of my styles.</p></div>{frames}</div>
{foot('15','Drawings &amp; paintings')}
</section>''')

# 16 Drawings & paintings, one compact page
g = ['map-2','travel-india-lake','art-chair','tik-17','travel-nara','map-1','tik-34','art-portrait','gouache-lake','travel-goa','painting-round','art-pink','map-3','travel-vietnam','ink-building','art-car']
grid = ''.join(f'<img src="{I("g-"+x)}">' for x in g)
pages.append(f'''<section class="pg coal art">
<div class="hd"><div class="lbl">07 — Personal work</div><h2>Drawings &amp; paintings</h2><p>Sketchbooks, travel paintings, portraits drawn over survey maps.</p></div>
<div class="grid">{grid}</div>
{foot('16','Drawings &amp; paintings')}
</section>''')

# 17 contact: the site footer
pages.append(f'''<section class="pg coal end">
<div class="lbl">Contact</div>
<h2>Let’s turn ideas into visuals.</h2>
<div class="mail">{EMAIL}</div>
<p class="av">Working digitally, with clients anywhere.</p>
{name('inv')}
</section>''')

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v3.css')).read().replace('GRAIN', I('grain','png'))
open(os.environ.get('OUT', '/tmp/pdf/v3.html'), 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + '\n'.join(pages) + '</body></html>')
print(len(pages), 'pages')
