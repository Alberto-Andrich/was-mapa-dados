# Alerta WAS: tabela de países (ISO 3166 alfa-2) com nomes em PT/EN/ES/FR e o código alfa-3,
# tirada do CLDR pela biblioteca Babel. Roda uma vez (17/12/2026); o gerador de alertas lê v1/alerta/paises.json.
import json, re
from babel import Locale
from babel.core import get_global
L = [Locale('pt', 'BR'), Locale('en'), Locale('es'), Locale('fr')]
al = get_global('territory_aliases')
a3 = {}
for k, v in al.items():
    if re.fullmatch(r'[A-Z]{3}', k) and len(v) == 1 and re.fullmatch(r'[A-Z]{2}', v[0]):
        a3.setdefault(v[0], k)
out = {}
for c, n in L[1].territories.items():
    if not re.fullmatch(r'[A-Z]{2}', c) or c in ('ZZ', 'QO', 'EU', 'EZ', 'UN', 'XA', 'XB'):
        continue
    out[c.lower()] = {'n': [l.territories.get(c, n) for l in L], 'a3': a3.get(c, '')}
FIX = {'cd': ['República Democrática do Congo', 'Democratic Republic of the Congo', 'República Democrática del Congo', 'République démocratique du Congo'],
       'cg': ['República do Congo', 'Republic of the Congo', 'República del Congo', 'République du Congo'],
       'hk': ['Hong Kong', 'Hong Kong', 'Hong Kong', 'Hong Kong'], 'mo': ['Macau', 'Macao', 'Macao', 'Macao'],
       'mm': ['Mianmar', 'Myanmar', 'Myanmar', 'Myanmar'], 'ps': ['Palestina', 'Palestine', 'Palestina', 'Palestine']}
for k, v in FIX.items(): out[k]['n'] = v
for k in ('cq', 'ea', 'ic'): out.pop(k, None)
json.dump({'v': 1, 'fonte': 'CLDR (Babel 2.18)', 'p': out}, open('v1/alerta/paises.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), out['ci'], out['cd'], out['ps'])
