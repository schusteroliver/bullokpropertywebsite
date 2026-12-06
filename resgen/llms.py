# -*- coding: utf-8 -*-
"""Builds /llms.txt and /llms-full.txt from the live pages, so they always say what the site says."""
import re, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from blog import ART
import gen  # rebuilds the resource pages and gives us GUIDES, CASES, url_of

R, SITE = gen.R, gen.SITE
EN = open(R + '/index.html', encoding='utf-8').read()

def md(s):
    """Small HTML → Markdown converter for our own markup."""
    s = re.sub(r'<(script|style|svg|button|form)[^>]*>.*?</\1>', '', s, flags=re.S)
    s = s.replace('</span><b>', ': <b>')
    s = re.sub(r'</b>(?=[A-Za-z<])', '</b> ', s)
    s = re.sub(r'</?span[^>]*>', ' ', s)
    s = re.sub(r'<img[^>]*>', '', s)
    s = re.sub(r'<summary>(.*?)</summary>', r'\n\n### \1\n\n', s, flags=re.S)
    s = re.sub(r'<h1[^>]*>(.*?)</h1>', r'\n\n# \1\n\n', s, flags=re.S)
    s = re.sub(r'<h2[^>]*>(.*?)</h2>', r'\n\n## \1\n\n', s, flags=re.S)
    s = re.sub(r'<h3[^>]*>(.*?)</h3>', r'\n\n### \1\n\n', s, flags=re.S)
    s = re.sub(r'<tr[^>]*>(.*?)</tr>', lambda m: '\n- ' + ' | '.join(x.strip() for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S)), s, flags=re.S)
    s = re.sub(r'<li[^>]*>', '\n- ', s)
    s = re.sub(r'</?(b|strong)>', '**', s)
    s = re.sub(r'</?em>', '*', s)
    s = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'[{m.group(2)}]({m.group(1) if m.group(1).startswith("http") else SITE + ('/' if m.group(1).startswith('#') else '') + m.group(1)})', s, flags=re.S)
    s = re.sub(r'<(p|div|section|ul|table|br)[^>]*>', '\n\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = re.sub(r'\*\*\s*\*\*', '', s)
    s = '\n'.join(l.strip() for l in s.split('\n'))
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()

def sec(id_):
    return re.search(r'<section[^>]*id="%s">(.*?)</section>' % id_, EN, re.S).group(1)

L = lambda kind, key, l='en': SITE + gen.url_of(kind, key, l)
G, C = gen.GUIDES, gen.CASES

# ---------------------------------------------------------------- llms.txt (short index)
short = f'''# BULLOK Properties

> Independent review for people buying a home in Barcelona, before they make an offer, pay a reservation or sign the arras (deposit) contract. BULLOK works only for the buyer, for a fixed fee, with no commission. It reviews the documents and the contracts and, from the INSPECT level, a technical architect inspects the home and the building. Barcelona, its metropolitan area and the Maresme coast, in English, Spanish and German.

BULLOK Properties is a brand of Bullok Advisory, S.L. (NIF B05904602), Calle Taulat 40, 08005 Barcelona. Founder and responsible person: Oliver Schuster. Contact: hola@bullokproperties.es, +34 653 170 007 (phone and WhatsApp).

BULLOK does not sell, list or search for property, and takes no payment from sellers or agencies. It does not guarantee that a property has no defects.

## Services and prices (fixed fees, VAT included)

- CHECK, €690: an initial review of the documents the buyer provides, with a written report of risks and open questions within 48 hours of receiving all the documents, and one session to explain it. No visit, no inspection, no contract review.
- INSPECT, €2,474: a technical architect's home inspection and technical report, a full review of the documents, review of the contracts by an independent practising lawyer, a diagnosis of each material risk and a conclusion. No negotiation, drafting or contact with third parties.
- ADVISE, €5,374: everything in INSPECT, plus proposed purchase conditions, contract drafting by an independent practising lawyer, guidance on the property's value, communication with the agent and other parties, and negotiation support through to the signature.
- Details: [Services and prices]({SITE}/#services)

## Main pages

- [Home (English)]({SITE}/): what we check, two real cases, the team, services, FAQ, contact
- [Inicio (Español)]({SITE}/es/)
- [Startseite (Deutsch)]({SITE}/de/)
- [Frequently asked questions]({SITE}/#faq): arras contract, nota simple, ITE, home inspection, timing
- [Resources: guides, cases and blog]({L('hub', None)})
- [Architecture and renovation]({L('arch', None)}): Christian Díaz, architect in Barcelona since 2008 – renovation budgets, reports, ITE and habitability before you buy; licences, projects and site management after; for property managers and communities of owners: ITE, façade rehabilitation, lift projects, building logbook

## Free guides (PDF, no sign-up)

- [{G['prices']['en']['title']}]({L('guide', 'prices')}): {G['prices']['en']['card']} Also in [Spanish]({L('guide', 'prices', 'es')}) and [German]({L('guide', 'prices', 'de')}).
- [{G['offer']['en']['title']}]({L('guide', 'offer')}): {G['offer']['en']['card']} Also in [Spanish]({L('guide', 'offer', 'es')}).

## Real cases

''' + '\n'.join(f'- [{C[k]["en"]["title"]}]({L("case", k)}): {C[k]["en"]["card"]}' for k in C) + '''

## Articles

''' + '\n'.join(f'- [{ART[k]["en"]["title"]}]({L("blog", k)}): {ART[k]["en"]["card"]}' for k in ART) + f'''

## Optional

- [Full knowledge base in one file]({SITE}/llms-full.txt): services in detail, all FAQ answers, the cases and the articles as plain text
- [Legal notice]({SITE}/aviso-legal.html) · [Privacy]({SITE}/privacidad.html)
- [Google Business Profile](https://maps.app.goo.gl/BDSJXt7GjRiEheQo6)
- [Founder on LinkedIn](https://www.linkedin.com/in/oliver-schuster-mba-2686642/) · [Company on LinkedIn](https://www.linkedin.com/company/bullok-properties)
'''

# ---------------------------------------------------------------- llms-full.txt
def strip_chips(s):  # remove the 'Ask for the dossier' style calls to action and the WhatsApp/form notes
    return s

parts = [short.split('## Main pages')[0].strip(), '---',
  '# How BULLOK works', md(sec('checks')), md(sec('team')), md(sec('services')), md(sec('independence')),
  '---', md(sec('faq')).replace('## What buyers ask before they sign.', '# Frequently asked questions'),
  '---', '# Real cases']
for k in C:
    parts += [f'Source page: {L("case", k)}', md(C[k]['en']['html']).replace('\n# ', '\n## ').replace('\n## ', '\n## ', 1)]
parts += ['---', '# Free guides']
for k in G:
    g = G[k]['en']
    parts += [f'## {g["title"]}', g['lede'], 'Contents:\n' + '\n'.join('- ' + i for i in g['items']), f'Download: {SITE}/downloads/{g["pdf"]} ({g["size"]}). Page: {L("guide", k)}', g['note']]
parts += ['---', '# Articles']
for k in ART:
    a = ART[k]['en']
    body = md(re.sub(r'\{case:(\w+)\}', lambda m: C[m.group(1)]['en']['slug'], a['body']))
    parts += [f'## {a["title"]}', f'By Oliver Schuster, 6 December 2026. Page: {L("blog", k)}', body.replace('\n## ', '\n### '), 'Sources: ' + md(a['sources'])]
parts += ['---', '# Contact', 'Email hola@bullokproperties.es · phone and WhatsApp +34 653 170 007 · form at ' + SITE + '/#contact. We reply within one working day.',
          'Bullok Advisory, S.L. · NIF B05904602 · Calle Taulat 40, 1º 2ª, 08005 Barcelona · Registro Mercantil de Barcelona, hoja B-666765, inscripción 1ª.']
full = '\n\n'.join(parts) + '\n'
full = re.sub(r'\n{3,}', '\n\n', full)

open(R + '/llms.txt', 'w', encoding='utf-8').write(short)
open(R + '/llms-full.txt', 'w', encoding='utf-8').write(full)
print('llms.txt', len(short), 'chars; llms-full.txt', len(full), 'chars')
