# Portfolio PDF v2. Pages are plain HTML blocks below; images live in IMG.
import os, html
IMG = os.environ.get('IMG', '/tmp/pdf/v2/')
EMAIL = 'oz.editt@gmail.com'
def I(n, ext='jpg'): return f'file://{IMG}{n}.{ext}'

def foot(num, label, dark=False):
    return f'<div class="foot{" d" if dark else ""}"><span>Inbal Oz — Portfolio 2026</span><span>{label}</span><span>{num}</span></div>'

def info(rows):
    return '<dl class="info">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'

frames = ''.join(f'<img src="{I(f"f{i:02d}")}">' for i in range(14))

pages = []

# 1 cover
pages.append(f'''<section class="pg cover">
<div class="row top"><span>Portfolio 2026</span><span>Illustration · Graphic design · Large format</span></div>
<img class="cat" src="{I('about-cat','png')}">
<h1>Inbal Oz<i></i></h1>
<div class="row bot"><span>Illustrator &amp; designer</span><span>{EMAIL}</span></div>
</section>''')

# 2 about
pages.append(f'''<section class="pg about">
<div class="lbl">About</div>
<h2 class="state">Designer, illustrator, animator.<br>From the first idea to the real thing.</h2>
<div class="bio">
<p><b>Inbal Oz</b> is an illustrator, designer and animator. I mix whatever tools the work needs: a brush or ink, the Adobe apps and AI, and I make it work wherever it is needed: print, a wall, packaging, a vehicle, a billboard. I work with businesses, with couples, and on drawings of my own.</p>
<p>I trained in visual arts at Thelma Yellin and in classical animation at IAC, and I teach art. I work digitally, from anywhere, with people across Israel and around the world.</p>
</div>
<div class="facts">
<div><b>Disciplines</b><span>Illustration, graphic design, print, large format</span></div>
<div><b>Tools</b><span>Photoshop, Illustrator, InDesign, After Effects, Premiere · watercolor, ink, gouache, acrylic</span></div>
<div><b>Languages</b><span>Hebrew, English</span></div>
<div><b>Also</b><span>Curator, “What Home Means to Me”, Aviv BeShapira Festival, Tel Aviv-Yafo</span></div>
</div>
<div class="frames">{frames}</div>
<div class="fcap">One face, fourteen hands: a selfie redrawn in fourteen of my styles.</div>
{foot('02','About')}
</section>''')

# 3 process + index
idx = [('01','Vehicle wrap','Chevrolet Traverse','Large format','2025'),
       ('02','Koral &amp; Barak','Wedding stationery suite','Print &amp; paper','2025'),
       ('03','Sunflowers','Cover and illustrations, book by Chen Shalev','Book illustration','2023'),
       ('04','Yarden &amp; Shahaf','Illustrated wedding invitation','Watercolor','2018'),
       ('05','Illustration','Digital and hand-drawn pieces','Illustration','—'),
       ('06','Drawings &amp; paintings','Sketchbooks, travel, mixed media','Personal work','2018–26')]
rows = ''.join(f'<div class="ir"><span class="n">{a}</span><span class="t">{b}</span><span>{c}</span><span>{d}</span><span class="y">{e}</span></div>' for a,b,c,d,e in idx)
steps = [('A','Conversation','We talk about what it is for, who will see it, and what you already have.'),
         ('B','Idea and sketches','A few quick directions on paper, before anything is polished.'),
         ('C','Drawing and design','The chosen direction, drawn and built properly.'),
         ('D','Production','Files ready for print, screen or wall, and help with the printer if you need it.'),
         ('E','Handover','Everything organised, with the sources, so it keeps working after we finish.')]
st = ''.join(f'<div class="st"><b>{a}</b><strong>{b}</strong><span>{c}</span></div>' for a,b,c in steps)
pages.append(f'''<section class="pg index">
<div class="lbl">Selected work</div>
<div class="irs">{rows}</div>
<div class="lbl l2">How I work</div>
<div class="steps">{st}</div>
{foot('03','Contents')}
</section>''')

# 4-6 car
pages.append(f'''<section class="pg dark bleed">
<img class="full" src="{I('car-wrap-fixed')}" style="object-position:50% 62%">
<div class="ovl"><div class="pn">01</div><h2>Vehicle wrap</h2><p>Chevrolet Traverse · full wrap · 2025</p></div>
{foot('04','01 — Vehicle wrap',True)}
</section>''')
pages.append(f'''<section class="pg dark car2">
<div class="side"><div class="pn">01 — Vehicle wrap</div><h3>From template<br>to road</h3>
<p>Measure first, then draw. The design is built on an exact template of the car, so every line lands on the doors and the wheel arches. Each view gets the design on its own, and the yellow lines carry on from side to side.</p>
{info([('Vehicle','Chevrolet Traverse, 5,189 mm'),('Scope','Both sides, front, back, bonnet'),('Delivered','Print-ready wrap files')])}</div>
<figure class="f1"><img src="{I('car-wrap-template')}"><figcaption>The template: the car as it came</figcaption></figure>
<figure class="f2"><img src="{I('car-wrap-side')}"><figcaption>The design on the same template</figcaption></figure>
{foot('05','01 — Vehicle wrap',True)}
</section>''')
pages.append(f'''<section class="pg dark car3">
<div class="pn">01 — Vehicle wrap</div><h3>Every view</h3>
<div class="sheet">
<img class="s1" src="{I('car-turn-sideL')}"><img class="s2" src="{I('car-turn-sideR')}">
<img class="s3" src="{I('car-turn-front')}"><img class="s4" src="{I('car-turn-back')}">
</div>
{foot('06','01 — Vehicle wrap',True)}
</section>''')

# 7-8 Koral & Barak
pages.append(f'''<section class="pg split">
<img class="half" src="{I('kb-hero')}" style="object-position:38% 50%">
<div class="txt"><div class="pn">02</div><h2>Koral &amp; Barak</h2>
<p class="lead">A wedding stationery suite built around a hand-drawn portrait of the couple.</p>
<p>One drawing carries the whole day: the invitation, a floral menu, a welcome sign printed on glass, K|B monogram wax seals and the envelopes they close.</p>
{info([('Client','Koral &amp; Barak'),('Year','2025'),('Scope','Illustration, invitation, menu, signage, seals'),('Printing','Paper, glass, wax')])}</div>
{foot('07','02 — Koral &amp; Barak')}
</section>''')
pages.append(f'''<section class="pg kb2">
<div class="g">
<figure class="a"><img src="{I('kb-08')}" style="object-position:50% 45%"><figcaption>Invitation</figcaption></figure>
<figure class="b"><img src="{I('kb-09')}" style="object-position:50% 40%"><figcaption>Menu</figcaption></figure>
<figure class="c"><img src="{I('kb-13')}" style="object-position:50% 55%"><figcaption>Welcome sign on glass</figcaption></figure>
<figure class="d"><img src="{I('kb-14')}"><figcaption>K|B wax seals</figcaption></figure>
<figure class="e"><img src="{I('kb-15')}" style="object-position:50% 50%"><figcaption>Envelopes</figcaption></figure>
</div>
{foot('08','02 — Koral &amp; Barak')}
</section>''')

# 9-10 Sunflowers
pages.append(f'''<section class="pg split r">
<img class="half" src="{I('chen-cover')}" style="object-position:50% 40%">
<div class="txt"><div class="pn">03</div><h2>Sunflowers</h2>
<p class="lead">Cover illustration for “Hamaniyot”, a book by Chen Shalev.</p>
<p>Sunflowers drawn in a loose, quiet line and finished with gold foil, so the flowers catch the light on the shelf. The same drawing became the invitation for the launch evening.</p>
{info([('Client','Chen Shalev'),('Year','2023'),('Scope','Cover illustration, foil artwork, launch invitation')])}</div>
{foot('09','03 — Sunflowers')}
</section>''')
pages.append(f'''<section class="pg sun2">
<figure class="a"><img src="{I('photo-gold-1')}"></figure>
<figure class="b"><img src="{I('chen-15')}" style="object-fit:contain;background:#fff"><figcaption>Cover artwork, before the gold foil</figcaption></figure>
{foot('10','03 — Sunflowers')}
</section>''')
pages.append(f'''<section class="pg sun3">
<div class="hd"><div class="pn">03 — Sunflowers</div><h2>Inside the book</h2><p>Pencil and digital illustrations for the chapters: fields, hands, ladders and a city growing out of a face.</p></div>
<figure class="a"><img src="{I('chen-40')}"></figure>
<figure class="b"><img src="{I('chen-41')}"></figure>
<figure class="c"><img src="{I('chen-42')}"></figure>
<figure class="d"><img src="{I('chen-32')}"></figure>
<figure class="e"><img src="{I('chen-28')}"></figure>
<figure class="f"><img src="{I('chen-19')}"></figure>
{foot('11','03 — Sunflowers')}
</section>''')

# 11 Yarden & Shahaf
pages.append(f'''<section class="pg ys">
<div class="txt"><div class="pn">04</div><h2>Yarden &amp; Shahaf</h2>
<p class="lead">A watercolor invitation with portraits of the couple.</p>
<p>Painted by hand, scanned and set into the printed invitation: the couple on the front, the day’s schedule drawn as small icons on the back.</p>
{info([('Client','Yarden &amp; Shahaf'),('Year','2018'),('Medium','Watercolor, print')])}</div>
<figure class="a"><img src="{I('yarden-shahaf-invitation-3')}"></figure>
<figure class="b"><img src="{I('yarden-shahaf-invitation-1')}" style="object-position:50% 40%"></figure>
<figure class="c"><img src="{I('yarden-shahaf-invitation-2')}" style="object-position:50% 35%"></figure>
{foot('12','04 — Yarden &amp; Shahaf')}
</section>''')

# 05 illustration
pages.append(f'''<section class="pg ill">
<div class="hd"><div class="pn">05</div><h2>Illustration</h2><p>Digital and hand-drawn illustration: an editorial image, a couple and their sea, a figure melting into a grid.</p></div>
<figure class="a"><img src="{I('digital-illustration')}"></figure>
<figure class="b"><img src="{I('tik-08')}"></figure>
<figure class="c"><img src="{I('tik-36')}"></figure>
{foot('13','05 — Illustration')}
</section>''')
pages.append(f'''<section class="pg art">
<div class="hd"><div class="pn">06</div><h2>Drawings &amp; paintings</h2><p>Personal work that keeps the hand going: sketchbooks, travel paintings, portraits drawn over survey maps.</p></div>
<div class="grid"><img src="{I('g-map-2')}"><img src="{I('g-travel-india-lake')}"><img src="{I('g-art-chair')}"><img src="{I('g-tik-17')}"><img src="{I('g-travel-nara')}"><img src="{I('g-map-1')}"><img src="{I('g-tik-34')}"><img src="{I('g-art-portrait')}"><img src="{I('g-gouache-lake')}"><img src="{I('g-travel-goa')}"><img src="{I('g-painting-round')}"><img src="{I('g-art-pink')}"><img src="{I('g-map-3')}"><img src="{I('g-travel-vietnam')}"><img src="{I('g-ink-building')}"><img src="{I('g-art-car')}"><img src="{I('g-storyboard')}"><img src="{I('g-sketchbook-chakra')}"></div>
{foot('14','06 — Drawings &amp; paintings')}
</section>''')

# 15 contact
pages.append(f'''<section class="pg cover end">
<div class="row top"><span>Contact</span><span>Available for projects worldwide</span></div>
<h2 class="big">Let’s turn ideas<br>into visuals.</h2>
<div class="mail">{EMAIL}</div>
<div class="row bot"><span>Inbal Oz</span><span>Illustrator &amp; designer</span></div>
</section>''')

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2.css')).read()
open(os.environ.get('OUT', '/tmp/pdf/v2.html'), 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + '\n'.join(pages) + '</body></html>')
print(len(pages), 'pages')
