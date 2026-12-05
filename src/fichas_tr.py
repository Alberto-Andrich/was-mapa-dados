"""Fichas básicas das áreas protegidas da Turquia: v1/fichas/TR.json e a chave TR de v1/fichas/indice.json (05/12/2026).
Entradas: v1/mapa-areas-protegidas.json; fontes/fichas/wikidata-tr.txt (q|províncias ¦|área|unidade Q|criação|IUCN|rótulo en|rótulo tr|wp en|wp tr|wp es|wp fr|wp pt|categoria Commons|P18,
coletado no Wikidata pelo Chrome), fontes/fichas/fotos-commons-tr.json, textos/tr_sec_*.py (S, KM, CR, EST, NM) e textos/tr_fonte_*.py (FRN = nome em francês).
Também grava fichas-fr/lugares-tr.json e tr-nomes.json para o resumo em francês (fichas-fr/tr.py).
Uso: python3 src/fichas_tr.py"""
import json, os, re, glob, importlib.util
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TX = os.environ.get('FICHAS_TEXTOS', '/mnt/project-files/mapa-aventura/fichas-areas/textos')
FRD = os.environ.get('FICHAS_FR', '/mnt/project-files/mapa-aventura/fichas-fr')
A = {x[0]: x for x in json.load(open(f'{R}/v1/mapa-areas-protegidas.json')) if x[5] == 'TR'}
WD = {}
p = f'{R}/fontes/fichas/wikidata-tr.txt'
if os.path.exists(p):
    for l in open(p):
        c = l.rstrip('\n').split('|')
        if len(c) >= 7: WD[int(c[0])] = c
fp = f'{R}/fontes/fichas/fotos-commons-tr.json'
FOTOS = json.load(open(fp)) if os.path.exists(fp) else {}
S = {}; KMX = {}; CRX = {}; NM = {}; ESTX = {}; FRN = {}
for f in sorted(glob.glob(f'{TX}/tr_sec_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    S.update(m.S); KMX.update(getattr(m, 'KM', {})); CRX.update(getattr(m, 'CR', {})); NM.update(getattr(m, 'NM', {})); ESTX.update(getattr(m, 'EST', {}))
for f in sorted(glob.glob(f'{TX}/tr_fonte_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    FRN.update(getattr(m, 'FRN', {}))
UN = {'Q35852': .01, 'Q712226': 1}
IUCNF = {
 'Ia': ('Na classificação da IUCN, está na categoria Ia, a das reservas naturais estritas, voltadas à ciência e com visita muito restrita.', 'Under the IUCN system it is category Ia, a strict nature reserve set aside for science, with very limited visits.', 'En la clasificación de la UICN está en la categoría Ia, la de las reservas naturales estrictas, dedicadas a la ciencia y con visitas muy restringidas.'),
 'Ib': ('Na classificação da IUCN, está na categoria Ib, a das áreas selvagens: grandes espaços quase intocados.', 'Under the IUCN system it is category Ib, a wilderness area: a large, largely untouched space.', 'En la clasificación de la UICN está en la categoría Ib, la de las áreas silvestres: grandes espacios casi intactos.'),
 'II': ('Na classificação da IUCN, está na categoria II, a dos parques nacionais: protege ecossistemas inteiros e recebe visitantes.', 'Under the IUCN system it is category II, the national park category: it protects whole ecosystems and welcomes visitors.', 'En la clasificación de la UICN está en la categoría II, la de los parques nacionales: protege ecosistemas enteros y recibe visitantes.'),
 'III': ('Na classificação da IUCN, está na categoria III, a dos monumentos naturais.', 'Under the IUCN system it is category III, a natural monument.', 'En la clasificación de la UICN está en la categoría III, la de los monumentos naturales.'),
 'IV': ('Na classificação da IUCN, está na categoria IV, a das áreas de manejo de habitats e espécies.', 'Under the IUCN system it is category IV, a habitat and species management area.', 'En la clasificación de la UICN está en la categoría IV, la de las áreas de gestión de hábitats y especies.'),
 'V': ('Na classificação da IUCN, está na categoria V, a das paisagens terrestres ou marinhas protegidas.', 'Under the IUCN system it is category V, a protected landscape or seascape.', 'En la clasificación de la UICN está en la categoría V, la de los paisajes terrestres o marinos protegidos.'),
 'VI': ('Na classificação da IUCN, está na categoria VI, a das áreas de uso sustentável dos recursos naturais.', 'Under the IUCN system it is category VI, a protected area with sustainable use of natural resources.', 'En la clasificación de la UICN está en la categoría VI, la de las áreas de uso sostenible de los recursos naturales.')}
# tipos: (pt, en, es, gênero pt, gênero es)
TIPOS = {'np': ('parque nacional', 'national park', 'parque nacional', 'm', 'm'), 'hnp': ('parque nacional histórico', 'historical national park', 'parque nacional histórico', 'm', 'm'),
 'mnp': ('parque nacional marinho', 'marine national park', 'parque nacional marino', 'm', 'm'), 'hs': ('sítio histórico', 'historical site', 'sitio histórico', 'm', 'm'),
 'nr': ('reserva natural', 'nature reserve', 'reserva natural', 'f', 'f')}
TIPOQ = {1616641: 'hnp', 6031100: 'hnp', 20471962: 'hnp', 20473289: 'hnp', 20473521: 'hnp', 56279770: 'hnp', 56280876: 'hnp',
 141133181: 'mnp', 141133199: 'mnp', 42171362: 'hs', 620593: 'hs', 20476308: 'nr'}
# sujeito da 1ª frase quando o nome não leva "Parque": (pt, en, es)
SN = {620593: ('O sítio de Göreme', 'Göreme', 'El sitio de Göreme'), 20476308: ('A laguna de Yumurtalık', 'Yumurtalık Lagoon', 'La laguna de Yumurtalık'),
 31454590: ('A caldeira do Nemrut', 'Nemrut Caldera', 'La caldera del Nemrut'), 42171362: ('O Sítio Histórico da Península de Galípoli', 'Gallipoli Peninsula Historical Site', 'El Sitio Histórico de la Península de Galípoli')}
def junta(xs, e):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {e} ' + xs[-1]
def tam(km, l):
    if km >= 100: s = f'{round(km):,}'
    elif km >= 1: s = f'{km:,.1f}'.rstrip('0').rstrip('.')
    else: s = f'{km:.2f}'.rstrip('0').rstrip('.')
    if l != 'en': s = s.replace(',', '§').replace('.', ',').replace('§', '.')
    if l == 'es' and km >= 1000 and km < 10000: s = s.replace('.', '')
    return s + ' km²'
def junta(xs, e):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {e} ' + xs[-1]
def apresentacao(q, pt, en, es, d, ests):
    km, ano, iu = d.get('km'), (d.get('cr') or '')[:4] or None, d.get('iucn')
    tp = TIPOS[TIPOQ.get(q, 'np')]; sn = SN.get(q, (None,) * 3)
    if ests:
        g = (('na província de ' if len(ests) == 1 else 'nas províncias de ') + junta(ests, 'e') + ', na Turquia',
             'in ' + junta(ests, 'and') + (' Province' if len(ests) == 1 else ' provinces') + ', Turkey',
             ('en la provincia de ' if len(ests) == 1 else 'en las provincias de ') + junta(ests, 'y') + ', Turquía',
             ('dans la province ' if len(ests) == 1 else 'dans les provinces ') + junta([("d’" if e[0] in 'AEIİOÖUÜ' else 'de ') + e for e in ests], 'et') + ', en Turquie')
    else: g = ('na Turquia', 'in Turkey', 'en Turquía', 'en Turquie')
    o = {}
    spt = sn[0] or (('O ' if tp[3] == 'm' else 'A ') + pt)
    prot = 'protegido' if spt.startswith('O ') else 'protegida'
    s = [f'{spt} é {"um" if tp[3] == "m" else "uma"} {tp[0]} {g[0]}.']
    if km and ano: s.append(f'Tem {tam(km, "pt")} e está {prot} desde {ano}.')
    elif km: s.append(f'Tem {tam(km, "pt")}.')
    elif ano: s.append(f'Está {prot} desde {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][0])
    o['pt'] = ' '.join(s)
    sen = sn[1] or en
    s = [f'{sen} is a {tp[1]} {g[1]}.']
    if km and ano: s.append(f'It covers {tam(km, "en")} and has been protected since {ano}.')
    elif km: s.append(f'It covers {tam(km, "en")}.')
    elif ano: s.append(f'It has been protected since {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][1])
    o['en'] = ' '.join(s)
    ses = sn[2] or (('El ' if tp[4] == 'm' else 'La ') + es)
    prot = 'protegido' if ses.startswith('El ') else 'protegida'
    s = [f'{ses} es {"un" if tp[4] == "m" else "una"} {tp[2]} {g[2]}.']
    if km and ano: s.append(f'Tiene {tam(km, "es")} y está {prot} desde {ano}.')
    elif km: s.append(f'Tiene {tam(km, "es")}.')
    elif ano: s.append(f'Está {prot} desde {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][2])
    o['es'] = ' '.join(s)
    return o, sen, g
def autor(a): return re.sub(r'\s*\d{1,2}:\d{2}, \d{1,2} \w+ \d{4} \(UTC\)', '', re.sub(r'https?://\S+', '', a or '')).strip(' ,;-·')[:70]
def lic(l): return (l or '').replace('Public domain', 'Domínio público')
out = {}; idx = []; LUG = {}; NOMES = {}
for q, x in A.items():
    if q not in NM: continue
    r = WD.get(q)
    pt, es, en = NM[q]
    ests = ESTX.get(q) or ([re.sub(r' Province$', '', e) for e in r[1].split('¦') if e] if r and r[1] else [])
    d = {'pv': ['TR']}
    if r and r[2]:
        try:
            km = float(r[2]) * UN.get(r[3], 0)
            if km > 0: d['km'] = round(km, 2) if km < 1 else round(km, 1) if km < 100 else round(km)
        except ValueError: pass
    if r and r[4] and not r[4].startswith('-'): d['cr'] = r[4][:4] if r[4][4:10] == '-01-01' else r[4][:10]
    m = re.match(r'IUCN category (Ia|Ib|IV|VI|V|III|II|I)\b', r[5] if r else '')
    if m and m.group(1) in IUCNF: d['iucn'] = m.group(1)
    if q in (620593, 42171362, 20476308): d.pop('iucn', None)  # deixaram de ser parque nacional
    if x[6]: d['wp'] = x[6]
    elif r and r[8]: d['wp'] = 'en:' + r[8].replace(' ', '_')
    elif r and r[9]: d['wp'] = 'tr:' + r[9].replace(' ', '_')
    d['fn'] = 'w'
    if q in KMX:
        if KMX[q]: d['km'] = KMX[q]
        else: d.pop('km', None)
    if q in CRX:
        if CRX[q]: d['cr'] = CRX[q]
        else: d.pop('cr', None)
    fs = FOTOS.get(str(q)) or []
    if fs: d['f'] = [[f[0], autor(f[1]), lic(f[2])] for f in fs[:5]]
    t, sen, g = apresentacao(q, pt, en, es, d, ests)
    d['t'] = t; d['ta'] = 1
    LUG[g[1]] = g[3]
    if q in FRN: NOMES[sen] = FRN[q]
    if q in S:
        d['t'] = {l: dict(r=d['t'][l], **{k: v for k, v in S[q][l].items() if v}) for l in ('pt', 'en', 'es')}; d.pop('ta')
    out[str(q)] = d; idx.append(q)
json.dump(out, open(f'{R}/v1/fichas/TR.json', 'w'), ensure_ascii=False, separators=(',', ':'))
ip = f'{R}/v1/fichas/indice.json'
I = json.load(open(ip)) if os.path.exists(ip) else {}
I['TR'] = sorted(idx)
json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
if os.path.isdir(FRD):
    json.dump(LUG, open(f'{FRD}/lugares-tr.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(NOMES, open(f'{FRD}/tr-nomes.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'áreas de', len(A), {k: sum(1 for d in out.values() if k in d) for k in ('km', 'cr', 'iucn', 'f')}, 'seções', len(S))
