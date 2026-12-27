"""python3 -B coordenadas.py <mini-mapa-v145.js>: distância de cada ponto dos 23 (e dos lugares de Flávio Leão) ao lugar de mesmo nome no GeoNames (pacote geonamescache, CC BY 4.0). Os que não são cidade saem como 'sem': ver FONTES-V145.md."""
import geonamescache, json, math, re, sys, unicodedata
import textos_v145 as X
n = lambda t: re.sub('[^a-z]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
I = {}
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    for a in {c['name'], *c['alternatenames']}: I.setdefault(n(a), []).append((c['longitude'], c['latitude'], c['name'], c['countrycode']))
def km(a, b): return math.hypot(((a[0] - b[0] + 180) % 360 - 180) * math.cos(math.radians((a[1] + b[1]) / 2)), a[1] - b[1]) * 111.2
s = open(sys.argv[1], encoding='utf8').read(); B = json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]
for k in list(X.T) + ['flavio-leao']:
    e = B[k][0] if isinstance(B[k], list) else B[k]; o = []
    for p in e['pts']:
        nm = {x for l in X.L for x in re.split(r'[(),]', p[2][l]) if x.strip()}; g = sorted((km(p, q), q[2], q[3]) for x in nm for q in I.get(n(x), []))
        o.append(f"{p[2]['pt']} " + (f'{g[0][0]:.0f} km' + ('' if g[0][0] < 8 else f' <<< {g[0][1]} {g[0][2]}') if g and g[0][0] < 300 else 'sem'))
    print(k, '|', '; '.join(o))
