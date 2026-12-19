"""v124 (18/12/2026) = v123 + item técnico "Ficha do mini mapa de Purja: '3 de 11' para 15 pontos".
Causa: os pontos não diziam a que fase pertencem; o gruposC punha cada ponto em TODAS as rotas próximas,
e na Fase 1 (Nepal) entravam Manaslu, Cho Oyu, Shishapangma e Dana. Agora cada ponto de nirmal-purja
leva q[6] = índice da fase (Dana = -1, vai para "Outros lugares"). Desfazer = rodapé do modelo de volta para a v123."""
import json
base, nova = 123, 124
src = open(f'v1/mini/mini-mapa-v{base}.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
e = CFG['nirmal-purja'][0]
lin = e['lin']
def fase(p):
    for ri, l in enumerate(lin):
        if any(abs(p[0]-q[0]) < 0.02 and abs(p[1]-q[1]) < 0.02 for q in l['p']): return ri
    return -1
for p in e['pts']:
    while len(p) < 6: p.append(None)
    p[6:7] = [fase(p)]
    print(p[6], p[2]['pt'])
out = src[:a] + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
out = out.replace('/* WAS · mini mapa interativo · ', f'/* WAS · mini mapa interativo · v{nova} (18/12/2026): = v{base} + pontos de Purja ligados à própria fase (ficha "1 de 7" na Fase 1, não "de 11"). Antes: ', 1)
open(f'v1/mini/mini-mapa-v{nova}.js', 'w', encoding='utf8').write(out)
print('ok', len(out))
