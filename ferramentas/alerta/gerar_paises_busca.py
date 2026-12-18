# Gera v1/alerta/paises-busca.json para a busca por país e continente do Alerta WAS (1.1.3).
# c: país -> continentes (af, as, eu, na = América do Norte e Central com Caribe, sa, oc, an).
#    Base: campo CONTINENT do Natural Earth 1:50m (domínio público); territórios ausentes e
#    "Seven seas" decididos à mão (abaixo); transcontinentais nos dois continentes.
# d: país -> destinos da WAS [slug, [nome PT, EN, ES, FR]], a partir de destinos-paises.json e do
#    índice da busca (v1/busca/indice.json).
# Uso: python3 ferramentas/alerta/gerar_paises_busca.py /caminho/ne_50m_admin_0_countries.geojson
import json, sys, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pa = json.load(open(R + '/v1/alerta/paises.json'))['p']
g = json.load(open(sys.argv[1]))
CM = {'Africa': 'af', 'Asia': 'as', 'Europe': 'eu', 'North America': 'na', 'South America': 'sa',
      'Oceania': 'oc', 'Antarctica': 'an'}
c = {}
for f in g['features']:
    p = f['properties']
    k = (p.get('ISO_A2_EH') or p.get('ISO_A2') or '').lower()
    if k in pa and p['CONTINENT'] in CM:
        c[k] = [CM[p['CONTINENT']]]
MAO = {  # territórios fora do NE 50m ou em "Seven seas"
    'ac': ['af'], 'ta': ['af'], 'sh': ['af'], 'dg': ['af'], 'io': ['af'], 're': ['af'], 'yt': ['af'],
    'sc': ['af'], 'mu': ['af'], 'mv': ['as'], 'bq': ['na'], 'gp': ['na'], 'mq': ['na'], 'cp': ['na'],
    'gf': ['sa'], 'gi': ['eu'], 'sj': ['eu'], 'tk': ['oc'], 'um': ['oc'],
    'bv': ['an'], 'gs': ['sa', 'an'], 'hm': ['oc', 'an'], 'tf': ['af', 'an'], 'cc': ['oc', 'as'], 'cx': ['oc', 'as'],
}
c.update(MAO)
DOIS = {'tr': ['eu', 'as'], 'cy': ['eu', 'as'], 'ge': ['eu', 'as'], 'am': ['eu', 'as'], 'az': ['eu', 'as'],
        'ru': ['eu', 'as'], 'kz': ['as', 'eu'], 'eg': ['af', 'as']}
c.update(DOIS)
falta = sorted(set(pa) - set(c))
dp = json.load(open(R + '/v1/alerta/destinos-paises.json'))['d']
idx = json.load(open(R + '/v1/busca/indice.json'))['itens']
nomes = {}
for x in idx:
    pth = x.get('p', '')
    if not pth.startswith('/destinations/'):
        continue
    s = pth.split('/')[2]
    ns = []
    for lg in ('pt', 'en', 'es', 'fr'):
        l = (x.get('l') or {}).get(lg) or ['']
        n = (l[2] if len(l) > 2 and l[2] else '').split(' — ')[0].strip() or l[0].split(':')[0].split(',')[0].strip()
        ns.append(n)
    nomes[s] = ns
d = {}
sem = []
for s, ps in dp.items():
    if s not in nomes:
        sem.append(s); continue
    for k in ps:
        d.setdefault(k, []).append([s, nomes[s]])
for k in d:
    d[k].sort(key=lambda v: v[1][0])
out = {'v': 1, 'fonte': 'Continentes: Natural Earth 1:50m (domínio público) e decisões da WAS; destinos: CMS da WAS',
       'c': dict(sorted(c.items())), 'd': dict(sorted(d.items()))}
json.dump(out, open(R + '/v1/alerta/paises-busca.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('países:', len(c), '| sem continente:', falta, '| países com destino:', len(d), '| destinos sem nome:', sem)
