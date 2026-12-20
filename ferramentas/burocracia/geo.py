#!/usr/bin/env python3
"""Contornos dos países da Burocracia (Natural Earth 1:110m, domínio público).
Uso: python3 -I geo.py ne_110m_admin_0_countries.geojson v1/burocracia/dados.json v1/burocracia/paises.geojson"""
import json, sys
ne, dados, out = sys.argv[1:4]
quer = set(json.load(open(dados, encoding='utf-8'))['p'])
def r(c):
    if isinstance(c[0], (int, float)): return [round(c[0], 2), round(c[1], 2)]
    return [r(x) for x in c]
fs = []
for f in json.load(open(ne, encoding='utf-8'))['features']:
    p = f['properties']; iso = (p.get('ISO_A2_EH') or p.get('ISO_A2') or '').lower()
    if iso in quer:
        fs.append({'type': 'Feature', 'properties': {'iso': iso}, 'geometry': {'type': f['geometry']['type'], 'coordinates': r(f['geometry']['coordinates'])}})
json.dump({'type': 'FeatureCollection', 'fonte': 'Natural Earth 1:110m (domínio público)', 'features': fs}, open(out, 'w', encoding='utf-8'), separators=(',', ':'))
print(len(fs), sorted(x['properties']['iso'] for x in fs))
