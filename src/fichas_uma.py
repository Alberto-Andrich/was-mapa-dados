"""Fichas dos países com 1 área no mapa (08/12/2026): um arquivo v1/fichas/<PP>.json por país + chaves no indice.json.
Textos escritos à mão nos 4 idiomas em textos/uma_fonte_*.py (r, h, ff, at); fotos em fontes/fichas/fotos-commons-uma.txt (q|arquivo|autor|licença).
Uso: python3 src/fichas_uma.py [uma|dois]  (uma = 1 área por país; dois = 2 áreas, textos dois_fonte_*.py e fotos fotos-commons-dois.txt)"""
import json, os, re, glob, importlib.util, sys
LOTE = sys.argv[1] if len(sys.argv) > 1 else 'uma'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TX = os.environ.get('FICHAS_TEXTOS', '/mnt/project-files/mapa-aventura/fichas-areas/textos')
A = {x[0]: x for x in json.load(open(f'{R}/v1/mapa-areas-protegidas.json'))}
WP = {65130605: 'fr:Parc_national_de_Fountain_Cavern'}
L = []
for f in sorted(glob.glob(f'{TX}/{LOTE}_fonte_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); L += m.L
FOT = {}
FD = os.environ.get('FICHAS_FOTOS', f'{R}/fontes/fichas')
for l in open(f'{FD}/fotos-commons-{LOTE}.txt', encoding='utf-8'):
    c = l.rstrip('\n').split('|')
    if len(c) == 4: FOT.setdefault(int(c[0]), []).append([c[1], c[2], c[3].replace('Public domain', 'Domínio público')])
def nb(s):  # francês: espaço fino inseparável antes de : ; ! ? », depois de «, entre milhar e antes de km²/%/°C
    if s is None: return s
    s = re.sub(r' ([:;!?»%])', '\u00a0\\1', s); s = s.replace('« ', '«\u00a0')
    s = re.sub(r'(\d) (\d{3})\b', '\\1\u00a0\\2', s); s = re.sub(r'(\d) (km|m\b|°C|hectares|mm)', '\\1\u00a0\\2', s)
    return s
POR = {}
for x in L:
    q = x['q']; assert q in A, q
    d = {'pv': [x['arq']]}
    if x['km']: d['km'] = x['km']
    if x['cr']: d['cr'] = x['cr']
    if x['iucn']: d['iucn'] = x['iucn']
    wp = A[q][6] or WP.get(q)
    if wp: d['wp'] = wp
    d['fn'] = 'w'
    if q in FOT: d['f'] = FOT[q][:5]
    t = {}
    for lg, (r, h, ff, at) in x['t'].items():
        assert r and h and at, (q, lg)
        if lg == 'fr': r, h, ff, at = nb(r), nb(h), nb(ff), [nb(a) for a in at]
        o = {'r': r, 'h': h}
        if ff: o['ff'] = ff
        o['at'] = at
        t[lg] = o
    assert set(t) == {'pt', 'en', 'es', 'fr'}, q
    d['t'] = t
    POR.setdefault(x['arq'], {})[str(q)] = d
ip = f'{R}/v1/fichas/indice.json'; I = json.load(open(ip))
ja = {q for k, v in I.items() for q in v}
for k, v in POR.items():
    novos = {int(q) for q in v}
    assert k not in I or set(I[k]) == novos, k
    assert not (ja - set(I.get(k, []))) & novos, k
    json.dump(v, open(f'{R}/v1/fichas/{k}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    I[k] = sorted(int(q) for q in v)
json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
print(len(L), 'áreas em', len(POR), 'arquivos;', sum(1 for x in L if x['q'] in FOT), 'com fotos')
