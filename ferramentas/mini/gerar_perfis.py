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
for m in mods:
    P = importlib.import_module(m).P; mp = P['mapa']; sp = mp['spec']
    t = {l: mp['h2'][l].split(': ', 1)[-1].split(' : ', 1)[-1] for l in L}; t = {l: t[l][0].upper() + t[l][1:] for l in L}
    e = {'k': 'V', 'nm': 1, 'kt': t, 'pts': [], 'lin': []}
    for i, p in enumerate(sp['pts']['pt']):
        e['pts'].append([round(p[0], 4), round(p[1], 4), {l: sp['pts'][l][i][2] for l in L}, 'cid'])
    for j, r in enumerate(sp['rotas']):
        e['lin'].append({'c': COR[j % 4], 't': 'line', 'p': [[round(x, 4), round(y, 4)] for x, y in r], 'n': t})
    if sp['proj'] in ('pn', 'ps', 'sul', 'norte'): e.update({'pol': 1, 'globo': 2, 'gz': 0.8})
    elif sp.get('bbox'): x0, x1, y0, y1 = sp['bbox']; e['bb'] = [x0, x1, y0, y1]
    CFG[P['slug']] = [e]; print('+', P['slug'])
out = src[:a] + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
out = out.replace('/* WAS · mini mapa interativo · ', f'/* WAS · mini mapa interativo · v{nova} (16/12/2026): = v{base} + mapas de perfis novos ({", ".join(mods)}). Antes: ', 1)
open(f'v1/mini/mini-mapa-v{nova}.js', 'w', encoding='utf8').write(out)
print('ok', len(out))
