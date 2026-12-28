"""Gera a página Exploradores de hoje nas 4 línguas em ../v1-novos/exploradores/hoje/, mais seo.json e previa.html. Só lê o resto do repositório.
Uso: python3 -B gerar.py. Texto se corrige em textos.py; quem está vivo, em ../vivos.json."""
import html, json, os, re, sys, unicodedata
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '../../..')); sys.path.insert(0, D)
import textos as X
T = X.T; e = lambda s: html.escape(s, quote=True); LS = ['pt', 'en', 'es', 'fr']; V = '1.0.0'
WK = 'https://was-mapa-dados.albertoandrich.workers.dev/'; SITE = 'https://www.worldadventuresociety.org'; CAM = '/world/explorers-today'
S = os.path.join(D, '../v1-novos/exploradores/hoje'); os.makedirs(S, exist_ok=True)
B = {x['s']: x for x in json.load(open(R + '/ferramentas/exploradores/categorias/base-2026-12-28-vintetres-nacd.json', encoding='utf8')).values()}
IDX = {i['p'] for i in json.load(open(R + '/v1/busca/indice.json', encoding='utf8'))['itens']}
F = json.load(open(D + '/fotos.json')); VIV = {v['slug'] for v in json.load(open(D + '/../vivos.json', encoding='utf8'))['na_pagina']}
AR = {n: k for k, n, _ in X.AREAS}; NA = {k: n for k, _, n in X.AREAS}
chave = lambda s: unicodedata.normalize('NFD', s.replace('Ø', 'O').replace('ø', 'o')).encode('ascii', 'ignore').decode().lower()
G = sorted(X.P, key=lambda p: chave(B[p[0]]['L']['pt']['n'])); N = len(G); erros = []
if {p[0] for p in G} != VIV: erros.append('textos.py e vivos.json não batem: %s' % ({p[0] for p in G} ^ VIV))
usadas = {AR[c] for p in G for c in B[p[0]]['c']}; seo = {}
for i, L in enumerate(LS):
    pre = '' if i == 0 else '/' + L; url = SITE + pre + CAM; t = lambda k: T[k][i].replace('{n}', str(N))
    h = [f'<div class="eh"><p class="eh-ab">{e(t("abertura"))}</p>', f'<div class="eh-fl"><fieldset class="eh-gr"><legend>{e(t("area"))}</legend><button type="button" data-v="" aria-pressed="true">{e(t("todas"))}</button>']
    h += [f'<button type="button" data-v="{k}" aria-pressed="false">{e(n[i])}</button>' for k, _, n in X.AREAS if k in usadas]
    h += [f'</fieldset><p class="eh-ct" aria-live="polite" data-um="{e(T["um"][i])}" data-v="{e(T["varios"][i])}">{e(t("varios"))}</p></div>', f'<h2 class="eh-h">{e(t("lista"))}</h2><ul class="eh-gd">']
    ld = []
    for n, (s, pos, eh, fr) in enumerate(G):
        b = B[s]; nome = b['L'][L]['n']; cr = b['L'][L]['cr']; f, w, a = F[s]; k = [AR[c] for c in b['c']]; end = '/explorers/' + s
        if end not in IDX: erros.append('sem perfil no índice: ' + s)
        if not os.path.exists(os.path.join(R, f)): erros.append('sem foto: ' + f)
        if not cr or not re.search(r'CC|omínio|omain|ominio|omaine', cr): erros.append(f'crédito sem licença: {s} {L}')
        alt = X.LEG[s][i] if not eh else {'pt': 'Foto de ', 'en': 'Photo of ', 'es': 'Foto de ', 'fr': 'Photo de '}[L] + nome
        q = min(w, a); estilo = 'object-fit:contain' if pos == 'inteira' else 'object-position:' + pos
        h.append(f'<li class="eh-c" data-a="{" ".join(k)}"><img src="{WK}{f}" width="{q}" height="{q}" alt="{e(alt)}" style="{estilo}" {"" if n < 4 else "loading=\"lazy\" "}decoding="async"><div class="eh-tx"><p class="eh-ar">{e(" · ".join(NA[x][i] for x in k[:2]))}</p><h3><a href="{pre}{end}">{e(nome)}</a></h3><p class="eh-fr">{e(fr[i])}</p><p class="eh-cr">{e(cr)}</p></div></li>')
        ld.append({'@type': 'ListItem', 'position': n + 1, 'item': {'@type': 'Person', 'name': nome, 'url': SITE + pre + end, 'description': fr[i]}})
    h.append(f'</ul><div class="eh-fm"><h2>{e(t("fim_t"))}</h2><p><a href="{pre}/world/grandes-exploradores">{e(t("hist"))}</a></p><p><a href="{pre}/world/exploradores-e-aventureiros">{e(t("was"))}</a></p><p class="eh-cf">{e(t("conf"))}</p></div></div>')
    dados = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': t('h1'), 'description': t('desc'), 'inLanguage': 'pt-BR' if L == 'pt' else L, 'dateModified': '2026-12-28', 'isPartOf': {'@type': 'WebSite', 'name': 'World Adventure Society', 'url': SITE}, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': N, 'itemListElement': ld}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'World Adventure Society', 'item': SITE + (pre or '/')}, {'@type': 'ListItem', 'position': 2, 'name': t('h1'), 'item': url}]}]}
    corpo = f'<section id="was-exploradores-hoje" lang="{"pt-BR" if L == "pt" else L}"><script type="application/ld+json">{json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>\n' + '\n'.join(h) + '\n</section>\n'
    open(f'{S}/corpo-{V}-{L}.html', 'w', encoding='utf8').write(corpo)
    visivel = re.sub(r'<script[\s\S]*?</script>', '', corpo)
    if '—' in corpo: erros.append('travessão em ' + L)
    if visivel.count('class="eh-c"') != N: erros.append('cartões em ' + L)
    if len(t('titulo')) > 60 or len(t('desc')) > 155: erros.append(f'tamanho de título ou descrição em {L}: {len(t("titulo"))}, {len(t("desc"))}')
    seo[L] = {'endereco': pre + CAM, 'h1': t('h1'), 'titulo': t('titulo'), 'descricao': t('desc'), 'og_image': WK + 'v1/leves/6b1ee8704d8162bf8033ec7a_6b1ee1c54c22920a9afbb2f2_explorador-buzz-aldrin-lua-1600.webp'}
    print(L, len(corpo.encode()) // 1024, 'KB', len(t('titulo')), len(t('desc')))
css = open(D + '/modelo.css', encoding='utf8').read().replace('CLARO', 'html[data-tema="claro"]:not(#e1):not(#e2):not(#e3):not(#e4):not(#e5):not(#e6)')
open(f'{S}/exploradores-hoje-{V}.css', 'w', encoding='utf8').write(css); js = open(D + '/modelo.js', encoding='utf8').read(); open(f'{S}/exploradores-hoje-{V}.js', 'w', encoding='utf8').write(js)
json.dump(seo, open(D + '/seo.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('Tudo certo:' if not erros else 'ERROS:', N, 'pessoas', *erros, sep='\n' if erros else ' '); sys.exit(bool(erros))
