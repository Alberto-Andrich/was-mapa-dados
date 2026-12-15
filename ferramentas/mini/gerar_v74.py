"""Gera v1/mini/mini-mapa-v74.js a partir da v73 (15/12/2026). Regra do Alberto (14/12 12h21): um só mapa interativo por aventureiro.
- Guilherme Kodja, Valter Patrial e Alexandre Socci tinham 2 mapas. Agora: o 1º mapa da página leva tudo (o mapa mais amplo + os pontos,
  linhas, áreas e rótulos do outro) e tem um seletor de vistas; o 2º fica oculto. Desfazer = voltar o modelo Aventureiros para a v73.
"""
import json, sys, copy
src = open('v1/mini/mini-mapa-v73.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
def t(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
def nm(p): return p[2]['pt'] if isinstance(p[2], dict) else p[2]
def bbde(c, pad=0.12):
    xs, ys = [], []
    for p in c.get('pts', []): xs.append(p[0]); ys.append(p[1])
    for l in c.get('lin', []):
        for q in l.get('p', []):
            if isinstance(q[0], (int, float)): xs.append(q[0]); ys.append(q[1])
    if c.get('bb'): return c['bb']
    mx = max(3, (max(xs) - min(xs)) * pad); my = max(2, (max(ys) - min(ys)) * pad)
    return [round(max(-180, min(xs) - mx), 1), round(min(180, max(xs) + mx), 1), round(max(-80, min(ys) - my), 1), round(min(84, max(ys) + my), 1)]
def junta(slug, base_i, det_i, vs, kt, cap):
    L = CFG[slug]; base = copy.deepcopy(L[base_i]); det = L[det_i]
    vdet = bbde(det)
    tem = {nm(p) for p in base.get('pts', [])}
    for p in det.get('pts', []):
        if nm(p) not in tem: base.setdefault('pts', []).append(copy.deepcopy(p)); tem.add(nm(p))
    for k in ('lin', 'ar', 'tx', 'rio'):
        v = det.get(k)
        if not v: continue
        if isinstance(v, list) and isinstance(base.get(k, []), list): base.setdefault(k, []).extend(copy.deepcopy(v))
        elif k not in base: base[k] = copy.deepcopy(v)
    base.pop('bb', None)
    todos = bbde(base)
    base['vs'] = [{'n': vs[0], 'bb': todos}, {'n': vs[1], 'bb': vdet}]
    base['kt'] = kt; base['cap'] = cap
    CFG[slug] = [base, 'oculta']
    return base
junta('guilherme-kodja', 1, 0,
      [t('Tudo', 'Everything', 'Todo', 'Tout'), t('Laje de Santos e Ilhabela', 'Laje de Santos and Ilhabela', 'Laje de Santos e Ilhabela', 'Laje de Santos et Ilhabela')],
      t('O mar de Guilherme Kodja', 'Guilherme Kodja’s sea', 'El mar de Guilherme Kodja', 'La mer de Guilherme Kodja'),
      t('O mar de Guilherme Kodja: Santos, a Laje de Santos, Alcatrazes e Ilhabela, e a travessia do Atlântico de 2022, num só mapa.',
        'Guilherme Kodja’s sea: Santos, Laje de Santos, Alcatrazes and Ilhabela, and the 2022 Atlantic crossing, on a single map.',
        'El mar de Guilherme Kodja: Santos, la Laje de Santos, Alcatrazes e Ilhabela, y la travesía del Atlántico de 2022, en un solo mapa.',
        'La mer de Guilherme Kodja : Santos, la Laje de Santos, Alcatrazes et Ilhabela, et la traversée de l’Atlantique de 2022, sur une seule carte.'))
junta('valter-patrial', 1, 0,
      [t('Pelo mundo', 'Around the world', 'Por el mundo', 'Dans le monde'), t('Pantanal', 'Pantanal', 'Pantanal', 'Pantanal')],
      t('Valter Patrial, do Pantanal ao mundo', 'Valter Patrial, from the Pantanal to the world', 'Valter Patrial, del Pantanal al mundo', 'Valter Patrial, du Pantanal au monde'),
      t('Os lugares de Valter Patrial no Pantanal e pelo mundo, num só mapa.', 'Valter Patrial’s places in the Pantanal and around the world, on a single map.',
        'Los lugares de Valter Patrial en el Pantanal y por el mundo, en un solo mapa.', 'Les lieux de Valter Patrial dans le Pantanal et dans le monde, sur une seule carte.'))
junta('alexandre-socci', 1, 0,
      [t('Pelo mundo', 'Around the world', 'Por el mundo', 'Dans le monde'), t('Ártico', 'Arctic', 'Ártico', 'Arctique')],
      t('Lugares onde Socci fotografou e filmou', 'Places where Socci has photographed and filmed', 'Lugares donde Socci fotografió y filmó', 'Lieux où Socci a photographié et filmé'),
      t('Os lugares de Alexandre Socci pelo mundo e no Ártico, num só mapa.', 'Alexandre Socci’s places around the world and in the Arctic, on a single map.',
        'Los lugares de Alexandre Socci por el mundo y en el Ártico, en un solo mapa.', 'Les lieux d’Alexandre Socci dans le monde et dans l’Arctique, sur une seule carte.'))
head = src[:a].replace('/* WAS · mini mapa interativo · v73', '/* WAS · mini mapa interativo · v74 (15/12/2026): = v73 + um mapa só nos perfis de Guilherme Kodja, Valter Patrial e Alexandre Socci (o 2º fica oculto; seletor de vistas). v73', 1)
if head == src[:a]: head = '/* WAS · mini mapa interativo · v74 (15/12/2026): = v73 + um mapa só em Guilherme Kodja, Valter Patrial e Alexandre Socci. */\n' + head
novo = head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
open('v1/mini/mini-mapa-v74.js', 'w', encoding='utf8').write(novo)
for s in ('guilherme-kodja', 'valter-patrial', 'alexandre-socci'):
    b = CFG[s][0]; print(s, len(b.get('pts', [])), 'pts', len(b.get('lin', [])), 'lin', [v['bb'] for v in b['vs']])
