# Builds the visa portfolio PDF. To add a work: add an entry to PAGES and drop its images in IMG.
import html, sys
import os; IMG = os.path.dirname(os.path.abspath(__file__)) + '/images/'
EMAIL = 'oz.editt@gmail.com'

def img(name, fit='cover', pos='center'):
    return f'<div class="ph"><img src="file://{IMG}{name}.jpg" style="object-fit:{fit};object-position:{pos}"></div>'

def head(num, title, meta, text):
    return (f'<div class="head"><div class="num">{num}</div><h2>{html.escape(title)}</h2>'
            f'<div class="meta">{html.escape(meta)}</div><p>{html.escape(text)}</p></div>')

# Each page: (layout, dict). Layouts are CSS grid templates defined below.
PAGES = [
 ('cover', {}),
 ('about', {}),
 # 01 Koral & Barak
 ('hero', dict(num='01', title='Wedding stationery suite', meta='Koral & Barak · Print & paper · 2025',
   text='A complete stationery suite built around a hand-drawn portrait of the couple: invitation, floral menu, '
        'a welcome sign printed on glass, K|B monogram wax seals and envelopes.',
   imgs=[('kb-hero','cover')])),
 ('g5', dict(num='01', title='Wedding stationery suite', meta='Invitation · menu · glass sign · seals · envelopes',
   imgs=[('kb-05','cover'),('kb-09','cover'),('kb-13','cover'),('kb-14','cover'),('kb-15','cover')])),
 # 02 Hamaniyot
 ('hero', dict(num='02', title='Book cover: “Hamaniyot” (Sunflowers)', meta='Book by Chen Shalev · Illustration & print · 2023',
   text='Cover illustration of sunflowers finished with gold foil, and the invitation for the book launch evening.',
   imgs=[('chen-cover','cover')])),
 ('g3', dict(num='02', title='Book cover: “Hamaniyot” (Sunflowers)', meta='Printed books · launch invitation',
   imgs=[('photo-gold-1','cover'),('photo-gold-2','cover'),('invite-vertical','contain')])),
 # 03 Yarden & Shahaf
 ('hero2', dict(num='03', title='Illustrated wedding invitation', meta='Yarden & Shahaf · Watercolor · 2018',
   text='Watercolor portraits of the couple, painted by hand and set into a printed invitation.',
   imgs=[('yarden-shahaf-invitation-1','cover'),('yarden-shahaf-invitation-2','cover')])),
 # 04 Car wrap
 ('hero', dict(num='04', title='Vehicle wrap design', meta='Chevrolet Traverse · Large format',
   text='Full wrap designed on the vehicle template, side, front and rear, and prepared as print files.',
   imgs=[('car-wrap','cover')])),
 ('car', dict(num='04', title='Vehicle wrap design', meta='Template · design · front and rear views',
   imgs=[('car-wrap-template','contain'),('car-wrap-side','contain'),('car-turn-front','contain'),('car-turn-back','contain')])),
 # 05 Travel sketchbook
 ('g4', dict(num='05', title='Travel sketchbook', meta='Japan, India, Vietnam · 2019–2020',
   text='Small paintings made on location while travelling: watercolor, ink, colored pencil and paint markers.',
   imgs=[('travel-nara','contain'),('travel-india-lake','contain'),('travel-goa','contain'),('travel-vietnam','contain')])),
 # 06 Maps
 ('g3t', dict(num='06', title='Faces on survey maps', meta='Mixed media series',
   text='Portraits drawn in ink and marker over old municipal survey plans.',
   imgs=[('map-1','cover'),('map-2','cover'),('map-3','cover')])),
 # 07 Illustration
 ('g4', dict(num='07', title='Illustration', meta='Watercolor · digital · ink · painting',
   text='A watercolor storyboard, a digital illustration, an ink drawing and a painting on a round panel.',
   imgs=[('storyboard','contain'),('digital-illustration','cover'),('ink-building','cover'),('painting-round','cover')])),
 # 08 Sketchbooks
 ('g3t', dict(num='08', title='Sketchbooks', meta='Everyday drawing practice',
   text='Pages from working sketchbooks, where most projects start.',
   imgs=[('gouache-lake','cover'),('sketchbook-chakra','cover'),('sketchbook-cafe','cover')])),
 # 09 Curation
 ('hero', dict(num='09', title='Curation: “What Home Means to Me”', meta='Aviv BeShapira Festival 16 · Tel Aviv-Yafo',
   text='A community exhibition curated by Inbal Oz. The works in the exhibition were made by the participating groups.',
   imgs=[('poster-mahu-bayit','contain')])),
 ('contact', {}),
]

def page(layout, d):
    if layout == 'cover':
        return f'''<section class="pg cover"><div class="top"><span>Portfolio</span><span>2026</span></div>
<h1>INBAL<br>OZ</h1><div class="sub">Illustrator &amp; Graphic Designer</div>
<div class="bot"><span>Selected work, 2018–2026</span><span>{EMAIL}</span></div></section>'''
    if layout == 'about':
        return f'''<section class="pg about"><div class="col">
<div class="num">About</div><h2>Inbal Oz</h2>
<p class="lead">Independent illustrator and graphic designer, born in 1997 in Israel.</p>
<p>I trained in visual arts at Thelma Yellin High School of the Arts and studied classical animation at IAC.
I work by hand and digitally, in watercolor, ink, acrylic and digital illustration, and I take each piece through to
print-ready or screen-ready files.</p>
<p>My work covers print and paper (book covers, wedding stationery, menus and invitations), large formats
(vehicle wraps, signage and posters) and my own artwork. I also teach art and curate community exhibitions.</p>
</div><div class="col">
<h3>What I make</h3><ul><li>Illustration, by hand and digital</li><li>Book covers</li><li>Wedding and event stationery</li>
<li>Posters, signage and vehicle wraps</li><li>Original paintings and drawings</li></ul>
<h3>Tools</h3><p>Adobe Photoshop, Illustrator, InDesign, After Effects, Premiere · watercolor, gouache, ink, acrylic, paint markers</p>
<h3>Contact</h3><p>{EMAIL}</p></div></section>'''
    if layout == 'contact':
        return f'''<section class="pg cover end"><div class="top"><span>Thank you</span><span>2026</span></div>
<h1>INBAL<br>OZ</h1><div class="sub">{EMAIL}</div><div class="bot"><span>Illustrator &amp; Graphic Designer</span><span></span></div></section>'''
    ims = ''.join(img(n, f) for n, f in d['imgs'])
    h = head(d['num'], d['title'], d['meta'], d.get('text', ''))
    return f'<section class="pg {layout}">{h}<div class="imgs">{ims}</div><div class="foot"><span>Inbal Oz</span><span>{d["num"]}</span></div></section>'

CSS = '''
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:#1E1C1A;background:#F4F3F1;letter-spacing:-.01em}
.pg{width:297mm;height:210mm;padding:14mm 16mm;position:relative;overflow:hidden;page-break-after:always;background:#F4F3F1}
.num{font-size:9pt;font-weight:600;color:#D3172E;letter-spacing:.06em;text-transform:uppercase;margin-bottom:3mm}
h2{font-size:22pt;font-weight:600;letter-spacing:-.03em;line-height:1.05}
.meta{font-size:9pt;color:#6b6661;margin-top:2mm}
.head p{font-size:10pt;line-height:1.5;margin-top:5mm;max-width:80mm}
.ph{overflow:hidden;background:#E9E6E1}
.ph img{width:100%;height:100%;display:block}
.foot{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between;font-size:7.5pt;color:#8a847e}
.imgs{position:absolute;display:grid;gap:4mm}
/* hero: text left column, one big image right */
.hero .head,.hero2 .head{width:78mm}
.hero .imgs{left:104mm;right:16mm;top:14mm;bottom:16mm;grid-template-columns:1fr}
.hero2 .imgs{left:104mm;right:16mm;top:14mm;bottom:16mm;grid-template-columns:1fr 1fr}
/* top-heading grids */
.g5 .head p,.g3 .head p{display:none}
.g5 .imgs,.g3 .imgs,.car .imgs{left:16mm;right:16mm;top:42mm;bottom:16mm}
.g5 .imgs{grid-template-columns:repeat(5,1fr)}
.g3 .imgs{grid-template-columns:repeat(3,1fr)}
.car .head p{display:none}
.car .imgs{grid-template-columns:1fr 1fr;grid-template-rows:1fr 1.25fr}
.car .ph{background:#fff}
/* side-text grids */
.g4 .head,.g3t .head{width:70mm}
.g4 .imgs{left:96mm;right:16mm;top:14mm;bottom:16mm;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.g3t .imgs{left:96mm;right:16mm;top:14mm;bottom:16mm;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.g3t .ph:first-child{grid-row:span 2}
/* cover */
.cover{background:#1E1C1A;color:#F4F3F1}
.cover .top,.cover .bot{display:flex;justify-content:space-between;font-size:9pt;color:#bdb6ae}
.cover .bot{position:absolute;left:16mm;right:16mm;bottom:14mm}
.cover h1{font-size:150pt;font-weight:700;letter-spacing:-.06em;line-height:.82;margin-top:22mm}
.cover .sub{font-size:16pt;margin-top:8mm;color:#F4F3F1}
.cover h1::after{content:"";display:inline-block;width:.16em;height:.16em;border-radius:50%;background:#D3172E;margin-left:.04em}
/* about */
.about{display:grid;grid-template-columns:1.25fr 1fr;gap:18mm}
.about p{font-size:10.5pt;line-height:1.55;margin-top:4mm;max-width:120mm}
.about .lead{font-size:14pt;line-height:1.35;margin-top:6mm}
.about h3{font-size:9pt;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#D3172E;margin-top:8mm}
.about h3:first-child{margin-top:9mm}
.about ul{list-style:none;margin-top:3mm;font-size:10.5pt;line-height:1.7}
.about li{border-bottom:.3pt solid #cfc9c2}
'''

out = '<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + ''.join(page(l, d) for l, d in PAGES) + '</body></html>'
open('/tmp/pdf/portfolio.html', 'w').write(out)
print(len(PAGES), 'pages')
