# -*- coding: utf-8 -*-
"""Blog articles, EN / ES / DE. Facts only from: Generalitat sold-price data (Jan–Jun 2026),
Guide 01 legal sources (Civil Code of Catalonia), the approved cases on the site, the EP02 script."""

SRC_PRICES = {
 'en': 'Generalitat de Catalunya, Housing Secretariat, from Land Registry data (Col·legi de Registradors): average price per built m² of registered home sales, January–June 2026, published on <a href="https://opendata-ajuntament.barcelona.cat/" rel="noopener">Barcelona City Council’s open data portal</a> (CC BY 4.0). No figure is published for Baró de Viver, Can Peguera and La Clota (too few sales).',
 'es': 'Generalitat de Catalunya, Secretaría de Vivienda, a partir de datos del Registro de la Propiedad (Colegio de Registradores): precio medio por m² construido de las compraventas de vivienda inscritas, enero–junio 2026, publicado en el <a href="https://opendata-ajuntament.barcelona.cat/" rel="noopener">portal de datos abiertos del Ayuntamiento de Barcelona</a> (CC BY 4.0). No se publica cifra para Baró de Viver, Can Peguera y La Clota (muy pocas ventas).',
 'de': 'Generalitat de Catalunya, Wohnungsbausekretariat, auf Basis von Grundbuchdaten (Colegio de Registradores): Durchschnittspreis pro m² Baufläche der eingetragenen Wohnungsverkäufe, Januar–Juni 2026, veröffentlicht im <a href="https://opendata-ajuntament.barcelona.cat/" rel="noopener">Open-Data-Portal der Stadt Barcelona</a> (CC BY 4.0). Für Baró de Viver, Can Peguera und La Clota gibt es keine Angabe (zu wenige Verkäufe).',
}
BOE = '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-2017-2466" rel="noopener">Law 3/2017, Book Six of the Civil Code of Catalonia (BOE)</a>'
BOE_ES = '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-2017-2466" rel="noopener">Ley 3/2017, libro sexto del Código civil de Cataluña (BOE)</a>'
BOE_DE = '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-2017-2466" rel="noopener">Gesetz 3/2017, Sechstes Buch des katalanischen Zivilgesetzbuchs (BOE, spanischer Text)</a>'
PARK = 'https://barcelona.cat/en/que-pots-fer-a-bcn/parcs-i-jardins/parc-de-diagonal-mar-99085102712'

def table500(lang):
    rows = [("Les Tres Torres", 7866, 64), ("La Dreta de l'Eixample", 7105, 70), ("El Poblenou", 6317, 79), ("La Vila de Gràcia", 5831, 86), ("El Barri Gòtic", 4837, 103), ("Ciutat Meridiana", 2296, 218)]
    h = {'en': ('Neighbourhood', 'Sold price per m²', '€500,000 buys'), 'es': ('Barrio', 'Precio de venta por m²', 'Con 500.000 €'), 'de': ('Viertel', 'Verkaufspreis pro m²', '500.000 € ergeben')}[lang]
    f = (lambda v: f'€{v:,}') if lang == 'en' else (lambda v: f'{v:,} €'.replace(',', '.'))
    t = f'<table class="dt"><thead><tr><th>{h[0]}</th><th>{h[1]}</th><th>{h[2]}</th></tr></thead><tbody>'
    for n, p, m in rows: t += f'<tr><td>{n}</td><td>{f(p)}</td><td>{m} m²</td></tr>'
    return t + '</tbody></table>'

ART = {}

# ------------------------------------------------------------------ 1 · sold vs asking prices
ART['prices'] = {
 'img': 'map', 'date': '2026-12-06',
 'en': dict(slug='/blog/sold-vs-asking-prices-barcelona/',
  title='Sold price or asking price? What homes in Barcelona really cost',
  desc='Homes in Barcelona sold for an average of €5,143 per built m² in January–June 2026. The range by neighbourhood, from Land Registry data, and how to use it.',
  card='The average was €5,143 per m² in the first half of 2026. Behind it: a range from €2,296 to €7,866.',
  body=f'''
<p>When you search for a flat, the price you see is the asking price: what the seller hopes to get. What buyers actually paid is recorded later, when the sale is registered. The Government of Catalonia publishes those registered prices, neighbourhood by neighbourhood. They are the most honest starting point we know.</p>
<h2>The city average: €5,143 per m²</h2>
<p>In January–June 2026, homes in Barcelona sold for an average of €5,143 per built square metre. Behind that one number is a city of very different markets.</p>
<figure><img src="/assets/res/map-en.jpg" alt="Map of Barcelona's neighbourhoods coloured by sold price per square metre, darker where prices are higher" width="1080" height="810"><figcaption>Sold price per built m² by neighbourhood, January–June 2026. Darker means more expensive.</figcaption></figure>
<h2>From €2,296 to €7,866</h2>
<ul>
<li><b>Most expensive:</b> Les Tres Torres €7,866 per m², Pedralbes €7,725, Sarrià €7,647.</li>
<li><b>Least expensive:</b> Ciutat Meridiana €2,296 per m², Vallbona €2,396, Torre Baró €2,425.</li>
</ul>
<p>The most expensive neighbourhood costs more than three times as much per square metre as the least expensive. And 46 of the 70 neighbourhoods with data sit below the city average.</p>
<h2>What €500,000 buys</h2>
<p>Divide your budget by the sold price per m², and you get the size of home it buys at an average price:</p>
{table500('en')}
<p class="small">Built m², rounded. The full list of 70 neighbourhoods is in the free guide below.</p>
<h2>Four things to keep in mind</h2>
<ul>
<li><b>Built m² are not usable m².</b> Built area includes walls and a share of the common areas. The space you live in is smaller.</li>
<li><b>An average is not a valuation.</b> Floor, light, lift, condition and the building itself move each flat's price up or down.</li>
<li><b>Small neighbourhoods move a lot.</b> Where only a few homes sold, one sale can shift the average.</li>
<li><b>Listings are usually higher.</b> Judge an asking price against what homes nearby actually sold for, not against other listings.</li>
</ul>
<p>Once you have found a specific flat, the average is only the start. What the building needs, what the community of owners is planning and what the documents say can change what that flat is worth to you. That is what we check.</p>
''',
  sources=SRC_PRICES['en'], guide='prices'),
 'es': dict(slug='/es/blog/precio-de-venta-vs-precio-de-anuncio/',
  title='¿Precio de venta o precio de anuncio? Lo que cuesta de verdad una vivienda en Barcelona',
  desc='En enero–junio de 2026 las viviendas de Barcelona se vendieron a una media de 5.143 € por m² construido. El abanico por barrios, con datos del Registro, y cómo usarlo.',
  card='La media fue de 5.143 € por m² en el primer semestre de 2026. Detrás: un abanico de 2.296 € a 7.866 €.',
  body=f'''
<p>Cuando buscas piso, el precio que ves es el precio de anuncio: lo que el vendedor espera conseguir. Lo que los compradores pagaron de verdad queda registrado después, cuando la venta se inscribe. La Generalitat publica esos precios registrados, barrio a barrio. Es el punto de partida más honesto que conocemos.</p>
<h2>La media de la ciudad: 5.143 € por m²</h2>
<p>En enero–junio de 2026, las viviendas de Barcelona se vendieron a una media de 5.143 € por metro cuadrado construido. Detrás de esa cifra hay una ciudad con mercados muy distintos.</p>
<figure><img src="/assets/res/map-es.jpg" alt="Mapa de los barrios de Barcelona coloreados según el precio de venta por metro cuadrado, más oscuros donde los precios son más altos" width="1080" height="810"><figcaption>Precio de venta por m² construido por barrio, enero–junio 2026. Más oscuro, más caro.</figcaption></figure>
<h2>De 2.296 € a 7.866 €</h2>
<ul>
<li><b>Los más caros:</b> Les Tres Torres 7.866 € por m², Pedralbes 7.725 €, Sarrià 7.647 €.</li>
<li><b>Los más baratos:</b> Ciutat Meridiana 2.296 € por m², Vallbona 2.396 €, Torre Baró 2.425 €.</li>
</ul>
<p>El barrio más caro cuesta más del triple por metro cuadrado que el más barato. Y 46 de los 70 barrios con datos están por debajo de la media de la ciudad.</p>
<h2>Qué compras con 500.000 €</h2>
<p>Divide tu presupuesto entre el precio de venta por m² y obtienes el tamaño de vivienda que compra a precio medio:</p>
{table500('es')}
<p class="small">m² construidos, redondeados. La lista completa de los 70 barrios está en la guía gratuita de abajo.</p>
<h2>Cuatro cosas a tener en cuenta</h2>
<ul>
<li><b>m² construidos no son m² útiles.</b> La superficie construida incluye muros y una parte de las zonas comunes. El espacio en el que vives es menor.</li>
<li><b>Una media no es una tasación.</b> La planta, la luz, el ascensor, el estado y el propio edificio suben o bajan el precio de cada piso.</li>
<li><b>Los barrios pequeños se mueven mucho.</b> Donde se vendieron pocas viviendas, una sola venta puede mover la media.</li>
<li><b>Los anuncios suelen ser más altos.</b> Compara un precio de anuncio con lo que se vendió de verdad cerca, no con otros anuncios.</li>
</ul>
<p>Cuando ya has encontrado un piso concreto, la media es solo el principio. Lo que necesita el edificio, lo que planea la comunidad de propietarios y lo que dicen los documentos pueden cambiar lo que ese piso vale para ti. Eso es lo que revisamos.</p>
''',
  sources=SRC_PRICES['es'], guide='prices'),
 'de': dict(slug='/de/blog/verkaufspreis-vs-angebotspreis/',
  title='Verkaufspreis oder Angebotspreis? Was Wohnungen in Barcelona wirklich kosten',
  desc='Wohnungen in Barcelona wurden im Januar–Juni 2026 im Schnitt für 5.143 € pro m² Baufläche verkauft. Die Spanne nach Vierteln, aus Grundbuchdaten, und wie man sie nutzt.',
  card='Der Durchschnitt lag im ersten Halbjahr 2026 bei 5.143 € pro m². Dahinter: eine Spanne von 2.296 € bis 7.866 €.',
  body=f'''
<p>Wer eine Wohnung sucht, sieht den Angebotspreis: das, was der Verkäufer erzielen möchte. Was Käufer tatsächlich bezahlt haben, wird später festgehalten, wenn der Verkauf eingetragen wird. Die katalanische Regierung veröffentlicht diese eingetragenen Preise Viertel für Viertel. Sie sind der ehrlichste Ausgangspunkt, den wir kennen.</p>
<h2>Der Durchschnitt der Stadt: 5.143 € pro m²</h2>
<p>Im Januar–Juni 2026 wurden Wohnungen in Barcelona im Schnitt für 5.143 € pro Quadratmeter Baufläche verkauft. Hinter dieser einen Zahl steht eine Stadt mit sehr unterschiedlichen Märkten.</p>
<figure><img src="/assets/res/map-de.jpg" alt="Karte der Viertel Barcelonas, eingefärbt nach Verkaufspreis pro Quadratmeter, dunkler wo die Preise höher sind" width="1080" height="810"><figcaption>Verkaufspreis pro m² Baufläche nach Viertel, Januar–Juni 2026. Dunkler heißt teurer.</figcaption></figure>
<h2>Von 2.296 € bis 7.866 €</h2>
<ul>
<li><b>Am teuersten:</b> Les Tres Torres 7.866 € pro m², Pedralbes 7.725 €, Sarrià 7.647 €.</li>
<li><b>Am günstigsten:</b> Ciutat Meridiana 2.296 € pro m², Vallbona 2.396 €, Torre Baró 2.425 €.</li>
</ul>
<p>Das teuerste Viertel kostet pro Quadratmeter mehr als dreimal so viel wie das günstigste. Und 46 der 70 Viertel mit Daten liegen unter dem Durchschnitt der Stadt.</p>
<h2>Was 500.000 € kaufen</h2>
<p>Teilen Sie Ihr Budget durch den Verkaufspreis pro m², und Sie erhalten die Wohnungsgröße, die es zum Durchschnittspreis kauft:</p>
{table500('de')}
<p class="small">Baufläche, gerundet. Die vollständige Liste der 70 Viertel steht im kostenlosen Ratgeber unten.</p>
<h2>Vier Dinge, die Sie im Kopf behalten sollten</h2>
<ul>
<li><b>Baufläche ist nicht Wohnfläche.</b> Die Baufläche enthält Wände und einen Anteil der Gemeinschaftsflächen. Der Raum, in dem Sie wohnen, ist kleiner.</li>
<li><b>Ein Durchschnitt ist keine Bewertung.</b> Etage, Licht, Aufzug, Zustand und das Gebäude selbst verschieben den Preis jeder Wohnung nach oben oder unten.</li>
<li><b>Kleine Viertel schwanken stark.</b> Wo nur wenige Wohnungen verkauft wurden, kann ein einziger Verkauf den Durchschnitt verschieben.</li>
<li><b>Inserate liegen meist höher.</b> Vergleichen Sie einen Angebotspreis mit dem, wofür in der Nähe tatsächlich verkauft wurde, nicht mit anderen Inseraten.</li>
</ul>
<p>Sobald Sie eine bestimmte Wohnung gefunden haben, ist der Durchschnitt nur der Anfang. Was das Gebäude braucht, was die Eigentümergemeinschaft plant und was in den Unterlagen steht, kann verändern, was diese Wohnung für Sie wert ist. Genau das prüfen wir.</p>
''',
  sources=SRC_PRICES['de'], guide='prices'),
}

# ------------------------------------------------------------------ 2 · arras contract
ART['arras'] = {
 'img': 'poblenou-street', 'date': '2026-12-06',
 'en': dict(slug='/blog/arras-contract-explained/',
  title='The arras contract in Barcelona: what you sign, and when',
  desc='What the contrato de arras is, how it differs from an offer and a reservation, what Catalan law says about your deposit and a refused mortgage, and what to check before you sign.',
  card='The signature that commits you usually comes weeks before the notary. What it is, and what Catalan law says about your deposit.',
  body=f'''
<p>In most second-hand purchases in Barcelona, the signature that commits you is not the deed at the notary. It comes weeks earlier: the <em>contrato de arras</em>, the private deposit contract between buyer and seller.</p>
<h2>What the arras contract is</h2>
<p>It fixes the price and the deadline for the deed, and you pay a deposit with it, often 10% of the price. What happens to that deposit if either side pulls out depends on how the contract is written.</p>
<h2>Offer, reservation and arras are not the same</h2>
<ul>
<li><b>The offer</b> is your proposal: price, payment, deadlines and conditions. An offer accepted in writing may already be an agreement with effects for both sides.</li>
<li><b>The reservation</b> (<em>reserva</em> or <em>señal</em>) is money paid to take the home off the market, often to the agency. Who holds it and when it is returned must be in writing.</li>
<li><b>The arras contract</b> is the private contract before the deed that fixes the price, the deadlines and what happens if one side pulls out.</li>
</ul>
<h2>What Catalan law says about your deposit</h2>
<p>Under the Civil Code of Catalonia, money handed over is treated by default as a confirmatory deposit (<em>arras confirmatorias</em>): a payment on account of the price. The kind that lets either side walk away, the buyer by losing the deposit and the seller by returning double (<em>arras penitenciales</em>), applies only if the contract says so expressly (article 621-8).</p>
<p>If the contract says part of the price will be paid with a mortgage and the bank refuses it, the buyer may withdraw and recover what was paid, provided the refusal is documented within the agreed period and is not the buyer's own fault (article 621-49). The parties can agree to exclude this rule, so check that the document you sign does not.</p>
<p>We have seen exactly that. In one of our cases, the agency's standard offer form gave up the buyer's right to withdraw if the mortgage was refused, unless a box was marked. <a class="textlink" href="{{case:codols}}">Read the case</a></p>
<h2>What to check before you sign</h2>
<ul>
<li><b>The land registry extract</b> (<em>nota simple</em>): who owns the home, what charges sit on it, and whether it describes what you were shown.</li>
<li><b>The home and the building:</b> their condition, and the building's technical inspection (<em>ITE</em>).</li>
<li><b>The community of owners:</b> the latest minutes and accounts, planned works and extra levies (<em>derramas</em>).</li>
<li><b>The contract itself:</b> the amount of the deposit, who holds it, the deadlines, and what happens if the mortgage is refused or a problem appears.</li>
</ul>
<h2>If you have already paid a reservation</h2>
<p>It is not necessarily too late. The time before the arras is the time to check the home, the building and the contract.</p>
<p class="note">This article is general information, not legal advice. Every contract has to be read on its own terms by a qualified professional.</p>
''',
  sources=BOE + ', articles 621-8 and 621-49, consolidated text.', guide='offer'),
 'es': dict(slug='/es/blog/contrato-de-arras-explicado/',
  title='El contrato de arras en Barcelona: qué firmas y cuándo',
  desc='Qué es el contrato de arras, en qué se diferencia de una oferta y una reserva, qué dice el derecho catalán sobre tu señal y la hipoteca denegada, y qué revisar antes de firmar.',
  card='La firma que te compromete suele llegar semanas antes del notario. Qué es, y qué dice el derecho catalán sobre tu señal.',
  body=f'''
<p>En la mayoría de compras de segunda mano en Barcelona, la firma que te compromete no es la escritura ante notario. Llega semanas antes: el <em>contrato de arras</em>, el contrato privado entre comprador y vendedor.</p>
<h2>Qué es el contrato de arras</h2>
<p>Fija el precio y el plazo para la escritura, y con él pagas una señal, a menudo el 10% del precio. Lo que pasa con esa señal si una de las partes se echa atrás depende de cómo esté redactado el contrato.</p>
<h2>Oferta, reserva y arras no son lo mismo</h2>
<ul>
<li><b>La oferta</b> es tu propuesta: precio, forma de pago, plazos y condiciones. Una oferta aceptada por escrito puede ser ya un acuerdo con efectos para ambas partes.</li>
<li><b>La reserva</b> (o <em>señal</em>) es dinero que se paga para retirar la vivienda del mercado, a menudo a la agencia. Quién la guarda y cuándo se devuelve debe constar por escrito.</li>
<li><b>El contrato de arras</b> es el contrato privado previo a la escritura que fija el precio, los plazos y qué pasa si una parte se retira.</li>
</ul>
<h2>Qué dice el derecho catalán sobre tu señal</h2>
<p>Según el Código civil de Cataluña, el dinero entregado se considera por defecto arras confirmatorias: un pago a cuenta del precio. Las que permiten a cualquiera de las partes desistir, el comprador perdiendo la señal y el vendedor devolviéndola doblada (<em>arras penitenciales</em>), solo se aplican si el contrato lo dice expresamente (artículo 621-8).</p>
<p>Si el contrato prevé que parte del precio se pague con una hipoteca y el banco la deniega, el comprador puede desistir y recuperar lo pagado, siempre que la denegación se acredite dentro del plazo pactado y no se deba a su propia culpa (artículo 621-49). Las partes pueden pactar excluir esta regla, así que comprueba que el documento que firmas no lo haga.</p>
<p>Lo hemos visto. En uno de nuestros casos, el formulario de oferta estándar de la agencia renunciaba al derecho del comprador a desistir si se denegaba la hipoteca, salvo que se marcara una casilla. <a class="textlink" href="{{case:codols}}">Leer el caso</a></p>
<h2>Qué revisar antes de firmar</h2>
<ul>
<li><b>La nota simple</b> del Registro: quién es el propietario, qué cargas tiene la vivienda y si describe lo que te enseñaron.</li>
<li><b>La vivienda y el edificio:</b> su estado y la inspección técnica del edificio (<em>ITE</em>).</li>
<li><b>La comunidad de propietarios:</b> las últimas actas y cuentas, las obras previstas y las derramas.</li>
<li><b>El propio contrato:</b> el importe de la señal, quién la guarda, los plazos y qué pasa si se deniega la hipoteca o aparece un problema.</li>
</ul>
<h2>Si ya has pagado una reserva</h2>
<p>No es necesariamente tarde. El tiempo antes de las arras es el momento de revisar la vivienda, el edificio y el contrato.</p>
<p class="note">Este artículo es información general, no asesoramiento jurídico. Cada contrato debe leerlo, en sus propios términos, un profesional cualificado.</p>
''',
  sources=BOE_ES + ', artículos 621-8 y 621-49, texto consolidado.', guide='offer'),
 'de': dict(slug='/de/blog/arras-vertrag-erklaert/',
  title='Der Arras-Vertrag in Barcelona: was Sie unterschreiben, und wann',
  desc='Was der contrato de arras ist, wie er sich von Angebot und Reservierung unterscheidet, was das katalanische Recht zur Anzahlung und zur abgelehnten Hypothek sagt, und was Sie vor der Unterschrift prüfen sollten.',
  card='Die Unterschrift, die Sie bindet, kommt meist Wochen vor dem Notar. Was sie bedeutet, und was das katalanische Recht zu Ihrer Anzahlung sagt.',
  body=f'''
<p>Bei den meisten Käufen von Bestandswohnungen in Barcelona ist die Unterschrift, die Sie bindet, nicht die beim Notar. Sie kommt Wochen früher: der <em>contrato de arras</em>, der private Anzahlungsvertrag zwischen Käufer und Verkäufer.</p>
<h2>Was der Arras-Vertrag ist</h2>
<p>Er legt den Preis und die Frist für die notarielle Urkunde fest, und Sie leisten mit ihm eine Anzahlung, oft 10 % des Preises. Was mit dieser Anzahlung geschieht, wenn eine Seite zurücktritt, hängt davon ab, wie der Vertrag formuliert ist.</p>
<h2>Angebot, Reservierung und Arras sind nicht dasselbe</h2>
<ul>
<li><b>Das Angebot</b> ist Ihr Vorschlag: Preis, Zahlung, Fristen und Bedingungen. Ein schriftlich angenommenes Angebot kann bereits eine Vereinbarung mit Wirkung für beide Seiten sein.</li>
<li><b>Die Reservierung</b> (<em>reserva</em> oder <em>señal</em>) ist Geld, das gezahlt wird, um die Wohnung vom Markt zu nehmen, oft an die Agentur. Wer es verwahrt und wann es zurückgezahlt wird, muss schriftlich festgehalten sein.</li>
<li><b>Der Arras-Vertrag</b> ist der private Vertrag vor der Urkunde, der Preis, Fristen und die Folgen eines Rücktritts festlegt.</li>
</ul>
<h2>Was das katalanische Recht zu Ihrer Anzahlung sagt</h2>
<p>Nach dem katalanischen Zivilgesetzbuch gilt übergebenes Geld im Zweifel als bestätigende Anzahlung (<em>arras confirmatorias</em>): eine Zahlung auf den Kaufpreis. Die Art, die beiden Seiten den Rücktritt erlaubt, dem Käufer durch Verlust der Anzahlung und dem Verkäufer durch Rückzahlung des doppelten Betrags (<em>arras penitenciales</em>), gilt nur, wenn der Vertrag dies ausdrücklich vorsieht (Artikel 621-8).</p>
<p>Sieht der Vertrag vor, dass ein Teil des Preises mit einer Hypothek bezahlt wird, und lehnt die Bank sie ab, kann der Käufer zurücktreten und das Gezahlte zurückverlangen, sofern die Ablehnung innerhalb der vereinbarten Frist nachgewiesen wird und nicht auf sein eigenes Verschulden zurückgeht (Artikel 621-49). Die Parteien können diese Regel vertraglich ausschließen. Prüfen Sie also, dass Ihr Dokument das nicht tut.</p>
<p>Genau das haben wir erlebt. In einem unserer Fälle verzichtete das Standard-Angebotsformular der Agentur auf das Rücktrittsrecht des Käufers bei abgelehnter Hypothek, außer ein Kästchen war angekreuzt. <a class="textlink" href="{{case:codols}}">Zum Fall</a></p>
<h2>Was Sie vor der Unterschrift prüfen sollten</h2>
<ul>
<li><b>Der Grundbuchauszug</b> (<em>nota simple</em>): wem die Wohnung gehört, welche Lasten darauf liegen und ob er beschreibt, was Ihnen gezeigt wurde.</li>
<li><b>Wohnung und Gebäude:</b> ihr Zustand und die technische Gebäudeinspektion (<em>ITE</em>).</li>
<li><b>Die Eigentümergemeinschaft:</b> die letzten Protokolle und Abrechnungen, geplante Arbeiten und Sonderumlagen (<em>derramas</em>).</li>
<li><b>Der Vertrag selbst:</b> die Höhe der Anzahlung, wer sie verwahrt, die Fristen und was geschieht, wenn die Hypothek abgelehnt wird oder ein Problem auftaucht.</li>
</ul>
<h2>Wenn Sie schon eine Reservierung bezahlt haben</h2>
<p>Es ist nicht unbedingt zu spät. Die Zeit vor den Arras ist die Zeit, Wohnung, Gebäude und Vertrag zu prüfen.</p>
<p class="note">Dieser Artikel ist eine allgemeine Information, keine Rechtsberatung. Jeder Vertrag muss für sich von einer qualifizierten Fachperson gelesen werden.</p>
''',
  sources=BOE_DE + ', Artikel 621-8 und 621-49, konsolidierte Fassung.', guide='offer'),
}

# ------------------------------------------------------------------ 3 · Sant Martí by the sea
def sm_fig(img, cap, alt, w=1400, h=929):
    return f'<figure><img src="/assets/res/{img}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

ART['santmarti'] = {
 'img': 'bogatell-beach', 'date': '2026-12-06', 'author': True,
 'en': dict(slug='/blog/sant-marti-poblenou-vila-olimpica-diagonal-mar/',
  title='Living by the sea in Barcelona: Poblenou, Vila Olímpica or Diagonal Mar?',
  desc='Three neighbourhoods of Sant Martí, all close to the beach and each very different. What they feel like for a family, the catch in each, and what homes actually sell for.',
  card='Three neighbourhoods by the beach, three very different lives. What each feels like for a family, and the catch in each.',
  body=f'''
<p>If you want to live by the sea in Barcelona with your family, the district of Sant Martí has three very different answers: Poblenou, Vila Olímpica and Diagonal Mar. All three are close to the beach. Each one feels completely different.</p>
{sm_fig('bogatell-beach', 'Bogatell beach, Poblenou. My own photo.', 'Wide sandy beach with a promenade and a lifeguard hut under a blue sky', 1400, 933)}
<h2>Poblenou: the village by the sea</h2>
<p>To me, the most "neighbourhood" of the three. The Rambla, terraces, family restaurants, and neighbours who know each other. For children: Bogatell beach, and next door the big Parc del Centre del Poblenou, with play areas.</p>
<p><b>The catch:</b> if you want an international school, plan the school run.</p>
<p><b>Sold price, January–June 2026:</b> €6,317 per m².</p>
{sm_fig('poblenou-hostal', 'Poblenou. My own photo.', 'Street corner in Poblenou with a painted Hostal Poblenou sign on a brick wall')}
<h2>Vila Olímpica: built for 1992</h2>
<p>Built for the 1992 Olympic Games. Wide streets, lots of green, and the beach right in front of you. Parks like Parc de Carles I, with play areas.</p>
<p><b>The catch:</b> fewer local shops, and some noise near the port at night.</p>
<p><b>Sold price, January–June 2026:</b> €6,013 per m².</p>
{sm_fig('vila-olimpica', 'Vila Olímpica. My own photo.', 'Two tall towers at Vila Olímpica behind palm trees')}
<h2>Diagonal Mar: the new Barcelona</h2>
<p>The newest of the three. Modern buildings, many with a pool, garden and concierge. And Parc de Diagonal Mar, with a lake and giant slides.</p>
<p><b>The catch:</b> it feels less like a neighbourhood, and community fees can be high. Community fees (<em>cuota de comunidad</em>) are the monthly charges every owner pays for the building's shared costs; a pool, garden and concierge make them higher. Check them before you buy.</p>
<p><b>Sold price, January–June 2026:</b> €6,722 per m².</p>
{sm_fig('diagonal-mar', 'Diagonal Mar. My own photo.', 'Glass residential towers in Diagonal Mar with palm trees in front')}
<h2>In one line each</h2>
<p>Poblenou for village life. Vila Olímpica for space and green. Diagonal Mar for comfort.</p>
<p>Tell us how your family lives, and we will tell you which neighbourhood to look at first.</p>
''',
  sources=SRC_PRICES['en'].split(' No figure')[0] + f' Park facilities: Barcelona City Council park pages (for example <a href="{PARK}" rel="noopener">Parc de Diagonal Mar</a>). Parc del Centre del Poblenou is officially in the neighbouring Provençals del Poblenou. The views on each neighbourhood are mine.', guide='prices'),
 'es': dict(slug='/es/blog/sant-marti-poblenou-vila-olimpica-diagonal-mar/',
  title='Vivir junto al mar en Barcelona: ¿Poblenou, Vila Olímpica o Diagonal Mar?',
  desc='Tres barrios de Sant Martí, todos cerca de la playa y muy distintos entre sí. Cómo se vive en cada uno en familia, el inconveniente de cada uno y a qué precio se venden las viviendas.',
  card='Tres barrios junto a la playa, tres vidas muy distintas. Cómo se vive en cada uno en familia, y el inconveniente de cada uno.',
  body=f'''
<p>Si quieres vivir junto al mar en Barcelona con tu familia, el distrito de Sant Martí tiene tres respuestas muy distintas: Poblenou, Vila Olímpica y Diagonal Mar. Los tres están cerca de la playa. Cada uno se vive de forma completamente diferente.</p>
{sm_fig('bogatell-beach', 'Playa del Bogatell, Poblenou. Foto propia.', 'Playa amplia de arena con paseo y caseta de socorrista bajo un cielo azul', 1400, 933)}
<h2>Poblenou: el pueblo junto al mar</h2>
<p>Para mí, el más «de barrio» de los tres. La Rambla, terrazas, restaurantes familiares y vecinos que se conocen. Para los niños: la playa del Bogatell y, justo al lado, el gran Parc del Centre del Poblenou, con zonas de juego.</p>
<p><b>El inconveniente:</b> si quieres un colegio internacional, planifica el trayecto al cole.</p>
<p><b>Precio de venta, enero–junio 2026:</b> 6.317 € por m².</p>
{sm_fig('poblenou-hostal', 'Poblenou. Foto propia.', 'Esquina del Poblenou con un rótulo pintado de Hostal Poblenou en una pared de ladrillo')}
<h2>Vila Olímpica: construida para el 92</h2>
<p>Construida para los Juegos Olímpicos de 1992. Calles anchas, mucho verde y la playa justo delante. Parques como el Parc de Carles I, con zonas de juego.</p>
<p><b>El inconveniente:</b> menos comercio de barrio y algo de ruido cerca del puerto por la noche.</p>
<p><b>Precio de venta, enero–junio 2026:</b> 6.013 € por m².</p>
{sm_fig('vila-olimpica', 'Vila Olímpica. Foto propia.', 'Dos torres altas de la Vila Olímpica detrás de unas palmeras')}
<h2>Diagonal Mar: la Barcelona nueva</h2>
<p>El más nuevo de los tres. Edificios modernos, muchos con piscina, jardín y conserje. Y el Parc de Diagonal Mar, con lago y toboganes gigantes.</p>
<p><b>El inconveniente:</b> se siente menos como un barrio y las cuotas de comunidad pueden ser altas. La cuota de comunidad es lo que cada propietario paga al mes por los gastos comunes del edificio; piscina, jardín y conserje la encarecen. Compruébala antes de comprar.</p>
<p><b>Precio de venta, enero–junio 2026:</b> 6.722 € por m².</p>
{sm_fig('diagonal-mar', 'Diagonal Mar. Foto propia.', 'Torres residenciales de cristal en Diagonal Mar con palmeras delante')}
<h2>En una línea cada uno</h2>
<p>Poblenou para la vida de pueblo. Vila Olímpica para el espacio y el verde. Diagonal Mar para la comodidad.</p>
<p>Cuéntanos cómo vive tu familia y te diremos en qué barrio mirar primero.</p>
''',
  sources=SRC_PRICES['es'].split(' No se publica')[0] + f' Equipamientos de los parques: páginas de parques del Ayuntamiento de Barcelona (por ejemplo, <a href="{PARK}" rel="noopener">Parc de Diagonal Mar</a>). El Parc del Centre del Poblenou está oficialmente en el barrio vecino de Provençals del Poblenou. Las opiniones sobre cada barrio son mías.', guide='prices'),
 'de': dict(slug='/de/blog/sant-marti-poblenou-vila-olimpica-diagonal-mar/',
  title='Am Meer wohnen in Barcelona: Poblenou, Vila Olímpica oder Diagonal Mar?',
  desc='Drei Viertel in Sant Martí, alle nah am Strand und jedes ganz anders. Wie es sich dort als Familie lebt, der Haken bei jedem und wofür Wohnungen tatsächlich verkauft werden.',
  card='Drei Viertel am Strand, drei sehr verschiedene Leben. Wie es sich in jedem als Familie lebt, und der Haken bei jedem.',
  body=f'''
<p>Wer in Barcelona mit seiner Familie am Meer wohnen möchte, findet im Bezirk Sant Martí drei sehr unterschiedliche Antworten: Poblenou, Vila Olímpica und Diagonal Mar. Alle drei liegen nah am Strand. Jedes fühlt sich ganz anders an.</p>
{sm_fig('bogatell-beach', 'Strand Bogatell, Poblenou. Eigenes Foto.', 'Breiter Sandstrand mit Promenade und Rettungsschwimmerhäuschen unter blauem Himmel', 1400, 933)}
<h2>Poblenou: das Dorf am Meer</h2>
<p>Für mich das „Kiez-artigste“ der drei. Die Rambla, Terrassen, Familienrestaurants und Nachbarn, die sich kennen. Für Kinder: der Strand Bogatell und gleich nebenan der große Parc del Centre del Poblenou mit Spielplätzen.</p>
<p><b>Der Haken:</b> Wenn Sie eine internationale Schule wollen, planen Sie den Schulweg ein.</p>
<p><b>Verkaufspreis, Januar–Juni 2026:</b> 6.317 € pro m².</p>
{sm_fig('poblenou-hostal', 'Poblenou. Eigenes Foto.', 'Straßenecke in Poblenou mit einem gemalten Schriftzug Hostal Poblenou an einer Backsteinwand')}
<h2>Vila Olímpica: gebaut für 1992</h2>
<p>Gebaut für die Olympischen Spiele 1992. Breite Straßen, viel Grün und der Strand direkt vor der Tür. Parks wie der Parc de Carles I mit Spielplätzen.</p>
<p><b>Der Haken:</b> weniger Geschäfte im Viertel und nachts etwas Lärm in Hafennähe.</p>
<p><b>Verkaufspreis, Januar–Juni 2026:</b> 6.013 € pro m².</p>
{sm_fig('vila-olimpica', 'Vila Olímpica. Eigenes Foto.', 'Zwei hohe Türme der Vila Olímpica hinter Palmen')}
<h2>Diagonal Mar: das neue Barcelona</h2>
<p>Das neueste der drei. Moderne Gebäude, viele mit Pool, Garten und Concierge. Und der Parc de Diagonal Mar mit See und Riesenrutschen.</p>
<p><b>Der Haken:</b> Es fühlt sich weniger wie ein Viertel an, und das Hausgeld kann hoch sein. Das Hausgeld (<em>cuota de comunidad</em>) ist der monatliche Beitrag jedes Eigentümers zu den gemeinsamen Kosten des Gebäudes; Pool, Garten und Concierge machen es teurer. Prüfen Sie es vor dem Kauf.</p>
<p><b>Verkaufspreis, Januar–Juni 2026:</b> 6.722 € pro m².</p>
{sm_fig('diagonal-mar', 'Diagonal Mar. Eigenes Foto.', 'Wohntürme aus Glas in Diagonal Mar mit Palmen davor')}
<h2>In einem Satz</h2>
<p>Poblenou für das Dorfleben. Vila Olímpica für Platz und Grün. Diagonal Mar für Komfort.</p>
<p>Erzählen Sie uns, wie Ihre Familie lebt, und wir sagen Ihnen, welches Viertel Sie sich zuerst ansehen sollten.</p>
''',
  sources=SRC_PRICES['de'].split(' Für Baró')[0] + f' Ausstattung der Parks: Parkseiten der Stadt Barcelona (zum Beispiel <a href="{PARK}" rel="noopener">Parc de Diagonal Mar</a>). Der Parc del Centre del Poblenou liegt offiziell im Nachbarviertel Provençals del Poblenou. Die Einschätzungen zu den Vierteln sind meine eigenen.', guide='prices'),
}

# ------------------------------------------------------------------ 4 · 12 checks before the arras (from the published carousel, 30 Nov 2026)
CHECKS = {
 'en': [('What you are signing', [('The seller', 'Is the person signing the registered owner, and are all the owners signing?'), ('The offer you already made', 'Did you sign a purchase offer? Was it accepted, and does it already bind you?'), ('The type of arras', 'Does the contract expressly allow withdrawal? What happens to the deposit on each side?')]),
        ('What the papers say', [('Land Registry extract', 'A current nota simple. Who owns the flat, and which mortgages or charges sit on it?'), ('Registry, cadastre and reality', 'Do the surface, the rooms and the terrace match in all three?'), ('Certificates', 'A valid occupancy certificate (cédula de habitabilidad) and energy certificate.')]),
        ('The building around the flat', [('Building inspection (ITE)', 'Has the building passed? Is work pending? Have a technician look at the flat too.'), ('The owners’ community', 'Recent minutes, debts, the statutes, and extra charges already voted (derramas).'), ('Past renovations', 'Were they done with permits, and do they comply with planning rules?')]),
        ('The terms that protect you', [('What you receive', 'Free of tenants and occupants? What stays in the flat?'), ('Financing and review conditions', 'If the mortgage is refused or a check fails, is the full deposit returned? In writing.'), ('Where the deposit sits', 'Who holds it, when is it released, and what are the dates and extensions?')])],
 'es': [('Lo que vas a firmar', [('El vendedor', '¿Quien firma es el propietario registral? ¿Firman todos los propietarios?'), ('La oferta que ya hiciste', '¿Firmaste una oferta de compra? ¿Se aceptó? ¿Te vincula ya?'), ('El tipo de arras', '¿El contrato permite expresamente desistir? ¿Qué pasa con la señal en cada lado?')]),
        ('Lo que dicen los papeles', [('Nota simple', 'Una nota simple actual. ¿Quién es el propietario y qué hipotecas o cargas tiene el piso?'), ('Registro, Catastro y realidad', '¿Coinciden la superficie, las estancias y la terraza en los tres?'), ('Certificados', 'Cédula de habitabilidad vigente y certificado energético.')]),
        ('El edificio alrededor del piso', [('Inspección técnica (ITE)', '¿Ha pasado el edificio la ITE? ¿Hay obras pendientes? Que un técnico vea también el piso.'), ('La comunidad de propietarios', 'Actas recientes, deudas, estatutos y derramas ya aprobadas.'), ('Reformas anteriores', '¿Se hicieron con licencia y cumplen la normativa urbanística?')]),
        ('Las condiciones que te protegen', [('Qué recibes', '¿Libre de inquilinos y ocupantes? ¿Qué se queda en el piso?'), ('Condiciones de financiación y de revisión', 'Si se deniega la hipoteca o falla una comprobación, ¿se devuelve toda la señal? Por escrito.'), ('Dónde está la señal', '¿Quién la guarda, cuándo se libera y cuáles son las fechas y prórrogas?')])],
 'de': [('Was Sie unterschreiben', [('Der Verkäufer', 'Ist die unterschreibende Person der eingetragene Eigentümer, und unterschreiben alle Eigentümer?'), ('Das Angebot, das Sie schon gemacht haben', 'Haben Sie ein Kaufangebot unterschrieben? Wurde es angenommen, und bindet es Sie bereits?'), ('Die Art der Arras', 'Erlaubt der Vertrag ausdrücklich den Rücktritt? Was geschieht mit der Anzahlung auf jeder Seite?')]),
        ('Was in den Unterlagen steht', [('Grundbuchauszug', 'Eine aktuelle nota simple. Wem gehört die Wohnung, und welche Hypotheken oder Lasten liegen darauf?'), ('Grundbuch, Kataster und Wirklichkeit', 'Stimmen Fläche, Zimmer und Terrasse in allen dreien überein?'), ('Bescheinigungen', 'Eine gültige Bewohnbarkeitsbescheinigung (cédula de habitabilidad) und ein Energieausweis.')]),
        ('Das Gebäude um die Wohnung', [('Gebäudeinspektion (ITE)', 'Hat das Gebäude sie bestanden? Stehen Arbeiten aus? Lassen Sie auch die Wohnung von einer Fachperson ansehen.'), ('Die Eigentümergemeinschaft', 'Aktuelle Protokolle, Schulden, die Satzung und bereits beschlossene Sonderumlagen (derramas).'), ('Frühere Renovierungen', 'Wurden sie mit Genehmigung durchgeführt, und entsprechen sie dem Baurecht?')]),
        ('Die Bedingungen, die Sie schützen', [('Was Sie bekommen', 'Frei von Mietern und Bewohnern? Was bleibt in der Wohnung?'), ('Finanzierungs- und Prüfvorbehalte', 'Wird die volle Anzahlung zurückgezahlt, wenn die Hypothek abgelehnt wird oder eine Prüfung scheitert? Schriftlich.'), ('Wo die Anzahlung liegt', 'Wer verwahrt sie, wann wird sie freigegeben, und welche Fristen und Verlängerungen gelten?')])],
}
def checks_html(l):
    out, n = '', 0
    for g, items in CHECKS[l]:
        out += f'<h2>{g}</h2><ol start="{n + 1}" class="chk12">'
        for t, q in items:
            n += 1; out += f'<li><b>{t}.</b> {q}</li>'
        out += '</ol>'
    return out

ART['checklist'] = {
 'img': 'arras-checklist', 'date': '2026-12-06',
 'en': dict(slug='/blog/checklist-before-signing-arras-barcelona/',
  title='12 checks before you sign the arras contract in Barcelona',
  desc='A checklist for buyers in Barcelona and Catalonia: the seller, the type of arras, the land registry, the building inspection (ITE), the community of owners, and the terms that protect your deposit.',
  card='The seller, the papers, the building and the terms that protect your deposit, in four groups of three.',
  body=f'''
<p><b>The short answer:</b> before you sign the arras, check who is selling, what kind of arras you are signing, what the land registry and the certificates say, the state of the building and its community of owners, and the terms that protect your deposit. Twelve checks, in four groups.</p>
<p>Before the arras, you can still ask for anything. After it, you are negotiating from inside a contract. And in Catalonia, a deposit only lets you walk away if the contract says so expressly. So the checks come first.</p>
{checks_html('en')}
<p>Each check is a question worth asking before your money moves. Some you can answer yourself from the documents. Others need a technical architect, or a lawyer to read the contract.</p>
<p>Why the type of arras matters so much, and what Catalan law says about a refused mortgage: <a class="textlink" href="/blog/arras-contract-explained/">The arras contract in Barcelona: what you sign, and when</a>.</p>
<p class="note">General information, not legal advice. Every contract has to be read on its own terms by a qualified professional.</p>
''',
  sources=BOE + ', articles 621-8 and 621-49.', guide='offer'),
 'es': dict(slug='/es/blog/checklist-antes-de-firmar-arras-barcelona/',
  title='12 comprobaciones antes de firmar el contrato de arras en Barcelona',
  desc='Una checklist para compradores en Barcelona y Cataluña: el vendedor, el tipo de arras, la nota simple, la ITE, la comunidad de propietarios y las condiciones que protegen tu señal.',
  card='El vendedor, los papeles, el edificio y las condiciones que protegen tu señal, en cuatro grupos de tres.',
  body=f'''
<p><b>La respuesta corta:</b> antes de firmar las arras, comprueba quién vende, qué tipo de arras firmas, qué dicen la nota simple y los certificados, el estado del edificio y de su comunidad de propietarios, y las condiciones que protegen tu señal. Doce comprobaciones, en cuatro grupos.</p>
<p>Antes de las arras todavía puedes pedirlo todo. Después, negocias desde dentro de un contrato. Y en Cataluña, una señal solo te permite echarte atrás si el contrato lo dice expresamente. Por eso las comprobaciones van primero.</p>
{checks_html('es')}
<p>Cada comprobación es una pregunta que vale la pena hacer antes de que se mueva tu dinero. Algunas las puedes responder tú con los documentos. Otras necesitan un arquitecto técnico o un abogado que lea el contrato.</p>
<p>Por qué importa tanto el tipo de arras y qué dice el derecho catalán si se deniega la hipoteca: <a class="textlink" href="/es/blog/contrato-de-arras-explicado/">El contrato de arras en Barcelona: qué firmas y cuándo</a>.</p>
<p class="note">Información general, no asesoramiento jurídico. Cada contrato debe leerlo, en sus propios términos, un profesional cualificado.</p>
''',
  sources=BOE_ES + ', artículos 621-8 y 621-49.', guide='offer'),
 'de': dict(slug='/de/blog/checkliste-vor-dem-arras-vertrag-barcelona/',
  title='12 Prüfpunkte vor der Unterschrift unter den Arras-Vertrag in Barcelona',
  desc='Eine Checkliste für Käufer in Barcelona und Katalonien: der Verkäufer, die Art der Arras, der Grundbuchauszug, die Gebäudeinspektion (ITE), die Eigentümergemeinschaft und die Bedingungen, die Ihre Anzahlung schützen.',
  card='Der Verkäufer, die Unterlagen, das Gebäude und die Bedingungen, die Ihre Anzahlung schützen, in vier Gruppen zu je drei.',
  body=f'''
<p><b>Die kurze Antwort:</b> Prüfen Sie vor den Arras, wer verkauft, welche Art von Arras Sie unterschreiben, was Grundbuchauszug und Bescheinigungen sagen, wie es um das Gebäude und seine Eigentümergemeinschaft steht und welche Bedingungen Ihre Anzahlung schützen. Zwölf Prüfpunkte in vier Gruppen.</p>
<p>Vor den Arras können Sie noch alles verlangen. Danach verhandeln Sie aus einem Vertrag heraus. Und in Katalonien erlaubt eine Anzahlung den Rücktritt nur, wenn der Vertrag das ausdrücklich vorsieht. Deshalb kommen die Prüfungen zuerst.</p>
{checks_html('de')}
<p>Jeder Prüfpunkt ist eine Frage, die sich lohnt, bevor Ihr Geld fließt. Manche können Sie selbst anhand der Unterlagen beantworten. Andere brauchen einen Bausachverständigen oder einen Anwalt, der den Vertrag liest.</p>
<p>Warum die Art der Arras so wichtig ist und was das katalanische Recht bei einer abgelehnten Hypothek sagt: <a class="textlink" href="/de/blog/arras-vertrag-erklaert/">Der Arras-Vertrag in Barcelona: was Sie unterschreiben, und wann</a>.</p>
<p class="note">Allgemeine Information, keine Rechtsberatung. Jeder Vertrag muss für sich von einer qualifizierten Fachperson gelesen werden.</p>
''',
  sources=BOE_DE + ', Artikel 621-8 und 621-49.', guide='offer'),
}

# ------------------------------------------------------------------ 5 · home inspection in Barcelona (from the live homepage wording)
ART['inspection'] = {
 'img': 'inspection-lintel', 'date': '2026-12-06',
 'en': dict(slug='/blog/home-inspection-barcelona/',
  title='Home inspection in Barcelona: what it covers, and what it does not',
  desc='What a home inspection by a technical architect looks at in a Barcelona flat and its building, what an inspection alone does not cover, when to do it, and what it costs with BULLOK.',
  card='What a technical architect looks at in the flat and the building, what an inspection alone misses, and when to do it.',
  body='''
<p><b>The short answer:</b> a home inspection (in Spanish, <em>inspección de vivienda</em>) is a visit by a technical architect who looks at the flat and the building: structure, damp, installations, and what a renovation would have to deal with. In Barcelona, where most buyers purchase a flat in an older building, the building and its community of owners matter as much as the flat. Do it before you make an offer, pay a reservation or sign the arras contract.</p>
<h2>What the inspection looks at</h2>
<ul>
<li><b>The flat:</b> structure, damp, installations, and what a renovation would have to deal with.</li>
<li><b>The building:</b> its condition, its technical building inspection (<em>ITE</em>), and the parts a viewing does not show, such as the roof and the inner courtyards.</li>
</ul>
<h2>What an inspection alone does not cover</h2>
<p>A flat is also a building, a community of owners and a set of contracts. An inspection does not tell you:</p>
<ul>
<li>what the land registry extract (<em>nota simple</em>) says about ownership and charges, and whether it matches what you were shown;</li>
<li>which works and extra levies (<em>derramas</em>) the community has agreed or is discussing;</li>
<li>what the offer, the reservation and the arras contract commit you to.</li>
</ul>
<p>That is why our INSPECT service combines the home inspection with a full review of the documents and a review of the contracts by an independent practising lawyer, and ends with one conclusion.</p>
<h2>A real example</h2>
<p>In one flat we reviewed in Barcelona, our technical architect went up to the shared roof and into the inner courtyards: peeling waterproofing, render coming away from the walls, decaying timber lintels. His indicative estimate for the community was €62,000–67,000, and the building's inspection was still pending. None of it was visible on a viewing. <a class="textlink" href="{case:codols}">Read the case</a></p>
<h2>When to do it, and how long it takes</h2>
<p>Before the first signature that commits you. With BULLOK you receive the dossier within 48 hours of us having all the documents and making the visit, with drafts on the way so urgent findings do not wait. Tell us your date first: we say what can be done in the time you have.</p>
<h2>What it costs with BULLOK</h2>
<p>INSPECT costs €2,474, VAT included, as a fixed fee: the home inspection and technical report, the full document review, the lawyer's contract review, a diagnosis of each material risk and a conclusion. No commission and no success fee. <a class="textlink" href="/#services">Compare the three levels</a></p>
<h2>What an inspection cannot do</h2>
<p>No inspection can guarantee that a property has no problems. We report what the documents and the inspection show, say where information is missing, and leave open what cannot be checked.</p>
<p>In BULLOK's INSPECT and ADVISE services, the inspection is done by Christian Díaz Ruiz, technical architect (CAATEEB no. 12310), who signs the technical report.</p>
''',
  sources='The services, timing and prices described here are those published on <a href="/#services">bullokproperties.es</a>. The example is our own case, shared with the clients’ permission.', guide='offer'),
 'es': dict(slug='/es/blog/inspeccion-de-vivienda-barcelona/',
  title='Inspección de vivienda en Barcelona: qué cubre y qué no',
  desc='Qué revisa un arquitecto técnico en una inspección de vivienda en Barcelona, en el piso y en el edificio, qué no cubre una inspección sola, cuándo hacerla y cuánto cuesta con BULLOK.',
  card='Qué mira un arquitecto técnico en el piso y en el edificio, qué se le escapa a una inspección sola y cuándo hacerla.',
  body='''
<p><b>La respuesta corta:</b> una inspección de vivienda es una visita de un arquitecto técnico que revisa el piso y el edificio: estructura, humedades, instalaciones y lo que una reforma tendría que resolver. En Barcelona, donde la mayoría compra un piso en un edificio antiguo, el edificio y su comunidad de propietarios importan tanto como el piso. Hazla antes de presentar una oferta, pagar una reserva o firmar las arras.</p>
<h2>Qué revisa la inspección</h2>
<ul>
<li><b>El piso:</b> estructura, humedades, instalaciones y lo que una reforma tendría que resolver.</li>
<li><b>El edificio:</b> su estado, su inspección técnica (<em>ITE</em>) y lo que una visita no enseña, como la cubierta y los patios interiores.</li>
</ul>
<h2>Lo que una inspección sola no cubre</h2>
<p>Un piso es también un edificio, una comunidad de propietarios y un conjunto de contratos. Una inspección no te dice:</p>
<ul>
<li>qué dice la nota simple sobre la propiedad y las cargas, y si coincide con lo que te enseñaron;</li>
<li>qué obras y derramas ha aprobado o está discutiendo la comunidad;</li>
<li>a qué te comprometen la oferta, la reserva y el contrato de arras.</li>
</ul>
<p>Por eso nuestro servicio INSPECT combina la inspección de vivienda con una revisión completa de los documentos y la revisión de los contratos por un abogado colegiado independiente, y termina con una conclusión.</p>
<h2>Un ejemplo real</h2>
<p>En un piso que revisamos en Barcelona, nuestro arquitecto técnico subió a la cubierta comunitaria y entró en los patios interiores: impermeabilización levantada, revoco desprendiéndose, dinteles de madera deteriorados. Su estimación orientativa para la comunidad fue de 62.000–67.000 €, y la ITE del edificio seguía pendiente. Nada de eso se veía en una visita. <a class="textlink" href="{case:codols}">Leer el caso</a></p>
<h2>Cuándo hacerla y cuánto tarda</h2>
<p>Antes de la primera firma que te compromete. Con BULLOK recibes el dossier en 48 horas desde que tenemos todos los documentos y hemos hecho la visita, con borradores por el camino para que lo urgente no espere. Dinos primero tu fecha: te decimos qué se puede hacer en el tiempo que tienes.</p>
<h2>Cuánto cuesta con BULLOK</h2>
<p>INSPECT cuesta 2.474 €, IVA incluido, con precio cerrado: la inspección de vivienda y el informe técnico, la revisión completa de los documentos, la revisión de los contratos por el abogado, un diagnóstico de cada riesgo relevante y una conclusión. Sin comisión ni honorarios de éxito. <a class="textlink" href="/es/#services">Comparar los tres niveles</a></p>
<h2>Lo que una inspección no puede hacer</h2>
<p>Ninguna inspección puede garantizar que una vivienda no tenga problemas. Informamos de lo que muestran los documentos y la inspección, decimos dónde falta información y dejamos abierto lo que no se puede comprobar.</p>
<p>En los servicios INSPECT y ADVISE de BULLOK, la inspección la realiza Christian Díaz Ruiz, arquitecto técnico (CAATEEB n.º 12310), que firma el informe técnico.</p>
''',
  sources='Los servicios, plazos y precios descritos son los publicados en <a href="/es/#services">bullokproperties.es</a>. El ejemplo es un caso propio, compartido con permiso de los clientes.', guide='offer'),
 'de': dict(slug='/de/blog/wohnungsinspektion-barcelona/',
  title='Wohnungsinspektion in Barcelona: was sie abdeckt, und was nicht',
  desc='Was ein Bausachverständiger bei einer Wohnungsinspektion in Barcelona an Wohnung und Gebäude prüft, was eine Inspektion allein nicht abdeckt, wann sie sinnvoll ist und was sie bei BULLOK kostet.',
  card='Was ein Bausachverständiger an Wohnung und Gebäude prüft, was eine Inspektion allein übersieht, und wann sie sinnvoll ist.',
  body='''
<p><b>Die kurze Antwort:</b> Eine Wohnungsinspektion (spanisch <em>inspección de vivienda</em>) ist ein Besuch eines Bausachverständigen (<em>arquitecto técnico</em>), der Wohnung und Gebäude prüft: Statik, Feuchtigkeit, Installationen und was eine Renovierung bewältigen müsste. In Barcelona, wo die meisten Käufer eine Wohnung in einem älteren Gebäude kaufen, zählen das Gebäude und seine Eigentümergemeinschaft genauso viel wie die Wohnung. Lassen Sie sie machen, bevor Sie ein Angebot abgeben, eine Reservierung bezahlen oder die Arras unterschreiben.</p>
<h2>Was die Inspektion prüft</h2>
<ul>
<li><b>Die Wohnung:</b> Statik, Feuchtigkeit, Installationen und was eine Renovierung bewältigen müsste.</li>
<li><b>Das Gebäude:</b> seinen Zustand, die technische Gebäudeinspektion (<em>ITE</em>) und die Teile, die eine Besichtigung nicht zeigt, etwa das Dach und die Innenhöfe.</li>
</ul>
<h2>Was eine Inspektion allein nicht abdeckt</h2>
<p>Eine Wohnung ist auch ein Gebäude, eine Eigentümergemeinschaft und eine Reihe von Verträgen. Eine Inspektion sagt Ihnen nicht:</p>
<ul>
<li>was der Grundbuchauszug (<em>nota simple</em>) über Eigentum und Lasten sagt und ob er mit dem übereinstimmt, was Ihnen gezeigt wurde;</li>
<li>welche Arbeiten und Sonderumlagen (<em>derramas</em>) die Gemeinschaft beschlossen hat oder diskutiert;</li>
<li>wozu Sie Angebot, Reservierung und Arras-Vertrag verpflichten.</li>
</ul>
<p>Deshalb verbindet unsere Leistung INSPECT die Wohnungsinspektion mit einer vollständigen Prüfung der Unterlagen und einer Prüfung der Verträge durch einen unabhängigen zugelassenen Anwalt, und endet mit einer Schlussfolgerung.</p>
<h2>Ein echtes Beispiel</h2>
<p>Bei einer Wohnung, die wir in Barcelona geprüft haben, stieg unser Bausachverständiger auf das gemeinsame Dach und in die Innenhöfe: abblätternde Abdichtung, sich lösender Putz, morsche Holzstürze. Seine grobe Schätzung für die Gemeinschaft lag bei 62.000–67.000 €, und die ITE des Gebäudes stand noch aus. Nichts davon war bei einer Besichtigung zu sehen. <a class="textlink" href="{case:codols}">Zum Fall</a></p>
<h2>Wann, und wie lange es dauert</h2>
<p>Vor der ersten Unterschrift, die Sie bindet. Bei BULLOK erhalten Sie das Dossier innerhalb von 48 Stunden, nachdem uns alle Unterlagen vorliegen und der Besuch stattgefunden hat, mit Entwürfen zwischendurch, damit Dringendes nicht wartet. Nennen Sie uns zuerst Ihren Termin: Wir sagen Ihnen, was in der verfügbaren Zeit möglich ist.</p>
<h2>Was es bei BULLOK kostet</h2>
<p>INSPECT kostet 2.474 € inklusive Mehrwertsteuer, als Festpreis: Wohnungsinspektion und technischer Bericht, vollständige Prüfung der Unterlagen, Vertragsprüfung durch den Anwalt, eine Diagnose jedes wesentlichen Risikos und eine Schlussfolgerung. Keine Provision, kein Erfolgshonorar. <a class="textlink" href="/de/#services">Die drei Stufen vergleichen</a></p>
<h2>Was eine Inspektion nicht leisten kann</h2>
<p>Keine Inspektion kann garantieren, dass eine Immobilie keine Probleme hat. Wir berichten, was Unterlagen und Inspektion zeigen, sagen, wo Informationen fehlen, und lassen offen, was sich nicht prüfen lässt.</p>
<p>Bei den Leistungen INSPECT und ADVISE von BULLOK führt Christian Díaz Ruiz die Inspektion durch, Arquitecto Técnico (CAATEEB Nr. 12310), der den technischen Bericht unterschreibt.</p>
''',
  sources='Die beschriebenen Leistungen, Fristen und Preise sind die auf <a href="/de/#services">bullokproperties.es</a> veröffentlichten. Das Beispiel ist ein eigener Fall, mit Zustimmung der Kunden.', guide='offer'),
}
