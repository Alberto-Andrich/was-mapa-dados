"""Gera v1/mini/mini-mapa-v78.js a partir da v77 (15/12/2026, Alberto: um mapa da WAS por página, também nas reportagens).
Reportagem Antártica (/mundo-was/antarctica): os 3 mapas viram um só (o 1º da página), com as vistas
"Lugares da reportagem", "Corrida ao Polo Sul" e "Expedição Endurance"; os outros 2 ficam ocultos.
Desfazer = voltar a página da reportagem para a v68.
"""
import json, copy
src = open('v1/mini/mini-mapa-v77.js', encoding='utf8').read()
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

b = junta('antarctica', [t('Lugares da reportagem', 'Places in this story', 'Lugares del reportaje', 'Lieux du reportage'),
                         t('Corrida ao Polo Sul', 'Race to the South Pole', 'Carrera al Polo Sur', 'Course au pôle Sud'),
                         t('Expedição Endurance', 'Endurance expedition', 'Expedición Endurance', 'Expédition Endurance')],
      t('A Antártica e os lugares desta reportagem, com as rotas da corrida ao Polo e da expedição Endurance, num só mapa. Use as vistas para ir a cada história. ',
        'Antarctica and the places in this story, with the routes of the race to the Pole and of the Endurance expedition, on a single map. Use the views to go to each story. ',
        'La Antártida y los lugares de este reportaje, con las rutas de la carrera al Polo y de la expedición Endurance, en un solo mapa. Use las vistas para ir a cada historia. ',
        'L’Antarctique et les lieux de ce reportage, avec les routes de la course au pôle et de l’expédition Endurance, sur une seule carte. Utilisez les vues pour aller à chaque histoire. '),
      t('A Antártica desta reportagem', 'The Antarctica of this story', 'La Antártida de este reportaje', 'L’Antarctique de ce reportage'))
for v, (c, z) in zip(b['vs'], [([-60, -85], 0.9), ([180, -83.5], 1.6), ([-42, -66], 1.8)]): v['c'] = c; v['z'] = z
code = src[fim:]
head = src[:a].replace('/* WAS · mini mapa interativo · v', '/* WAS · mini mapa interativo · v78 (15/12/2026): = v77 + um mapa só na reportagem Antártica. Antes: v', 1)
open('v1/mini/mini-mapa-v78.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + code)
print(len(b['pts']), len(b.get('lin', [])), [v.get('c') for v in b['vs']])
