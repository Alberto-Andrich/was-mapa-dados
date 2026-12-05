"""Fichas básicas das áreas protegidas do México: v1/fichas/MX.json e a chave MX de v1/fichas/indice.json (05/12/2026).
Entradas: v1/mapa-areas-protegidas.json; fontes/fichas/wikidata-mx.json ({q: [q, estados ¦ (rótulo es), área, unidade k/h, criação, IUCN, '', '', '', rótulo en, wp pt, wp es, wp en]},
coletado no Wikidata pelo Chrome), fontes/fichas/fotos-commons-mx.json e textos/mx_sec_*.py (S, KM, CR, NM = nomes pt/es).
Uso: python3 src/fichas_mx.py"""
import json, os, re, glob, importlib.util
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TX = os.environ.get('FICHAS_TEXTOS', '/mnt/project-files/mapa-aventura/fichas-areas/textos')
A = {x[0]: x for x in json.load(open(f'{R}/v1/mapa-areas-protegidas.json')) if x[5] == 'MX'}
def carregar(n, padrao):
    p = f'{R}/fontes/fichas/{n}'
    return json.load(open(p)) if os.path.exists(p) else padrao
WD = {int(k): v for k, v in carregar('wikidata-mx.json', {}).items()}
FOTOS = carregar('fotos-commons-mx.json', {})
S = {}; KMX = {}; CRX = {}; NM = {}; ESTX = {}
for f in sorted(glob.glob(f'{TX}/mx_sec_*.py')):
    sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    S.update(m.S); KMX.update(getattr(m, 'KM', {})); CRX.update(getattr(m, 'CR', {})); NM.update(getattr(m, 'NM', {})); ESTX.update(getattr(m, 'EST', {}))
UN = {'k': 1, 'h': .01}
IUCNF = {
 'Ia': ('Na classificação da IUCN, está na categoria Ia, a das reservas naturais estritas, voltadas à ciência e com visita muito restrita.', 'Under the IUCN system it is category Ia, a strict nature reserve set aside for science, with very limited visits.', 'En la clasificación de la UICN está en la categoría Ia, la de las reservas naturales estrictas, dedicadas a la ciencia y con visitas muy restringidas.'),
 'Ib': ('Na classificação da IUCN, está na categoria Ib, a das áreas selvagens: grandes espaços quase intocados.', 'Under the IUCN system it is category Ib, a wilderness area: a large, largely untouched space.', 'En la clasificación de la UICN está en la categoría Ib, la de las áreas silvestres: grandes espacios casi intactos.'),
 'II': ('Na classificação da IUCN, está na categoria II, a dos parques nacionais: protege ecossistemas inteiros e recebe visitantes.', 'Under the IUCN system it is category II, the national park category: it protects whole ecosystems and welcomes visitors.', 'En la clasificación de la UICN está en la categoría II, la de los parques nacionales: protege ecosistemas enteros y recibe visitantes.'),
 'III': ('Na classificação da IUCN, está na categoria III, a dos monumentos naturais.', 'Under the IUCN system it is category III, a natural monument.', 'En la clasificación de la UICN está en la categoría III, la de los monumentos naturales.'),
 'IV': ('Na classificação da IUCN, está na categoria IV, a das áreas de manejo de habitats e espécies.', 'Under the IUCN system it is category IV, a habitat and species management area.', 'En la clasificación de la UICN está en la categoría IV, la de las áreas de gestión de hábitats y especies.'),
 'V': ('Na classificação da IUCN, está na categoria V, a das paisagens terrestres ou marinhas protegidas.', 'Under the IUCN system it is category V, a protected landscape or seascape.', 'En la clasificación de la UICN está en la categoría V, la de los paisajes terrestres o marinos protegidos.'),
 'VI': ('Na classificação da IUCN, está na categoria VI, a das áreas de uso sustentável dos recursos naturais.', 'Under the IUCN system it is category VI, a protected area with sustainable use of natural resources.', 'En la clasificación de la UICN está en la categoría VI, la de las áreas de uso sostenible de los recursos naturales.')}
# estados (rótulo es do Wikidata) -> (pt, en, es)
EST = {'Estado de México': ('Estado do México', 'State of Mexico', 'Estado de México'), 'Ciudad de México': ('Cidade do México', 'Mexico City', 'Ciudad de México'),
 'Estado de Oaxaca': ('Oaxaca', 'Oaxaca', 'Oaxaca'), 'Estado de Veracruz': ('Veracruz', 'Veracruz', 'Veracruz'), 'Coahuila de Zaragoza': ('Coahuila', 'Coahuila', 'Coahuila'),
 'Michoacán': ('Michoacán', 'Michoacán', 'Michoacán'), 'Nuevo León': ('Nuevo León', 'Nuevo León', 'Nuevo León'), 'Querétaro': ('Querétaro', 'Querétaro', 'Querétaro'),
 'San Luis Potosí': ('San Luis Potosí', 'San Luis Potosí', 'San Luis Potosí'), 'Yucatán': ('Yucatán', 'Yucatán', 'Yucatán'), 'Baja California': ('Baja California', 'Baja California', 'Baja California'),
 'Baja California Sur': ('Baja California Sur', 'Baja California Sur', 'Baja California Sur')}
def est(n): return EST.get(n, (n, n, n))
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
    np_ = re.search(r'Parque Nacional|Parque Marinho Nacional', pt)
    o = {}
    E = [est(e) for e in ests]
    if E:
        w = 'nos estados de' if len(E) > 1 else 'no estado de'
        if any(x[0] in ('Estado do México', 'Cidade do México') for x in E):
            onde_pt = junta([('no ' if x[0] == 'Estado do México' else 'na ' if x[0] == 'Cidade do México' else 'em ') + x[0] for x in E], 'e') + ', no México'
        else: onde_pt = f'{w} {junta([x[0] for x in E], "e")}, no México'
        onde_en = f'in {junta([x[1] for x in E], "and")}, Mexico'
        onde_es = f'en {junta([x[2] for x in E], "y")}, México'
    else: onde_pt, onde_en, onde_es = 'no México', 'in Mexico', 'en México'
    ep = re.search(r'Parque Estadual', pt)
    tp = ('parque nacional', 'national park', 'parque nacional') if np_ else ('parque estadual', 'state park', 'parque estatal') if ep else ('área protegida', 'protected area', 'área protegida')
    art = 'O' if pt.startswith('Parque') else 'A'
    s = [f'{art} {pt} é {"um" if tp[0].startswith("parque") else "uma"} {tp[0]} {onde_pt}.']
    prot = 'protegido' if art == 'O' else 'protegida'
    if km and ano: s.append(f'Tem {tam(km, "pt")} e está {prot} desde {ano}.')
    elif km: s.append(f'Tem {tam(km, "pt")}.')
    elif ano: s.append(f'Está {prot} desde {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][0])
    o['pt'] = ' '.join(s)
    s = [f'{en} is a {tp[1]} {onde_en}.']
    if km and ano: s.append(f'It covers {tam(km, "en")} and has been protected since {ano}.')
    elif km: s.append(f'It covers {tam(km, "en")}.')
    elif ano: s.append(f'It has been protected since {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][1])
    o['en'] = ' '.join(s)
    art = 'El' if es.startswith(('Parque', 'Área', 'Arrecife')) else 'La'
    s = [f'{art} {es} es un {tp[2]} {onde_es}.']
    prot = 'protegido' if es.startswith(('Parque', 'Arrecife')) else 'protegida'
    if km and ano: s.append(f'Tiene {tam(km, "es")} y está {prot} desde {ano}.')
    elif km: s.append(f'Tiene {tam(km, "es")}.')
    elif ano: s.append(f'Está {prot} desde {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][2])
    o['es'] = ' '.join(s)
    return o
def autor(a): return re.sub(r'\s*\d{1,2}:\d{2}, \d{1,2} \w+ \d{4} \(UTC\)', '', re.sub(r'https?://\S+', '', a or '')).strip(' ,;-·')[:70]
def lic(l): return (l or '').replace('Public domain', 'Domínio público')
out = {}; idx = []
for q, x in A.items():
    r = WD.get(q)
    en = (r[9] if r and r[9] else None) or x[1]
    nm = tuple(NM.get(q, ())) + (None, None, None)
    pt, es = nm[0], nm[1]
    if nm[2]: en = nm[2]
    if not pt: pt = re.sub(r'^(.*) National Park$', r'Parque Nacional \1', en).strip()
    if not es: es = re.sub(r'^(.*) National Park$', r'Parque Nacional \1', en).strip()
    ests = ESTX.get(q) or ([e for e in r[1].split('¦') if e] if r and r[1] else [])
    d = {'pv': ['MX']}
    if r and r[2]:
        try:
            km = float(r[2]) * UN.get(r[3], 0)
            if km > 0: d['km'] = round(km, 2) if km < 1 else round(km, 1) if km < 100 else round(km)
        except ValueError: pass
    if r and r[4] and not r[4].startswith('-'): d['cr'] = r[4][:4] if r[4][4:10] == '-01-01' else r[4][:10]
    if r and r[5] in IUCNF: d['iucn'] = r[5]
    if x[6]: d['wp'] = x[6]
    elif r and r[11]: d['wp'] = 'es:' + r[11]
    d['fn'] = 'w'
    if q in KMX: d['km'] = KMX[q]
    if q in CRX:
        if CRX[q]: d['cr'] = CRX[q]
        else: d.pop('cr', None)
    fs = FOTOS.get(str(q)) or []
    if fs: d['f'] = [[f[0], autor(f[1]), lic(f[2])] for f in fs[:5]]
    d['t'] = apresentacao(q, pt, en, es, d, ests); d['ta'] = 1
    if q in S:
        d['t'] = {l: dict(r=d['t'][l], **{k: v for k, v in S[q][l].items() if v}) for l in ('pt', 'en', 'es')}; d.pop('ta')
    out[str(q)] = d; idx.append(q)
json.dump(out, open(f'{R}/v1/fichas/MX.json', 'w'), ensure_ascii=False, separators=(',', ':'))
ip = f'{R}/v1/fichas/indice.json'
I = json.load(open(ip)) if os.path.exists(ip) else {}
I['MX'] = sorted(idx)
json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
print(len(out), 'áreas', {k: sum(1 for d in out.values() if k in d) for k in ('km', 'cr', 'iucn', 'f')}, 'seções', len(S))
