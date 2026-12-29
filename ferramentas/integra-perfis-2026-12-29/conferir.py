"""Confere saida/ antes de instalar: mini-mapa, categorias, scripts, heróis, filas dos guias e eventos. Não grava nada.
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/conferir.py"""
import glob, json, os, re, subprocess, sys
import comum, lugares, lote
from comum import CFG, IDS, J, LG, R, S
Ps = comum.carrega(); er = []; e = er.append; B = {x['p'] for x in J(R + '/v1/busca/indice.json')['itens']} | {'/explorers/' + P['slug'] for P in Ps.values()}
assert len(Ps) == 22 and len({IDS[P['slug']]['id'] for P in Ps.values()}) == 22 and all(re.fullmatch('[0-9a-f]{24}', IDS[P['slug']]['id']) for P in Ps.values())
mm = glob.glob(S + '/v1/mini/mini-mapa-v*.js'); assert len(mm) == 1; t = open(mm[0], encoding='utf-8').read(); C, _ = json.JSONDecoder().raw_decode(t[t.index('const CFG=') + 10:])
for n, P in Ps.items():
    c = C.get(P['slug'])
    if not c: e(n + ' fora do mini-mapa'); continue
    for q in c['pts']:
        x = q[0] + (360 if q[0] < c['bb'][0] and c['bb'][1] > 180 else 0); vis = [c['bb']] + [v['bb'] for v in c.get('vs', [])]
        if not any(b[0] <= x <= b[1] and b[2] <= q[1] <= b[3] for b in vis): e(f"{n}: {q[2]['pt']} fora de todas as vistas")
corpo = {i['fieldData']['slug']: i['fieldData']['corpo'] for f in ('exploradores-pessoas-1.json', 'herois-artistas-1.json') for i in J(f'{R}/ferramentas/cms/fila/{f}')['itens']} | {i['fieldData']['slug']: i['fieldData']['corpo'] for i in J(comum.PES + '/fila/exploradores-pessoas-2.json')['itens']}
sem = [s for s in corpo if 'dw-fig-map' not in corpo[s]]; print('perfis SEM figura de mapa no corpo (o mini-mapa não aparece neles):', len(sem), sem)
prontos = {P['slug'] for l in comum.prontos() for n in comum.LOTES[l] for P in [Ps[n]]}; vistos = set()
cats = glob.glob(S + '/v1/exploradores/cat-*'); assert len(cats) == 1
for a in sorted(os.listdir(cats[0])):
    for i in J(f'{cats[0]}/{a}')['itens']:
        if i['s'] in {P['slug'] for P in Ps.values()}:
            vistos.add(i['s'])
            if not os.path.exists(comum.acha(i['f'].split('.workers.dev/')[1])): e(f"{a} {i['s']}: falta {i['f'].split('/')[-1]}")
            for l in LG:
                for k in ('n', 'k', 'r', 'a', 'o', 'cr'):
                    v = i['L'][l].get(k, '')
                    if not v or re.search('—|undefined|\\[\\[', v): e(f"{a} {i['s']} {l} {k}: {v[:60]!r}")
if vistos != prontos: print('categorias: nem todos os prontos entraram' if vistos < prontos else 'categorias: entrou gente sem foto', sorted(vistos ^ prontos)); e('categorias fora de passo com as fotos: rodar categorias.py')
print('nas categorias', len(vistos), '| ainda fora', sorted({P['slug'] for P in Ps.values()} - vistos))
for f in glob.glob(S + '/v1/**/*.js', recursive=True):
    r = subprocess.run(['node', '--check', f], capture_output=True, text=True); r.returncode and e(f + r.stderr)
for i in J(S + '/ferramentas/cms/fila/exploradores-pessoas-2.json')['itens']:
    f = i['fieldData']; im = re.findall(r"<img src='([^']+)'", f['corpo']) + [f['foto-de-compartilhamento-worker']]
    for u in im: os.path.exists(comum.acha(u.split('.workers.dev/')[1])) or e(f"{f['slug']}: falta {u}")
    if not re.fullmatch('[0-9a-f]{24}', i['id']): e('id ' + i['id'])
H = J(S + '/trocar/herois.json'); assert len({h['slug'] for h in H['herois']}) == len(H['herois']) == 42 and all(h['g'] in {g['id'] for g in H['grupos']} for h in H['herois'])
L = J(S + '/ferramentas/cms/fila/' + lugares.LER); assert L['colecao'] == lote.DEST and all(i['fieldData'] == {} for i in L['itens']) and len(L['itens']) % 4 == 0
for n in CFG['lugares']:
    for s in CFG['lugares'][n]: assert '/destinations/' + s in B and s in lugares.G, s
E = J(comum.B + '/eventos.json'); 
for x in E['eventos']:
    for l in x['l']: l['u'] in B or e(f"{x['id']}: {l['u']}")
for f in glob.glob(comum.B + '/**/*', recursive=True) + glob.glob(comum.B + '/*'):
    if os.path.isfile(f) and re.search(r'[\w.]+@[\w-]+\.\w{2,}', open(f, encoding='utf-8', errors='ignore').read()) and '/v1/' not in f and 'base-' not in f: e('parece e-mail em ' + f)
print(os.path.basename(mm[0]), '|', os.path.basename(cats[0]), '| heróis', len(H['herois']), '| guias', len(L['itens']) // 4, '| fatos', len(E['eventos'])); print('\n'.join('ERRO ' + x for x in er) or 'sem erro'); sys.exit(bool(er))
