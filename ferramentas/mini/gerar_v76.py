"""Gera v1/mini/mini-mapa-v75.js a partir da v74 (15/12/2026, Alberto: um mapa só também em grandes exploradores e destinos).
Um só mapa (o 1º da página) com seletor de vistas; os outros ficam ocultos: Roald Amundsen, Børge Ousland,
Parque Nacional do Iguaçu e Chapada dos Veadeiros. (Nordeste da Groenlândia fica como está: os dois mapas usam
coordenadas de desenho diferentes.) Desfazer = voltar os modelos Exploradores e Destinos para a v68.
"""
import json, copy
src = open('v1/mini/mini-mapa-v74.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
def t(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def nm(p): return json.dumps(p[2], ensure_ascii=False)
def bbde(c, pad=0.12):
    if c.get('bb'): return c['bb']
    xs, ys = [], []
    for p in c.get('pts', []): xs.append(p[0]); ys.append(p[1])
    for l in c.get('lin', []):
        for q in l.get('p', []):
            if isinstance(q[0], (int, float)): xs.append(q[0]); ys.append(q[1])
    mx = max(2, (max(xs) - min(xs)) * pad); my = max(2, (max(ys) - min(ys)) * pad)
    return [round(max(-180, min(xs) - mx), 1), round(min(180, max(xs) + mx), 1), round(max(-89, min(ys) - my), 1), round(min(89, max(ys) + my), 1)]
def junta(slug, vs, cap, kt=None):
    L = CFG[slug]; base = copy.deepcopy(L[0]); bbs = [bbde(x) for x in L]
    tem = {nm(p) for p in base.get('pts', [])}
    kx = {json.dumps(k, ensure_ascii=False) for k in base.get('kx', []) or []}
    for det in L[1:]:
        for p in det.get('pts', []):
            if nm(p) not in tem: base.setdefault('pts', []).append(copy.deepcopy(p)); tem.add(nm(p))
        for k in ('lin', 'ar', 'tx', 'rio'):
            v = det.get(k)
            if isinstance(v, list): base.setdefault(k, []).extend(copy.deepcopy(v))
        for k in det.get('kx', []) or []:
            j = json.dumps(k, ensure_ascii=False)
            if j not in kx: base.setdefault('kx', []).append(copy.deepcopy(k)); kx.add(j)
        for k in ('mz',):
            if det.get(k) and (not base.get(k) or det[k] > base[k]): base[k] = det[k]
    todos = bbde({k: v for k, v in base.items() if k != 'bb'}) if not L[0].get('bb') else L[0]['bb']
    base['vs'] = [{'n': vs[0], 'bb': todos}] + [{'n': n, 'bb': b} for n, b in zip(vs[1:], bbs[1:] if L[0].get('bb') else bbs)]
    if cap: base['cap'] = cap
    if kt: base['kt'] = kt
    CFG[slug] = [base] + ['oculta'] * (len(L) - 1)
    return base
junta('iguazu-national-park', [t('Parque', 'Park', 'Parque', 'Parc'), t('Cataratas', 'Falls', 'Cataratas', 'Chutes'), t('Garganta do Diabo', 'Devil’s Throat', 'Garganta del Diablo', 'Gorge du Diable')], None)
junta('chapada-dos-veadeiros-national-park', [t('Parque', 'Park', 'Parque', 'Parc'), t('São Jorge e as trilhas', 'São Jorge and the trails', 'São Jorge y los senderos', 'São Jorge et les sentiers')], None)
junta('roald-amundsen', [t('Tudo', 'Everything', 'Todo', 'Tout'), t('Ártico, 1903–1926', 'Arctic, 1903–1926', 'Ártico, 1903–1926', 'Arctique, 1903–1926'), t('Polo Sul, 1911–1912', 'South Pole, 1911–1912', 'Polo Sur, 1911–1912', 'Pôle Sud, 1911–1912')],
      t('As viagens de Amundsen no Ártico e a corrida ao Polo Sul, num só mapa.', 'Amundsen’s Arctic voyages and the race to the South Pole, on a single map.', 'Los viajes de Amundsen en el Ártico y la carrera al Polo Sur, en un solo mapa.', 'Les voyages d’Amundsen dans l’Arctique et la course au pôle Sud, sur une seule carte.'),
      t('Amundsen nos dois polos, 1903–1926', 'Amundsen at both poles, 1903–1926', 'Amundsen en los dos polos, 1903–1926', 'Amundsen aux deux pôles, 1903–1926'))
junta('borge-ousland', [t('Tudo', 'Everything', 'Todo', 'Tout'), t('Ártico', 'Arctic', 'Ártico', 'Arctique'), t('Travessia da Antártida', 'Crossing of Antarctica', 'Travesía de la Antártida', 'Traversée de l’Antarctique')],
      t('As expedições de Ousland no Ártico e a travessia da Antártida, num só mapa.', 'Ousland’s Arctic expeditions and his crossing of Antarctica, on a single map.', 'Las expediciones de Ousland en el Ártico y la travesía de la Antártida, en un solo mapa.', 'Les expéditions d’Ousland dans l’Arctique et sa traversée de l’Antarctique, sur une seule carte.'))
# vistas polares: centro e zoom do globo de cada mapa original (gzc, gz), em vez de bb
C0 = {'roald-amundsen': [([0, 25], 0.35), ([0, 82], 0.55), ([-165, -84], 1.3)],
      'borge-ousland': [([0, 25], 0.35), ([-30, 85], 0.75), ([60, -85], 1.0)]}
for slug, vv in C0.items():
    for v, (c, z) in zip(CFG[slug][0]['vs'], vv): v['c'] = c; v['z'] = z
code = src[fim:]
anc = "map.fitBounds([[x.bb[0],x.bb[2]],[x.bb[1],x.bb[3]]],{padding:30,duration:1600,essential:true,maxZoom:cfg.mz||11});"
assert code.count(anc) == 1
code = code.replace(anc, "if(x.c){map.flyTo({center:x.c.slice(0,2),zoom:x.z!=null?x.z:map.getZoom(),duration:1600,essential:true})}else "+anc)
src = src[:fim] + code
head = src[:a].replace('/* WAS · mini mapa interativo · v74 (15/12/2026):', '/* WAS · mini mapa interativo · v76 (15/12/2026): = v75 com o zoom da vista Polo Sul menor (Amundsen e Ousland). v75 = v74 + um mapa só em Amundsen, Ousland, Iguaçu e Chapada dos Veadeiros. v74:', 1)
open('v1/mini/mini-mapa-v76.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + code)
for s in ('iguazu-national-park', 'chapada-dos-veadeiros-national-park', 'roald-amundsen', 'borge-ousland'):
    b = CFG[s][0]; print(s, len(b['pts']), [(v.get('c'), v.get('z')) if v.get('c') else v['bb'] for v in b['vs']])
