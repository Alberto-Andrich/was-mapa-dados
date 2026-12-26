#!/usr/bin/env python3
"""Lê os XML gravados por rss_teste.mjs com um leitor estrito e confere as regras do RSS 2.0 (rssboard.org). Uso: python3 -I xml_teste.py /tmp/rss-saida"""
import sys, html, re, email.utils as E, datetime as D, xml.etree.ElementTree as X
P = sys.argv[1]; A = '{http://www.w3.org/2005/Atom}link'; n = 0
def ok(c, m):
    global n
    if not c: sys.exit('FALHOU ' + str(m))
    n += 1
for l, g in (('pt', 'pt-BR'), ('en', 'en'), ('es', 'es'), ('fr', 'fr')):
    b = open(f'{P}/{l}.xml', 'rb').read(); r = X.fromstring(b); c = r.find('channel'); pre = '' if l == 'pt' else '/' + l; W = 'https://www.worldadventuresociety.org'
    ok(r.tag == 'rss' and r.get('version') == '2.0' and len(r) == 1, 'raiz'); ok(c.findtext('title') and c.findtext('description') and c.findtext('link') == W + (pre or '/'), 'canal'); ok(c.findtext('language') == g, 'língua')
    s = c.find(A); ok(s.get('rel') == 'self' and s.get('href') == f'{W}{pre}/rss.xml' and s.get('type') == 'application/rss+xml', 'self')
    it = c.findall('item'); ds = []; ok(10 <= len(it) <= 40, len(it)); ok(len({i.findtext('guid') for i in it}) == len(it), 'guid repetido')
    for i in it:
        u = i.findtext('link'); ok(u == i.findtext('guid') and i.find('guid').get('isPermaLink') == 'true' and u.startswith(W + pre + '/'), u); ok(0 < len(i.findtext('title')) < 200, u)
        t = i.findtext('description'); ok(20 <= len(t) <= 320 and not re.search('<[a-z]', html.unescape(t)), (u, t)); p = i.findtext('pubDate'); ok(re.fullmatch(r'[A-Z][a-z]{2}, \d\d [A-Z][a-z]{2} \d{4} \d\d:\d\d:\d\d \+0000', p), p); ds.append(E.parsedate_to_datetime(p)); ok(p[:3] == ds[-1].strftime('%a'), p)
        e = i.findall('enclosure'); ok(len(e) <= 1 and all(int(k.get('length')) > 0 and k.get('type').startswith('image/') and k.get('url').startswith('https://') for k in e), u); ok('website-files' not in X.tostring(i, 'unicode'), 'foto do Webflow')
    ok(ds == sorted(ds, reverse=True), 'ordem'); print(l, len(it), 'itens', len(b), 'bytes')
    d = X.parse(f'{P}/dificil-{l}.xml').find('channel/item'); q = 'A & B <i>"x"</i> ]]> &amp; ’ “ł” 日本 🐋  fim'
    ok(d.findtext('title') == q, d.findtext('title')); ok(html.unescape(d.findtext('description')) == q.replace('&amp;', '&') or d.findtext('description') == html.escape(q, quote=False), d.findtext('description'))
print('ok', n, 'falhas 0')
