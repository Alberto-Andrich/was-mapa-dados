"""Tira (ou repõe) Alcides e Tatiana de v1/links/grupos.json, a lista de nomes que o ligador transforma em link nas páginas.
Esse arquivo não tem versão no nome: é corrigido no lugar, como nos lotes de exploradores (variantes.py). Só mexe nessa entrada.
Uso, na raiz: python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder-2026-12-28/ligador.py tirar | repor [arquivo]"""
import json, sys
U = '/aventureiros-e-exploradores/alcides-falanghe-e-tatiana-zanardi'
if len(sys.argv) < 2 or sys.argv[1] not in ('tirar', 'repor'): raise SystemExit(__doc__)
p = sys.argv[2] if len(sys.argv) > 2 else 'v1/links/grupos.json'; t = open(p, encoding='utf-8').read(); g = json.loads(t)
E_ = {'pt': 'e', 'en': 'and', 'es': 'y', 'fr': 'et', '&': '&'}.values()
NOMES = [f'{a} {e} {b}' for a, b in (('Alcides Falanghe', 'Tatiana Zanardi'), ('Tatiana Zanardi', 'Alcides Falanghe'), ('Alcides', 'Tatiana'), ('Tatiana', 'Alcides')) for e in E_]
if sys.argv[1] == 'tirar': assert g['v'].get(U) in (None, NOMES), 'a entrada mudou: olhar antes'; g['v'].pop(U, None)
else: g['v'][U] = NOMES
open(p, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')); print(sys.argv[1], 'feito:', p, len(g['v']))
