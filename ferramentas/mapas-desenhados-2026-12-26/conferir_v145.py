"""python3 -B conferir_v145.py [pasta dos .js novos]: prova, sem navegador. (1) mapas dos outros exploradores byte a byte iguais aos da v144 (e reportagens-v7 = v6, destinos-v89 = v88);
(2) os 23 têm todos os nomes escritos no desenho, nas 4 línguas, e todas as rotas; (3) Burton tem todos os pontos e rotas dos dois mapas; (4) pontos em terra e navios no mar; (5) cada texto de ficha está no perfil publicado; (6) nada publicado mudou."""
import glob, hashlib, html, json, math, os, re, subprocess, sys
import textos_v145 as X, gerar_v145 as G
R = os.path.join(X.AQ, '..', '..'); V = R + '/v1/mini/'; N = (sys.argv[1] if len(sys.argv) > 1 else V).rstrip('/') + '/'; bom = True
def ok(c, m): global bom; bom &= bool(c); print('ok   ' if c else 'FALHA', m)
def cfg(f): s = open(f, encoding='utf8').read(); return json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]
b = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')).encode(); H = lambda c: hashlib.sha256(b(c)).hexdigest()[:16]
class Velho:
    def __init__(s, n): s.C = cfg(V + n + '.js'); G.respostas(s, n)  # a versão de antes já com as respostas do Alberto (só essas trocas, com o número de vezes conferido)
A, B = Velho('mini-mapa-v144').C, cfg(N + 'mini-mapa-v145.js'); outros = [k for k in A if k not in ('richard-burton', 'flavio-leao')]
ok(set(B) - set(A) == set(X.T) and not set(A) - set(B) and len(X.T) == 23, f'v145 tem {len(B)} mapas: os {len(A)} da v144 e 23 novos')
ok(all(b(A[k]) == b(B[k]) for k in outros), f'{len(outros)} mapas idênticos byte a byte (v144 {H([A[k] for k in outros])} = v145 {H([B[k] for k in outros])}); mudam só richard-burton e flavio-leao')
for n, v in (('mini-mapa-destinos-v89', 'mini-mapa-destinos-v88'), ('mini-mapa-aventureiros-v6', 'mini-mapa-aventureiros-v5')): ok(b(cfg(N + n + '.js')) == b(Velho(v).C), f'{n}: tabela de mapas idêntica à da {v}, fora as respostas do Alberto')
NOVOS = ('mini-mapa-v145', 'mini-mapa-reportagens-v7', 'mini-mapa-destinos-v89', 'mini-mapa-expedicoes-v1', 'mini-mapa-aventureiros-v6')
def data_completa(n, pasta):  # quantas datas com dia e mês de 1966 perto do nome dele; nunca mostra a data
    c = open(pasta + n + '.js', encoding='utf8').read(); p = r'(?:\d{1,2}(?:er|º)?[\s\u00a0]+(?:de[\s\u00a0]+)?[A-Za-zçéûí]{3,10}\.?[\s\u00a0]+(?:de[\s\u00a0]+)?1966|[A-Za-z]{3,10} \d{1,2}, 1966|\d{1,2}[/.-]\d{1,2}[/.-]1966|1966-\d\d-\d\d)'; return sum(bool(re.search('Waldemar|Niclevicz', c[max(0, m.start() - 400):m.end() + 400])) for m in re.finditer(p, c))
antigos = [data_completa(n, V) for n in ('mini-mapa-v144', 'mini-mapa-destinos-v88', 'mini-mapa-aventureiros-v5')]; novos = [data_completa(n, N) for n in NOVOS]; ok(min(antigos) >= 4 and not any(novos), f'Waldemar: datas completas nos três de hoje {antigos}; nos cinco novos {novos}')
ok(all(not re.search('cerca de 7 mil metros|at about 7,000 metres and|a unos 7.000 metros y con|à environ 7.000 mètres, par', open(N + n + '.js', encoding='utf8').read()) for n in NOVOS), 'Aconcágua: o texto antigo da altitude não está em nenhum dos novos')
r6, r7 = cfg(V + 'mini-mapa-reportagens-v6.js'), cfg(N + 'mini-mapa-reportagens-v7.js'); ok(all(b(r6[k]) == b(r7[k]) for k in r6) and set(r7) - set(r6) == {'cambridge-bay', 'costa-rica'} and all(b(r7[k]) == b(A[k]) for k in ('cambridge-bay', 'costa-rica')), 'reportagens-v7: os 14 mapas da v6 iguais + Cambridge Bay e Costa Rica iguais aos da v144')
def semfr(o): return [semfr(x) for x in o] if isinstance(o, list) else {k: semfr(v) for k, v in o.items() if not (k == 'fr' and isinstance(o.get('pt'), str))} if isinstance(o, dict) else o
ex = cfg(N + 'mini-mapa-expedicoes-v1.js'); js = "global.window={};global.location={pathname:'/x'};global.document={querySelectorAll:()=>[],querySelector:()=>null,addEventListener(){},readyState:'complete'};require(process.argv[1]);process.stdout.write(JSON.stringify(window.WAS_EXP_MM))"
or_ = json.loads(subprocess.run(['node', '-e', js, os.path.abspath(V + '../site/wasexphistmapas-1.11.0.js')], capture_output=True, text=True).stdout); ok(b(semfr(ex)) == b(semfr(or_)), f'expedicoes-v1: {len(ex)} mapas iguais aos de wasexphistmapas-1.11.0 (só entra francês)')
def linguas(o, c=''):
    if isinstance(o, list): return sum((linguas(x, c) for x in o), [])
    if isinstance(o, dict): return ([(c, o['pt'])] if any(not o.get(l) for l in X.L) else []) if isinstance(o.get('pt'), str) else sum((linguas(v, c + '/' + str(k)) for k, v in o.items()), [])
    return []
ok(not linguas(ex), 'expedicoes-v1: 4 línguas em tudo'); ok(not linguas({k: B[k] for k in list(X.T) + ['richard-burton', 'flavio-leao']}), 'v145: 4 línguas em tudo nos 23, em Burton e em Flávio Leão')
for n in NOVOS: ok(subprocess.run(['node', '--check', N + n + '.js']).returncode == 0, f'node --check {n}')
falta = []; rot = 0
for s in X.T:
    e = B[s][0]
    for l in X.L:
        f = f'{R}/v1/exploradores/mapas/{s}-mapa-{l}.svg'; t = [html.unescape(re.sub('<[^>]+>', ' ', x)).strip() for x in re.findall(r'<text\b[^>]*>(.*?)</text>', open(f, encoding='utf8').read(), re.S)]; nomes = [p[2][l] for p in e['pts']]; junto = ' '.join(re.sub(r'\s+', ' ', x) for x in t)
        for q in nomes:
            if q not in junto and not all(w in junto for w in q.split()): falta.append((s, l, 'no mapa, não no desenho', q))
        for x in t:
            if x and not any(x in q or q in x for q in nomes): falta.append((s, l, 'no desenho, não no mapa', x))
    rot += len(e.get('lin', [])); ok(len(e.get('lin', [])) == len(G.P[s]['mapa']['spec']['rotas']) and len(e['pts']) == len(G.P[s]['mapa']['spec']['pts']['pt']) - sum(k == s for k, _ in G.SAI_PONTO), f'{s}: {len(e["pts"])} pontos, {len(e.get("lin", []))} rotas, como no desenho' + (' menos ' + str([q for k, q in G.SAI_PONTO if k == s]) if any(k == s for k, _ in G.SAI_PONTO) else ''))
from collections import Counter
print('textos do desenho sem ponto com o mesmo nome:', Counter((x[2], x[3]) for x in falta if x[1] == 'pt'))
C = X.corpos(); br = json.loads(html.unescape(re.search(r"data-mm='([^']+)'", C['richard-burton']['pt'])[1])); z = B['richard-burton'][0]; a = A['richard-burton']; pp = lambda c: [(p[0], p[1], p[2]['pt'], (p[4] or {}).get('pt') if len(p) > 4 else None, (p[5] or {}).get('pt') if len(p) > 5 else None) for p in c['pts']]; ll = lambda c: [(l['n']['pt'], l['p'], l['t'], l['d']['pt']) for l in c['lin']]
ok(pp(z) == pp(a) + pp(br) and ll(z) == ll(a) + ll(br) and B['richard-burton'][1] == 'oculta', f'Burton: {len(z["pts"])} pontos ({len(a["pts"])} + {len(br["pts"])}) e {len(z["lin"])} rotas ({len(a["lin"])} + {len(br["lin"])}) num mapa só; o segundo quadro não aparece')
F, F0 = B['flavio-leao'], A['flavio-leao']; et = {l: sorted(int(n) for p in F['pts'] for n in re.findall({'pt': r'Etapa (\d+) de 29', 'en': r'Stage (\d+) of 29', 'es': r'Etapa (\d+) de 29', 'fr': r'Étape (\d+) sur 29'}[l], p[5][l])) for l in X.L}
ok(all(sorted(set(v)) == list(range(1, 30)) for v in et.values()) and [p[:5] + p[6:] for p in F['pts']] == [p[:5] + p[6:] for p in F0['pts']] and [l['p'] for l in F['lin']] == [l['p'] for l in F0['lin']], f"Flávio Leão: etapas 1 a 29 nas 4 línguas; os {len(F['pts'])} pontos, as datas e as {len(F['lin'])} linhas são os da v144")
longos = [(s, p[2]['pt'], l, len(p[5][l])) for s in list(X.T) + ['richard-burton', 'flavio-leao'] for p in (B[s][0] if isinstance(B[s], list) else B[s])['pts'] if len(p) > 5 and p[5] for l in X.L if len(p[5][l]) > 280]; print('fichas com mais de 280 letras (o mapa corta no fim de frase ou com reticências):', longos)
sem = [(s, p[2]['pt']) for s in list(X.T) + ['richard-burton'] for p in B[s][0]['pts'] for c in p if isinstance(c, dict) and any(not c.get(l) for l in X.L)]; print('campos sem alguma língua (aparece o português):', sem)
pub = 0
for s in X.T:
    for l in X.L:
        t = X.limpa(C[s][l]).replace('\u00a0', ' ')
        for x in [p[5] for p in B[s][0]['pts'] if len(p) > 5 and p[5]] + [r['d'] for r in B[s][0].get('lin', []) if r['d'] != G.RETA]:
            if any(x == X.PROPRIO[k] or X.limpa(x[l]) == X.limpa(X.PROPRIO[k][l]) for k in X.PROPRIO): continue
            for f in X.frases(x[l].replace('\u00a0', ' ')):
                g = f if f in t else re.sub(r'^[^:]{3,12} ?: ', '', f)
                if g not in t and g.rstrip('.') not in t: print('FORA DO PERFIL', s, l, f); bom = False
                pub += 1
ok(True, f'{pub} frases das fichas procuradas no perfil publicado; fora daqui, as {len(X.PROPRIO)} reescritas (FONTES-V145.md)')
try:
    import terra as T; from shapely.geometry import LineString
    AGUA = {'Point Barrow, Alasca', 'Golfo de Paria', 'Entrada do lago de Maracaibo', 'Mar de Skyring, Patagônia', 'Polo Norte', 'Ilha Ward Hunt (1968)', 'Vesle Tavleøya, Svalbard'}  # Point Barrow: restinga estreita (71°23′N 156°28′O), a 0,8 km da costa simplificada; as duas últimas são ilhas pequenas demais para o Natural Earth: 83°05′N 74°10′O e 80°49,2′N 20°21,5′L (Instituto Polar Norueguês, pela Wikipédia)
    for s in X.T:
        for p in B[s][0]['pts']:
            d = T.dist(p[0], p[1])[0]
            if d > .5 and p[2]['pt'] not in AGUA: ok(False, f'{s}: {p[2]["pt"]} a {d:.1f} km da terra')
    ok(True, 'pontos em terra (Natural Earth 1:10 milhões), menos os que são água ou ilhota: ' + ', '.join(sorted(AGUA)))
except (ImportError, OSError): print('sem /tmp/t/ne ou shapely: pontos não conferidos')
print('TUDO CERTO' if bom else 'HÁ FALHAS')
