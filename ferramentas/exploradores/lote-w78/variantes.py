"""Soma as 'variantes' do lote.json (outros nomes) a v1/links/grupos.json, para o ligador. Só soma; repetir não duplica.
Uso, na raiz, depois de git pull e dos perfis no ar: python3 -B ferramentas/exploradores/lote-w78/variantes.py [mostrar|aplicar] [pasta-v1]"""
import json, os, sys
B = os.path.dirname(os.path.abspath(__file__)); V = sys.argv[2] if len(sys.argv) > 2 else os.path.join(B, '..', '..', '..', 'v1')
S = {'guidon': 'niede-guidon', 'keish': 'keish-skookum-jim'}; p = V + '/links/grupos.json'; t = open(p, encoding='utf-8').read(); g = json.loads(t)
for n, vs in json.load(open(B + '/lote.json', encoding='utf-8'))['variantes'].items():
    u = '/explorers/' + S[n]; g['v'][u] = list(dict.fromkeys(g['v'].get(u, []) + vs)); print(u, g['v'][u])
if sys.argv[1:2] == ['aplicar']: open(p, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')); print('gravado')
