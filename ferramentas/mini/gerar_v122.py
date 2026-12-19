"""v122 (18/12/2026) = v121 + correção dos perfis antigos de um trecho só (item técnico "Ellsworth").
Antes: a legenda repetia o título do mapa no único trecho e a ficha dos pontos dizia "Cidade".
Agora: o trecho leva "A → B" quando as duas pontas caem num ponto nomeado (mesma regra do gerar_perfis.py)
e a camada ganha tk = "Lugar" (padrão dos perfis novos). Só mexe nas camadas k='V' sem tk cujo único trecho
tem o nome igual ao título. Desfazer = voltar o rodapé do modelo de Grandes exploradores para a v121.
Uso: python3 ferramentas/mini/gerar_v122.py"""
import json, math
base, nova = 121, 122
src = open(f'v1/mini/mini-mapa-v{base}.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
L = ('pt', 'en', 'es', 'fr')
TK = {'pt': 'Lugar', 'en': 'Place', 'es': 'Lugar', 'fr': 'Lieu'}
def perto(p, pts):
    d = [(math.hypot((((p[0] - q[0]) + 180) % 360 - 180) * math.cos(math.radians(p[1])), p[1] - q[1]), i) for i, q in enumerate(pts)]
    m = min(d)
    return m[1] if m[0] < 0.7 else None
mud = []
for k, v in CFG.items():
    for e in (v if isinstance(v, list) else [v]):
        if not isinstance(e, dict) or e.get('k') != 'V' or 'tk' in e: continue
        lin = e.get('lin', [])
        if len(lin) != 1 or lin[0].get('n') != e.get('kt'): continue
        e['tk'] = TK
        ia, ib = perto(lin[0]['p'][0], e['pts']), perto(lin[0]['p'][-1], e['pts'])
        if ia is not None and ib is not None and ia != ib:
            lin[0]['n'] = {l: e['pts'][ia][2][l] + ' → ' + e['pts'][ib][2][l] for l in L}
        mud.append((k, lin[0]['n']['pt']))
for m in mud: print(*m, sep=' | ')
out = src[:a] + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:]
out = out.replace('/* WAS · mini mapa interativo · ', f'/* WAS · mini mapa interativo · v{nova} (18/12/2026): = v{base} + perfis antigos de um trecho só com "A → B" na legenda e "Lugar" na ficha. Antes: ', 1)
open(f'v1/mini/mini-mapa-v{nova}.js', 'w', encoding='utf8').write(out)
print('ok', len(out))
