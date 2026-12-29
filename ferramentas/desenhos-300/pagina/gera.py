#!/usr/bin/env python3
"""Página Desenhos, pinturas e ilustrações 2.2.0, nas 4 línguas. Um comando só: python3 -B gera.py
Junta as 60 e os lotes 1 a 11, aplica complemento.py, tira repetidas e obras sem imagem em v1/leves-h ou sem licença certa, e grava aqui
corpo-2.2.0-XX.html, cabeca-XX.html e relatorio.txt. Não escreve em v1/ nem em worker/.
--todas PASTA : põe também as obras sem imagem, só para medir o tamanho; grava em PASTA (nunca publicar)."""
import gzip, html, json, os, re, sys, unicodedata, urllib.parse
sys.dont_write_bytecode = True
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); L300 = os.path.dirname(D); R = os.path.dirname(os.path.dirname(L300)); sys.path.insert(0, D)
import complemento as C, textos as P
V = '2.2.0'; DATA = '2026-12-29'; LG = ['pt', 'en', 'es', 'fr']; LIMITE = 280 * 1024
TODAS = '--todas' in sys.argv; SAI = sys.argv[sys.argv.index('--todas') + 1] if TODAS else D; os.makedirs(SAI, exist_ok=True)
T = P.T; e = lambda s: html.escape(s, quote=True)
WK = 'https://was-mapa-dados.albertoandrich.workers.dev/'; SITE = 'https://www.worldadventuresociety.org'; CAM = '/content/drawings-and-illustrations'
rel = []; diz = lambda *a: (print(*a), rel.append(' '.join(map(str, a))))
le = lambda p: json.load(open(p, encoding='utf8'))
# a chave do arquivo é a mesma do robô das fotos leves
_s = open(os.path.join(R, 'ferramentas/fotos-leves/commons.py'), encoding='utf8').read(); _n = {'re': re, 'urllib': urllib}
for f in ('norm', 'djb2', 'chave'): exec(re.search(r'^def %s\(.*?(?=^def |\Z)' % f, _s, re.S | re.M).group(0), _n)
chave = _n['chave']
def sem_acento(s): return re.sub('[^a-z0-9]+', '-', unicodedata.normalize('NFD', s.replace('ı', 'i').replace('ø', 'o')).encode('ascii', 'ignore').decode().lower()).strip('-')

# 1. juntar
todas = [dict(o, principal=True) for o in le(os.path.join(R, 'ferramentas/desenhos-ilustracoes-2026-12-28/obras.json'))['obras']]
for o in todas: o['tecnica'], o['artista'], o['povo'] = C.SESSENTA[o['id']]
for n in range(1, 12):
    if str(n) not in open(os.path.join(D, 'lotes-conferidos.txt')).read().split(): continue  # só entra lote com as imagens olhadas por alguém
    j = le(os.path.join(L300, f'lote{n}/obras.json')); todas += [dict(o, lote=n) for o in (j if isinstance(j, list) else j['obras'])]
for o in todas:
    o.update(C.AJUSTES.get(o['id'], {}))
    o['regiao'] = {'polos': 'artico'}.get(o['regiao'], o['regiao']); o['tema'] = {'paisagens': 'lugares'}.get(o['tema'], o['tema'])
    o['povo'] = o.get('povo') or ''; o['artista'] = o.get('artista') or 'anonimo'
    for k in ('autor', 'data', 'lugar', 'acervo', 'titulo', 'legenda', 'importa', 'alt'):
        if isinstance(o[k], str): o[k] = {l: o[k] for l in LG}
# 2. escolher
ids = {o['id'] for o in todas if not o.get('fora')}; O, vistos, arqs = [], set(), set(); fora, rep, falta, lic, erro = [], [], [], [], []
for x in set(C.AJUSTES) - {o['id'] for o in todas}: erro.append(f'complemento cita {x}, que não existe')
validos = {'epoca': {x[0] for x in P.EPOCAS}, 'regiao': {x[0] for x in P.REGIOES}, 'tema': {x[0] for x in P.TEMAS}, 'tecnica': set(P.TECNICAS)}
for o in todas:
    i, arq = o['id'], o['arquivo'].replace(' ', '_')
    if o.get('fora'): fora.append(i); continue
    if i in vistos or arq in arqs or C.REPETIDAS.get(i) in ids: rep.append(i); continue
    ruins = [f'{k}={o[k]}' for k in validos if o[k] not in validos[k]] + [f'povo={p}' for p in o['povo'].split() if p not in P.POVOS] \
        + [f'{k} incompleto' for k in ('autor', 'data', 'lugar', 'acervo', 'titulo', 'legenda', 'importa', 'alt') if not all(o[k].get(l) for l in LG)]
    if ruins: erro.append(f'{i}: ' + ', '.join(ruins)); continue
    vistos.add(i); arqs.add(arq)
    if o['licenca'] not in P.LIC: lic.append(f'{i} ({o["licenca"]})'); continue
    if o.get('recorte') and not o.get('chave_propria'):  # recorte [x,y,w,h] em fração da imagem 1600: grava um arquivo nosso, nunca a imagem inteira
        o['chave_propria'] = 'desenho-' + o['id']; _b = os.path.join(R, 'v1/leves-h', chave(o['arquivo']) + '-1600.webp'); _d = os.path.join(R, 'v1/leves-h', o['chave_propria'])
        if os.path.exists(_b) and not os.path.exists(_d + '-1600.webp'):
            from PIL import Image as _I
            _i = _I.open(_b).convert('RGB'); _x, _y, _w, _h = o['recorte']; _W, _H = _i.size
            _c = _i.crop((round(_x*_W), round(_y*_H), round(min(1, _x+_w)*_W), round(min(1, _y+_h)*_H))); _c.save(_d + '-1600.webp', quality=84); _c.thumbnail((800, 800)); _c.save(_d + '-800.webp', quality=82)
    o['k'] = 'v1/leves-h/' + (o.get('chave_propria') or chave(o['arquivo'])); f8, f16 = (os.path.join(R, o['k'] + s) for s in ('-800.webp', '-1600.webp'))
    if os.path.exists(f8) and os.path.exists(f16):
        with Image.open(f16) as im: o['w'], o['h'] = im.size
    else:
        falta.append(o)
        if not TODAS: continue
        w, h = o['w'] or 1600, o['h'] or 1200; q = min(1, 1600 / w); o['w'], o['h'] = round(w * q), round(h * q)
    O.append(o)
ordem = [x[0] for x in P.EPOCAS]; O.sort(key=lambda o: (ordem.index(o['epoca']), o['ano'])); N = len(O)
# 3. nomes de artista
def nome_artista(s):
    if s in P.ARTISTAS: return P.ARTISTAS[s]
    r = []
    for l in LG:
        achou = ''
        for o in todas:
            if s not in o['artista'].split(): continue
            for pd in re.split(r'\s*[,;()]\s*| e | and | y | et | ou | or | o | u |, | para | for | pour | segundo | after | según | d’après | a partir de ', o['autor'][l]):
                if sem_acento(pd) == s: achou = achou or pd.strip()
        r.append(achou)
    b = r[0] or r[1] or r[2] or r[3]
    if not b: erro.append(f'artista sem nome: {s} (pôr em ARTISTAS, textos.py)'); b = s.replace('-', ' ').title()
    return [x or b for x in r]
usa = lambda campo: sorted({x for o in O for x in o[campo].split()})
ART = {s: nome_artista(s) for s in usa('artista')}
conta = lambda campo, v: sum(v in o[campo].split() for o in O)
# 4. "Leia também" (só as 60 têm)
IDX = {i['p']: i['l'] for i in le(os.path.join(R, 'v1/busca/indice.json'))['itens']}
VEJA = {'/explorers/': ['Conheça', 'Meet', 'Conozca', 'Découvrir'], '/destinations/': ['Guia', 'Guide', 'Guía', 'Guide'], '/historic-expeditions/': ['Leia também', 'Read also', 'Lea también', 'À lire aussi']}
def rotulo(link, i, L):
    nome = re.split(r' \| ', (IDX[link].get(L) or IDX[link]['pt'])[0])[0]
    if '/historic-' not in link: nome = re.split(r'\s?: |, |\. | \(', nome)[0]
    nome = re.sub(r'(\d)[–—](\d)', r'\1 ' + ['a', 'to', 'a', 'à'][i] + r' \2', nome)
    return f'{VEJA[next(k for k in VEJA if link.startswith(k))][i]}{" :" if L == "fr" else ":"} {nome}'
# 5. páginas
for i, L in enumerate(LG):
    pre = '' if i == 0 else '/' + L; url = SITE + pre + CAM; dp = ' :' if L == 'fr' else ':'
    t = lambda k: T[k][i].replace('{n}', str(N))
    js = {k: T[k][i] for k in ('um', 'varios', 'nenhuma', 'filtrar', 'sem', 'zoom', 'menos', 'mais', 'ajusta', 'fecha', 'ant', 'prox')}
    pr = [o for o in O if o.get('principal')]
    dados = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': t('h1'), 'description': t('desc'), 'inLanguage': 'pt-BR' if i == 0 else L, 'dateModified': DATA, 'isPartOf': {'@type': 'WebSite', 'name': 'World Adventure Society', 'url': SITE},
       'mainEntity': {'@type': 'ItemList', 'numberOfItems': N, 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'item': {'@type': 'VisualArtwork', 'name': o['titulo'][L], 'creator': {'@type': 'Organization' if o['artista'] == 'anonimo' else 'Person', 'name': o['autor'][L]}, 'image': WK + o['k'] + '-1600.webp'}} for n, o in enumerate(pr)]}},
      {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'World Adventure Society', 'item': SITE + (pre or '/')}, {'@type': 'ListItem', 'position': 2, 'name': t('h1'), 'item': url}]}]}
    h = ['<div id="was-desenhos"><script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>',
      f'<div class="di" data-v="{V}" data-t="{e(json.dumps(js, ensure_ascii=False))}">', f'<div class="di-ab"><p>{e(t("abertura"))}</p></div>',
      f'<details class="di-df"><summary>{e(t("dif_t"))}</summary><dl>' + ''.join(f'<div><dt>{e(x[0])}</dt><dd>{e(x[1])}</dd></div>' for x in T['dif'][i]) + f'</dl><p>{e(t("dif_f"))}</p></details>',
      f'<nav class="di-ix" aria-label="{e(t("indice"))}"><h2>{e(t("indice"))}</h2><ol>' + ''.join(f'<li data-e="{x[0]}"><a href="#epoca-{x[0]}">{e(x[1][i])} <b>{conta("epoca", x[0])}</b></a></li>' for x in P.EPOCAS if conta('epoca', x[0])) + '</ol></nav>',
      f'<div class="di-fl"><div class="di-bu"><label for="di-q">{e(t("busca"))}</label><input id="di-q" type="search" autocomplete="off" enterkeyhint="search" maxlength="60" placeholder="{e(t("exemplo"))}"><button type="button" class="di-ab-f" aria-expanded="false" aria-controls="di-pn">{e(t("filtrar"))}</button></div><div class="di-pn" id="di-pn">']
    for k, rot, tds, itens, campo in (('e', 'fe', 'todas', P.EPOCAS, 'epoca'), ('r', 'fr', 'todas', P.REGIOES, 'regiao'), ('t', 'ft', 'todos', P.TEMAS, 'tema')):
        h.append(f'<fieldset class="di-gr"><legend>{e(t(rot))}</legend><button type="button" data-k="{k}" data-v="" aria-pressed="true">{e(t(tds))}</button>'
          + ''.join(f'<button type="button" data-k="{k}" data-v="{x[0]}" aria-pressed="false">{e(x[1][i])}</button>' for x in itens if conta(campo, x[0])) + '</fieldset>')
    h.append('<div class="di-sl">')
    for k, rot, tds, nomes, campo in (('c', 'fc', 'todas', P.TECNICAS, 'tecnica'), ('p', 'fp', 'todos', P.POVOS, 'povo'), ('a', 'fa', 'todos', ART, 'artista')):
        op = sorted(usa(campo), key=lambda x: (x != 'anonimo', sem_acento(nomes[x][i])))
        h.append(f'<label>{e(t(rot))}<select data-k="{k}"><option value="">{e(t(tds))}</option>' + ''.join(f'<option value="{x}">{e(nomes[x][i])} ({conta(campo, x)})</option>' for x in op) + '</select></label>')
    h.append(f'</div><button type="button" class="di-ok">{e(t("ver"))}</button></div><p class="di-ct"><span aria-live="polite">{e(t("varios"))}</span><button type="button" hidden>{e(t("limpa"))}</button></p></div>')
    for ep, nome, sub in P.EPOCAS:
        grupo = [x for x in O if x['epoca'] == ep]
        if not grupo: continue
        h.append(f'<section class="di-ep" id="epoca-{ep}"><h2>{e(nome[i])}</h2><p>{e(sub[i])}</p><div class="di-gd">')
        for o in grupo:
            w, a = o['w'], o['h']; larga = w / a > 2.3; ln, lurl = P.LIC[o['licenca']]; u = WK + o['k']
            c = [f'<article class="di-c{" di-w" if larga else ""}" id="{o["id"]}" data-e="{ep}" data-r="{o["regiao"]}" data-m="{o["tema"]}" data-c="{o["tecnica"]}" data-p="{o["povo"]}" data-a="{o["artista"]}">']
            c.append(f'<button type="button" class="di-im" aria-label="{e(t("ampliar"))}: {e(o["titulo"][L])}"><img src="{u}-800.webp"')
            if larga: c.append(f' srcset="{u}-800.webp 800w, {u}-1600.webp 1600w" sizes="(max-width:767px) 94vw, 1100px"')
            c.append(f' width="{w}" height="{a}" alt="{e(o["alt"][L])}" loading="lazy" decoding="async"></button>')
            c.append(f'<div class="di-tx"><p class="di-da">{e(o["data"][L])} · {e(o["lugar"][L])}</p><h3>{e(o["titulo"][L])}</h3><p class="di-au">{e(o["autor"][L])}</p>')
            if o.get('aviso'): c.append(f'<p class="di-av">{e(o["aviso"][L] if isinstance(o["aviso"], dict) else t("inventada"))}</p>')
            c.append(f'<p class="di-le">{e(o["legenda"][L])}</p><p class="di-pq"><strong>{e(t("porque"))}</strong> {e(o["importa"][L])}</p>')
            if o.get('link'): c.append(f'<p class="di-lk"><a href="{pre}{o["link"]}">{e(rotulo(o["link"], i, L))}</a></p>')
            cred = o['acervo'][L] + '. ' + (f'{t("foto")}{dp} {o["foto"]}. ' if o['foto'] else '')
            c.append(f'<p class="di-cr">{e(cred)}<a href="{lurl}" rel="license noopener" target="_blank">{e(ln[i])}</a>. <a href="{e(o["pagina"])}" rel="noopener" target="_blank">{e(t("commons"))}</a></p></div></article>')
            h.append(''.join(c))
        h.append('</div></section>')
    h.append(f'<div class="di-fm"><h2>{e(t("fim_t"))}</h2>' + ''.join(f'<p>{e(x)}</p>' for x in T['fim'][i]) + '</div></div></div>')
    corpo = '\n'.join(h) + '\n'
    og = WK + next(o for o in O if o['id'] == 'biombo-namban')['k'] + '-1600.webp'
    cab = f'<title>{e(t("titulo"))}</title>\n<meta name="description" content="{e(t("desc"))}">\n<meta property="og:title" content="{e(t("titulo"))}">\n<meta property="og:description" content="{e(t("desc"))}">\n<meta property="og:image" content="{og}">\n'
    open(os.path.join(SAI, f'corpo-{V}-{L}.html'), 'w', encoding='utf8').write(corpo); open(os.path.join(SAI, f'cabeca-{L}.html'), 'w', encoding='utf8').write(cab)
    b = corpo.encode(); z = len(gzip.compress(b, 9)); na = len(t('abertura').split())
    diz(f'{L}: {len(b) // 1024} KB, {z / 1024:.1f} KB em gzip{"  <<< PASSOU DE 420 KB" if z > LIMITE else ""}; título {len(t("titulo"))}, descrição {len(t("desc"))}, abertura {na} palavras')
    if len(t('titulo')) > 60 or len(t('desc')) > 155: erro.append(f'título ou descrição longos em {L}')
    if re.search('[—–]', corpo + cab): erro.append(f'travessão em {L}: ' + re.search('.{30}[—–].{20}', corpo + cab).group(0))
diz(f'{N} obras na página' + (' (com as sem imagem: só para medir)' if TODAS else ''))
for nome, x in (('com "fora": true', fora), ('repetidas', rep), ('licença por conferir no Commons (ficam fora; quando souber, pôr {"licenca": "...", "foto": "..."} em AJUSTES)', lic), ('PROBLEMAS', erro)): diz(f'\n{nome}: {len(x)}' + ''.join('\n  ' + y for y in x))
diz(f'\nsem imagem em v1/leves-h: {len(falta)}' + ''.join(f'\n  lote {o.get("lote", "60")}: {o["id"]} | {o["arquivo"]}' for o in falta))
open(os.path.join(SAI, 'relatorio.txt'), 'w', encoding='utf8').write('\n'.join(rel) + '\n')
sys.exit(1 if erro else 0)
