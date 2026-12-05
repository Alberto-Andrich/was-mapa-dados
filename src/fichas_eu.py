"""Fichas básicas das áreas protegidas da Espanha e da França: v1/fichas/ES.json, v1/fichas/FR.json e as chaves ES e FR de v1/fichas/indice.json (05/12/2026).
Entradas: v1/mapa-areas-protegidas.json; fontes/fichas/wikidata-fr-es.txt (q|área|unidade k/h|criação|IUCN|rótulo|wp en|wp es|wp pt|wp fr|rótulo en,
coletado no Wikidata pelo Chrome), fontes/fichas/fotos-commons-es.json e -fr.json, textos/es_sec_*.py e fr_sec_*.py (S, KM, CR, EST = chaves de REG, NM = nomes pt/es/en).
Também grava, para o resumo em francês (fichas-fr/tr.py): fichas-fr/lugares-eu.json {lugar en: lugar fr} e fichas-fr/eu-nomes.json {nome en: nome fr}.
Uso: python3 src/fichas_eu.py"""
import json, os, re, glob, importlib.util
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TX = os.environ.get('FICHAS_TEXTOS', '/mnt/project-files/mapa-aventura/fichas-areas/textos')
FRD = os.environ.get('FICHAS_FR', '/mnt/project-files/mapa-aventura/fichas-fr')
MAPA = json.load(open(f'{R}/v1/mapa-areas-protegidas.json'))
WD = {}
p = f'{R}/fontes/fichas/wikidata-fr-es.txt'
if os.path.exists(p):
    for l in open(p):
        c = l.rstrip('\n').split('|')
        if len(c) >= 5: WD[int(c[0])] = c
UN = {'k': 1, 'h': .01}
IUCNF = {
 'Ia': ('Na classificação da IUCN, está na categoria Ia, a das reservas naturais estritas, voltadas à ciência e com visita muito restrita.', 'Under the IUCN system it is category Ia, a strict nature reserve set aside for science, with very limited visits.', 'En la clasificación de la UICN está en la categoría Ia, la de las reservas naturales estrictas, dedicadas a la ciencia y con visitas muy restringidas.'),
 'Ib': ('Na classificação da IUCN, está na categoria Ib, a das áreas selvagens: grandes espaços quase intocados.', 'Under the IUCN system it is category Ib, a wilderness area: a large, largely untouched space.', 'En la clasificación de la UICN está en la categoría Ib, la de las áreas silvestres: grandes espacios casi intactos.'),
 'II': ('Na classificação da IUCN, está na categoria II, a dos parques nacionais: protege ecossistemas inteiros e recebe visitantes.', 'Under the IUCN system it is category II, the national park category: it protects whole ecosystems and welcomes visitors.', 'En la clasificación de la UICN está en la categoría II, la de los parques nacionales: protege ecosistemas enteros y recibe visitantes.'),
 'III': ('Na classificação da IUCN, está na categoria III, a dos monumentos naturais.', 'Under the IUCN system it is category III, a natural monument.', 'En la clasificación de la UICN está en la categoría III, la de los monumentos naturales.'),
 'IV': ('Na classificação da IUCN, está na categoria IV, a das áreas de manejo de habitats e espécies.', 'Under the IUCN system it is category IV, a habitat and species management area.', 'En la clasificación de la UICN está en la categoría IV, la de las áreas de gestión de hábitats y especies.'),
 'V': ('Na classificação da IUCN, está na categoria V, a das paisagens terrestres ou marinhas protegidas.', 'Under the IUCN system it is category V, a protected landscape or seascape.', 'En la clasificación de la UICN está en la categoría V, la de los paisajes terrestres o marinos protegidos.'),
 'VI': ('Na classificação da IUCN, está na categoria VI, a das áreas de uso sustentável dos recursos naturais.', 'Under the IUCN system it is category VI, a protected area with sustainable use of natural resources.', 'En la clasificación de la UICN está en la categoría VI, la de las áreas de uso sostenible de los recursos naturales.')}
# regiões -> (pt, lugar en no formato "in X, País", es, fr)
REG = {
 'CLM': ('em Castela-La Mancha, na Espanha', 'in Castilla-La Mancha, Spain', 'en Castilla-La Mancha, España', 'en Castille-La Manche, en Espagne'),
 'PICOS': ('entre as Astúrias, a Cantábria e Castela e Leão, na Espanha', 'in Asturias, Cantabria and Castile and León, Spain', 'entre Asturias, Cantabria y Castilla y León, España', 'dans les Asturies, en Cantabrie et en Castille-et-León, en Espagne'),
 'IC': ('nas Ilhas Canárias, na Espanha', 'in the Canary Islands, Spain', 'en las Islas Canarias, España', 'aux îles Canaries, en Espagne'),
 'AND': ('na Andaluzia, na Espanha', 'in Andalusia, Spain', 'en Andalucía, España', 'en Andalousie, en Espagne'),
 'ARA': ('em Aragão, na Espanha', 'in Aragon, Spain', 'en Aragón, España', 'en Aragon, en Espagne'),
 'GUAD': ('na Comunidade de Madri e em Castela e Leão, na Espanha', 'in the Community of Madrid and Castile and León, Spain', 'en la Comunidad de Madrid y Castilla y León, España', 'dans la Communauté de Madrid et en Castille-et-León, en Espagne'),
 'CAT': ('na Catalunha, na Espanha', 'in Catalonia, Spain', 'en Cataluña, España', 'en Catalogne, en Espagne'),
 'GAL': ('na Galiza, na Espanha', 'in Galicia, Spain', 'en Galicia, España', 'en Galice, en Espagne'),
 'BAL': ('nas Ilhas Baleares, na Espanha', 'in the Balearic Islands, Spain', 'en las Islas Baleares, España', 'aux îles Baléares, en Espagne'),
 'EXT': ('na Estremadura, na Espanha', 'in Extremadura, Spain', 'en Extremadura, España', 'en Estrémadure, en Espagne'),
 'VAL': ('na Comunidade Valenciana, na Espanha', 'in the Valencian Community, Spain', 'en la Comunidad Valenciana, España', 'dans la Communauté valencienne, en Espagne'),
 'MUR': ('na Região de Múrcia, na Espanha', 'in the Region of Murcia, Spain', 'en la Región de Murcia, España', 'dans la région de Murcie, en Espagne'),
 'SAV': ('no departamento da Savoia, na França', 'in Savoie, France', 'en el departamento de Saboya, Francia', 'en Savoie, en France'),
 'GUF': ('na Guiana Francesa, departamento ultramarino da França', 'in French Guiana, France', 'en la Guayana Francesa, departamento de ultramar de Francia', 'en Guyane, en France'),
 'VAR': ('no departamento do Var, na França', 'in Var, France', 'en el departamento de Var, Francia', 'dans le Var, en France'),
 'ECR': ('nos departamentos de Isère e Altos Alpes, na França', 'in Isère and Hautes-Alpes, France', 'en los departamentos de Isère y Altos Alpes, Francia', 'en Isère et dans les Hautes-Alpes, en France'),
 'REU': ('na ilha da Reunião, departamento ultramarino da França', 'on Réunion, France', 'en la isla de La Reunión, departamento de ultramar de Francia', 'à La Réunion, en France'),
 'ISE': ('no departamento de Isère, na França', 'in Isère, France', 'en el departamento de Isère, Francia', 'en Isère, en France'),
 'PYR': ('nos departamentos de Pirineus Atlânticos e Altos Pirineus, na França', 'in Pyrénées-Atlantiques and Hautes-Pyrénées, France', 'en los departamentos de Pirineos Atlánticos y Altos Pirineos, Francia', 'dans les Pyrénées-Atlantiques et les Hautes-Pyrénées, en France'),
 'GLP': ('em Guadalupe, departamento ultramarino da França', 'in Guadeloupe, France', 'en Guadalupe, departamento de ultramar de Francia', 'en Guadeloupe, en France'),
 'CEV': ('nos departamentos de Lozère, Gard e Ardèche, na França', 'in Lozère, Gard and Ardèche, France', 'en los departamentos de Lozère, Gard y Ardèche, Francia', 'en Lozère, dans le Gard et en Ardèche, en France'),
 'MER': ('nos departamentos de Alpes Marítimos e Alpes da Alta Provença, na França', 'in Alpes-Maritimes and Alpes-de-Haute-Provence, France', 'en los departamentos de Alpes Marítimos y Alpes de Alta Provenza, Francia', 'dans les Alpes-Maritimes et les Alpes-de-Haute-Provence, en France'),
 'BDR': ('no departamento de Bocas do Ródano, junto a Marselha, na França', 'in Bouches-du-Rhône, France', 'en el departamento de Bocas del Ródano, junto a Marsella, Francia', 'dans les Bouches-du-Rhône, en France'),
 'FOR': ('nos departamentos de Alto Marne e Côte-d’Or, na França', 'in Haute-Marne and Côte-d’Or, France', 'en los departamentos de Alto Marne y Côte-d’Or, Francia', 'en Haute-Marne et en Côte-d’Or, en France'),
 'ANT': ('nas águas das Antilhas Francesas, na França', 'in the waters of the French Antilles, France', 'en las aguas de las Antillas Francesas, Francia', 'dans les eaux des Antilles françaises, en France'),
 'SXM': ('em Saint-Martin, coletividade ultramarina da França', 'in Saint-Martin, France', 'en San Martín, colectividad de ultramar de Francia', 'à Saint-Martin, en France'),
 'BLM': ('em Saint-Barthélemy, coletividade ultramarina da França', 'in Saint-Barthélemy, France', 'en San Bartolomé, colectividad de ultramar de Francia', 'à Saint-Barthélemy, en France'),
 'HDS': ('no departamento de Altos do Sena, perto de Paris, na França', 'in Hauts-de-Seine, France', 'en el departamento de Altos del Sena, cerca de París, Francia', 'dans les Hauts-de-Seine, en France')}
PAISES = {'ES': ('na Espanha', 'in Spain', 'en España', 'en Espagne'), 'FR': ('na França', 'in France', 'en Francia', 'en France')}
# tipos: (pt, en, es, gênero pt m/f, gênero es m/f)
TIPOS = {'np': ('parque nacional', 'national park', 'parque nacional', 'm', 'm'), 'mr': ('reserva marinha', 'marine reserve', 'reserva marina', 'f', 'f'),
 'nr': ('reserva natural', 'nature reserve', 'reserva natural', 'f', 'f'), 'ms': ('santuário marinho', 'marine sanctuary', 'santuario marino', 'm', 'm'),
 'mpa': ('área marinha protegida', 'marine protected area', 'área marina protegida', 'f', 'm'), 'pa': ('área protegida', 'protected area', 'área protegida', 'f', 'm')}
TIPOQ = {3471722: 'ms', 108079375: 'nr', 15632519: 'nr', 15632531: 'nr', 103871431: 'mpa', 1658753: 'pa', 19802141: 'pa'}
# nome como sujeito da 1ª frase (pt, en, es, fr); o fr vai para eu-nomes.json
SN = {1658753: ('O arquipélago das Ilhas Cíes', 'The Cíes Islands archipelago', 'El archipiélago de las Islas Cíes', 'L’archipel des îles Cíes'),
 103871431: ('A zona Sul de Almería - Banco de Chella', 'Southern Almería - Chella Bank', 'La zona Sur de Almería - Banco de Chella', 'Le Sud d’Almería - banc de Chella'),
 1969050: (None, 'Sierra Nevada National Park', None, None)}
NFR = {48567: 'Le parc national des Pics d’Europe', 23988114: 'Le parc national de la Caldera de Taburiente', 1969050: 'Le parc national de la Sierra Nevada',
 1658753: 'L’archipel des îles Cíes', 15632531: 'La réserve naturelle nationale de Saint-Barthélemy', 19802141: 'Le domaine national de Meudon', 103871431: 'Le Sud d’Almería - banc de Chella',
 6106257: 'La réserve marine du cap de Palos et des îles Hormigas', 6106259: 'La réserve marine de l’île de Tabarca'}
def tipo(q, pt):
    if q in TIPOQ: return TIPOS[TIPOQ[q]]
    if pt.startswith(('Parque Nacional', 'Parque Amazônico')): return TIPOS['np']
    if pt.startswith('Reserva Marinha'): return TIPOS['mr']
    return TIPOS['pa']
def tam(km, l):
    if km >= 100: s = f'{round(km):,}'
    elif km >= 1: s = f'{km:,.1f}'.rstrip('0').rstrip('.')
    else: s = f'{km:.2f}'.rstrip('0').rstrip('.')
    if l != 'en': s = s.replace(',', '§').replace('.', ',').replace('§', '.')
    if l == 'es' and km >= 1000 and km < 10000: s = s.replace('.', '')
    return s + ' km²'
def junta(xs, e):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {e} ' + xs[-1]
def apresentacao(q, pt, en, es, d, regs, pais):
    km, ano, iu = d.get('km'), (d.get('cr') or '')[:4] or None, d.get('iucn')
    G = [REG[k] for k in regs] or [PAISES[pais]]
    g = G[0]
    tp = tipo(q, pt); sn = SN.get(q, (None,) * 4)
    o = {}
    spt = sn[0] or (('O ' if tp[3] == 'm' or pt.startswith(('Parque', 'Domínio', 'Santuário')) else 'A ') + pt)
    prot = 'protegido' if spt.startswith('O ') else 'protegida'
    s = [f'{spt} é {"um" if tp[3] == "m" else "uma"} {tp[0]} {g[0]}.']
    if km and ano: s.append(f'Tem {tam(km, "pt")} e está {prot} desde {ano}.')
    elif km: s.append(f'Tem {tam(km, "pt")}.')
    elif ano: s.append(f'Está {prot} desde {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][0])
    o['pt'] = ' '.join(s)
    sen = sn[1] or en
    s = [f'{sen} is {"an" if tp[1][0] in "aeiou" else "a"} {tp[1]} {g[1]}.']
    if km and ano: s.append(f'It covers {tam(km, "en")} and has been protected since {ano}.')
    elif km: s.append(f'It covers {tam(km, "en")}.')
    elif ano: s.append(f'It has been protected since {ano}.')
    if iu in IUCNF: s.append(IUCNF[iu][1])
    o['en'] = ' '.join(s)
    ses = sn[2] or (('El ' if es.startswith(('Parque', 'Santuario', 'Dominio')) else 'La ') + es)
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
LUG = {}; NOMES = {}
for pais in ('ES', 'FR'):
    p = pais.lower()
    A = {x[0]: x for x in MAPA if x[5] == pais}
    S = {}; KMX = {}; CRX = {}; NM = {}; ESTX = {}
    for f in sorted(glob.glob(f'{TX}/{p}_sec_*.py')):
        sp = importlib.util.spec_from_file_location('s', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        S.update(m.S); KMX.update(getattr(m, 'KM', {})); CRX.update(getattr(m, 'CR', {})); NM.update(getattr(m, 'NM', {})); ESTX.update(getattr(m, 'EST', {}))
    fp = f'{R}/fontes/fichas/fotos-commons-{p}.json'
    FOTOS = json.load(open(fp)) if os.path.exists(fp) else {}
    out = {}; idx = []
    for q, x in A.items():
        if q not in NM: continue
        r = WD.get(q)
        pt, es, en = NM[q]
        d = {'pv': [pais]}
        if r and r[1]:
            try:
                km = float(r[1]) * UN.get(r[2], 0)
                if km > 0: d['km'] = round(km, 2) if km < 1 else round(km, 1) if km < 100 else round(km)
            except ValueError: pass
        if r and r[3] and not r[3].startswith('-'): d['cr'] = r[3][:4] if r[3][4:10] == '-01-01' else r[3][:10]
        if r and r[4] in IUCNF: d['iucn'] = r[4]
        if x[6]: d['wp'] = x[6]
        elif r and len(r) > 7 and r[7]: d['wp'] = 'es:' + r[7].replace(' ', '_')
        elif r and len(r) > 9 and r[9]: d['wp'] = 'fr:' + r[9].replace(' ', '_')
        d['fn'] = 'w'
        if q in KMX: d['km'] = KMX[q]
        if q in CRX:
            if CRX[q]: d['cr'] = CRX[q]
            else: d.pop('cr', None)
        fs = FOTOS.get(str(q)) or []
        if fs: d['f'] = [[f[0], autor(f[1]), lic(f[2])] for f in fs[:5]]
        t, sen, g = apresentacao(q, pt, en, es, d, ESTX.get(q, []), pais)
        d['t'] = t; d['ta'] = 1
        LUG[g[1]] = g[3]
        if q in NFR: NOMES[sen] = NFR[q]
        elif r and len(r) > 9 and r[9]: NOMES[sen] = re.sub(r'^(Parc|Réserve|Sanctuaire)', lambda m: {'Parc': 'Le parc', 'Réserve': 'La réserve', 'Sanctuaire': 'Le sanctuaire'}[m.group(1)], r[9]).replace("'", '’')
        if q in S:
            d['t'] = {l: dict(r=d['t'][l], **{k: v for k, v in S[q][l].items() if v}) for l in ('pt', 'en', 'es')}; d.pop('ta')
        out[str(q)] = d; idx.append(q)
    json.dump(out, open(f'{R}/v1/fichas/{pais}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    ip = f'{R}/v1/fichas/indice.json'
    I = json.load(open(ip)) if os.path.exists(ip) else {}
    I[pais] = sorted(idx)
    json.dump(dict(sorted(I.items())), open(ip, 'w'), separators=(',', ':'))
    print(pais, len(out), 'áreas de', len(A), {k: sum(1 for d in out.values() if k in d) for k in ('km', 'cr', 'iucn', 'f')}, 'seções', len(S))
if os.path.isdir(FRD):
    json.dump(LUG, open(f'{FRD}/lugares-eu.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(NOMES, open(f'{FRD}/eu-nomes.json', 'w'), ensure_ascii=False, indent=0)
