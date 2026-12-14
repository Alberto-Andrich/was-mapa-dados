"""Gera v1/mini/mini-mapa-v70.js a partir da v68 (14/12/2026, 11h40). = v69 + ao escolher uma expedição no seletor, a ficha mostra essa expedição (campo r da vista = índice da linha).
Base v69 (pedido do Alberto às 10h52):
Muda só a config "beto-pandiani" (perfil de aventureiro /aventureiros-e-exploradores/beto-pandiani):
- os mapas "Rumo à Antártica" e "Beto Pandiani no Ártico" saem da página (oculta);
- fica um mapa só, "As travessias no mapa", com seletor por expedição (chips) e "Todas";
- Rota Polar completa: reboque por estrada de Port Townsend/Seattle a Tuktoyaktuk + paradas
  Paulatuk, Kugluktuk, Cambridge Bay, Gjoa Haven, Estreito de Bellot, Port Leopold (dados da
  config da reportagem Rota Polar, já conferidos);
- cada linha (ficha) termina com Início / Fim / Paradas nas 4 línguas.
O código é igual ao da v68."""
import json, sys, copy
src = open('v1/mini/mini-mapa-v68.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:])
fim += a
bp = CFG['beto-pandiani']
rp = CFG['mundo-was--rota-polar'][0]
w = bp[2]
L4 = ('pt', 'en', 'es', 'fr')
def t(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

# 1. reboque por estrada (linha 7), mesma cor da Rota Polar, tracejada
road = copy.deepcopy(next(l for l in rp['lin'] if l['p'][0] == [-122.76, 48.12]))
w['lin'].append({'c': w['lin'][6]['c'], 't': 'dash', 'p': road['p'], 'n': road['n'], 'lg': road['lg'], 'd': road['d']})

# 2. paradas da Rota Polar
PAR = t('parada, 2022', 'stop, 2022', 'escala, 2022', 'escale, 2022')
DMAR = t('Parada da Rota Polar pela Passagem Noroeste, em 2022.', 'A Polar Route stop along the Northwest Passage, in 2022.', 'Escala de la Ruta Polar por el Paso del Noroeste, en 2022.', 'Escale de la Rota Polar par le passage du Nord-Ouest, en 2022.')
DEST = t('Rota Polar, 2022: ponto do caminho por estrada que levou o Igloo até Tuktoyaktuk.', 'Polar Route, 2022: a point on the road journey that took the Igloo to Tuktoyaktuk.', 'Ruta Polar, 2022: punto del camino por carretera que llevó el Igloo hasta Tuktoyaktuk.', 'Rota Polar, 2022 : étape de la route qui a conduit l’Igloo jusqu’à Tuktoyaktuk.')
def nome(n):
    n = dict(n); n.setdefault('fr', n['pt']); return n
for p in rp['pts']:
    nm = p[2]['pt']
    if nm in ('Paulatuk', 'Kugluktuk', 'Cambridge Bay', 'Gjoa Haven', 'Estreito de Bellot', 'Port Leopold'):
        sub = p[4] if len(p) > 4 and isinstance(p[4], dict) else PAR
        if nm == 'Port Leopold': sub = t('belugas, 2022', 'belugas, 2022', 'belugas, 2022', 'bélougas, 2022')
        w['pts'].append([p[0], p[1], nome(p[2]), p[3], sub, DMAR, 6])
    elif nm in ('Port Townsend', 'Whitehorse', 'Inuvik', 'Seattle'):
        sub = t('início por estrada, 2022', 'road start, 2022', 'inicio por carretera, 2022', 'départ par la route, 2022') if nm in ('Port Townsend', 'Seattle') else t('por estrada, 2022', 'by road, 2022', 'por carretera, 2022', 'par la route, 2022')
        w['pts'].append([p[0], p[1], nome(p[2]), p[3], sub, DEST, 7])

# 3. Início / Fim / Paradas no fim de cada ficha
def nm(p, l): return p[2].get(l) or p[2]['pt']
def idxs(p): return p[6] if isinstance(p[6], list) else [p[6]]
ROT = {'pt': ('Início', 'Fim', 'Paradas'), 'en': ('Start', 'End', 'Stops'), 'es': ('Inicio', 'Fin', 'Escalas'), 'fr': ('Départ', 'Arrivée', 'Escales')}
seq = {0: (['Miami'], ['Ilhabela'], []), 1: (['Puerto Montt'], ['Rio de Janeiro'], ['Cabo Horn']), 2: (['Ushuaia'], ['Península Antártica'], []),
       3: (['Nova York'], ['Sisimiut'], []), 4: (['Chile (Viña del Mar)'], ['Austrália'], []), 5: (['Cidade do Cabo'], ['Ilhabela'], []),
       6: (['Tuktoyaktuk'], ['Arctic Bay'], ['Paulatuk', 'Kugluktuk', 'Cambridge Bay', 'Gjoa Haven', 'Estreito de Bellot', 'Port Leopold']),
       7: (['Seattle', 'Port Townsend'], ['Tuktoyaktuk'], ['Whitehorse', 'Inuvik'])}
P = {p[2]['pt']: p for p in w['pts']}
for k, (ini, fi, pa) in seq.items():
    for n in ini + fi + pa:
        if n not in P: sys.exit('ponto não achado: ' + n)
    d = w['lin'][k]['d']
    for l in L4:
        r = ROT[l]
        j = lambda ns: ', '.join(nm(P[n], l) for n in ns)
        x = f' {r[0]}: {j(ini)}. {r[1]}: {j(fi)}.'
        if pa: x += f' {r[2]}: {j(pa)}.'
        d[l] = (d.get(l) or d['pt']) + x

# 4. seletor por expedição (chips) + Todas
def bb(k):
    xs, ys = [], []
    for q in w['lin'][k]['p'] + ([] if k != 6 else w['lin'][7]['p']):
        xs.append(q[0]); ys.append(q[1])
    for p in w['pts']:
        if k in idxs(p) or (k == 6 and 7 in idxs(p)): xs.append(p[0]); ys.append(p[1])
    mx = max(4, (max(xs) - min(xs)) * .12); my = max(3, (max(ys) - min(ys)) * .12)
    return [round(min(xs) - mx, 1), round(max(xs) + mx, 1), round(max(-80, min(ys) - my), 1), round(min(84, max(ys) + my), 1)]
vs = [{'n': t('Todas as travessias', 'All crossings', 'Todas las travesías', 'Toutes les traversées'), 'bb': [-215, 25, -66, 78]}]
for k in range(7):
    lg = dict(w['lin'][k]['lg']); lg.setdefault('fr', lg['pt'])
    vs.append({'n': lg, 'bb': bb(k), 'r': k})
w['vs'] = vs

CFG['beto-pandiani'] = ['oculta', 'oculta', w]
old = "map.fitBounds([[x.bb[0],x.bb[2]],[x.bb[1],x.bb[3]]],{padding:30,duration:1600,essential:true,maxZoom:cfg.mz||11})});"
if src.count(old) != 1: sys.exit('âncora do seletor não encontrada')
src = src.replace(old, "map.fitBounds([[x.bb[0],x.bb[2]],[x.bb[1],x.bb[3]]],{padding:30,duration:1600,essential:true,maxZoom:cfg.mz||11});if(x.r!=null){try{abreR(M,x.r,false)}catch(_){}}});")
novo = src[:a] + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
novo = novo.replace('/* WAS · mini mapa interativo · v68 (13/12/2026)', '/* WAS · mini mapa interativo · v70 (14/12/2026): = v69 + o seletor de expedição abre a ficha dela. v69: = v68 + mapa único das travessias de Beto Pandiani (perfil de aventureiro), com seletor por expedição e Rota Polar completa. v68 (13/12/2026)', 1)
open('v1/mini/mini-mapa-v70.js', 'w', encoding='utf8').write(novo)
print('ok', len(novo), [v['n']['pt'] for v in vs], [v['bb'] for v in vs])
print(w['lin'][6]['d']['pt'][-260:])
