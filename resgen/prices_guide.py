"""BULLOK lead magnet: Barcelona sold prices per m², every neighbourhood (Generalitat, Jan–Jun 2026)."""
import sys, csv, json, math, os
sys.argv = ['x']; sys.path.insert(0, '/home/claude/barrio')
from ep01 import Image, ImageDraw, font, text_img, block, put, logo_img, BLUE, MIST, WHITE, SAGE, LINE

# -*- coding: utf-8 -*-
T = {
'BULLOK PROPERTIES · BUYER INTELLIGENCE': ('BULLOK PROPERTIES · BUYER INTELLIGENCE', 'BULLOK PROPERTIES · BUYER INTELLIGENCE'),
'What homes in Barcelona': ('Lo que se paga de verdad', 'Was Wohnungen in Barcelona'),
'actually sell for': ('por una vivienda en Barcelona', 'wirklich kosten'),
'Sold price per built m², every neighbourhood · January–June 2026': ('Precio de venta por m² construido, todos los barrios · enero–junio 2026', 'Verkaufspreis pro m² Baufläche, alle Viertel · Januar–Juni 2026'),
'Mediterranean Sea': ('Mar Mediterráneo', 'Mittelmeer'),
'Too few registered sales to publish': ('Muy pocas ventas registradas para publicar', 'Zu wenige registrierte Verkäufe für eine Angabe'),
'Barcelona average: {} / m²': ('Media de Barcelona: {} / m²', 'Durchschnitt Barcelona: {} / m²'),
'Every neighbourhood, most to least expensive': ('Todos los barrios, del más caro al más barato', 'Alle Viertel, vom teuersten zum günstigsten'),
'Sold price per built m² · Jan–Jun 2026 · page {} of {}': ('Precio de venta por m² construido · ene–jun 2026 · página {} de {}', 'Verkaufspreis pro m² Baufläche · Jan–Jun 2026 · Seite {} von {}'),
'Neighbourhood': ('Barrio', 'Viertel'), 'District': ('Distrito', 'Bezirk'), '€500k buys': ('500.000 €', '500.000 €'),
'How to use these numbers': ('Cómo usar estas cifras', 'So nutzen Sie diese Zahlen'),
'These are sold prices, not asking prices.': ('Son precios de venta, no precios de anuncio.', 'Das sind Verkaufs-, keine Angebotspreise.'),
'Averages of home sales registered at the Land Registry. Listings on portals are usually higher.': ('Medias de las compraventas de viviendas inscritas en el Registro de la Propiedad. Los anuncios de los portales suelen ser más altos.', 'Durchschnitte der im Grundbuch eingetragenen Wohnungsverkäufe. Inserate auf Portalen liegen meist höher.'),
'Built m² are not usable m².': ('m² construidos no son m² útiles.', 'Baufläche ist nicht Wohnfläche.'),
'Built area includes walls and a share of common areas. The space you live in is smaller.': ('La superficie construida incluye muros y una parte de las zonas comunes. El espacio en el que vives es menor.', 'Die Baufläche enthält Wände und einen Anteil der Gemeinschaftsflächen. Der Raum, in dem Sie wohnen, ist kleiner.'),
'An average is not a valuation.': ('Una media no es una tasación.', 'Ein Durchschnitt ist keine Bewertung.'),
'Floor, light, lift, condition and the building itself move the price of each flat up or down.': ('La planta, la luz, el ascensor, el estado y el propio edificio suben o bajan el precio de cada piso.', 'Etage, Licht, Aufzug, Zustand und das Gebäude selbst verschieben den Preis jeder Wohnung nach oben oder unten.'),
'Small neighbourhoods move a lot.': ('Los barrios pequeños se mueven mucho.', 'Kleine Viertel schwanken stark.'),
'Where only a few homes sold, one sale can shift the average. Read them as a guide.': ('Donde se vendieron pocas viviendas, una sola venta puede mover la media. Léelas como orientación.', 'Wo nur wenige Wohnungen verkauft wurden, kann ein Verkauf den Durchschnitt verschieben. Lesen Sie sie als Orientierung.'),
'Your budget ÷ sold price per m² = the home you can really buy': ('Presupuesto ÷ precio de venta por m² = la vivienda que puedes comprar', 'Ihr Budget ÷ Verkaufspreis pro m² = die Wohnung, die Sie kaufen können'),
'SOURCE': ('Fuente: Generalitat de Catalunya, Secretaría de Vivienda, a partir de datos del Registro de la Propiedad (Colegio de Registradores). Precio medio por m² construido de las compraventas de vivienda inscritas, enero–junio 2026, publicado en el portal de datos abiertos del Ayuntamiento de Barcelona (CC BY 4.0). Sin datos: {} (muy pocas ventas).',
           'Quelle: Generalitat de Catalunya, Wohnungsbausekretariat, auf Basis von Grundbuchdaten (Colegio de Registradores). Durchschnittspreis pro m² Baufläche der eingetragenen Wohnungsverkäufe, Januar–Juni 2026, veröffentlicht im Open-Data-Portal der Stadt Barcelona (CC BY 4.0). Ohne Angabe: {} (zu wenige Verkäufe).'),
'Want to know what a specific flat is really worth?': ('¿Quieres saber cuánto vale de verdad un piso concreto?', 'Sie wollen wissen, was eine bestimmte Wohnung wirklich wert ist?'),
'Send us a DM. You don’t buy alone.': ('Escríbenos por DM. No compras solo.', 'Schreiben Sie uns eine DM. Sie kaufen nicht allein.'),
'FREE GUIDE  ·  BUYER INTELLIGENCE': ('GUÍA GRATUITA  ·  BUYER INTELLIGENCE', 'KOSTENLOSER RATGEBER  ·  BUYER INTELLIGENCE'),
'What homes in': ('Lo que se paga', 'Was Wohnungen in'),
'Barcelona': ('de verdad por una', 'Barcelona'),
'COVER3': ('casa en Barcelona', 'wirklich kosten'),
'Sold prices per m² in every neighbourhood': ('Precios de venta por m² en todos los barrios', 'Verkaufspreise pro m² in allen Vierteln'),
'January–June 2026 · Land Registry data': ('Enero–junio 2026 · Datos del Registro de la Propiedad', 'Januar–Juni 2026 · Daten aus dem Grundbuch'),
'You don’t buy alone.': ('No compras solo.', 'Sie kaufen nicht allein.'),
'WHO WE ARE': ('QUIÉNES SOMOS', 'WER WIR SIND'),
'Buy your home in Barcelona': ('Compra tu casa en Barcelona', 'Kaufen Sie Ihr Zuhause in Barcelona'),
'in good hands.': ('en buenas manos.', 'in guten Händen.'),
'Mortgage, flat, building, renovation. One team that knows Barcelona inside out, with you all the way.': ('Hipoteca, piso, edificio, reforma. Un equipo que conoce Barcelona a fondo, contigo hasta el final.', 'Hypothek, Wohnung, Gebäude, Renovierung. Ein Team, das Barcelona genau kennt und Sie bis zum Ende begleitet.'),
'Founder · your contact': ('Fundador · tu contacto', 'Gründer · Ihr Ansprechpartner'),
'In Barcelona since 2007. With you from the first conversation to the end.': ('En Barcelona desde 2007. Contigo de principio a fin.', 'Seit 2007 in Barcelona. Von Anfang bis Ende an Ihrer Seite.'),
'Architect': ('Arquitecto', 'Architekt'),
'Working as an architect in Barcelona since 2008.': ('Arquitecto en Barcelona desde 2008.', 'Seit 2008 als Architekt in Barcelona tätig.'),
'Your mortgage': ('Tu hipoteca', 'Ihre Hypothek'),
'Edgar Perales, mortgage broker since 2018, finds the mortgage that fits you.': ('Edgar Perales, bróker hipotecario desde 2018, encuentra la hipoteca que te encaja.', 'Edgar Perales, Hypothekenvermittler seit 2018, findet die Hypothek, die zu Ihnen passt.'),
'Your purchase': ('Tu compra', 'Ihr Kauf'),
'Before you sign, we check the flat, the building and the papers.': ('Antes de firmar, revisamos el piso, el edificio y los papeles.', 'Vor der Unterschrift prüfen wir Wohnung, Gebäude und Unterlagen.'),
'Your building work': ('Tu obra', 'Ihr Umbau'),
'Christian tells you what a renovation costs, and runs the project after you buy.': ('Christian te dice cuánto cuesta una reforma y lleva el proyecto después de la compra.', 'Christian sagt Ihnen, was eine Renovierung kostet, und führt das Projekt nach dem Kauf.'),
'We work for the buyer only. We don’t sell or search for properties.': ('Trabajamos solo para el comprador. No vendemos ni buscamos inmuebles.', 'Wir arbeiten nur für Käufer. Wir verkaufen und suchen keine Immobilien.'),
'Send us a DM  ·  bullokproperties.es': ('Escríbenos  ·  bullokproperties.es', 'Schreiben Sie uns  ·  bullokproperties.es'),
}

LANG = os.environ.get('GLANG', 'en')
def L(k, *a):
    t = k if LANG == 'en' or k not in T else T[k][0 if LANG == 'es' else 1]
    return t.format(*a) if a else t
W, H = 1080, 1350
OUT = '/home/claude/barrio/out/prices_guide'; os.makedirs(OUT, exist_ok=True)
INK = (35, 52, 64)
FIX = {'el Poble Sec - AEI Parc Montjuïc': 'el Poble-sec', 'la Marina del Prat Vermell - AEI Zona Franca': 'la Marina del Prat Vermell'}

rows = [r for r in csv.DictReader(open('geo/generalitat_registered_sale_prices_barris.csv', encoding='utf-8-sig'))
        if r['Dim-00:TEMPS'].startswith('2026') and r['TIME_TYPE'] == 'Any' and r['VALUE']]
price = {FIX.get(r['Dim-01:TERRITORI'], r['Dim-01:TERRITORI']): float(r['VALUE']) for r in rows if r['Dim-01:TERRITORI (type)'] == 'Barri'}
city = [float(r['VALUE']) for r in rows if r['Dim-01:TERRITORI'] == 'Barcelona'][0]
G = json.load(open('geo/barris.geojson')); Dg = json.load(open('geo/districtes.geojson'))
dname = {f['properties']['DISTRICTE']: f['properties']['NOM'] for f in Dg['features']}
bdist = {f['properties']['NOM']: dname[f['properties']['DISTRICTE']] for f in G['features']}
assert all(n in bdist for n in price), [n for n in price if n not in bdist]
nodata = sorted(n for n in bdist if n not in price)

# colour scale: 5 bands from Mist to Intelligence Blue
BANDS = [(0, 3500, '< €3,500'), (3500, 4500, '€3,500–4,500'), (4500, 5500, '€4,500–5,500'), (5500, 6500, '€5,500–6,500'), (6500, 99999, '> €6,500')]
if LANG != 'en': BANDS = [(a, b, l.replace('€', '').replace(',', '.') + ' €') for a, b, l in BANDS]
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
COLS = [mix((236, 242, 245), BLUE, k) for k in (0.05, 0.28, 0.5, 0.74, 1.0)]
def col(v):
    for (a, b, _), c in zip(BANDS, COLS):
        if a <= v < b: return c

def fmt(v): return f'€{v:,.0f}' if LANG == 'en' else f'{v:,.0f} €'.replace(',', '.')

# ---------- page 1: map
def page_map():
    im = Image.new('RGB', (W, H), WHITE)
    put(im, text_img(L('BULLOK PROPERTIES · BUYER INTELLIGENCE'), font(24, 700), SAGE), 64, 60, 1, 0)
    put(im, text_img(L('What homes in Barcelona'), font(62, 800), BLUE), 64, 105, 1, 0)
    put(im, text_img(L('actually sell for'), font(62, 800), BLUE), 64, 178, 1, 0)
    put(im, text_img(L('Sold price per built m², every neighbourhood · January–June 2026'), font(28, 500), INK), 64, 268, 1, 0)
    # projection
    lat0 = 41.39; kx = math.cos(math.radians(lat0))
    pts = []
    for f in G['features']:
        g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        for p in polys: pts += p[0]
    xs = [x * kx for x, y in pts]; ys = [y for x, y in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    box = (50, 330, W - 50, 1110); s = min((box[2] - box[0]) / (x1 - x0), (box[3] - box[1]) / (y1 - y0))
    ox = box[0] + ((box[2] - box[0]) - (x1 - x0) * s) / 2; oy = box[1] + ((box[3] - box[1]) - (y1 - y0) * s) / 2
    def P(x, y): return (ox + (x * kx - x0) * s, oy + (y1 - y) * s)
    big = Image.new('RGB', (W * 2, H * 2), WHITE); d = ImageDraw.Draw(big)
    for f in G['features']:
        n = f['properties']['NOM']; g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        c = col(price[n]) if n in price else (225, 225, 225)
        for p in polys:
            d.polygon([(2 * P(x, y)[0], 2 * P(x, y)[1]) for x, y in p[0]], fill=c, outline=WHITE, width=3)
    for f in Dg['features']:  # district outlines
        g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        for p in polys: d.line([(2 * P(x, y)[0], 2 * P(x, y)[1]) for x, y in p[0]], fill=INK, width=4)
    big = big.resize((W, H), Image.LANCZOS); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); im.paste(big, (0, 0), m)
    put(im, text_img(L('Mediterranean Sea'), font(24, 500), LINE), 720, 1000, 1, 0)
    # legend
    y = 1140; x = 64
    for (a, b, lab), c in zip(BANDS, COLS):
        ImageDraw.Draw(im).rectangle([x, y, x + 34, y + 34], fill=c, outline=(200, 210, 216))
        t = text_img(lab, font(22, 600), INK); put(im, t, x + 44, y + 6, 1, 0); x += 44 + t.width + 26
    ImageDraw.Draw(im).rectangle([64, y + 52, 98, y + 86], fill=(225, 225, 225))
    put(im, text_img(L('Too few registered sales to publish'), font(22, 600), INK), 108, y + 58, 1, 0)
    put(im, text_img(L('Barcelona average: {} / m²', fmt(city)), font(30, 800), WHITE, (18, 10), BLUE), 64, 1255, 1, 0)
    return im

# ---------- pages 2–4: the full table
order = sorted(price, key=lambda n: -price[n])
def page_table(chunk, start, pno, npages):
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    put(im, text_img(L('Every neighbourhood, most to least expensive'), font(38, 800), BLUE), 64, 60, 1, 0)
    put(im, text_img(L('Sold price per built m² · Jan–Jun 2026 · page {} of {}', pno, npages), font(24, 500), INK), 64, 112, 1, 0)
    y = 170
    d.rectangle([40, y, W - 40, y + 46], fill=BLUE)
    for txt, x, al in [('#', 58, 'l'), (L('Neighbourhood'), 104, 'l'), (L('District'), 560, 'l'), ('€ / m²', 870, 'r'), (L('€500k buys'), 1030, 'r')]:
        t = text_img(txt, font(22, 800), WHITE); put(im, t, x if al == 'l' else x - t.width, y + 12, 1, 0)
    y += 50; rh = 44
    for k, n in enumerate(chunk):
        i = start + k; v = price[n]
        if k % 2 == 0: d.rectangle([40, y, W - 40, y + rh], fill=(244, 247, 249))
        d.rectangle([40, y + 8, 48, y + rh - 8], fill=col(v))
        f1 = font(23, 700); f2 = font(21, 500)
        name = n[0].upper() + n[1:]
        while text_img(name, f1, INK).width > 440: name = name[:-2] + '…' if not name.endswith('…') else name[:-2] + '…'
        put(im, text_img(str(i + 1), f2, SAGE), 58, y + 11, 1, 0)
        put(im, text_img(name, f1, INK), 104, y + 10, 1, 0)
        put(im, text_img(bdist[n], f2, INK), 560, y + 11, 1, 0)
        t = text_img(fmt(v), font(23, 800), BLUE); put(im, t, 870 - t.width, y + 10, 1, 0)
        t = text_img(f'{500000 / v:.0f} m²', f2, INK); put(im, t, 1030 - t.width, y + 11, 1, 0)
        y += rh
    put(im, text_img('BULLOK PROPERTIES · bullokproperties.es', font(20, 700), SAGE), 64, H - 50, 1, 0)
    return im

# ---------- page 5: how to read it
def page_notes():
    im = Image.new('RGB', (W, H), BLUE)
    put(im, text_img(L('How to use these numbers'), font(58, 800), WHITE), 64, 90, 1, 0)
    y = 210
    items = [(L(x), L(y)) for x, y in [('These are sold prices, not asking prices.', 'Averages of home sales registered at the Land Registry. Listings on portals are usually higher.'),
             ('Built m² are not usable m².', 'Built area includes walls and a share of common areas. The space you live in is smaller.'),
             ('An average is not a valuation.', 'Floor, light, lift, condition and the building itself move the price of each flat up or down.'),
             ('Small neighbourhoods move a lot.', 'Where only a few homes sold, one sale can shift the average. Read them as a guide.')]]
    for h, b in items:
        put(im, text_img(h, font(34, 800), MIST), 64, y, 1, 0); y += 52
        for ln in rp_wrap(b, font(28, 500), W - 128): put(im, text_img(ln, font(28, 500), WHITE), 64, y, 1, 0); y += 40
        y += 34
    put(im, text_img(L('Your budget ÷ sold price per m² = the home you can really buy'), font(28, 800), BLUE, (18, 10), MIST), 64, y + 10, 1, 0)
    y += 110
    for ln in rp_wrap(L('SOURCE', ', '.join(n[0].upper() + n[1:] for n in nodata)) if LANG != 'en' else ('Source: Generalitat de Catalunya, Housing Secretariat, from Land Registry data (Col·legi de Registradors). Average price per built m² of registered home sales, January–June 2026, published on Barcelona City Council’s open data portal (CC BY 4.0). Not shown: ' + ', '.join(n[0].upper() + n[1:] for n in nodata) + ' (too few sales).'), font(22, 500), W - 128):
        put(im, text_img(ln, font(22, 500), MIST), 64, y, 1, 0); y += 32
    lg = logo_img(300); put(im, lg, 64, H - 200, 1, 0)
    put(im, text_img(L('Want to know what a specific flat is really worth?'), font(28, 700), WHITE), 64, H - 100, 1, 0)
    put(im, text_img(L('Send us a DM. You don’t buy alone.'), font(28, 700), MIST), 64, H - 62, 1, 0)
    return im

def rp_wrap(t, f, w):
    out, cur = [], ''
    for word in t.split():
        test = (cur + ' ' + word).strip()
        if text_img(test, f, WHITE).width > w and cur: out.append(cur); cur = word
        else: cur = test
    return out + [cur]


# ---------- cover: Oliver's own photo, Sagrada Família at night
FD = '/mnt/user-data/uploads/BULLOK Properties/Fotos/'
PHOTO, PCX, CAP = os.environ.get('COVER', FD + 'Editadas - Port Olimpic 2026-12-05/IMG_1822_sin_gente.jpg|0.55|Vila Olímpica, Barcelona').split('|'); PCX = float(PCX)
def page_cover():
    from PIL import ImageOps; ph = ImageOps.exif_transpose(Image.open(PHOTO)).convert('RGB'); r = max(W / ph.width, H / ph.height)
    ph = ph.resize((round(ph.width * r), round(ph.height * r)), Image.LANCZOS); x = int((ph.width - W) * PCX)
    im = ph.crop((x, 0, x + W, H))
    ov = Image.new('L', (W, H), 0); d = ImageDraw.Draw(ov)
    for y in range(H):
        a = 0.0
        if y < 620: a = 0.92 - 0.92 * max(0, (y - 380) / 240)          # top: title area
        if y > 1020: a = max(a, min(0.95, (y - 1020) / 200 * 0.95))     # bottom: logo area
        d.line([(0, y), (W, y)], fill=int(255 * a))
    im = Image.composite(Image.new('RGB', (W, H), BLUE), im, ov)
    put(im, text_img(L('FREE GUIDE  ·  BUYER INTELLIGENCE'), font(24, 700), BLUE, (16, 8), MIST), 64, 64, 1, 0)
    put(im, text_img(L('What homes in'), font(86, 800), WHITE), 64, 140, 1, 0)
    put(im, text_img(L('Barcelona'), font(86, 800), WHITE), 64, 240, 1, 0)
    put(im, block(L('COVER3') if LANG != 'en' else 'actually sell for', 86, 800, True, (22, 8)), 42, 345, 1, 0)
    put(im, text_img(L('Sold prices per m² in every neighbourhood'), font(32, 600), MIST), 64, 480, 1, 0)
    put(im, text_img(L('January–June 2026 · Land Registry data'), font(32, 500), MIST), 64, 524, 1, 0)
    lg = logo_img(380); put(im, lg, 64, H - 200, 1, 0)
    el = text_img(L('You don’t buy alone.'), font(30, 600), WHITE); put(im, el, W - el.width - 64, H - 92, 1, 0)
    el = text_img(CAP, font(20, 700), WHITE, (12, 6), BLUE); put(im, el, W - el.width - 64, 1040, 1, 0)
    return im

# ---------- last page: who we are (website portraits, no prices)
OLI = '/mnt/user-data/uploads/BULLOK Properties/General/bullok-segunda-web/assets/oliver-schuster-bullok.png'
CHR = '/home/claude/schusteroliver/bullokpropertywebsite/assets/christian.jpg'
def page_about():
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    put(im, text_img(L('WHO WE ARE'), font(24, 700), SAGE), 64, 60, 1, 0)
    put(im, text_img(L('Buy your home in Barcelona'), font(54, 800), BLUE), 64, 98, 1, 0)
    put(im, text_img(L('in good hands.'), font(54, 800), BLUE), 64, 164, 1, 0)
    y = 248
    for ln in rp_wrap(L('Mortgage, flat, building, renovation. One team that knows Barcelona inside out, with you all the way.'), font(27, 500), W - 128):
        put(im, text_img(ln, font(27, 500), INK), 64, y, 1, 0); y += 38
    S = 420; py = 340
    for k, (f, name, role, line) in enumerate([(OLI, 'Oliver Schuster', L('Founder · your contact'), L('In Barcelona since 2007. With you from the first conversation to the end.')),
                                              (CHR, 'Christian Díaz', L('Architect'), L('Working as an architect in Barcelona since 2008.'))]):
        x = 64 + k * (S + 32) + 40 * k
        p = Image.open(f).convert('RGB').resize((S, S), Image.LANCZOS); im.paste(p, (x, py))
        yy = py + S + 18
        put(im, text_img(name, font(32, 800), BLUE), x, yy, 1, 0)
        put(im, text_img(role, font(23, 700), SAGE), x, yy + 44, 1, 0); yy += 80
        for ln in rp_wrap(line, font(22, 500), S): put(im, text_img(ln, font(22, 500), INK), x, yy, 1, 0); yy += 31
    y = 945
    for h, t in [('Your mortgage', 'Edgar Perales, mortgage broker since 2018, finds the mortgage that fits you.'),
                 ('Your purchase', 'Before you sign, we check the flat, the building and the papers.'),
                 ('Your building work', 'Christian tells you what a renovation costs, and runs the project after you buy.')]:
        put(im, text_img(L(h), font(24, 800), BLUE), 64, y, 1, 0)
        for ln in rp_wrap(L(t), font(23, 500), W - 400): put(im, text_img(ln, font(23, 500), INK), 330, y + 1, 1, 0); y += 32
        y += 12
    d.rectangle([0, H - 190, W, H], fill=BLUE)
    put(im, text_img(L('We work for the buyer only. We don’t sell or search for properties.'), font(25, 600), WHITE), 64, H - 160, 1, 0)
    put(im, text_img(L('Send us a DM  ·  bullokproperties.es'), font(27, 800), BLUE, (16, 8), MIST), 64, H - 90, 1, 0)
    lg = logo_img(250); put(im, lg, W - lg.width - 56, H - 98, 1, 0)
    return im

pages = [page_cover(), page_map()]
chunks = [order[0:24], order[24:47], order[47:]]
st = 0
for k, ch in enumerate(chunks):
    pages.append(page_table(ch, st, k + 1, 3)); st += len(ch)
pages.append(page_notes()); pages.append(page_about())
PDFN = {'en': 'BULLOK_Barcelona_Sold_Prices_Jan-Jun2026.pdf', 'es': 'BULLOK_Precios_de_venta_Barcelona_ene-jun2026.pdf', 'de': 'BULLOK_Verkaufspreise_Barcelona_Jan-Jun2026.pdf'}[LANG]
if LANG == 'en':
    for i, p in enumerate(pages, 1): p.save(f'{OUT}/BULLOK_Barcelona_Sold_Prices_{i}.jpg', quality=93)
pages[0].save(f'{OUT}/{PDFN}', save_all=True, append_images=pages[1:], resolution=150)
c = Image.new('RGB', (len(pages) * 310, 390), 'white')
for i, p in enumerate(pages): c.paste(p.resize((300, 375)), (i * 310, 5))
c.save(f'/home/claude/barrio/tmp/guide_contact_{LANG}.jpg'); print(len(price), 'barris; no data:', nodata, 'city', city)
