"""Junta os fatos dos 3 grupos em eventos.json e numera (lt13-e01...). Nada é aplicado: isso é com aplicar-eventos.py. Na raiz: python3 -B ferramentas/exploradores-13-2026-12-27/eventos.py"""
import json
import comum
E, G = [], []
for a in ('1/eventos.json', '2/eventos.json', '3/eventos_g3.json'): d = json.load(open(comum.GR + a, encoding='utf-8')); E += d['eventos']; G += d['ligar']
for i, e in enumerate(E): e['id'] = 'lt13-e%02d' % (i + 1)
json.dump(dict(v=1, feito='2026-12-27', eventos=E, ligar=G), open(comum.B + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(E), 'fatos |', len(G), 'links em fatos antigos')
