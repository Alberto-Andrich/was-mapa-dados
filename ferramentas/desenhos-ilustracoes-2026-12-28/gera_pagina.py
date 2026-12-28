#!/usr/bin/env python3
"""Gera, nas 4 línguas, pagina/corpo-XX.html (o que vai na página), pagina/cabeca-XX.html (título, descrição, og, dados estruturados)
e pagina/previa-XX.html (para olhar no computador). Uso: python3 gera_pagina.py   (roda o montar.py antes)"""
import html, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D)); sys.path.insert(0, os.path.join(D, 'textos'))
subprocess.run([sys.executable, '-B', os.path.join(D, 'montar.py')], check=True)
import pagina as P
T = P.T; e = lambda s: html.escape(s, quote=True)
WK = 'https://was-mapa-dados.albertoandrich.workers.dev/'; SITE = 'https://www.worldadventuresociety.org'; CAM = '/content/drawings-and-illustrations'
O = json.load(open(os.path.join(D, 'obras.json'), encoding='utf8'))['obras']; N = len(O)
IDX = {i['p']: i['l'] for i in json.load(open(os.path.join(R, 'v1/busca/indice.json'), encoding='utf8'))['itens']}
os.makedirs(os.path.join(D, 'pagina'), exist_ok=True)
VEJA = {'/explorers/': ['Conheça', 'Meet', 'Conozca', 'Découvrir'], '/destinations/': ['Guia', 'Guide', 'Guía', 'Guide'], '/historic-expeditions/': ['Leia também', 'Read also', 'Lea también', 'À lire aussi']}
PQ = ['Por que importa', 'Why it matters', 'Por qué importa', 'Pourquoi c’est important']
def rotulo(link, i, L):
    nome = (IDX[link].get(L) or IDX[link]['pt'])[0]
    nome = re.split(r' \| ', nome)[0]
    if '/historic-' not in link: nome = re.split(r'\s?: |, |\. | \(', nome)[0]
    nome = re.sub(r'(\d)[–—](\d)', r'\1 ' + ['a', 'to', 'a', 'à'][i] + r' \2', nome)
    k = next(k for k in VEJA if link.startswith(k)); return f'{VEJA[k][i]}{" :" if L == "fr" else ":"} {nome}'
def med(o):
    f = min(1, 1600 / o['w']); return round(o['w'] * f), round(o['h'] * f)
for i, L in enumerate(['pt', 'en', 'es', 'fr']):
    pre = '' if i == 0 else '/' + L; url = SITE + pre + CAM
    t = lambda k: T[k][i].replace('{n}', str(N))
    js = {k: T[k][i] for k in ('um', 'varios', 'sem', 'zoom', 'menos', 'mais', 'ajusta', 'fecha', 'ant', 'prox')}
    h = [f'<div class="di" data-t="{e(json.dumps(js, ensure_ascii=False))}">', f'<div class="di-ab"><p>{e(t("abertura"))}</p></div>', '<div class="di-fl">']
    for k, rot, tds, itens, campo in (('e', 'fe', 'todas', P.EPOCAS, 'epoca'), ('r', 'fr', 'todas', P.REGIOES, 'regiao'), ('t', 'ft', 'todos', P.TEMAS, 'tema')):
        usados = {o[campo] for o in O}
        h.append(f'<fieldset class="di-gr"><legend>{e(t(rot))}</legend><button type="button" data-k="{k}" data-v="" aria-pressed="true">{e(t(tds))}</button>'
          + ''.join(f'<button type="button" data-k="{k}" data-v="{x[0]}" aria-pressed="false">{e(x[1][i])}</button>' for x in itens if x[0] in usados) + '</fieldset>')
    h.append(f'<p class="di-ct"><span aria-live="polite">{e(t("varios"))}</span><button type="button" hidden>{e(t("limpa"))}</button></p></div>')
    prim, ld = True, []
    for ep, nome, sub in P.EPOCAS:
        h.append(f'<section class="di-ep"><h2>{e(nome[i])}</h2><p>{e(sub[i])}</p><div class="di-gd">')
        for o in [x for x in O if x['epoca'] == ep]:
            w, a = med(o); larga = w / a > 2.3; lic, lurl = P.LIC[o['licenca']]; u8, u16 = WK + o['imagem800'], WK + o['imagem1600']
            c = [f'<article class="di-c{" di-w" if larga else ""}" id="{o["id"]}" data-e="{ep}" data-r="{o["regiao"]}" data-m="{o["tema"]}">']
            c.append(f'<button type="button" class="di-im" data-g="{u16}" aria-label="{e(t("ampliar"))}: {e(o["titulo"][L])}"><img src="{u8}"')
            if larga: c.append(f' srcset="{u8} 800w, {u16} 1600w" sizes="(max-width:767px) 94vw, 1100px"')
            c.append(f' width="{w}" height="{a}" alt="{e(o["alt"][L])}" {"fetchpriority=\"high\"" if prim else "loading=\"lazy\""} decoding="async"></button>')
            c.append(f'<div class="di-tx"><p class="di-da">{e(o["data"][L])} · {e(o["lugar"][L])}</p><h3>{e(o["titulo"][L])}</h3><p class="di-au">{e(o["autor"][L])}</p>')
            if o['aviso']: c.append(f'<p class="di-av">{e(t("inventada"))}</p>')
            c.append(f'<p class="di-le">{e(o["legenda"][L])}</p>')
            c.append(f'<p class="di-pq"><strong>{PQ[i]}</strong> {e(o["importa"][L])}</p>')
            if o['link']: c.append(f'<p class="di-lk"><a href="{pre}{o["link"]}">{e(rotulo(o["link"], i, L))}</a></p>')
            cred = o['acervo'][L] + '. ' + (f'{t("foto")}{" :" if L == "fr" else ":"} {o["foto"]}. ' if o['foto'] else '')
            c.append(f'<p class="di-cr">{e(cred)}<a href="{lurl}" rel="license noopener" target="_blank">{e(lic[i])}</a>. <a href="{e(o["pagina"])}" rel="noopener" target="_blank">{e(t("commons"))}</a></p></div></article>')
            h.append(''.join(c)); prim = False
            ld.append({'@type': 'ImageObject', 'name': o['titulo'][L], 'description': o['importa'][L], 'contentUrl': u16, 'license': lurl, 'acquireLicensePage': o['pagina'], 'creditText': (o['foto'] or o['acervo'][L]), 'creator': {'@type': 'Organization' if re.match('Pintor|Escultor|Astr|Povos|Pastores|Gravador', o['autor']['pt']) else 'Person', 'name': o['autor'][L]}})
        h.append('</div></section>')
    h.append(f'<div class="di-fm"><h2>{e(t("fim_t"))}</h2>' + ''.join(f'<p>{e(x)}</p>' for x in T['fim'][i]) + '</div></div>')
    corpo = '\n'.join(h)
    dados = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': t('h1'), 'description': t('desc'), 'inLanguage': L if L != 'pt' else 'pt-BR', 'dateModified': '2026-12-28', 'isPartOf': {'@type': 'WebSite', 'name': 'World Adventure Society', 'url': SITE}, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': N, 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'item': x} for n, x in enumerate(ld)]}},
      {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'World Adventure Society', 'item': SITE + (pre or '/')}, {'@type': 'ListItem', 'position': 2, 'name': t('h1'), 'item': url}]}]}
    og = WK + next(o for o in O if o['id'] == 'biombo-namban')['imagem1600']
    cab = (f'<title>{e(t("titulo"))}</title>\n<meta name="description" content="{e(t("desc"))}">\n<meta property="og:title" content="{e(t("titulo"))}">\n<meta property="og:description" content="{e(t("desc"))}">\n<meta property="og:image" content="{og}">\n<link rel="canonical" href="{url}">\n<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>')
    g = lambda n, s: open(os.path.join(D, 'pagina', n), 'w', encoding='utf8').write(s)
    g(f'corpo-{L}.html', corpo + '\n'); g(f'cabeca-{L}.html', cab + '\n')
    g(f'previa-{L}.html', f'<!doctype html>\n<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">\n{cab}\n<link rel="stylesheet" href="desenhos-pagina-1.0.0.css"><style>body{{margin:0;background:#0b0f14}}html[data-tema="claro"] body{{background:#f7f5f0}}main{{max-width:1240px;margin:0 auto;padding:28px 20px 80px}}h1{{font:800 clamp(34px,4.6vw,64px)/1.05 Montserrat,Arial,sans-serif;color:#fff;margin:0 0 18px}}html[data-tema="claro"] h1{{color:#1a1d21}}</style></head>\n<body><main><h1>{e(t("h1"))}</h1>\n{corpo}</main>\n<script>if(/[?&]claro/.test(location.search))document.documentElement.setAttribute("data-tema","claro")</script><script src="desenhos-pagina-1.0.0.js"></script></body></html>\n')
    nt, nd, na = len(t('titulo')), len(t('desc')), len(t('abertura').split())
    print(L, 'título', nt, 'descrição', nd, 'abertura', na, 'palavras; corpo', len(corpo.encode()) // 1024, 'KB; cabeça', len(cab.encode()) // 1024, 'KB', '' if nt <= 60 and nd <= 155 and 80 <= na <= 120 else '<<< FORA DO LIMITE')
    if corpo.count('class="di-pq"') != N: print('  por que importa: faltam cartões em', L)
    if '—' in corpo + cab or '–' in corpo: print('  travessão em', L)
