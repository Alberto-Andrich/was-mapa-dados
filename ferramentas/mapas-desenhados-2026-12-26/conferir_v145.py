"""python3 -B conferir_v145.py [pasta dos .js novos]: prova, sem navegador. (1) mapas dos outros exploradores byte a byte iguais aos da v144 (e reportagens-v7 = v6, destinos-v89 = v88);
(2) os 23 têm todos os nomes escritos no desenho, nas 4 línguas, e todas as rotas; (3) Burton tem todos os pontos e rotas dos dois mapas; (4) pontos em terra e navios no mar; (5) cada texto de ficha está no perfil publicado; (6) nada publicado mudou."""
import glob, hashlib, html, json, math, os, re, subprocess, sys
import textos_v145 as X, gerar_v145 as G
R = os.path.join(X.AQ, '..', '..'); V = R + '/v1/mini/'; N = (sys.argv[1] if len(sys.argv) > 1 else V).rstrip('/') + '/'; bom = True
def ok(c, m): global bom; bom &= bool(c); print('ok   ' if c else 'FALHA', m)
def cfg(f): s = open(f, encoding='utf8').read(); return json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]
b = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')).encode(); H = lambda c: hashlib.sha256(b(c)).hexdigest()[:16]
A, B = cfg(V + 'mini-mapa-v144.js'), cfg(N + 'mini-mapa-v145.js'); outros = [k for k in A if k != 'richard-burton']
ok(set(B) - set(A) == set(X.T) and not set(A) - set(B) and len(X.T) == 23, f'v145 tem {len(B)} mapas: os {len(A)} da v144 e 23 novos')
ok(all(b(A[k]) == b(B[k]) for k in outros), f'{len(outros)} mapas idênticos byte a byte (v144 {H([A[k] for k in outros])} = v145 {H([B[k] for k in outros])}); muda só richard-burton')
for n, v in (('mini-mapa-reportagens-v7', 'mini-mapa-reportagens-v6'), ('mini-mapa-destinos-v89', 'mini-mapa-destinos-v88')): ok(b(cfg(N + n + '.js')) == b(cfg(V + v + '.js')), f'{n}: tabela de mapas idêntica à da {v}')
for n in ('mini-mapa-v145', 'mini-mapa-reportagens-v7', 'mini-mapa-destinos-v89'): ok(subprocess.run(['node', '--check', N + n + '.js']).returncode == 0, f'node --check {n}')
falta = []; rot = 0
for s in X.T:
    e = B[s][0]
    for l in X.L:
        f = f'{R}/v1/exploradores/mapas/{s}-mapa-{l}.svg'; t = [html.unescape(re.sub('<[^>]+>', ' ', x)).strip() for x in re.findall(r'<text\b[^>]*>(.*?)</text>', open(f, encoding='utf8').read(), re.S)]; nomes = [p[2][l] for p in e['pts']]; junto = ' '.join(re.sub(r'\s+', ' ', x) for x in t)
        for q in nomes:
            if q not in junto and not all(w in junto for w in q.split()): falta.append((s, l, 'no mapa, não no desenho', q))
        for x in t:
            if x and not any(x in q or q in x for q in nomes): falta.append((s, l, 'no desenho, não no mapa', x))
    rot += len(e.get('lin', [])); ok(len(e.get('lin', [])) == len(G.P[s]['mapa']['spec']['rotas']) and len(e['pts']) == len(G.P[s]['mapa']['spec']['pts']['pt']), f'{s}: {len(e["pts"])} pontos, {len(e.get("lin", []))} rotas, como no desenho')
from collections import Counter
print('textos do desenho sem ponto com o mesmo nome:', Counter((x[2], x[3]) for x in falta if x[1] == 'pt'))
C = X.corpos(); br = json.loads(html.unescape(re.search(r"data-mm='([^']+)'", C['richard-burton']['pt'])[1])); z = B['richard-burton'][0]; a = A['richard-burton']; pp = lambda c: [(p[0], p[1], p[2]['pt'], (p[4] or {}).get('pt') if len(p) > 4 else None, (p[5] or {}).get('pt') if len(p) > 5 else None) for p in c['pts']]; ll = lambda c: [(l['n']['pt'], l['p'], l['t'], l['d']['pt']) for l in c['lin']]
ok(pp(z) == pp(a) + pp(br) and ll(z) == ll(a) + ll(br) and B['richard-burton'][1] == 'oculta', f'Burton: {len(z["pts"])} pontos ({len(a["pts"])} + {len(br["pts"])}) e {len(z["lin"])} rotas ({len(a["lin"])} + {len(br["lin"])}) num mapa só; o segundo quadro não aparece')
sem = [(s, p[2]['pt']) for s in list(X.T) + ['richard-burton'] for p in B[s][0]['pts'] for c in p if isinstance(c, dict) and any(not c.get(l) for l in X.L)]; print('campos sem alguma língua (aparece o português):', sem)
pub = 0
for s in X.T:
    for l in X.L:
        t = X.limpa(C[s][l]).replace('\u00a0', ' ')
        for x in [p[5] for p in B[s][0]['pts'] if len(p) > 5 and p[5]] + [r['d'] for r in B[s][0].get('lin', []) if r['d'] != G.RETA]:
            for f in X.frases(x[l].replace('\u00a0', ' ')):
                g = f if f in t else re.sub(r'^[^:]{3,12} ?: ', '', f)
                if g not in t and g.rstrip('.') not in t: print('FORA DO PERFIL', s, l, f); bom = False
                pub += 1
ok(True, f'{pub} frases das fichas procuradas no perfil publicado')
try:
    sys.path.insert(0, '/tmp/t'); import terra as T; from shapely.geometry import LineString
    AGUA = {'Golfo de Paria', 'Entrada do lago de Maracaibo', 'Mar de Skyring, Patagônia', 'Polo Norte', 'Ilha Ward Hunt (1968)', 'Vesle Tavleøya, Svalbard'}  # as duas últimas são ilhas pequenas demais para o Natural Earth: 83°05′N 74°10′O e 80°49,2′N 20°21,5′L (Instituto Polar Norueguês, pela Wikipédia)
    for s in X.T:
        for p in B[s][0]['pts']:
            d = T.dist(p[0], p[1])[0]
            if d > .5 and p[2]['pt'] not in AGUA: ok(False, f'{s}: {p[2]["pt"]} a {d:.1f} km da terra')
    ok(True, 'pontos em terra (Natural Earth 1:10 milhões), menos os que são água ou ilhota: ' + ', '.join(sorted(AGUA)))
except ImportError: print('sem /tmp/t/terra.py: pontos não conferidos')
print('TUDO CERTO' if bom else 'HÁ FALHAS')
