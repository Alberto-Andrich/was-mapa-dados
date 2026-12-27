"""Confere dados-lote-3.json e mapas-lote-3.json. Uso: python3 conferir_lote3.py [países.geojson]
Países: ne_10m_admin_0_countries.geojson do Natural Earth (sem ele, só confere caixas)."""
import json, math, os, re, sys, copy
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../../v1/mini/'; LG = ('pt', 'en', 'es', 'fr')
S = json.load(open(A + '/dados-lote-3.json')); M = json.load(open(A + '/mapas-lote-3.json')); from fontes import F
def cfgs(f): s = open(V + f, encoding='utf8').read(); return json.JSONDecoder().raw_decode(s[s.find('const CFG=') + 10:])[0]
B = {'destinos': cfgs('mini-mapa-destinos-v88.js'), 'exploradores': cfgs('mini-mapa-v144.js')}
ERR, AV = [], []; e = ERR.append
km = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), a[1] - b[1]) * 111.2
# região certa de cada página: lon mín, lon máx, lat mín, lat máx, países
R = {'nepal': (83.2, 88.9, 26.8, 28.95, 'Nepal China India'), 'paq': (74, 77, 34.9, 36.2, 'Pakistan China')}
REG = {**{s: R['nepal'] for s in 'mount-everest lhotse cho-oyu annapurna-i dhaulagiri makalu manaslu kangchenjunga'.split()}, **{s: R['paq'] for s in 'k2 broad-peak gasherbrum-i nanga-parbat'.split()},
 'mount-kosciuszko': (148.1, 148.6, -36.6, -36.3, 'Australia'), 'vinson-massif': (-86.3, -85.3, -78.6, -78.4, 'Antarctica'), 'ojos-del-salado': (-70.6, -67.5, -28, -26.6, 'Chile Argentina'), 'carlsbad-caverns': (-105, -104, 31.7, 32.6, 'United States of America'),
 'caves-of-drach': (3.1, 3.45, 39.45, 39.65, 'Spain'), 'blue-grotto-capri': (14.1, 14.45, 40.5, 40.7, 'Italy'), 'eisriesenwelt': (13, 13.35, 47.35, 47.6, 'Austria'), 'frasassi-caves': (12.8, 13.1, 43.3, 43.5, 'Italy'), 'skocjan-caves': (13.8, 14.1, 45.55, 45.75, 'Slovenia'),
 'waitomo-caves': (174.7, 175.3, -38.4, -38.1, 'New Zealand'), 'mammoth-cave': (-86.55, -85.8, 36.9, 37.4, 'United States of America'), 'banff-national-park': (-117.5, -114.9, 50.6, 52.4, 'Canada'), 'manu-national-park': (-72.7, -70.4, -13.7, -11.1, 'Peru'),
 'aleutian-islands': (-180, -160, 51, 56, 'United States of America'), 'cape-horn': (-69.6, -66, -56.2, -54.5, 'Chile Argentina'), 'santorini-volcano': (24.2, 26.6, 36.1, 37.3, 'Greece'), 'ss-thistlegorm': (32.9, 35, 26.9, 28.7, 'Egypt'), 'valdes-peninsula': (-65.5, -63.3, -43.4, -41.9, 'Argentina'), 'john-rae': (-96, -92, 57, 60, 'Canada')}
CLICHE = r'imperd[ií]ve|imperdible|deslumbra|paradis|paraíso|paradise|tirar o fôlego|breathtaking|stunning|hidden gem|must-see|nestled|joia|joya|joyau|à couper le souffle|époustoufl|mágic|magical|magique|inesquecíve|inolvidable|unforgettable|inoubliable|impresionante|impressionante|incontournable|imprescindible|de tirar|quitar el aliento|único no mundo|once in a lifetime|spectacular|espetacular|espectacular|spectaculaire|icônic|iconic|icónic|emblemátic'
PAIS = None  # Capri não está no Natural Earth: 9 km de folga só ali
if len(sys.argv) > 1:
    from shapely.geometry import shape, Point
    PAIS = {f['properties'].get('ADMIN') or f['properties'].get('NAME'): shape(f['geometry']) for f in json.load(open(sys.argv[1]))['features']}
def coord(s, p, q):
    if s in REG:
        x0, x1, y0, y1, ps = REG[s]
        if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1): e(f'{s}: {q} {p[:2]} fora da região' + (' (lon e lat trocadas?)' if x0 <= p[1] <= x1 and y0 <= p[0] <= y1 else ''))
        elif PAIS:
            d = min(PAIS[n].distance(Point(p[0], p[1])) * 111 for n in re.findall('United States of America|New Zealand|\\w+', ps))
            if d > (9 if s == 'blue-grotto-capri' else 4): e(f'{s}: {q} a {d:.0f} km do país')
def textos(s, o, cam=''):
    if isinstance(o, dict):
        if 'pt' in o or 'en' in o:
            if set(o) != set(LG) or not all(isinstance(o[l], str) and o[l].strip() for l in LG): e(f'{s}{cam}: falta língua {sorted(o)}'); return
            for l in LG:
                t = o[l]
                if '—' in t: e(f'{s}{cam}.{l}: travessão longo')
                if re.search(CLICHE, re.sub('Gruta do Paraíso|Paradise Cave|cueva del Paraíso|grotte du Paradis', '', t), re.I): e(f'{s}{cam}.{l}: palavra de propaganda: {t[:80]}')
                if '  ' in t or ' .' in t or ' ,' in t or '..' in t: e(f'{s}{cam}.{l}: pontuação: {t[:80]}')
                if "'" in t: e(f'{s}{cam}.{l}: apóstrofo reto: {t[:80]}')
            if len(o['pt']) > 60 and len({o[l] for l in LG}) < 4: e(f'{s}{cam}: texto repetido entre línguas')
        else: [textos(s, v, f'{cam}.{k}') for k, v in o.items() if k not in ('trocas', 'fora', 'obs')]
    elif isinstance(o, list): [textos(s, v, f'{cam}[{i}]') for i, v in enumerate(o)]
if len(S) != 35: e(f'{len(S)} páginas, eram 35')
FX = {(v[0], v[1]) for v in F.values()}; n = {'pts': 0, 'lin': 0, 'rio': 0, 'tx': 0}
for s, d in S.items():
    textos(s, d); ent = d.get('entra', {}); base = B[d['tipo']][s]; base = base[0] if isinstance(base, list) else base
    velhos = {tuple(p[:2]) for p in base['pts']} | {tuple(q) for l in base.get('lin', []) + base.get('rio', []) for q in l['p']}
    for k in n: n[k] += len(ent.get(k, []))
    for p in ent.get('pts', []):
        coord(s, p, p[2]['pt'])
        if tuple(p[:2]) not in FX: e(f'{s}: {p[2]["pt"]} sem linha em fontes.py')
        if p[3] not in ('cid', 'poi'): e(f'{s}: tipo {p[3]}')
        if any(km(p, q) < .3 for q in M[s][0]['pts'] if q[:2] != p[:2]) if isinstance(M[s], list) else any(km(p, q) < .3 for q in M[s]['pts'] if q[:2] != p[:2]): AV.append(f'{s}: {p[2]["pt"]} a menos de 300 m de outro ponto')
    for l in (M[s][0] if isinstance(M[s], list) else M[s]).get('lin', []) if s in M else []:
        if not l.get('cru') and not l.get('al'): e(f'{s}: linha sem cru nem al')
    for l in ent.get('lin', []):
        if not all('n' in l and 'd' in l and 'lg' in l for _ in '1'): e(f'{s}: linha sem texto')
        for g in LG:
            if d['aviso'][g] not in l['d'].get(g, ''): e(f'{s}: linha sem aviso em {g}')
        for q in l['p']:
            coord(s, q, l['n']['pt'])
            if tuple(q) not in FX: e(f'{s}: vértice {q} sem linha em fontes.py')
        for a, b in zip(l['p'], l['p'][1:]):
            if not .3 < km(a, b) < 45: e(f'{s}: {l["n"]["pt"]}: {km(a, b):.1f} km entre {a} e {b}')
            elif km(a, b) > 24: AV.append(f'{s}: {l["n"]["pt"]}: trecho reto de {km(a, b):.0f} km')
    for l in ent.get('rio', []):
        [coord(s, q, l['n']['pt']) for q in l['p']]
        for a, b in zip(l['p'], l['p'][1:]):
            if km(a, b) > 45: e(f'{s}: {l["n"]["pt"]}: {km(a, b):.0f} km entre pontos')
    for x in ent.get('tx', []): coord(s, x, str(x[2]['pt']))
    if (ent.get('lin') or ent.get('rio')) and not d.get('cap'): e(f'{s}: sem legenda com o aviso')
    if d['tipo'] == 'destinos' and (d.get('so') or 'sem rota' in d['estado'] or 'retida' in d['estado']) and not d.get('alt'): e(f'{s}: sem texto novo para leitor de tela')
    if s in M:
        m = M[s][0] if isinstance(M[s], list) else M[s]
        if d['tipo'] == 'destinos' and m.get('px') != 1: e(f'{s}: sem px')
        if m.get('bb'):
            x0, x1, y0, y1 = m['bb']
            for p in ent.get('pts', []) + ent.get('tx', []) + [q for l in ent.get('lin', []) for q in l['p']]:
                if not ((x0 <= p[0] <= x1 or x0 <= p[0] - 360 <= x1) and y0 <= p[1] <= y1): e(f'{s}: {p[:2]} fora do quadro inicial {m["bb"]}')
        for k in ('pts', 'lin', 'rio', 'tx', 'kx'):  # nada some sem estar escrito em trocas
            if len(m.get(k, [])) != len(base.get(k, [])) + len(ent.get(k, [])) - (sum(1 for t in d.get('trocas', []) if t.get('sai')) if k == 'pts' else 0): e(f'{s}: {k} não bate com a v88')
if 'asmara' in S or 'elbrus' in S: e('Asmara e Elbrus não têm mapa')
j = json.dumps(M['hang-son-doong']) + json.dumps(M['carlsbad-caverns'])
if '106.2875' in j or '-104.5031' in j: e('entrada de caverna fechada ainda no mapa')
if S['carstensz-pyramid'].get('entra'): e('Carstensz com acesso')
# segunda leitura (26/12/2026)
u = lambda m: m[0] if isinstance(m, list) else m
for s in ('k2', 'broad-peak', 'gasherbrum-i', 'nanga-parbat'):
    if S[s].get('entra'): e(f'{s}: entrou coisa nova no mapa do Paquistão')
    if [l['n'] for l in u(M[s])['lin']] != [l['n'] for l in u(B['destinos'][s])['lin']]: e(f'{s}: as linhas não são só as históricas da v88')
    if any('26/12/2026' not in S[s]['cap'][l] for l in ('pt', 'es', 'fr')) or '26 December 2026' not in S[s]['cap']['en']: e(f'{s}: legenda sem a data dos avisos')
h = u(M['hang-son-doong'])
if h.get('p') or h.get('so') != 1: e('Sơn Đoòng: o alfinete da camada Cavernas (entrada exata) volta a aparecer')
if any(km(q, [106.2875, 17.4569]) < 1 for q in [p[:2] for p in h['pts']] + [q for l in h['lin'] for q in l['p']]): e('Sơn Đoòng: ponto a menos de 1 km da entrada')
r = u(M['john-rae'])['lin'][2]['p']
if r[0] != [-92.3, 57.0] or [-94.17, 58.77] in r: e('John Rae: a linha de 1853 não sai de York Factory')
for s, m in M.items():  # toda linha com trecho reto de mais de 20 km avisa na ficha
    for l in u(m).get('lin', []):
        if max(km(a, b) for a, b in zip(l['p'], l['p'][1:])) > 20:
            for g, w in (('pt', 'proximad|simplificad'), ('en', 'pproximate|implified'), ('es', 'proximad|implificad'), ('fr', 'pproximati|implifi')):
                if not re.search(w, l.get('d', {}).get(g, '')): e(f'{s}: {l["n"]} com trecho reto longo sem aviso em {g}')
for s, d in S.items():  # quem tem rota nova, trecho reto longo ou estrada em poucos pontos avisa também na legenda
    ls = u(M[s]).get('lin', []) if s in M else []
    if d.get('cap') and (d.get('entra', {}).get('lin') or d.get('entra', {}).get('rio') or s in ('k2', 'broad-peak', 'gasherbrum-i', 'nanga-parbat', 'hang-son-doong')):
        for l, a in (('pt', 'Traçado aproximado, não serve para navegação.'), ('en', 'Approximate route, not for navigation.'), ('es', 'Trazado aproximado, no sirve para la navegación.'), ('fr', 'Tracé approximatif, à ne pas utiliser pour la navigation.')):
            if a not in d['cap'][l]: e(f'{s}: legenda sem o aviso em {l}')
print('entram:', n, '| páginas:', len(S), '| países conferidos:', bool(PAIS)); [print('AVISO', a) for a in AV]
print('\n'.join('ERRO ' + x for x in ERR) if ERR else 'TUDO CERTO'); sys.exit(bool(ERR))
