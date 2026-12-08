"""Gerador genérico de fichas por país (a partir do da Turquia): v1/fichas/<PP>.json e a chave <PP> de v1/fichas/indice.json (05/12/2026).
Uso: python3 src/fichas_pais.py EG  (lê fontes/fichas/wikidata-eg.txt, textos/eg_sec_*.py e eg_fonte_*.py).
Nos textos *_fonte_*: EST[q] = (pt, lugar en "in X, País", es, fr) com o lugar inteiro; TIPOQ, SN e FRN opcionais.
Entradas: v1/mapa-areas-protegidas.json; fontes/fichas/wikidata-{pp}.txt (q|províncias ¦|área|unidade Q|criação|IUCN|rótulo en|rótulo tr|wp en|wp tr|wp es|wp fr|wp pt|categoria Commons|P18,
coletado no Wikidata pelo Chrome), fontes/fichas/fotos-commons-{pp}.json, textos/tr_sec_*.py (S, KM, CR, EST, NM) e textos/tr_fonte_*.py (FRN = nome em francês).
Também grava fichas-fr/lugares-{pp}.json e {pp}-nomes.json para o resumo em francês (fichas-fr/tr.py).
Uso: python3 src/fichas_tr.py"""
import json, os, re, glob, importlib.util, sys
PP = sys.argv[1].upper(); pp = PP.lower()
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TX = os.environ.get('FICHAS_TEXTOS', '/mnt/project-files/mapa-aventura/fichas-areas/textos')
FRD = os.environ.get('FICHAS_FR', '/mnt/project-files/mapa-aventura/fichas-fr')
A = {x[0]: x for x in json.load(open(f'{R}/v1/mapa-areas-protegidas.json')) if x[5] == PP}
WD = {}
p = f'{R}/fontes/fichas/wikidata-{pp}.txt'
if os.path.exists(p):
    for l in open(p):
        c = l.rstrip('\n').split('|')
        if len(c) >= 7: WD[int(c[0])] = c
fp = f'{R}/fontes/fichas/fotos-commons-{pp}.json'
FOTOS = json.load(open(fp)) if os.path.exists(fp) else {}
S = {}; KMX = {}; CRX = {}; NM = {}; ESTX = {}; FRN = {}; TIPOQX = {}; SNX = {}
for f in sorted(glob.glob(f'{TX}/{pp}_sec_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    S.update(m.S); KMX.update(getattr(m, 'KM', {})); CRX.update(getattr(m, 'CR', {})); NM.update(getattr(m, 'NM', {})); ESTX.update(getattr(m, 'EST', {}))
for f in sorted(glob.glob(f'{TX}/{pp}_fonte_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    FRN.update(getattr(m, 'FRN', {})); TIPOQX.update(getattr(m, 'TIPOQ', {})); SNX.update(getattr(m, 'SN', {}))
UN = {'Q35852': .01, 'Q712226': 1, 'Q25343': 1e-6, 'Q81292': .004047, 'Q1399890': .0042, 'Q3396758': .001}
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
 'nr': ('reserva natural', 'nature reserve', 'reserva natural', 'f', 'f'), 'up': ('parque urbano', 'urban park', 'parque urbano', 'm', 'm'),
 'pa': ('área protegida', 'protected area', 'área protegida', 'f', 'm'), 'gr': ('reserva de caça', 'game reserve', 'reserva de caza', 'f', 'f'), 'mr': ('reserva marinha', 'marine reserve', 'reserva marina', 'f', 'f'),
 'ws': ('santuário de vida selvagem', 'wildlife sanctuary', 'santuario de vida silvestre', 'm', 'm'), 'nm': ('monumento natural', 'natural monument', 'monumento natural', 'm', 'm'),
 'mpa': ('área marinha protegida', 'marine protected area', 'área marina protegida', 'f', 'm'), 'pp': ('parque provincial', 'provincial park', 'parque provincial', 'm', 'm'), 'fp': ('parque florestal nacional', 'national forest park', 'parque forestal nacional', 'm', 'm'), 'fl': ('parque florestal', 'forest park', 'parque forestal', 'm', 'm'), 'sa': ('área cênica', 'scenic area', 'área escénica', 'f', 'm'), 'gp': ('geoparque nacional', 'national geopark', 'geoparque nacional', 'm', 'm'), 'wg': ('parque de fauna', 'wildlife park', 'parque de fauna', 'm', 'm'), 'wa': ('área selvagem', 'wilderness area', 'área silvestre', 'f', 'f'), 'nup': ('parque urbano nacional', 'national urban park', 'parque urbano nacional', 'm', 'm'), 'xnp': ('antigo parque nacional', 'former national park', 'antiguo parque nacional', 'm', 'm'), 'mpk': ('parque marinho', 'marine park', 'parque marino', 'm', 'm'), 'mcz': ('zona de conservação marinha', 'marine conservation zone', 'zona de conservación marina', 'f', 'f'), 'pnp': ('proposta de parque nacional', 'proposed national park', 'propuesta de parque nacional', 'f', 'f'), 'sp': ('parque estadual', 'state park', 'parque estatal', 'm', 'm'), 'msp': ('parque estadual marinho', 'marine state park', 'parque estatal marino', 'm', 'm'), 'ees': ('estação ecológica estadual', 'state ecological station', 'estación ecológica estatal', 'f', 'f')}
TIPOQ = TIPOQX
SN = SNX
PAIS = {'EG': ('no Egito', 'in Egypt', 'en Egipto', 'en Égypte'), 'ZA': ('na África do Sul', 'in South Africa', 'en Sudáfrica', 'en Afrique du Sud'),
 'IN': ('na Índia', 'in India', 'en la India', 'en Inde'), 'CN': ('na China', 'in China', 'en China', 'en Chine'), 'RU': ('na Rússia', 'in Russia', 'en Rusia', 'en Russie'),
 'NO': ('na Noruega', 'in Norway', 'en Noruega', 'en Norvège'), 'SE': ('na Suécia', 'in Sweden', 'en Suecia', 'en Suède'), 'FI': ('na Finlândia', 'in Finland', 'en Finlandia', 'en Finlande'),
 'DK': ('na Dinamarca', 'in Denmark', 'en Dinamarca', 'au Danemark'), 'PT': ('em Portugal', 'in Portugal', 'en Portugal', 'au Portugal'), 'DE': ('na Alemanha', 'in Germany', 'en Alemania', 'en Allemagne'),
 'GB': ('no Reino Unido', 'in the United Kingdom', 'en el Reino Unido', 'au Royaume-Uni'), 'BR': ('no Brasil', 'in Brazil', 'en Brasil', 'au Brésil')}
LW = {'EG': 'ar', 'IN': 'hi', 'CN': 'zh', 'RU': 'ru', 'NO': 'no', 'SE': 'sv', 'FI': 'fi', 'DK': 'da', 'PT': 'pt', 'DE': 'de', 'GB': 'en', 'BR': 'pt', 'ZA': 'af', 'TR': 'tr'}
def junta(xs, e):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {e} ' + xs[-1]
def tam(km, l):
    if km >= 100: s = f'{round(km):,}'
    elif km >= 1: s = f'{km:,.1f}'.rstrip('0').rstrip('.')
    else: s = f'{km:.2f}'.rstrip('0').rstrip('.')
    if l != 'en': s = s.replace(',', '§').replace('.', ',').replace('§', '.')
    if l == 'es' and km >= 1000 and km < 10000: s = s.replace('.', '')
    return s + ' km²'
PAIS = {'EG': ('no Egito', 'in Egypt', 'en Egipto', 'en Égypte'), 'ZA': ('na África do Sul', 'in South Africa', 'en Sudáfrica', 'en Afrique du Sud'),
 'IN': ('na Índia', 'in India', 'en la India', 'en Inde'), 'CN': ('na China', 'in China', 'en China', 'en Chine'), 'RU': ('na Rússia', 'in Russia', 'en Rusia', 'en Russie'),
 'NO': ('na Noruega', 'in Norway', 'en Noruega', 'en Norvège'), 'SE': ('na Suécia', 'in Sweden', 'en Suecia', 'en Suède'), 'FI': ('na Finlândia', 'in Finland', 'en Finlandia', 'en Finlande'),
 'DK': ('na Dinamarca', 'in Denmark', 'en Dinamarca', 'au Danemark'), 'PT': ('em Portugal', 'in Portugal', 'en Portugal', 'au Portugal'), 'DE': ('na Alemanha', 'in Germany', 'en Alemania', 'en Allemagne'),
 'GB': ('no Reino Unido', 'in the United Kingdom', 'en el Reino Unido', 'au Royaume-Uni'), 'BR': ('no Brasil', 'in Brazil', 'en Brasil', 'au Brésil')}
def junta(xs, e):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {e} ' + xs[-1]
# Artigo pelo 1º substantivo do nome (05/12): "O Parque de Tokai" mesmo quando o tipo é feminino.
ARTPT = {'Parque': 'O ', 'Santuário': 'O ', 'Domínio': 'O ', 'Grande': 'O ', 'Monte': 'O ', 'Reserva': 'A ', 'Área': 'A ', 'Fazenda': 'A ', 'Floresta': 'A ', 'Vale': 'O ', 'Sítio': 'O ', 'Mar': 'O ', 'Galeria': 'A ', 'Geoparque': 'O ', 'Montanha': 'A ', 'Cânion': 'O ', 'Horto': 'O ', 'Estação': 'A '}
ARTES = {'Parque': 'El ', 'Santuario': 'El ', 'Gran': 'El ', 'Monte': 'El ', 'Área': 'El ', 'Reserva': 'La ', 'Granja': 'La ', 'Floresta': 'La ', 'Valle': 'El ', 'Sitio': 'El ', 'Mar': 'El ', 'Galería': 'La ', 'Geoparque': 'El ', 'Montaña': 'La ', 'Cañón': 'El ', 'Bosque': 'El ', 'Estación': 'La '}
def apresentacao(q, pt, en, es, d, ests):
    km, ano, iu = d.get('km'), (d.get('cr') or '')[:4] or None, d.get('iucn')
    tp = TIPOS[TIPOQ.get(q, 'np')]; sn = SN.get(q, (None,) * 3)
    g = ests if isinstance(ests, tuple) else PAIS[PP]
    o = {}
    w = pt.split()[0]
    spt = sn[0] or ((ARTPT.get(w) or ('O ' if tp[3] == 'm' else 'A ')) + pt)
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
    w = es.split()[0]
    ses = sn[2] or ((ARTES.get(w) or ('El ' if tp[4] == 'm' else 'La ')) + es)
    prot = 'protegido' if ses.startswith('El ') and w != 'Área' else 'protegida'
    s = [f'{ses} es {"un" if tp[4] == "m" or tp[2].startswith("área") else "una"} {tp[2]} {g[2]}.']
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
    ests = tuple(ESTX[q]) if q in ESTX else None
    d = {'pv': [PP]}
    if r and r[2]:
        try:
            km = float(r[2]) * UN.get(r[3], 0)
            if km > 0: d['km'] = round(km, 2) if km < 1 else round(km, 1) if km < 100 else round(km)
        except ValueError: pass
    if r and r[4] and not r[4].startswith('-'): d['cr'] = r[4][:4] if r[4][4:10] == '-01-01' else r[4][:10]
    m = re.match(r'IUCN category (Ia|Ib|IV|VI|V|III|II|I)\b', r[5] if r else '')
    if m and m.group(1) in IUCNF: d['iucn'] = m.group(1)
    if x[6]: d['wp'] = x[6]
    elif r and r[8]: d['wp'] = 'en:' + r[8].replace(' ', '_')
    elif r and len(r) > 9 and r[9]: d['wp'] = LW.get(PP, 'en') + ':' + r[9].replace(' ', '_')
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
json.dump(out, open(f'{R}/v1/fichas/{PP}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
ip = f'{R}/v1/fichas/indice.json'
I = json.load(open(ip)) if os.path.exists(ip) else {}
I[PP] = sorted(idx)
json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
if os.path.isdir(FRD):
    json.dump(LUG, open(f'{FRD}/lugares-{pp}.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(NOMES, open(f'{FRD}/{pp}-nomes.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'áreas de', len(A), {k: sum(1 for d in out.values() if k in d) for k in ('km', 'cr', 'iucn', 'f')}, 'seções', len(S))
