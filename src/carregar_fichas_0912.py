"""Carrega o pacote_fichas_0912 (1.043 fichas) em was-mapa-dados/v1/fichas, com a conferência do Wikidata de 10/12/2026.
Mesma montagem de src/fichas_uma.py (pv, km, cr, iucn, wp, fn, t; FR com nb()), mais:
 - km/cr/iucn decididos por conferir_wikidata_resultado.csv (regra do LEIA do pacote):
   sim -> fica o da ficha; nao -> sai (None); so_wd -> entra o do Wikidata se mapa_km não contradiz (km) ; so_ficha/'' -> fica o da ficha
 - países que já têm arquivo (PS, MX, SC): as fichas novas são somadas às existentes (nenhuma existente é alterada).
Uso: python3 carregar_fichas_0912.py <pacote> <repo>"""
import csv, glob, importlib.util, json, re, sys
PK, R = sys.argv[1], sys.argv[2]
A = {x[0]: x for x in json.load(open(f'{R}/v1/mapa-areas-protegidas.json'))}
WD = {int(r['q']): r for r in csv.DictReader(open(f'{PK}/conferir_wikidata_resultado.csv', encoding='utf-8'))}
L = []
for f in sorted(glob.glob(f'{PK}/lotes/*/*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    L += getattr(m, 'L', [])
def nb(s):
    if s is None: return s
    s = re.sub(r' ([:;!?»%])', '\u00a0\\1', s); s = s.replace('« ', '«\u00a0')
    s = re.sub(r'(\d) (\d{3})\b', '\\1\u00a0\\2', s); s = re.sub(r'(\d) (km|m\b|°C|hectares|mm)', '\\1\u00a0\\2', s)
    return s
def num(v):
    v = round(float(v), 2)
    return int(v) if v == int(v) else v
LOG = []; POR = {}
for x in L:
    q = x['q']; assert q in A, q
    w = WD[q]; km, cr, iu = x['km'], x['cr'], x['iucn']
    dec = {}
    # área
    if w['ok_km'] == 'nao': dec['km'] = f'sai ({km} ficha x {w["wd_km"]} WD)'; km = None
    elif w['ok_km'] == 'so_wd':
        v = float(w['wd_km']); mk = float(w['mapa_km'] or 0)
        if v > 0 and (mk == 0 or abs(v - mk) <= max(1, 0.05 * max(v, mk))): km = num(v); dec['km'] = f'entra WD {km}'
        else: dec['km'] = f'WD {v} contradiz mapa_km {mk}: fica sem'
    # criação
    if w['ok_cr'] == 'nao': dec['cr'] = f'sai ({cr} ficha x {w["wd_cr"]} WD)'; cr = None
    elif w['ok_cr'] == 'so_wd': cr = w['wd_cr']; dec['cr'] = f'entra WD {cr}'
    # IUCN
    if w['ok_iucn'] == 'nao': dec['iucn'] = f'sai ({iu} ficha x {w["wd_iucn"]} WD)'; iu = None
    elif w['ok_iucn'] == 'so_wd' and w['wd_iucn'] in ('Ia', 'Ib', 'II', 'III', 'IV', 'V', 'VI'): iu = w['wd_iucn']; dec['iucn'] = f'entra WD {iu}'
    d = {'pv': [x['arq']]}
    if km: d['km'] = km
    if cr: d['cr'] = str(cr)
    if iu: d['iucn'] = iu
    if A[q][6]: d['wp'] = A[q][6]
    d['fn'] = 'w'
    t = {}
    for lg, (r, h, ff, at) in x['t'].items():
        assert r and h and at, (q, lg)
        if lg == 'fr': r, h, ff, at = nb(r), nb(h), nb(ff), [nb(a) for a in at]
        o = {'r': r, 'h': h}
        if ff: o['ff'] = ff
        o['at'] = at; t[lg] = o
    assert set(t) == {'pt', 'en', 'es', 'fr'}, q
    d['t'] = t
    POR.setdefault(x['arq'], {})[str(q)] = d
    LOG.append([q, x['arq'], A[q][1], dec.get('km', ''), dec.get('cr', ''), dec.get('iucn', '')])
ip = f'{R}/v1/fichas/indice.json'; I = json.load(open(ip))
ja = {q for v in I.values() for q in v}
for k, v in POR.items():
    novos = {int(q) for q in v}; assert not (ja & novos), k
    fp = f'{R}/v1/fichas/{k}.json'
    antigo = json.load(open(fp)) if k in I else {}
    assert set(int(q) for q in antigo) == set(I.get(k, [])), k
    tudo = dict(antigo); tudo.update(v)
    json.dump(tudo, open(fp, 'w'), ensure_ascii=False, separators=(',', ':'))
    I[k] = sorted(int(q) for q in tudo)
json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
with open(f'{PK}/decisoes_wikidata_2026-12-10.csv', 'w', newline='', encoding='utf-8') as f:
    c = csv.writer(f); c.writerow(['q', 'pais', 'nome', 'km', 'cr', 'iucn']); c.writerows(LOG)
print(len(L), 'fichas em', len(POR), 'arquivos')
