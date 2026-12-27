"""Soma os outros nomes dos 16 a v1/links/grupos.json, para o ligador. Só soma; repetir não duplica. Só depois de os perfis estarem no ar.
Uso, na raiz: python3 -B ferramentas/exploradores-16-2026-12-27/variantes.py [mostrar|aplicar] [A|B|AB]"""
import json, sys
import comum
p = comum.R + '/v1/links/grupos.json'; t = open(p, encoding='utf-8').read(); g = json.loads(t); Q = sys.argv[2] if len(sys.argv) > 2 else 'AB'; ns = [n for l in Q for n in comum.CFG['lotes'][l]]; Ps = comum.carrega()
dono = {v: u for u, vs in g['v'].items() for v in vs}
for n in ns:
    u = '/explorers/' + Ps[n]['slug']; vs = comum.ajustes.VARIANTES[n]
    for v in vs: assert dono.get(v, u) == u, (v, 'já leva a', dono[v])
    if vs: g['v'][u] = list(dict.fromkeys(g['v'].get(u, []) + vs)); print(u, g['v'][u])
if sys.argv[1:2] == ['aplicar']: open(p, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')); print('gravado')
