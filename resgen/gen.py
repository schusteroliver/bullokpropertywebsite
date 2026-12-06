# -*- coding: utf-8 -*-
"""Builds the Resources section (Guides, Cases, Blog) in EN / ES / DE into the website repo."""
import re, os, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from blog import ART
from arch import ARCH, CSS as ARCH_CSS

R = '/home/claude/schusteroliver/bullokpropertywebsite'
SITE = 'https://bullokproperties.es'
LANGS = ['en', 'es', 'de']
HOME = {'en': '/', 'es': '/es/', 'de': '/de/'}
SRC = {l: open(R + ('/index.html' if l == 'en' else f'/{l}/index.html'), encoding='utf-8').read() for l in LANGS}
DATE = {'en': '6 December 2026', 'es': '6 de diciembre de 2026', 'de': '6. Dezember 2026'}

def absol(s, l):
    s = s.replace('src="../assets/', 'src="/assets/').replace('src="assets/', 'src="/assets/')
    s = s.replace('href="../privacidad.html"', 'href="/privacidad.html"').replace('href="privacidad.html"', 'href="/privacidad.html"')
    s = s.replace('href="../aviso-legal.html"', 'href="/aviso-legal.html"').replace('href="aviso-legal.html"', 'href="/aviso-legal.html"')
    return re.sub(r'href="#([a-z0-9]+)"', lambda m: f'href="{HOME[l]}#{m.group(1)}"', s)

# ---------------------------------------------------------------- shared CSS
css = re.search(r'<style>(.*?)</style>', SRC['en'], re.S).group(1).replace('url(assets/', 'url(/assets/')
css += r'''
/* ---- resources section ---- */
.res main{padding-top:72px}
.phead{background:#111;color:#fff;padding:64px 0 56px}
.crumb{font-size:14px;color:#a9aeb3;margin:0 0 18px}
.crumb a{color:#a9aeb3;text-decoration:none}.crumb a:hover{color:#fff;text-decoration:underline;text-underline-offset:4px}
.phead h1{font-size:clamp(34px,4.4vw,58px);line-height:1.04;letter-spacing:-.03em;max-width:22ch}
.phead .lede{margin-top:18px;max-width:62ch;font-size:clamp(17px,1.4vw,19px);line-height:1.5;font-weight:300;color:#e4e6e8}
.phead .meta{margin-top:18px;font-size:14px;color:#a9aeb3}
.hubnav{display:flex;gap:28px;margin-top:28px;font-size:15px}.hubnav a{color:#fff;text-underline-offset:5px}
.hubsec{padding:72px 0 80px;border-bottom:1px solid var(--line)}
.hubsec:nth-of-type(even){background:var(--mist)}
.hubsec .sh{display:flex;justify-content:space-between;align-items:end;gap:32px;flex-wrap:wrap}
.hubsec .sh p{max-width:52ch;color:#33373b}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;margin-top:36px}
.card{display:flex;flex-direction:column;text-decoration:none;color:inherit;border-top:1px solid var(--ink);padding-top:18px}
.card .ph{aspect-ratio:4/3;overflow:hidden;background:var(--mist);margin-bottom:18px}
.card .ph img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.card:hover .ph img{transform:scale(1.03)}
.cards.g .ph{aspect-ratio:4/5}.cards.g .ph img{object-position:top}
.card .k{font-size:13px;color:var(--blue);font-weight:500;letter-spacing:.04em;text-transform:uppercase;margin-bottom:8px}
.card h3{font-size:22px;font-weight:400;line-height:1.22;letter-spacing:-.01em;margin-bottom:10px}
.card p{font-size:15px;color:#33373b}
.card:hover h3{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
/* article */
.art{padding-top:56px;padding-bottom:80px}
.prose{max-width:720px}
.prose>p,.prose li{font-size:18px;line-height:1.65}
.prose>p{margin:0 0 20px}
.prose h2{font-size:clamp(24px,2.4vw,32px);margin:48px 0 16px}
.prose ul,.prose ol{padding-left:22px;margin:0 0 24px}.prose ol.chk12{padding-left:30px}.prose ol.chk12 li::marker{color:var(--blue);font-weight:500}.prose li{margin-bottom:10px}
.prose figure{margin:32px 0}.prose figure img{width:100%;height:auto}
.prose figcaption,.small{font-size:14px;color:var(--muted);margin-top:10px}
.prose .note{background:var(--mist);padding:20px 24px;margin:32px 0;font-size:16px}
.dt{width:100%;border-collapse:collapse;margin:8px 0 6px;font-size:16px}
.dt th{text-align:left;font-weight:500;border-bottom:1px solid var(--ink);padding:10px 8px 10px 0}
.dt td,.dt th{color:var(--ink)}
.dt td{border-bottom:1px solid var(--line);padding:11px 8px 11px 0}
.dt td:nth-child(n+2),.dt th:nth-child(n+2){text-align:right}
.byline{display:flex;gap:14px;align-items:center;margin-bottom:32px;font-size:15px;color:var(--muted)}
.byline img{width:48px;height:48px;border-radius:50%;object-fit:cover}
.byline b{color:var(--ink);font-weight:500;display:block}
.heroimg{margin:0 0 36px}.heroimg img{width:100%;max-height:560px;object-fit:cover}
.sources{border-top:1px solid var(--line);margin-top:44px;padding-top:18px;font-size:14px;color:var(--muted)}
.sources b{color:var(--ink);font-weight:500}
.gbox{display:grid;grid-template-columns:120px 1fr;gap:22px;align-items:center;border:1px solid var(--line);padding:18px;margin:40px 0 0;text-decoration:none}
.gbox img{box-shadow:0 8px 24px rgba(17,17,17,.14)}
.gbox b{display:block;font-weight:500;font-size:18px;margin-bottom:4px}.gbox span{font-size:15px;color:#33373b}
.gbox:hover b{text-decoration:underline;text-underline-offset:4px}
/* guide page */
.gwrap{display:grid;grid-template-columns:5fr 7fr;gap:72px;padding:64px 0 80px;align-items:start}
.gwrap .cov img{width:100%;height:auto;box-shadow:0 30px 70px rgba(17,17,17,.2)}
.gwrap h2{margin-bottom:18px}
.gwrap ul{padding-left:22px;margin:0 0 24px}.gwrap li{font-size:17px;margin-bottom:10px}
.dl{display:flex;gap:16px;flex-wrap:wrap;margin:28px 0 12px}
.fileinfo{font-size:14px;color:var(--muted)}
/* case pages */
.res .casefile,.res .held,.res .own{padding-top:56px}
.caseh{font-size:clamp(30px,3.6vw,50px);line-height:1.06;letter-spacing:-.028em;font-weight:300}
.crumb.lt{color:var(--muted)}.crumb.lt a{color:var(--muted)}.crumb.lt a:hover{color:var(--ink)}
.more{padding:64px 0;border-top:1px solid var(--line)}
/* closing band */
.band{background:var(--blue);color:#fff;padding:64px 0}
.band .bw{display:flex;justify-content:space-between;gap:40px;align-items:center;flex-wrap:wrap}
.band h2{max-width:22ch}.band p{margin-top:12px;max-width:52ch;color:#e9eef1}
.band .acts{display:flex;gap:14px;flex-wrap:wrap}
@media(max-width:980px){.cards{grid-template-columns:1fr 1fr}.gwrap{grid-template-columns:1fr;gap:40px}.gwrap .cov{max-width:380px}}
@media(max-width:640px){.cards{grid-template-columns:1fr}.phead{padding:44px 0 40px}.gbox{grid-template-columns:84px 1fr}.prose>p,.prose li{font-size:17px}.hubnav{gap:20px}}
'''
css += ARCH_CSS
open(R + '/assets/res.css', 'w', encoding='utf-8').write(css)

# ---------------------------------------------------------------- UI strings
U = {
 'en': dict(nav=[('#stage', 'Your step'), ('#case', 'Real cases'), ('RES', 'Resources'), ('ARCH', ARCH['en']['nav']), ('#team', 'Who we are'), ('#services', 'Services and prices'), ('#faq', 'Questions')],
   contact='Contact us', hub='/resources/', hubname='Resources', guides='Guides', cases='Cases', blog='Blog', menu='Menu', guide='Guide', case='Case', article='Article',
   hubtitle='Learn before you buy.', hublede='Free guides to download, real cases from our work in Barcelona, and short articles on the questions buyers ask us.',
   gintro='Free PDFs. No sign-up, no email needed.', cintro='Real purchases we reviewed in Barcelona, shared with the clients’ permission.', bintro='Short answers to the questions we hear most.',
   band_h='Found a home? Tell us before you sign.', band_p='Send the listing and your date. We reply within one working day.', band_b='Send us the listing', wa='WhatsApp',
   by='Oliver Schuster', byrole='Founder, BULLOK Properties', src='Sources', dl='Download the PDF', free='Free · no sign-up', inside='What’s inside', more_c='More cases', more_b='More articles',
   readguide='Free guide', alsoin='Also in', hubdesc='Free guides, real cases and articles for people buying a home in Barcelona.', allres='All resources'),
 'es': dict(nav=[('#stage', 'Tu momento'), ('#case', 'Casos reales'), ('RES', 'Recursos'), ('ARCH', ARCH['es']['nav']), ('#team', 'Quiénes somos'), ('#services', 'Servicios y precios'), ('#faq', 'Preguntas')],
   contact='Contacto', hub='/es/recursos/', hubname='Recursos', guides='Guías', cases='Casos', blog='Blog', menu='Menú', guide='Guía', case='Caso', article='Artículo',
   hubtitle='Aprende antes de comprar.', hublede='Guías gratuitas para descargar, casos reales de nuestro trabajo en Barcelona y artículos breves sobre las preguntas que nos hacen los compradores.',
   gintro='PDF gratuitos. Sin registro y sin dejar tu email.', cintro='Compras reales que revisamos en Barcelona, compartidas con permiso de los clientes.', bintro='Respuestas breves a las preguntas que más oímos.',
   band_h='¿Has encontrado casa? Cuéntanoslo antes de firmar.', band_p='Envíanos el anuncio y tu fecha. Respondemos en un día laborable.', band_b='Envíanos el anuncio', wa='WhatsApp',
   by='Oliver Schuster', byrole='Fundador, BULLOK Properties', src='Fuentes', dl='Descargar el PDF', free='Gratis · sin registro', inside='Qué contiene', more_c='Más casos', more_b='Más artículos',
   readguide='Guía gratuita', alsoin='También en', hubdesc='Guías gratuitas, casos reales y artículos para quien compra vivienda en Barcelona.', allres='Todos los recursos'),
 'de': dict(nav=[('#stage', 'Ihr Schritt'), ('#case', 'Echte Fälle'), ('RES', 'Wissen'), ('ARCH', ARCH['de']['nav']), ('#team', 'Wer wir sind'), ('#services', 'Leistungen und Preise'), ('#faq', 'Fragen')],
   contact='Kontakt', hub='/de/wissen/', hubname='Wissen', guides='Ratgeber', cases='Fälle', blog='Blog', menu='Menü', guide='Ratgeber', case='Fall', article='Artikel',
   hubtitle='Erst verstehen, dann kaufen.', hublede='Kostenlose Ratgeber zum Herunterladen, echte Fälle aus unserer Arbeit in Barcelona und kurze Artikel zu den Fragen, die Käufer uns stellen.',
   gintro='Kostenlose PDFs. Ohne Anmeldung, ohne E-Mail.', cintro='Echte Käufe, die wir in Barcelona geprüft haben, mit Zustimmung der Kunden.', bintro='Kurze Antworten auf die Fragen, die wir am häufigsten hören.',
   band_h='Wohnung gefunden? Sprechen Sie mit uns, bevor Sie unterschreiben.', band_p='Schicken Sie uns das Inserat und Ihren Termin. Wir antworten innerhalb eines Werktags.', band_b='Inserat schicken', wa='WhatsApp',
   by='Oliver Schuster', byrole='Gründer, BULLOK Properties', src='Quellen', dl='PDF herunterladen', free='Kostenlos · ohne Anmeldung', inside='Was drinsteht', more_c='Weitere Fälle', more_b='Weitere Artikel',
   readguide='Kostenloser Ratgeber', alsoin='Auch auf', hubdesc='Kostenlose Ratgeber, echte Fälle und Artikel für alle, die in Barcelona eine Wohnung kaufen.', allres='Alle Inhalte'),
}

# ---------------------------------------------------------------- guides
GUIDES = {
 'prices': {
  'en': dict(slug='/guides/barcelona-sold-prices/', pdf='BULLOK_Barcelona_Sold_Prices_Jan-Jun2026.pdf', size='7 pages · PDF · 1.1 MB', img='guide-prices-en',
    title='What homes in Barcelona actually sell for', h1='What homes in Barcelona actually sell for: sold prices in every neighbourhood',
    desc='Free PDF: the sold price per m² in all 70 Barcelona neighbourhoods with data, January–June 2026, from Land Registry records. Map, full ranking and what €500,000 buys.',
    card='Sold price per m² in all 70 neighbourhoods with data, January–June 2026, with a map and what €500,000 buys in each.',
    lede='Not asking prices: what buyers actually paid, from Land Registry records, for every neighbourhood with enough sales.',
    items=['A map of Barcelona coloured by sold price per m²', 'All 70 neighbourhoods with data, most to least expensive, with the district and what €500,000 buys in built m²', 'How to read the numbers: sold versus asking prices, built versus usable m², why an average is not a valuation', 'The formula to turn your budget into square metres', 'Who we are'],
    note='Source: Generalitat de Catalunya, Housing Secretariat, from Land Registry data, published on Barcelona City Council’s open data portal (CC BY 4.0).'),
  'es': dict(slug='/es/guias/precios-de-venta-barcelona/', pdf='BULLOK_Precios_de_venta_Barcelona_ene-jun2026.pdf', size='7 páginas · PDF · 1,1 MB', img='guide-prices-es',
    title='Lo que se paga de verdad por una vivienda en Barcelona', h1='Lo que se paga de verdad por una vivienda en Barcelona: precios de venta en todos los barrios',
    desc='PDF gratuito: el precio de venta por m² en los 70 barrios de Barcelona con datos, enero–junio 2026, a partir del Registro de la Propiedad. Mapa, ranking completo y qué compras con 500.000 €.',
    card='Precio de venta por m² en los 70 barrios con datos, enero–junio 2026, con mapa y lo que compras con 500.000 € en cada uno.',
    lede='No son precios de anuncio: es lo que pagaron de verdad los compradores, según el Registro de la Propiedad, en cada barrio con suficientes ventas.',
    items=['Un mapa de Barcelona coloreado según el precio de venta por m²', 'Los 70 barrios con datos, del más caro al más barato, con su distrito y lo que compras con 500.000 € en m² construidos', 'Cómo leer las cifras: precio de venta frente a precio de anuncio, m² construidos frente a útiles, por qué una media no es una tasación', 'La fórmula para convertir tu presupuesto en metros cuadrados', 'Quiénes somos'],
    note='Fuente: Generalitat de Catalunya, Secretaría de Vivienda, a partir de datos del Registro de la Propiedad, publicado en el portal de datos abiertos del Ayuntamiento de Barcelona (CC BY 4.0).'),
  'de': dict(slug='/de/ratgeber/verkaufspreise-barcelona/', pdf='BULLOK_Verkaufspreise_Barcelona_Jan-Jun2026.pdf', size='7 Seiten · PDF · 1,1 MB', img='guide-prices-de',
    title='Was Wohnungen in Barcelona wirklich kosten', h1='Was Wohnungen in Barcelona wirklich kosten: Verkaufspreise in allen Vierteln',
    desc='Kostenloses PDF: der Verkaufspreis pro m² in allen 70 Vierteln Barcelonas mit Daten, Januar–Juni 2026, aus Grundbuchdaten. Karte, vollständige Rangliste und was 500.000 € kaufen.',
    card='Verkaufspreis pro m² in allen 70 Vierteln mit Daten, Januar–Juni 2026, mit Karte und was 500.000 € in jedem kaufen.',
    lede='Keine Angebotspreise: was Käufer laut Grundbuch tatsächlich bezahlt haben, für jedes Viertel mit genügend Verkäufen.',
    items=['Eine Karte Barcelonas, eingefärbt nach Verkaufspreis pro m²', 'Alle 70 Viertel mit Daten, vom teuersten zum günstigsten, mit Bezirk und dem, was 500.000 € an Baufläche kaufen', 'Wie man die Zahlen liest: Verkaufs- gegen Angebotspreis, Baufläche gegen Wohnfläche, warum ein Durchschnitt keine Bewertung ist', 'Die Formel, mit der Sie Ihr Budget in Quadratmeter umrechnen', 'Wer wir sind'],
    note='Quelle: Generalitat de Catalunya, Wohnungsbausekretariat, auf Basis von Grundbuchdaten, veröffentlicht im Open-Data-Portal der Stadt Barcelona (CC BY 4.0).'),
 },
 'offer': {
  'en': dict(slug='/guides/smart-purchase-offer/', pdf='BULLOK_Guide01_Smart_purchase_offer.pdf', size='5 pages · PDF · 1.3 MB', img='guide-offer-en',
    title='How to make a smart purchase offer', h1='How to make a smart purchase offer in Catalonia',
    desc='Free PDF: what an offer commits you to in Catalonia, how it differs from a reservation and the arras contract, which conditions protect you, and the legal sources.',
    card='What an offer commits you to, which conditions protect you, and how to stay attractive to the seller.',
    lede='Protect yourself without losing the home. What an offer commits you to in Catalonia, and how to write conditions that hold.',
    items=['Offer, reservation and arras contract: what each one is', 'What your offer should include', 'Conditional offers: vague conditions versus objective, bounded ones, with an illustrative example', 'Three ways to make an offer: competitive, balanced, conservative', 'The legal sources, with links to the official texts'],
    note='Informational and educational. It does not replace the legal review of an offer, reservation or deposit contract.'),
  'es': dict(slug='/es/guias/oferta-de-compra-inteligente/', pdf='BULLOK_Guia01_Oferta_de_compra_inteligente.pdf', size='5 páginas · PDF · 1,3 MB', img='guide-offer-es',
    title='Cómo presentar una oferta de compra inteligente', h1='Cómo presentar una oferta de compra inteligente en Cataluña',
    desc='PDF gratuito: a qué te compromete una oferta en Cataluña, en qué se diferencia de una reserva y de las arras, qué condiciones te protegen y las fuentes legales.',
    card='A qué te compromete una oferta, qué condiciones te protegen y cómo seguir siendo atractivo para el vendedor.',
    lede='Protégete sin perder la oportunidad. A qué te compromete una oferta en Cataluña y cómo redactar condiciones que sirvan.',
    items=['Oferta, reserva y contrato de arras: qué es cada uno', 'Qué debe incluir tu oferta', 'Ofertas condicionadas: condiciones vagas frente a condiciones objetivas y acotadas, con un ejemplo ilustrativo', 'Tres formas de ofertar: competitiva, equilibrada, conservadora', 'Las fuentes legales, con enlaces a los textos oficiales'],
    note='Documento informativo y educativo. No sustituye la revisión legal de una oferta, reserva o contrato de arras.'),
  'de': dict(slug='/de/ratgeber/kaufangebot/', pdf='BULLOK_Guide01_Smart_purchase_offer.pdf', size='5 Seiten · PDF · 1,3 MB · auf Englisch (auch auf Spanisch verfügbar)', img='guide-offer-en',
    title='Wie Sie ein kluges Kaufangebot machen', h1='Wie Sie in Katalonien ein kluges Kaufangebot machen',
    desc='Kostenloses PDF (Englisch): wozu Sie ein Angebot in Katalonien verpflichtet, wie es sich von Reservierung und Arras unterscheidet, welche Bedingungen Sie schützen.',
    card='Wozu ein Angebot Sie verpflichtet, welche Bedingungen Sie schützen und wie Sie für den Verkäufer attraktiv bleiben. Auf Englisch.',
    lede='Sich schützen, ohne die Wohnung zu verlieren. Wozu Sie ein Angebot in Katalonien verpflichtet und wie Bedingungen formuliert sein müssen, damit sie tragen. Der Ratgeber ist auf Englisch und Spanisch verfügbar.',
    items=['Angebot, Reservierung und Arras-Vertrag: was was ist', 'Was in Ihr Angebot gehört', 'Bedingte Angebote: vage gegen objektive, begrenzte Bedingungen, mit einem Beispiel', 'Drei Arten, ein Angebot zu machen: kompetitiv, ausgewogen, vorsichtig', 'Die Rechtsquellen, mit Links zu den amtlichen Texten'],
    note='Zur Information. Ersetzt nicht die rechtliche Prüfung eines Angebots, einer Reservierung oder eines Arras-Vertrags.'),
 },
}

# ---------------------------------------------------------------- cases (sections lifted from the live homepage)
CASES = {
 'codols': dict(sec='case', img='/assets/case/codols-dining.jpg',
   en=dict(slug='/cases/flat-with-the-questions-on-the-roof/', title='The flat was beautiful. The questions were on the roof.', desc='A flat from 1900 in Barcelona: the roof, the courtyards and a pending building inspection added up to €62,000–67,000 for the community. The couple decided not to make an offer.', card='Roof, courtyards and a pending building inspection: €62,000–67,000 for the community. The couple decided not to make an offer.'),
   es=dict(slug='/es/casos/piso-con-las-preguntas-en-el-tejado/', title=None, desc='Un piso de 1900 en Barcelona: tejado, patios e inspección técnica pendiente sumaban 62.000–67.000 € para la comunidad. La pareja decidió no hacer oferta.', card='Tejado, patios e ITE pendiente: 62.000–67.000 € para la comunidad. La pareja decidió no hacer oferta.'),
   de=dict(slug='/de/faelle/wohnung-mit-den-fragen-auf-dem-dach/', title=None, desc='Eine Wohnung von 1900 in Barcelona: Dach, Innenhöfe und eine ausstehende Gebäudeinspektion ergaben 62.000–67.000 € für die Gemeinschaft. Das Paar machte kein Angebot.', card='Dach, Innenhöfe und ausstehende ITE: 62.000–67.000 € für die Gemeinschaft. Das Paar machte kein Angebot.')),
 'granvia': dict(sec='case2', img='/assets/case/eixample-facade.jpg',
   en=dict(slug='/cases/renovated-flat-that-held-up/', title=None, desc='A fully renovated flat in a 1968 building in Barcelona: 22 minor deficiencies in the building inspection, a community already investing, fair contracts. Nothing stood in the way.', card='22 minor items in the building inspection, a community already investing, fair contracts. Nothing stood in the way.'),
   es=dict(slug='/es/casos/piso-reformado-que-supero-la-revision/', title=None, desc='Un piso reformado en un edificio de 1968 en Barcelona: 22 deficiencias leves en la ITE, una comunidad que ya invierte y contratos justos. Nada se interponía.', card='22 deficiencias leves en la ITE, una comunidad que ya invierte, contratos justos. Nada se interponía.'),
   de=dict(slug='/de/faelle/renovierte-wohnung-die-standhielt/', title=None, desc='Eine renovierte Wohnung in einem Gebäude von 1968 in Barcelona: 22 leichte Mängel in der ITE, eine Gemeinschaft, die schon investiert, faire Verträge. Nichts sprach dagegen.', card='22 leichte Mängel in der ITE, eine Gemeinschaft, die schon investiert, faire Verträge. Nichts sprach dagegen.')),
 'own': dict(sec='own', img='/assets/case/taulat-01.jpg',
   en=dict(slug='/cases/founders-own-flat/', title=None, desc='Oliver Schuster bought a flat in Poblenou that was sold with a terrace that is not in the land registry. The answers were in two documents nobody showed him.', card='Sold with a terrace that is not in the land registry. The answers were in two documents nobody showed him.'),
   es=dict(slug='/es/casos/el-piso-del-fundador/', title=None, desc='Oliver Schuster compró un piso en el Poblenou que se vendió con una terraza que no consta en el Registro. Las respuestas estaban en dos documentos que nadie le enseñó.', card='Vendido con una terraza que no consta en el Registro. Las respuestas estaban en dos documentos que nadie le enseñó.'),
   de=dict(slug='/de/faelle/die-wohnung-des-gruenders/', title=None, desc='Oliver Schuster kaufte in Poblenou eine Wohnung, die mit einer Terrasse verkauft wurde, die nicht im Grundbuch steht. Die Antworten standen in zwei Dokumenten, die ihm niemand zeigte.', card='Mit einer Terrasse verkauft, die nicht im Grundbuch steht. Die Antworten standen in zwei Dokumenten, die ihm niemand zeigte.')),
}
for k, c in CASES.items():
    for l in LANGS:
        sec = re.search(r'(<section class="[^"]*" id="%s">.*?</section>)' % c['sec'], SRC[l], re.S).group(1)
        c[l]['html'] = sec
        c[l]['title'] = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', sec, re.S).group(1)))
CAROUSEL = {l: re.search(r'(var photos=\[.*?show\(0\);)', SRC[l], re.S).group(1).replace("'../assets/case/'", "'/assets/case/'").replace("'assets/case/'", "'/assets/case/'") for l in LANGS}
FOOT = {l: absol(re.search(r'<footer>.*?</footer>', SRC[l], re.S).group(0), l).replace(' aria-current="true"', '') for l in LANGS}
WA = {l: re.search(r'<a class="wa".*?</a>', SRC[l], re.S).group(0) for l in LANGS}

ORG = {'@type': 'Organization', 'name': 'BULLOK Properties', 'legalName': 'Bullok Advisory, S.L.', 'url': SITE + '/', 'logo': SITE + '/assets/logo-primary.png', 'sameAs': ['https://www.linkedin.com/company/bullok-properties', 'https://maps.app.goo.gl/BDSJXt7GjRiEheQo6']}
HUB = {'en': '/resources/', 'es': '/es/recursos/', 'de': '/de/wissen/'}
def url_of(kind, key, l):
    if kind == 'hub': return HUB[l]
    if kind == 'guide': return GUIDES[key][l]['slug']
    if kind == 'case': return CASES[key][l]['slug']
    if kind == 'blog': return ART[key][l]['slug']
    if kind == 'arch': return ARCH[l]['slug']

def links(s, l):
    return re.sub(r'\{case:(\w+)\}', lambda m: CASES[m.group(1)][l]['slug'], s)

# ---------------------------------------------------------------- page shell
def page(l, kind, key, title, desc, body, og_img, jsonld=None, extra_js=''):
    u = U[l]; me = url_of(kind, key, l)
    alts = ''.join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{url_of(kind, key, x)}">\n' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{url_of(kind, key, "en")}">\n'
    def _href(h): return u['hub'] if h == 'RES' else ARCH[l]['slug'] if h == 'ARCH' else HOME[l] + h
    def _cur(h): return (h == 'ARCH' and kind == 'arch') or (h == 'RES' and kind != 'arch')
    nav = ''.join(f'<a{" class=\"sec\"" if h in ("#case", "ARCH", "#faq") else ""} href="{_href(h)}"{" aria-current=\"page\"" if _cur(h) else ""}>{t}</a>' for h, t in u['nav'])
    nav += f'<a class="navcontact" href="{HOME[l]}#contact">{u["contact"]}</a>'
    lang = ''.join(f'<a href="{url_of(kind, key, x)}" hreflang="{x}"{" aria-current=\"true\"" if x == l else ""}>{x.upper()}</a>' for x in LANGS)
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'BULLOK Properties', 'item': SITE + HOME[l]}, {'@type': 'ListItem', 'position': 2, 'name': u['hubname'], 'item': SITE + u['hub']}]
    if kind == 'arch':
        crumbs = [crumbs[0], {'@type': 'ListItem', 'position': 2, 'name': ARCH[l]['nav'], 'item': SITE + me}]
    elif kind != 'hub':
        crumbs.append({'@type': 'ListItem', 'position': 3, 'name': title, 'item': SITE + me})
    blocks = ([jsonld] if jsonld else []) + [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs}]
    ld = f'<script type="application/ld+json">{json.dumps(blocks, ensure_ascii=False)}</script>\n'
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | BULLOK</title>
<meta name="description" content="{html.escape(desc)}">
{alts}<link rel="canonical" href="{SITE}{me}">
<link rel="icon" type="image/png" href="/assets/icon.png">
<link rel="apple-touch-icon" href="/assets/icon.png">
<meta property="og:type" content="{'article' if kind in ('blog', 'case') else 'website'}">
<meta property="og:site_name" content="BULLOK Properties">
<meta property="og:locale" content="{dict(en='en_GB', es='es_ES', de='de_DE')[l]}">
<meta property="og:url" content="{SITE}{me}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{og_img}">
<link rel="preload" href="/assets/fonts/dm-sans-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/res.css">
{ld}</head>
<body class="res">
<header class="top solid" id="topbar"><div class="wrap bar">
  <a href="{HOME[l]}" aria-label="BULLOK Properties, home"><img src="/assets/logo-dark.png" alt="BULLOK Properties"></a>
  <nav aria-label="Main" id="mainnav">{nav}</nav>
  <span class="lang">{lang}</span>
  <button class="menu" type="button" aria-expanded="false" aria-controls="mainnav">{u['menu']}</button>
  <a class="btn onphoto" href="{HOME[l]}#contact">{u['contact']}</a>
</div></header>
<main>
{body}
<section class="band"><div class="wrap bw">
  <div><h2>{u['band_h']}</h2><p>{u['band_p']}</p></div>
  <div class="acts"><a class="btn onphoto" href="{HOME[l]}#contact">{u['band_b']}</a><a class="btn line" href="https://wa.me/34653170007">{u['wa']}</a></div>
</div></section>
</main>
{WA[l]}
{FOOT[l]}
<script>
(function(){{
  var mb=document.querySelector('.menu'),nv=document.getElementById('mainnav');
  mb.addEventListener('click',function(){{var o=nv.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false')}});
  {extra_js}
}})();
</script>
</body>
</html>
'''

def write(path, s):
    p = R + path + 'index.html'; os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s); return path

def crumb(l, kind, light=False):
    u = U[l]; sec = {'guide': (u['guides'], '#guides'), 'case': (u['cases'], '#cases'), 'blog': (u['blog'], '#blog')}[kind]
    return f'<p class="crumb{" lt" if light else ""}"><a href="{u["hub"]}">{u["hubname"]}</a> / <a href="{u["hub"]}{sec[1]}">{sec[0]}</a></p>'

def card(href, img, k, title, text):
    return f'<a class="card" href="{href}"><div class="ph"><img src="{img}" alt="" loading="lazy"></div><span class="k">{k}</span><h3>{html.escape(title)}</h3><p>{html.escape(text)}</p></a>'

ART_IMG_CAP = {'map': None, 'poblenou-street': {'en': 'Barcelona. Photo: Oliver Schuster.', 'es': 'Barcelona. Foto: Oliver Schuster.', 'de': 'Barcelona. Foto: Oliver Schuster.'}, 'bogatell-beach': None}
def art_img(key, l):
    i = ART[key]['img']; return f'/assets/res/map-{l}.jpg' if i == 'map' else f'/assets/res/{i}.jpg'

def g_cards(l, only=None):
    return ''.join(card(GUIDES[k][l]['slug'], f'/assets/res/{GUIDES[k][l]["img"]}.jpg', U[l]['guide'], GUIDES[k][l]['title'], GUIDES[k][l]['card']) for k in GUIDES if not only or k in only)
def c_cards(l, skip=None):
    return ''.join(card(CASES[k][l]['slug'], CASES[k]['img'], U[l]['case'], CASES[k][l]['title'], CASES[k][l]['card']) for k in CASES if k != skip)
def b_cards(l, skip=None):
    return ''.join(card(ART[k][l]['slug'], art_img(k, l), U[l]['article'], ART[k][l]['title'], ART[k][l]['card']) for k in ART if k != skip)

built = []
for l in LANGS:
    u = U[l]
    # ---- hub
    body = f'''<section class="phead"><div class="wrap">
  <h1>{u['hubtitle']}</h1><p class="lede">{u['hublede']}</p>
  <p class="hubnav"><a href="#guides">{u['guides']}</a><a href="#cases">{u['cases']}</a><a href="#blog">{u['blog']}</a></p>
</div></section>
<section class="hubsec" id="guides"><div class="wrap"><div class="sh"><h2>{u['guides']}</h2><p>{u['gintro']}</p></div><div class="cards g">{g_cards(l)}</div></div></section>
<section class="hubsec" id="cases"><div class="wrap"><div class="sh"><h2>{u['cases']}</h2><p>{u['cintro']}</p></div><div class="cards">{c_cards(l)}</div></div></section>
<section class="hubsec" id="blog"><div class="wrap"><div class="sh"><h2>{u['blog']}</h2><p>{u['bintro']}</p></div><div class="cards">{b_cards(l)}</div></div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': u['hubtitle'], 'url': SITE + HUB[l], 'inLanguage': l, 'publisher': ORG}
    built.append(write(HUB[l], page(l, 'hub', None, f"{u['guides']}, {u['cases'].lower()} & blog" if l == 'en' else (f"Guías, casos y blog" if l == 'es' else 'Ratgeber, Fälle und Blog'), u['hubdesc'], body, '/assets/res/map-en.jpg', ld)))

    # ---- guides
    for k, g in GUIDES.items():
        d = g[l]
        other = [(x, GUIDES[k][x]) for x in LANGS if x != l and GUIDES[k][x]['pdf'] != d['pdf']]
        alt = ''
        if other:
            alt = f'<p class="fileinfo">{u["alsoin"]}: ' + ' · '.join(f'<a class="textlink" href="/downloads/{o["pdf"]}" hreflang="{x}">{dict(en="English", es="Español", de="Deutsch")[x]} (PDF)</a>' for x, o in other) + '</p>'
        if l == 'de' and k == 'offer':
            alt = f'<p class="fileinfo">Auch auf: <a class="textlink" href="/downloads/{GUIDES[k]["es"]["pdf"]}" hreflang="es">Spanisch (PDF)</a></p>'
        body = f'''<section class="phead"><div class="wrap">{crumb(l, 'guide')}<h1>{html.escape(d['h1'])}</h1><p class="lede">{d['lede']}</p></div></section>
<div class="wrap gwrap">
  <a class="cov" href="/downloads/{d['pdf']}"><img src="/assets/res/{d['img']}.jpg" alt="{html.escape(d['title'])}, cover" width="792" height="990"></a>
  <div>
    <h2>{u['inside']}</h2>
    <ul>{''.join(f'<li>{html.escape(i)}</li>' for i in d['items'])}</ul>
    <div class="dl"><a class="btn" href="/downloads/{d['pdf']}" download>{u['dl']}</a></div>
    <p class="fileinfo">{d['size']} · {u['free']}</p>
    {alt}
    <p class="small" style="margin-top:28px">{d['note']}</p>
  </div>
</div>
<section class="more"><div class="wrap"><h2>{u['more_b']}</h2><div class="cards">{b_cards(l)}</div></div></section>'''
        ld = {'@context': 'https://schema.org', '@type': 'DigitalDocument', 'name': d['title'], 'description': d['desc'], 'url': SITE + d['slug'], 'inLanguage': l, 'encodingFormat': 'application/pdf', 'isAccessibleForFree': True, 'publisher': ORG}
        built.append(write(d['slug'], page(l, 'guide', k, d['title'], d['desc'], body, f'/assets/res/{d["img"]}.jpg', ld)))

    # ---- cases
    for k, c in CASES.items():
        d = c[l]; sec = absol(d['html'], l)
        sec = sec.replace('<h2>', '<h1 class="caseh">', 1).replace('</h2>', '</h1>', 1)
        sec = sec.replace('<div class="wrap">', '<div class="wrap">' + crumb(l, "case", light=k != "own"), 1)
        body = sec + f'<section class="more"><div class="wrap"><h2>{u["more_c"]}</h2><div class="cards">{c_cards(l, skip=k)}</div></div></section>'
        ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['title'], 'description': d['desc'], 'url': SITE + d['slug'], 'inLanguage': l, 'datePublished': '2026-12-06', 'author': {'@type': 'Person', 'name': 'Oliver Schuster'}, 'publisher': ORG, 'image': SITE + c['img']}
        js = CAROUSEL[l] + "document.querySelector('.car-btn.prev').addEventListener('click',function(){show(ci-1)});document.querySelector('.car-btn.next').addEventListener('click',function(){show(ci+1)});document.getElementById('car').addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(ci-1);if(e.key==='ArrowRight')show(ci+1)});" if k == 'own' else ''
        built.append(write(d['slug'], page(l, 'case', k, d['title'], d['desc'], body, c['img'], ld, js)))

    # ---- blog
    for k, a in ART.items():
        d = a[l]; img = art_img(k, l)
        g = GUIDES[d['guide']][l]
        cap = ART_IMG_CAP.get(a['img'])
        hero = '' if a['img'] in ('map', 'bogatell-beach') else f'<figure class="heroimg"><img src="{img}" alt="" width="1000" height="1507"><figcaption class="small">{cap[l]}</figcaption></figure>' if cap else ''
        body = f'''<section class="phead"><div class="wrap">{crumb(l, 'blog')}<h1>{html.escape(d['title'])}</h1><p class="lede">{html.escape(d['desc'])}</p></div></section>
<article class="wrap art"><div class="prose">
  <div class="byline"><img src="/assets/founder.jpg" alt=""><div><b>{u['by']}</b>{u['byrole']} · {DATE[l]}</div></div>
  {links(d['body'], l)}
  <a class="gbox" href="{g['slug']}"><img src="/assets/res/{g['img']}.jpg" alt=""><div><b>{u['readguide']}: {html.escape(g['title'])}</b><span>{html.escape(g['card'])}</span></div></a>
  <div class="sources"><b>{u['src']}:</b> {d['sources']}</div>
</div></article>
<section class="more"><div class="wrap"><h2>{u['more_b']}</h2><div class="cards">{b_cards(l, skip=k)}</div></div></section>'''
        ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': d['title'], 'description': d['desc'], 'url': SITE + d['slug'], 'inLanguage': l, 'datePublished': a['date'], 'author': {'@type': 'Person', 'name': 'Oliver Schuster', 'url': 'https://www.linkedin.com/in/oliver-schuster-mba-2686642/'}, 'publisher': ORG, 'image': SITE + img}
        built.append(write(d['slug'], page(l, 'blog', k, d['title'], d['desc'], body, img, ld)))


# ---------------------------------------------------------------- architecture page
for l in LANGS:
    a = ARCH[l]
    body = f"""<section class="phead"><div class="wrap archhead">
  <div><h1>{a['h1']}</h1><p class="lede">{a['lede']}</p><p class="hubnav"><a href="#buyers">{a['nav1']}</a><a href="#communities">{a['nav2']}</a></p></div>
  <figure><img src="/assets/christian.jpg" alt="Christian Díaz Ruiz" width="800" height="800"><figcaption class="cap"><b>{a['who']}</b>{a['role']}</figcaption></figure>
</div></section>
<div class="wrap svcgrid" id="buyers">
  <div><h2>{a['g1']}</h2><p class="sub">{a['g1p']}</p><ul>{''.join(f'<li>{x}</li>' for x in a['s1'])}</ul></div>
  <div><h2>{a['g2']}</h2><p class="sub">{a['g2p']}</p><ul>{''.join(f'<li>{x}</li>' for x in a['s2'])}</ul></div>
</div>
<section class="howto"><div class="wrap"><h2>{a['how']}</h2><ol>{''.join(f'<li>{x}</li>' for x in a['how_p'])}</ol></div></section>
<section class="mgr" id="communities"><div class="wrap mg">
  <div><h2>{a['g3']}</h2><p class="sub">{a['g3p']}</p><p>{a['g3c']}</p><p style="margin-top:20px"><a class="btn" href="{HOME[l]}#contact">{a['g3b']}</a></p></div>
  <ul>{''.join(f'<li>{x}</li>' for x in a['s3'])}</ul>
</div></section>
<div class="wrap archnote"><p>{a['note']}</p><p class="buy"><b>{a['more']}</b>{a['more_p']} <a class="textlink" href="{HOME[l]}#services">{a['more_l']}</a></p></div>"""
    ld = {'@context': 'https://schema.org', '@type': 'Service', 'name': a['title'], 'description': a['desc'], 'url': SITE + a['slug'], 'areaServed': 'Barcelona', 'inLanguage': l,
          'provider': {'@type': 'Person', 'name': 'Christian Díaz Ruiz', 'jobTitle': 'Arquitecto Técnico e Ingeniero de Edificación'}, 'broker': ORG}
    pg = page(l, 'arch', None, a['title'], a['desc'], body, '/assets/christian.jpg', ld)
    pg = pg.replace(U[l]['band_p'], a['band_p']).replace(U[l]['band_h'], a['band_h']).replace('>' + U[l]['band_b'] + '<', '>' + a['band_b'] + '<')
    built.append(write(a['slug'], pg))

# section index addresses that would otherwise 404 (/guides/, /cases/, /blog/ …) → hub anchors
for l, pairs in {'en': [('/guides/', 'guides'), ('/cases/', 'cases'), ('/blog/', 'blog')], 'es': [('/es/guias/', 'guides'), ('/es/casos/', 'cases'), ('/es/blog/', 'blog')], 'de': [('/de/ratgeber/', 'guides'), ('/de/faelle/', 'cases'), ('/de/blog/', 'blog')]}.items():
    for p, a in pairs:
        write(p, f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{HUB[l]}"><meta http-equiv="refresh" content="0;url={HUB[l]}#{a}"><title>BULLOK</title></head><body><a href="{HUB[l]}#{a}">{HUB[l]}</a></body></html>\n')

json.dump(built, open(os.path.dirname(__file__) + '/built.json', 'w'), indent=1)
print(len(built), 'pages'); print('\n'.join(built))

# ---------------------------------------------------------------- sitemap (homepages + all resource pages)
groups = [('hub', None), ('arch', None)] + [('guide', k) for k in GUIDES] + [('case', k) for k in CASES] + [('blog', k) for k in ART]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
def entry(loc, alts, mod):
    out = [f'  <url>', f'    <loc>{SITE}{loc}</loc>', f'    <lastmod>{mod}</lastmod>']
    out += [f'    <xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{alts[x]}"/>' for x in LANGS]
    out += [f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}"/>', '  </url>']
    return out
for x in LANGS: sm += entry(HOME[x], HOME, '2026-12-06')
for kind, key in groups:
    alts = {x: url_of(kind, key, x) for x in LANGS}
    for x in LANGS: sm += entry(alts[x], alts, '2026-12-06')
sm.append('</urlset>')
open(R + '/sitemap.xml', 'w', encoding='utf-8').write('\n'.join(sm) + '\n')
print('sitemap', sum(1 for s in sm if s.strip() == '<url>'), 'urls')
