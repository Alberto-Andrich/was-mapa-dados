"""python3 -B conferir_textos.py : confere ast, campos, tamanhos, travessão, links e mapa dos 14 textos desta pasta. Aceita link entre eles. Foto por escolher só é listada."""
import ast, glob, importlib, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); R = os.path.abspath(A + '/../../..')
import comum_br as C
M = R + '/ferramentas/destinos/fauna-2026-12-29'; sys.path.insert(0, M); mod = importlib.import_module('porto_jofre').D
idx = {i['p'] for i in json.load(open(R + '/v1/busca/indice.json'))['itens']} | {'/world/adventure-map', '/world/great-explorers'} | {'/destinations/' + s for s in json.load(open(R + '/ferramentas/guias/ids.json')).values()} | {'/destinations/' + s for x in ('7eua', '4br') for s in json.load(open(R + f'/ferramentas/destinos/parques-{x}-2027-01/ids.json'))}; ruim = 0; novos = {'/destinations/' + os.path.basename(p)[:-3] for p in glob.glob(A + '/*-park*.py')}
def txt(x): return x if isinstance(x, str) else ' '.join(map(txt, x))
for p in sorted(glob.glob(A + '/*-park*.py')):
    ast.parse(open(p).read()); D = importlib.import_module(os.path.basename(p)[:-3]).D; e = []
    if set(mod) - set(D) or set(D) - set(mod): e.append(('campos', set(mod) ^ set(D)))
    if '/destinations/' + D['slug'] in idx: e.append('slug existe')
    lo0, lo1, la0, la1 = D['mm']['bb']
    if not all(lo0 < x[0] < lo1 and la0 < x[1] < la1 for x in [D['mm']['c']] + D['mm']['pts']): e.append('mapa')
    for z in D['galeria']:
        if z['w'] < 1600 or z['w'] < z['h']: e.append(('foto', z['arquivo']))
    if re.search(r"@[A-Z]\d", json.dumps(D, ensure_ascii=False)) or len(D['galeria']) < 3: print('FALTA FOTO (não para):', D['slug'], '| galeria', len(D['galeria']), 'de 3 | marcas', sorted(set(re.findall(r'@[A-Z]\d\w*', json.dumps(D, ensure_ascii=False)))))
    tudo = json.dumps(D, ensure_ascii=False).lower()
    if 'araguaia-national-park' in tudo or 'tanaru' in tudo: e.append('link para o Araguaia ou o Tanaru, que estão fora')
    if re.search(r'\busted(es)?\b', json.dumps(D['es'], ensure_ascii=False).lower()): e.append('usted no espanhol')
    for l in C.LG:
        c = D[l]
        if set(c) != set(mod['pt']): e.append((l, set(c) ^ set(mod['pt'])))
        for k, v in D['pt'].items():
            if isinstance(v, (list, tuple)) and len(v) != len(c[k]): e.append((l, k, 'itens'))
        if len(c['seo_t']) > 65 or not 110 <= len(c['seo_d']) <= 160 or len(c['resumo']) > 330: e.append((l, 'seo', len(c['seo_t']), len(c['seo_d']), len(c['resumo'])))
        t = ' '.join(txt(v) for k, v in c.items() if k not in ('name', 'src'))
        if '—' in t or '–' in re.sub(r'\d–\d', '', t): e.append((l, 'travessão'))
        if l == 'fr' and re.search(r'(?<![\u00a0 \d])[:;?!](?!/)', re.sub(r'<[^>]+>|https?\S+', '', t)): e.append((l, 'espaço antes do sinal', re.search(r'.{12}(?<![\u00a0 \d])[:;?!](?!/)', re.sub(r'<[^>]+>', '', t)).group(0)))
        h = ' '.join(c['hist'])
        for a, u in D['xl'][l]:
            if a not in h: e.append((l, 'xl', a))
        pre = '' if l == 'pt' or not C.PREFIXO else '/' + l
        links = re.findall(r'href="(/[^"]+)"', t) + [x[0] for x in c['exp'] + c['near']] + [u for _, u in D['xl'][l]]
        for u in links:
            if not u.startswith(pre + '/') or u[len(pre):] not in idx | novos: e.append((l, 'link', u))
        if len(c['exp']) < 3: e.append((l, 'exp'))
        print(D['slug'], l, '| palavras', len(re.sub(r'<[^>]+>', ' ', t).split()), '| links', len(set(links)), '| seo', len(c['seo_t']), len(c['seo_d']), len(c['resumo']))
    ruim += len(e); print('  ', 'CERTO' if not e else e)
sys.exit(1 if ruim else 0)
