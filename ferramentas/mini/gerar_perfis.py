"""Gera uma versão nova do mini mapa (v1/mini/mini-mapa-v<N>.js) a partir de outra, somando o mapa interativo da WAS
para perfis novos de Grandes exploradores (perfis/*.py, campo mapa.spec). 16/12/2026.
Uso: python3 ferramentas/mini/gerar_perfis.py <versão-base> <versão-nova> perfil1 [perfil2 ...]
Mesma regra da v77: rotas e pontos do perfil viram camada própria do mapa da WAS (k='V'). Desfazer = voltar o rodapé do modelo para a versão anterior."""
import json, sys, importlib, os
B = os.path.dirname(os.path.abspath(__file__)) + '/../exploradores'
sys.path[:0] = [B + '/perfis']
base, nova, mods = sys.argv[1], sys.argv[2], sys.argv[3:]
src = open(f'v1/mini/mini-mapa-v{base}.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
L = ('pt', 'en', 'es', 'fr'); COR = ['#ff5a4a', '#e3c463', '#7fc6ea', '#b48ef0']
def arco(sp):
    "menor faixa de longitude (graus) que contém pontos e rotas"
    xs = sorted({((x + 180) % 360 + 360) % 360 - 180 for x, y in [p[:2] for p in sp['pts']['pt']] + [q for r in sp['rotas'] for q in r]})
    if len(xs) < 2: return 0
    gaps = [xs[i + 1] - xs[i] for i in range(len(xs) - 1)] + [xs[0] + 360 - xs[-1]]
    return 360 - max(gaps)
def nomes_auto(sp, t):
    pts = sp['pts']  # 16/12 v96: "A → B" também para trecho único (antes repetia o título na legenda, junto dos lugares citados)
    def perto(p):  # o ponto nomeado mais próximo, a menos de ~0,7° (longitude corrigida pela latitude)
        import math
        d = [(math.hypot((((p[0] - q[0]) + 180) % 360 - 180) * math.cos(math.radians(p[1])), p[1] - q[1]), i) for i, q in enumerate(pts['pt'])]
        m = min(d)
        return m[1] if m[0] < 0.7 else None
    out = []
    for r in sp['rotas']:
        a, b = perto(r[0]), perto(r[-1])
        if a is None or b is None or a == b: return [t] + [''] * (len(sp['rotas']) - 1)
        out.append({l: pts[l][a][2] + ' → ' + pts[l][b][2] for l in L})
    return out
# 16/12 (correção de mapas): ficha com o tipo do perfil (cfg.tk) e margem no enquadramento inicial (cfg.mg). Só vale para configs com tk/mg.
JS = [("c.t==='cid'?t('Cidade'):", "c.t==='cid'?(lo(S.cfg.tk)||t('Cidade')):"),
      ("const z=Math.min(Math.max(10,(cfg.mz||11)-1),Math.log2(Math.min((w-2*pad)/(512*dx/360),(h-2*pad)/(512*dy))));\n  return {center:[(bb[0]+bb[1])/2,yLat((mercY(bb[2])+mercY(bb[3]))/2)],zoom:Math.max(map.getMinZoom()+(M.plano?0:1),z)}}",
       "const ex=cfg.mg?[56,48]:[0,0];// 16/12: cfg.mg = margem extra para os botões (esq.) e os rótulos (dir.)\n  const z=Math.min(Math.max(10,(cfg.mz||11)-1),Math.log2(Math.min(Math.max(80,w-2*pad-ex[0]-ex[1])/(512*dx/360),(h-2*pad)/(512*dy))));const zz=Math.max(map.getMinZoom()+(M.plano?0:1),z);\n  return {center:[(bb[0]+bb[1])/2-(ex[0]-ex[1])/2*360/(512*Math.pow(2,zz)),yLat((mercY(bb[2])+mercY(bb[3]))/2)],zoom:zz}}")]
# 16/12 v96: com cfg.mg o rótulo do lugar muda de lado em vez de sumir (ex.: Popocatépetl ao lado do Orizaba)
JS.append(("map.addLayer({id:'ct-n',type:'symbol',source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:4.5,layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'text-anchor':'left','text-offset':[0.9,0],'text-optional':true}", "map.addLayer({id:'ct-n',type:'symbol',source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:4.5,layout:cfg.mg?{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'text-variable-anchor':['left','right','top','bottom'],'text-radial-offset':0.9,'text-justify':'auto','text-optional':true}:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'text-anchor':'left','text-offset':[0.9,0],'text-optional':true}"))
# 16/12 v97: tenta o rótulo à direita, depois em cima e embaixo; à esquerda só por último (à esquerda ficam os botões do mapa)
JS.append(("'text-variable-anchor':['left','right','top','bottom']", "'text-variable-anchor':['left','top','bottom','right']"))
# 16/12 v98: com cfg.mg os rótulos são posicionados de oeste para leste (o lugar mais a oeste escolhe primeiro e fica à direita, longe dos botões)
JS.append(("properties:{n:q.n,t:q.t}", "properties:{n:q.n,t:q.t,x:q.xy[0]}"))
JS.append(("'text-variable-anchor':['left','top','bottom','right'],", "'text-variable-anchor':['left','top','bottom','right'],'symbol-sort-key':['get','x'],"))
# 18/12 v121: spec['sk'] = {índice do ponto: chave}; a chave troca a longitude na ordem de posicionamento dos rótulos (q[8])
JS.append(("z:q[7]}));", "z:q[7],sk:q[8]}));"))
JS.append(("properties:{n:q.n,t:q.t,x:q.xy[0]}", "properties:{n:q.n,t:q.t,x:(q.sk!=null?q.sk:q.xy[0])}"))
for a_, b_ in JS:
    if b_ not in src:
        if a_ not in src: print('js (já aplicada e depois modificada):', a_[:40]); continue
        assert src.count(a_) == 1, a_[:40]
        src = src.replace(a_, b_); print('js +', a_[:30])
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
for m in mods:
    P = importlib.import_module(m).P; mp = P['mapa']; sp = mp['spec']
    t = {l: mp['h2'][l].split(': ', 1)[-1].split(' : ', 1)[-1] for l in L}; t = {l: t[l][0].upper() + t[l][1:] for l in L}
    e = {'k': 'V', 'nm': 1, 'kt': t, 'pts': [], 'lin': []}
    for i, p in enumerate(sp['pts']['pt']):
        e['pts'].append([round(p[0], 4), round(p[1], 4), {l: sp['pts'][l][i][2] for l in L}, 'cid'])
        if i in (sp.get('sk') or {}): e['pts'][-1] += [None, None, None, None, sp['sk'][i]]
    # 16/12 (correção de mapas): cada trecho com o próprio nome na legenda (spec['rot'], na ordem de spec['rotas']);
    # sem rot: um trecho só leva o título; vários trechos levam "A → B" quando as duas pontas caem num ponto nomeado,
    # senão só o 1º leva o título (uma única entrada na legenda) e os outros ficam sem nome.
    rot = sp.get('rot') or nomes_auto(sp, t)
    for j, r in enumerate(sp['rotas']):
        e['lin'].append({'c': COR[j % 4], 't': 'line', 'p': [[round(x, 4), round(y, 4)] for x, y in r], 'n': rot[j]})
    # ficha: tipo do ponto. "Cidade" só se o perfil pedir; o padrão é "Lugar" (montanhas, fossas, cavernas...)
    e['tk'] = sp.get('tipo') or {'pt': 'Lugar', 'en': 'Place', 'es': 'Lugar', 'fr': 'Lieu'}
    e['mg'] = 1  # margem para os botões (esquerda) e os rótulos (direita) no enquadramento inicial
    if sp['proj'] in ('pn', 'ps', 'sul', 'norte'): e.update({'pol': 1, 'globo': 2, 'gz': 0.8})
    elif sp.get('bbox'): x0, x1, y0, y1 = sp['bbox']; e['bb'] = [x0, x1, y0, y1]
    # rotas que ocupam mais de meio mundo não cabem num hemisfério do globo: abrem no Plano (cfg.pl), com tudo à vista
    if 'pol' not in e and arco(sp) > 180: e['pl'] = 1
    CFG[P['slug']] = [e]; print('+', P['slug'])
# 16/12 (correção de mapas): projeção polar gravada como 'globo': 2 (aqui e no gerar_v77) deixava o mini mapa sem centro
# (abria na África) e com o hemisfério errado (ficha vazia). Toda config com globo que não é [lon, lat] passa a ter
# globo = [média circular das longitudes, latitude média com |lat| entre 65 e 85] dos pontos e rotas.
import math
for k_, v_ in CFG.items():
    for e_ in (v_ if isinstance(v_, list) else [v_]):
        if isinstance(e_, dict) and 'globo' in e_ and not isinstance(e_['globo'], list):
            xy = [q[:2] for q in e_.get('pts', [])] + [q for l_ in e_.get('lin', []) for q in l_['p']]
            if not xy: continue
            lo_ = math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x, y in xy), sum(math.cos(math.radians(x)) for x, y in xy)))
            la_ = sum(y for x, y in xy) / len(xy)
            e_['globo'] = [round(lo_, 1), round(math.copysign(min(85, max(abs(la_), 65)), la_), 1)]
            print('globo', k_, e_['globo'])
out = src[:a] + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
out = out.replace('/* WAS · mini mapa interativo · ', f'/* WAS · mini mapa interativo · v{nova} (16/12/2026): = v{base} + mapas de perfis novos ({", ".join(mods)}). Antes: ', 1)
open(f'v1/mini/mini-mapa-v{nova}.js', 'w', encoding='utf8').write(out)
print('ok', len(out))
