"""Gera v1/mini/mini-mapa-v71.js a partir da v70 (14/12/2026, pedido do Alberto às 12h21).
Regra do Alberto: cada aventureiro e cada expedição tem só UM mapa interativo da WAS, com tudo daquele perfil.
- Perfil de aventureiro Roy Rudnick e Michelle Weiss: o mapa "Duas voltas" passa a ter tudo o que está no mapa da
  reportagem Mundo por Terra (duas voltas, trechos por navio/balsa, Latitude 70 e Expedição Patagônia), mais os pontos
  dos dois mapas antigos do perfil; o mapa "Latitude 70" sai da página (oculta).
- Seletor: Todas, 1ª volta, 2ª volta, Latitude 70, Expedição Patagônia (a escolha abre a ficha da rota).
- Código: config pode trazer "cap" (legenda do mapa nas 4 línguas), que troca o texto da legenda (o crédito fica).
"""
import json, sys, copy
src = open('v1/mini/mini-mapa-v70.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:])
fim += a
def t(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
mpt = copy.deepcopy(CFG['mundo-was--mundo-por-terra'][0])
roy = CFG['roy-rudnick-e-michelle-weiss']
# pontos dos mapas antigos do perfil que não estão no da reportagem
tem = {p[2]['pt'] if isinstance(p[2], dict) else p[2] for p in mpt['pts']}
for e in roy:
    if not isinstance(e, dict): continue
    for p in e.get('pts', []):
        n = p[2]['pt'] if isinstance(p[2], dict) else p[2]
        if n not in tem:
            mpt['pts'].append(copy.deepcopy(p)); tem.add(n)
mpt['kt'] = t('Lugares das viagens do Mundo por Terra', 'Places on the Mundo por Terra journeys', 'Lugares de los viajes de Mundo por Terra', 'Lieux des voyages de Mundo por Terra')
mpt['cap'] = t('As duas voltas ao mundo, a Expedição Patagônia e os três pontos do projeto Latitude 70, num só mapa.',
               'Both trips around the world, the Patagonia Expedition and the three Latitude 70 points, on a single map.',
               'Las dos vueltas al mundo, la Expedición Patagonia y los tres puntos del proyecto Latitud 70, en un solo mapa.',
               'Les deux tours du monde, l’expédition Patagonie et les trois points du projet Latitude 70, sur une seule carte.')
# seletor
def grupo(pref):
    return [i for i, l in enumerate(mpt['lin']) if (l.get('lg') or l.get('n') or {}).get('pt', '').startswith(pref)]
def bb(ix):
    xs = [q[0] for i in ix for q in mpt['lin'][i]['p'] if isinstance(q[0], (int, float))]
    ys = [q[1] for i in ix for q in mpt['lin'][i]['p'] if isinstance(q[0], (int, float))]
    mx = max(4, (max(xs) - min(xs)) * .08); my = max(3, (max(ys) - min(ys)) * .1)
    return [round(min(xs) - mx, 1), round(max(xs) + mx, 1), round(max(-80, min(ys) - my), 1), round(min(84, max(ys) + my), 1)]
v1, v2, pg = grupo('1ª volta ao mundo'), grupo('2ª volta ao mundo'), grupo('Expedição Patagônia')
if not (v1 and v2 and pg): sys.exit('grupos não achados')
old = {x['n']['pt']: x for x in mpt.get('vs', [])}
mpt['vs'] = [
    {'n': t('Todas as viagens', 'All journeys', 'Todos los viajes', 'Tous les voyages'), 'bb': old['As duas voltas ao mundo']['bb']},
    {'n': t('1ª volta, 2007–2009', '1st trip, 2007–2009', '1.ª vuelta, 2007–2009', '1er tour, 2007–2009'), 'bb': bb(v1), 'r': v1[0]},
    {'n': t('2ª volta, 2014–2017', '2nd trip, 2014–2017', '2.ª vuelta, 2014–2017', '2e tour, 2014–2017'), 'bb': bb(v2), 'r': v2[0]},
    {'n': old['Latitude 70']['n'], 'bb': old['Latitude 70']['bb']},
    {'n': t('Expedição Patagônia, 2024–2025', 'Patagonia Expedition, 2024–2025', 'Expedición Patagonia, 2024–2025', 'Expédition Patagonie, 2024–2025'), 'bb': bb(pg), 'r': pg[0]},
]
mpt['vs'][3]['n'].setdefault('fr', 'Latitude 70')
CFG['roy-rudnick-e-michelle-weiss'] = [mpt, 'oculta']
code = src[fim:]
anc = "if(L!=='pt'&&fig.hasAttribute('data-mm')) cfg=completaIdioma(cfg);"
if code.count(anc) != 1: sys.exit('âncora da legenda não encontrada')
code = code.replace(anc, anc + "\n   // v71: cfg.cap troca o texto da legenda do mapa (o crédito, em span, fica)\n   if(cfg&&cfg.cap){try{const fc=fig.querySelector('figcaption'),tn=fc&&[...fc.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());if(tn) tn.textContent=(typeof cfg.cap==='string'?cfg.cap:(cfg.cap[L]||cfg.cap.pt))+' '}catch(_){}}", 1)
head = src[:a].replace('/* WAS · mini mapa interativo · v70 (14/12/2026)', '/* WAS · mini mapa interativo · v71 (14/12/2026): = v70 + um mapa só no perfil de Roy Rudnick e Michelle Weiss (voltas, Latitude 70, Patagônia) e legenda por config (cap). v70 (14/12/2026)', 1)
novo = head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + code
open('v1/mini/mini-mapa-v71.js', 'w', encoding='utf8').write(novo)
print('ok', len(novo), 'pts', len(mpt['pts']), [(x['n']['pt'], x['bb'], x.get('r')) for x in mpt['vs']])
