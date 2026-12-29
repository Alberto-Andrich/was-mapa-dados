# Alerta WAS (17/12/2026, pedido do Alberto 12h34, 13h44 e 17h45): junta, a partir de fontes oficiais, os lugares onde o viajante
# deve conferir duas vezes antes de embarcar e grava v1/alerta/alertas.json (lido pela página /alerta-was, pela faixa da Home e pelos ⚠).
# Roda no GitHub Actions a cada 3 horas (.github/workflows/alerta-was.yml). Só biblioteca padrão do Python.
# Fontes:
#   GDACS (ONU/Comissão Europeia): terremotos, ciclones, inundações, vulcões, secas e incêndios com alerta laranja ou vermelho.
#   USGS: terremotos de magnitude 6 ou mais na última semana.
#   NOAA/NHC: furacões e tempestades tropicais ativos no Atlântico e no Pacífico leste e central.
#   Smithsonian GVP: relatório semanal de atividade vulcânica.
#   OMS (WHO Disease Outbreak News): surtos e epidemias dos últimos 45 dias.
#   Avisos de viagem do governo dos EUA (State Department) e do Reino Unido (FCDO).
# Conflitos: o texto automático é neutro ("o governo X desaconselha viagens") e cita a fonte. Quando a WAS revisa um país,
# o texto revisado fica em v1/alerta/conflitos.json e substitui o automático. Países em nível máximo sem texto revisado
# vão para v1/alerta/revisao.json (fila de revisão da WAS).
# Segurança: se uma fonte falha, os itens dela da rodada anterior são mantidos (nunca some tudo por erro de rede).
import json, re, sys, time, unicodedata, datetime as dt, urllib.request, xml.etree.ElementTree as ET, html, math, os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(RAIZ, *a)
AGORA = dt.datetime.now(dt.timezone.utc)
HOJE = AGORA.date()
def rfc(x):
    from email.utils import parsedate_to_datetime
    try: return parsedate_to_datetime(x).date().isoformat()
    except Exception: return ''
UA = {'User-Agent': 'WAS-Alerta/1.0 (World Adventure Society; github.com/Alberto-Andrich/was-mapa-dados)', 'Accept': '*/*'}
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s, flush=True)

def baixar(url, tent=3):
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return r.read()
        except Exception as e:
            log('  falhou', i + 1, url[:90], repr(e)[:120]); time.sleep(5 * (i + 1))
    raise RuntimeError('sem resposta: ' + url)

def jbaixar(url): return json.loads(baixar(url).decode('utf-8-sig'))

PA = json.load(open(P('v1/alerta/paises.json')))['p']
A3 = {v['a3']: k for k, v in PA.items() if v['a3']}
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(the|and|of|republic|islands?|island|democratic|people\'?s|kingdom|federation|state|plurinational|islamic|arab|united republic)\b', ' ', s)
    return re.sub(r'[^a-z]+', ' ', s).strip()
NOME = {}
for k, v in PA.items():
    NOME.setdefault(norm(v['n'][1]), k)
SIN = {'burma': 'mm', 'cote d ivoire': 'ci', 'ivory coast': 'ci', 'congo kinshasa': 'cd', 'drc': 'cd', 'congo brazzaville': 'cg',
       'czechia': 'cz', 'czech': 'cz', 'turkiye': 'tr', 'turkey': 'tr', 'russia': 'ru', 'south korea': 'kr', 'korea south': 'kr',
       'north korea': 'kp', 'korea north': 'kp', 'laos': 'la', 'lao pdr': 'la', 'syria': 'sy', 'iran': 'ir', 'venezuela': 've',
       'bolivia': 'bo', 'tanzania': 'tz', 'vietnam': 'vn', 'viet nam': 'vn', 'moldova': 'md', 'micronesia': 'fm', 'eswatini': 'sz',
       'swaziland': 'sz', 'cabo verde': 'cv', 'cape verde': 'cv', 'gaza': 'ps', 'west bank': 'ps', 'israel west bank gaza': 'il',
       'palestine': 'ps', 'palestinian territories': 'ps', 'occupied palestinian territories': 'ps', 'timor leste': 'tl', 'east timor': 'tl',
       'macau': 'mo', 'hong kong': 'hk', 'uk': 'gb', 'united kingdom': 'gb', 'usa': 'us', 'united states': 'us', 'brunei': 'bn',
       'gambia': 'gm', 'bahamas': 'bs', 'vatican': 'va', 'holy see': 'va', 'kosovo': 'xk', 'north macedonia': 'mk', 'st lucia': 'lc',
       'saint lucia': 'lc', 'st kitts nevis': 'kn', 'st vincent grenadines': 'vc', 'sao tome principe': 'st', 'curacao': 'cw',
       'reunion': 're', 'taiwan': 'tw', 'mainland china': 'cn', 'china': 'cn', 'netherlands': 'nl', 'philippines': 'ph',
       'central african': 'cf', 'dominican': 'do', 'congo': 'cg', 'south sudan': 'ss', 'sudan': 'sd', 'niger': 'ne', 'nigeria': 'ng',
       'guinea bissau': 'gw', 'equatorial guinea': 'gq', 'papua new guinea': 'pg', 'solomon': 'sb', 'marshall': 'mh', 'cook': 'ck',
       'fiji': 'fj', 'vanuatu': 'vu', 'tonga': 'to', 'samoa': 'ws', 'american samoa': 'as', 'guam': 'gu', 'northern mariana': 'mp',
       'virgin british': 'vg', 'british virgin': 'vg', 'virgin u s': 'vi', 'us virgin': 'vi', 'puerto rico': 'pr', 'mexico': 'mx',
       'kyrgyz': 'kg', 'kyrgyzstan': 'kg', 'yemen': 'ye', 'libya': 'ly', 'somalia': 'so', 'mali': 'ml', 'haiti': 'ht', 'ukraine': 'ua',
       'belarus': 'by', 'syrian': 'sy', 'syrian arab': 'sy', 'lao': 'la', 'viet': 'vn', 'afghanistan': 'af', 'iraq': 'iq', 'lebanon': 'lb', 'burkina faso': 'bf', 'chad': 'td', 'ethiopia': 'et'}
def iso(nome):
    if not nome: return ''
    b = nome.lower()
    if 'congo' in b and ('democratic' in b or 'kinshasa' in b or 'drc' in b): return 'cd'
    if 'korea' in b and ('north' in b or "people" in b or 'dprk' in b): return 'kp'
    if 'korea' in b: return 'kr'
    if 'central african' in b: return 'cf'
    if 'dominican republic' in b: return 'do'
    n = norm(nome)
    if n in SIN: return SIN[n]
    if n in NOME: return NOME[n]
    for k, v in SIN.items():
        if re.search(r'\b' + re.escape(k) + r'\b', n): return v
    for k, v in NOME.items():
        if k and len(k) > 3 and re.search(r'\b' + re.escape(k) + r'\b', n): return v
    return ''
def pn(c, i): return PA[c]['n'][i] if c in PA else c.upper()

def fmt(x, l, nd=1):
    s = f'{x:.{nd}f}'
    return s if l == 1 else s.replace('.', ',')

ANT = {}
try:
    for it in json.load(open(P('v1/alerta/alertas.json'))).get('itens', []):
        if it.get('b'): it['tit'], it['txt'] = it['b']  # volta ao texto sem "País:" (o padrão é aplicado no fim, uma vez só)
        ANT.setdefault(it.get('src'), []).append(it)
except Exception: pass
ITENS, OK, FALHA = [], [], []
def fonte(nome):
    def deco(fn):
        try:
            n0 = len(ITENS); fn(); OK.append(nome); log(f'{nome}: {len(ITENS) - n0} itens')
        except Exception as e:
            FALHA.append(nome); ITENS.extend(ANT.get(nome, [])); log(f'{nome}: FALHOU ({e!r:.200}); mantidos {len(ANT.get(nome, []))} itens da rodada anterior')
        return fn
    return deco

# ---------- GDACS ----------
TIPO_GD = {'EQ': 'terremoto', 'TC': 'ciclone', 'FL': 'inundacao', 'VO': 'vulcao', 'DR': 'seca', 'WF': 'incendio'}
@fonte('gdacs')
def _():
    de = (HOJE - dt.timedelta(days=21)).isoformat(); ate = HOJE.isoformat()
    j = jbaixar(f'https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH?eventlist=EQ;TC;FL;VO;DR;WF&alertlevel=orange;red&fromDate={de}&toDate={ate}')
    for f in j.get('features', []):
        pr = f.get('properties', {}); t = pr.get('eventtype'); tipo = TIPO_GD.get(t)
        if not tipo: continue
        fim = (pr.get('todate') or pr.get('fromdate') or '')[:10]
        try: fimd = dt.date.fromisoformat(fim)
        except Exception: continue
        janela = {'terremoto': 7, 'ciclone': 2, 'vulcao': 14}.get(tipo, 5)
        if (HOJE - fimd).days > janela: continue
        if tipo == 'seca':
            try:
                if (HOJE - dt.date.fromisoformat((pr.get('fromdate') or '')[:10])).days > 60: continue
            except Exception: continue
        cods = [A3.get(x.strip().upper(), '') for x in (pr.get('iso3') or '').split(',')]
        cods = [c for c in cods if c] or [c for c in [iso(x) for x in (pr.get('country') or '').split(',')] if c]
        g = 3 if (pr.get('alertlevel') or '').lower() == 'red' else 2
        lon, lat = (f.get('geometry') or {}).get('coordinates', [None, None])[:2]
        sev = (pr.get('severitydata') or {}); nome = (pr.get('eventname') or pr.get('name') or '').strip()
        url = ((pr.get('url') or {}).get('report') or f"https://www.gdacs.org/report.aspx?eventtype={t}&eventid={pr.get('eventid')}")
        lug = [', '.join(pn(c, l) for c in cods) for l in range(4)] if cods else [pr.get('country') or ''] * 4
        if tipo == 'terremoto':
            m = sev.get('severity')
            tit = [f'Terremoto de magnitude {fmt(m, 0)}', f'Magnitude {fmt(m, 1)} earthquake', f'Terremoto de magnitud {fmt(m, 2)}', f'Séisme de magnitude {fmt(m, 3)}'] if m else ['Terremoto', 'Earthquake', 'Terremoto', 'Séisme']
        elif tipo == 'ciclone':
            nm = nome.split('-')[0].title() if nome else ''
            tit = [f'Ciclone tropical {nm}', f'Tropical cyclone {nm}', f'Ciclón tropical {nm}', f'Cyclone tropical {nm}']
        elif tipo == 'vulcao':
            tit = [f'Erupção vulcânica {nome}'.strip(), f'Volcanic eruption {nome}'.strip(), f'Erupción volcánica {nome}'.strip(), f'Éruption volcanique {nome}'.strip()]
        else:
            tit = {'inundacao': ['Inundações', 'Floods', 'Inundaciones', 'Inondations'], 'seca': ['Seca', 'Drought', 'Sequía', 'Sécheresse'],
                   'incendio': ['Incêndios florestais', 'Wildfires', 'Incendios forestales', 'Feux de forêt']}[tipo]
        txt = [f'{lug[0]}. Alerta {"vermelho" if g == 3 else "laranja"} do GDACS, o sistema de alertas de desastres da ONU e da Comissão Europeia.',
               f'{lug[1]}. {"Red" if g == 3 else "Orange"} alert from GDACS, the UN and European Commission disaster alert system.',
               f'{lug[2]}. Alerta {"roja" if g == 3 else "naranja"} del GDACS, el sistema de alertas de desastres de la ONU y la Comisión Europea.',
               f'{lug[3]}. Alerte {"rouge" if g == 3 else "orange"} du GDACS, le système d’alerte aux catastrophes de l’ONU et de la Commission européenne.']
        ITENS.append(dict(id=f'gdacs-{t}-{pr.get("eventid")}', src='gdacs', t=tipo, g=g, p=cods, lat=lat, lon=lon,
                          d=(pr.get('fromdate') or '')[:10], ate=fim, u=max(fim, (pr.get('datemodified') or '')[:10]), tit=tit, txt=txt, f=[{'n': 'GDACS', 'u': url}]))

# ---------- USGS ----------
@fonte('usgs')
def _():
    j = jbaixar('https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_week.geojson')
    for f in j.get('features', []):
        pr = f['properties']; m = pr.get('mag') or 0
        if m < 6: continue
        lon, lat = f['geometry']['coordinates'][:2]
        d = dt.datetime.fromtimestamp(pr['time'] / 1000, dt.timezone.utc).date().isoformat()
        perto = [x for x in ITENS if x['t'] == 'terremoto' and x.get('lat') is not None and abs(x['lat'] - lat) < 1.5 and abs(x['lon'] - lon) < 1.5 and x['d'] in (d, '')]
        if perto:
            perto[0]['f'].append({'n': 'USGS', 'u': pr.get('url')}); continue
        lugar = pr.get('place') or ''
        c = iso(lugar.split(',')[-1]) if ',' in lugar else iso(lugar)
        g = 3 if (pr.get('alert') in ('red',)) or m >= 7.5 else 2
        ts = pr.get('tsunami') == 1
        l = [pn(c, i) if c else lugar for i in range(4)]
        ITENS.append(dict(id='usgs-' + f['id'], src='usgs', t='terremoto', g=g, p=[c] if c else [], lat=lat, lon=lon, d=d, ate=d, u=d,
            tit=[f'Terremoto de magnitude {fmt(m, 0)}', f'Magnitude {fmt(m, 1)} earthquake', f'Terremoto de magnitud {fmt(m, 2)}', f'Séisme de magnitude {fmt(m, 3)}'],
            txt=[f'{l[0]}. Registrado pelo Serviço Geológico dos EUA (USGS).' + (' Houve aviso de tsunami.' if ts else ''),
                 f'{l[1]}. Recorded by the US Geological Survey (USGS).' + (' A tsunami alert was issued.' if ts else ''),
                 f'{l[2]}. Registrado por el Servicio Geológico de EE. UU. (USGS).' + (' Hubo aviso de tsunami.' if ts else ''),
                 f'{l[3]}. Enregistré par l’Institut d’études géologiques des États-Unis (USGS).' + (' Une alerte au tsunami a été émise.' if ts else '')],
            f=[{'n': 'USGS', 'u': pr.get('url')}]))

# ---------- NOAA / NHC ----------
@fonte('nhc')
def _():
    j = jbaixar('https://www.nhc.noaa.gov/CurrentStorms.json')
    for s in j.get('activeStorms', []):
        nome = (s.get('name') or '').title(); cl = s.get('classification') or ''
        if cl not in ('HU', 'TS', 'STS'): continue
        url = ((s.get('publicAdvisory') or {}).get('url')) or 'https://www.nhc.noaa.gov/'
        ja = [x for x in ITENS if x['t'] == 'ciclone' and nome and nome.lower() in x['tit'][1].lower()]
        if ja:
            ja[0]['f'].append({'n': 'NOAA/NHC', 'u': url}); continue
        hu = cl == 'HU'
        lat, lon = s.get('latitudeNumeric'), s.get('longitudeNumeric')
        ITENS.append(dict(id='nhc-' + (s.get('id') or nome), src='nhc', t='ciclone', g=2 if hu else 1, p=[], lat=lat, lon=lon, d=HOJE.isoformat(), ate=HOJE.isoformat(), u=(s.get('lastUpdate') or '')[:10],
            tit=[f'{"Furacão" if hu else "Tempestade tropical"} {nome}', f'{"Hurricane" if hu else "Tropical storm"} {nome}', f'{"Huracán" if hu else "Tormenta tropical"} {nome}', f'{"Ouragan" if hu else "Tempête tropicale"} {nome}'],
            txt=['Acompanhado pelo Centro Nacional de Furacões dos EUA (NOAA/NHC). Confira o trajeto previsto antes de viajar para a região.',
                 'Tracked by the US National Hurricane Center (NOAA/NHC). Check the forecast track before travelling to the region.',
                 'Seguido por el Centro Nacional de Huracanes de EE. UU. (NOAA/NHC). Consulte la trayectoria prevista antes de viajar a la región.',
                 'Suivi par le Centre national des ouragans des États-Unis (NOAA/NHC). Vérifiez la trajectoire prévue avant de voyager dans la région.'],
            f=[{'n': 'NOAA/NHC', 'u': url}]))

# ---------- Smithsonian GVP ----------
@fonte('gvp')
def _():
    raiz = ET.fromstring(baixar('https://volcano.si.edu/news/WeeklyVolcanoRSS.xml'))
    for it in raiz.iter('item'):
        t = (it.findtext('title') or '').strip(); link = (it.findtext('link') or '').strip()
        m = re.match(r'(.+?)\s*\(([^)]+)\)', t)
        if not m: continue
        vul, pais = m.group(1).strip(), m.group(2).strip()
        if any(x['t'] == 'vulcao' and vul.lower() in x['tit'][1].lower() for x in ITENS): continue
        c = iso(pais.split('-')[0])
        desc = html.unescape(re.sub('<[^>]+>', ' ', it.findtext('description') or ''))
        nova = bool(re.search(r'new activity|unrest', t + ' ' + desc, re.I))
        geo = it.find('{http://www.georss.org/georss}point')
        lat = lon = None
        if geo is not None and geo.text:
            try: lat, lon = [float(x) for x in geo.text.split()]
            except Exception: pass
        l = [pn(c, i) if c else pais for i in range(4)]
        ITENS.append(dict(id='gvp-' + norm(vul).replace(' ', '-'), src='gvp', t='vulcao', g=1, p=[c] if c else [], lat=lat, lon=lon,
            d=HOJE.isoformat(), ate=HOJE.isoformat(), u=rfc(it.findtext('pubDate') or raiz.findtext('channel/pubDate') or raiz.findtext('channel/lastBuildDate')), novo=nova,
            tit=[f'Vulcão {vul} em atividade', f'{vul} volcano active', f'Volcán {vul} en actividad', f'Volcan {vul} en activité'],
            txt=[f'{l[0]}. Consta do relatório semanal de atividade vulcânica do Smithsonian. Antes de visitar, confira os avisos do observatório local e das autoridades.',
                 f'{l[1]}. Listed in the Smithsonian weekly volcanic activity report. Before visiting, check the local observatory and the authorities.',
                 f'{l[2]}. Figura en el informe semanal de actividad volcánica del Smithsonian. Antes de visitarlo, consulte al observatorio local y a las autoridades.',
                 f'{l[3]}. Figure dans le rapport hebdomadaire d’activité volcanique du Smithsonian. Avant de le visiter, consultez l’observatoire local et les autorités.'],
            f=[{'n': 'Smithsonian GVP', 'u': link or 'https://volcano.si.edu/reports_weekly.cfm'}]))

# ---------- OMS ----------
DOENCA = {
 'arboviral': ['Arboviroses (chikungunya, dengue e zika)', 'Arboviral diseases (chikungunya, dengue, Zika)', 'Arbovirosis (chikungunya, dengue y zika)', 'Arboviroses (chikungunya, dengue et Zika)'],
 'bundibugyo': ['Doença do Ebola (vírus Bundibugyo)', 'Ebola disease (Bundibugyo virus)', 'Enfermedad del Ébola (virus Bundibugyo)', 'Maladie à virus Ebola (virus Bundibugyo)'],
 'h5n1': ['Gripe aviária A(H5N1)', 'Avian influenza A(H5N1)', 'Gripe aviar A(H5N1)', 'Grippe aviaire A(H5N1)'],
 'vaccine-derived polio': ['Poliovírus derivado da vacina', 'Vaccine-derived poliovirus', 'Poliovirus derivado de la vacuna', 'Poliovirus dérivé d’une souche vaccinale'],
 'cholera': ['Cólera', 'Cholera', 'Cólera', 'Choléra'], 'mpox': ['Mpox', 'Mpox', 'Mpox', 'Mpox'], 'marburg': ['Doença pelo vírus de Marburgo', 'Marburg virus disease', 'Enfermedad por el virus de Marburgo', 'Maladie à virus de Marburg'],
 'ebola': ['Doença pelo vírus Ebola', 'Ebola virus disease', 'Enfermedad por el virus del Ébola', 'Maladie à virus Ebola'], 'dengue': ['Dengue', 'Dengue', 'Dengue', 'Dengue'],
 'yellow fever': ['Febre amarela', 'Yellow fever', 'Fiebre amarilla', 'Fièvre jaune'], 'avian influenza': ['Gripe aviária', 'Avian influenza', 'Gripe aviar', 'Grippe aviaire'],
 'influenza a': ['Gripe A', 'Influenza A', 'Gripe A', 'Grippe A'], 'mers': ['Síndrome respiratória do Oriente Médio (MERS)', 'Middle East respiratory syndrome (MERS)', 'Síndrome respiratorio de Oriente Medio (MERS)', 'Syndrome respiratoire du Moyen-Orient (MERS)'],
 'nipah': ['Vírus Nipah', 'Nipah virus', 'Virus de Nipah', 'Virus Nipah'], 'measles': ['Sarampo', 'Measles', 'Sarampión', 'Rougeole'], 'plague': ['Peste', 'Plague', 'Peste', 'Peste'],
 'rift valley': ['Febre do Vale do Rift', 'Rift Valley fever', 'Fiebre del Valle del Rift', 'Fièvre de la vallée du Rift'], 'chikungunya': ['Chikungunya', 'Chikungunya', 'Chikungunya', 'Chikungunya'],
 'lassa': ['Febre de Lassa', 'Lassa fever', 'Fiebre de Lassa', 'Fièvre de Lassa'], 'meningitis': ['Meningite', 'Meningitis', 'Meningitis', 'Méningite'], 'polio': ['Poliomielite', 'Poliomyelitis', 'Poliomielitis', 'Poliomyélite'],
 'diphtheria': ['Difteria', 'Diphtheria', 'Difteria', 'Diphtérie'], 'oropouche': ['Febre Oropouche', 'Oropouche fever', 'Fiebre de Oropouche', 'Fièvre d’Oropouche'], 'zika': ['Zika', 'Zika', 'Zika', 'Zika'],
 'crimean': ['Febre hemorrágica da Crimeia-Congo', 'Crimean-Congo haemorrhagic fever', 'Fiebre hemorrágica de Crimea-Congo', 'Fièvre hémorragique de Crimée-Congo'],
 'anthrax': ['Antraz', 'Anthrax', 'Ántrax', 'Charbon'], 'hepatitis e': ['Hepatite E', 'Hepatitis E', 'Hepatitis E', 'Hépatite E'], 'malaria': ['Malária', 'Malaria', 'Malaria', 'Paludisme'],
 'legionell': ['Legionelose', 'Legionellosis', 'Legionelosis', 'Légionellose'], 'covid': ['Covid-19', 'COVID-19', 'COVID-19', 'Covid-19']}
@fonte('oms')
def _():
    j = jbaixar("https://www.who.int/api/news/diseaseoutbreaknews?sf_culture=en&$orderby=PublicationDateAndTime%20desc&$top=30")
    for v in j.get('value', []):
        t = (v.get('Title') or v.get('OverrideTitle') or '').strip(); d = (v.get('PublicationDateAndTime') or v.get('PublicationDate') or '')[:10]
        try:
            if (HOJE - dt.date.fromisoformat(d)).days > 45: continue
        except Exception: continue
        log('  OMS título:', t)
        partes = re.split(r'\s*[–—-]\s+|\s+[–—-]\s*', t, maxsplit=1)
        doenca, lugar = (partes + [''])[:2]
        if not lugar and ',' in t:
            doenca, lugar = [x.strip() for x in t.split(',', 1)]
        if not lugar:  # "Nipah virus infection-India": hífen colado; só vale se o fim for exatamente um país
            h = re.match(r'(.+)[–—-]([^–—-]+)$', t)
            if h and (norm(h.group(2)) in NOME or norm(h.group(2)) in SIN): doenca, lugar = h.group(1).strip(), h.group(2).strip()
        c = [x for x in [iso(y) for y in re.split(r',| and ', lugar)] if x]
        nomes = next((n for k, n in DOENCA.items() if k in doenca.lower()), None)
        if not nomes:
            if not re.search(r'virus|fever|disease|infection|outbreak|syndrome|influenza|pox', doenca, re.I):
                log('  OMS ignorado (não é surto):', t); continue
            nomes = [doenca] * 4
        REG = {'global': ['Mundo', 'World', 'Mundo', 'Monde'], 'multi-country': ['Vários países', 'Several countries', 'Varios países', 'Plusieurs pays'],
               'african region': ['África (região da OMS)', 'Africa (WHO region)', 'África (región de la OMS)', 'Afrique (région de l’OMS)'],
               'region of the americas': ['Américas (região da OMS)', 'Americas (WHO region)', 'Américas (región de la OMS)', 'Amériques (région de l’OMS)'],
               'eastern mediterranean': ['Mediterrâneo Oriental (região da OMS)', 'Eastern Mediterranean (WHO region)', 'Mediterráneo Oriental (región de la OMS)', 'Méditerranée orientale (région de l’OMS)']}
        reg = next((v2 for k2, v2 in REG.items() if k2 in lugar.lower()), None)
        l = [', '.join(pn(x, i) for x in c) if c else (reg[i] if reg else (lugar or '')) for i in range(4)]
        tit_ = [f'{nomes[i]}{chr(160) + ":" if i == 3 else ":"} {l[i]}' if l[i] else nomes[i] for i in range(4)]
        url = 'https://www.who.int/emergencies/disease-outbreak-news/item/' + (v.get('UrlName') or '')
        ITENS.append(dict(id='oms-' + (v.get('UrlName') or norm(t).replace(' ', '-'))[:80], src='oms', t='epidemia', g=2, p=c, lat=None, lon=None, d=d, ate=d, u=d,
            tit=nomes, lug=None if c else l if any(l) else None,
            txt=['Surto notificado pela Organização Mundial da Saúde. Antes de viajar, confira vacinas e cuidados com um serviço de saúde do viajante.',
                 'Outbreak reported by the World Health Organization. Before travelling, check vaccines and precautions with a travel health service.',
                 'Brote notificado por la Organización Mundial de la Salud. Antes de viajar, consulte vacunas y precauciones con un servicio de salud del viajero.',
                 'Épidémie signalée par l’Organisation mondiale de la santé. Avant de partir, renseignez-vous sur les vaccins et précautions auprès d’un service de santé du voyageur.'],
            f=[{'n': 'OMS / WHO', 'u': url}], nome_doenca_en=doenca if nomes == [doenca] * 4 and doenca not in ('Mpox', 'Dengue', 'Zika') else None))

# ---------- Avisos de viagem (EUA e Reino Unido) ----------
AV, MAXN = {}, {}
# 23/12/2026 (pedido do Alberto 08h05): todo aviso diz o MOTIVO. A WAS escreve em v1/alerta/motivos.json (ferramentas/alerta/motivos.py); país novo, ou motivo novo no texto
# dos EUA ("due to ..."), entra sozinho por estas palavras. Fonte alterada depois da nossa leitura vai para revisao.json.
MOT = json.load(open(P('v1/alerta/motivos.json')))
PALAVRA = [('terror', r'terroris'), ('sequestro', r'kidnap|hostage'), ('guerra', r'\bwar\b'), ('conflito', r'armed conflict|\bfighting\b|\bclashes\b'), ('ebola', r'\bebola\b'),
           ('crime', r'\bcrime\b|criminal|banditry'), ('instab', r'\bunrest\b|protests|political instability'), ('prisao', r'wrongful(?:ly)? detain|wrongful detention|arbitrary (?:arrest|detention)'),
           ('minas', r'landmine'), ('saude', r'\bhealth\b|outbreak'), ('desastre', r'natural disaster|earthquake|volcan|hurricane|tsunami'), ('leis', r'arbitrary enforcement'), ('pirataria', r'\bpiracy\b'), ('fronteira', r'border tension')]
def limpa(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', str(h or '')))).strip()
def motivos(t): return [k for k, r in PALAVRA if re.search(r, t, re.I)]
def porque(resumo):
    # só a primeira frase com "due to": é a que explica o nível do país inteiro
    m = re.search(r'\bdue to (.{3,260}?)(?:\.|;|$)', limpa(resumo), re.I)
    return motivos(m.group(1)) if m else []
def dia(x):
    m = re.search(r'\d{4}-\d{2}-\d{2}', str(x or '')); return m.group(0) if m else ''
@fonte('eua')
def _():
    j = jbaixar('https://cadataapi.state.gov/api/TravelAdvisories')
    n = 0
    for a in j:
        t = a.get('Title') or ''
        m = re.match(r'(.+?)\s*[-–]\s*Level\s*(\d)', t)
        if not m: continue
        c = iso(m.group(1)); lv = int(m.group(2))
        if not c:
            log('  EUA sem país reconhecido:', t); continue
        if lv >= 3:
            MAXN[c] = max(MAXN.get(c, 0), lv)  # território com mais de um aviso (Gaza 4, Cisjordânia 3): vale o mais alto
            AV.setdefault(c, {})['eua'] = (lv, a.get('Link') or 'https://travel.state.gov/', porque(a.get('Summary')), dia(a.get('Updated') or a.get('Published'))); n += 1
    log('  EUA níveis 3 e 4:', n)
@fonte('reino-unido')
def _():
    from concurrent.futures import ThreadPoolExecutor
    j = jbaixar('https://www.gov.uk/api/content/foreign-travel-advice')
    filhos = (j.get('links') or {}).get('children', [])
    def um(f):
        base = f.get('base_path') or ''
        try:
            d = jbaixar('https://www.gov.uk/api/content' + base) if base else {}
        except Exception as e:
            return None
        det = d.get('details') or {}
        nome = ((det.get('country') or {}).get('name')) or d.get('title') or f.get('title') or ''
        w = next((limpa(x.get('body')) for x in det.get('parts') or [] if x.get('slug') == 'warnings-and-insurance'), '')
        return (nome, det.get('alert_status') or [], base, motivos(w), dia(det.get('updated_at')))
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(um, filhos))
    ok = [r for r in res if r]
    if len(ok) < 0.8 * max(1, len(filhos)): raise RuntimeError(f'só {len(ok)} de {len(filhos)} países responderam')
    n = 0
    for nome, st, base, mw, du in ok:
        c = iso(nome)
        if not c or not st: continue
        if 'avoid_all_travel_to_whole_country' in st: nv = 4
        elif 'avoid_all_travel_to_parts' in st or 'avoid_all_but_essential_travel_to_whole_country' in st: nv = 3
        else: continue
        AV.setdefault(c, {})['uk'] = (nv, 'https://www.gov.uk' + base, mw, du, 'avoid_all_but_essential_travel_to_whole_country' in st); n += 1
    log('  Reino Unido com alerta:', n, 'de', len(ok))

_vistos = set(); _novos = []
for x in ITENS:
    if x['t'] == 'epidemia':
        k = (x['tit'][1], tuple(sorted(x['p'])) or str(x.get('lug')))
        if k in _vistos: continue
        _vistos.add(k)
    _novos.append(x)
ITENS[:] = _novos
CONF = {}
try: CONF = json.load(open(P('v1/alerta/conflitos.json'))).get('paises', {})
except Exception: pass
REV, REVM = [], []
RASC = {k for k, v in MOT['p'].items() if v.get('r')}
for c, a in sorted(AV.items()):
    eua, uk = a.get('eua'), a.get('uk')
    g = 3 if MAXN.get(c) == 4 or (eua and eua[0] == 4) or (uk and uk[0] == 4) else 2
    fr = []
    if eua: fr.append({'n': 'U.S. Department of State', 'u': eua[1]})
    if uk: fr.append({'n': 'UK FCDO', 'u': uk[1]})
    p_ = [pn(c, i) for i in range(4)]
    frases = [[], [], [], []]
    if eua:
        if eua[0] == 4: frases[0].append('o governo dos EUA pede que não se viaje ao país (nível 4 de 4)'); frases[1].append('the US government advises against all travel to the country (level 4 of 4)'); frases[2].append('el gobierno de EE. UU. pide no viajar al país (nivel 4 de 4)'); frases[3].append('le gouvernement des États-Unis demande de ne pas se rendre dans le pays (niveau 4 sur 4)')
        else: frases[0].append('o governo dos EUA pede que se reconsidere a viagem (nível 3 de 4)'); frases[1].append('the US government advises reconsidering travel (level 3 of 4)'); frases[2].append('el gobierno de EE. UU. pide reconsiderar el viaje (nivel 3 de 4)'); frases[3].append('le gouvernement des États-Unis demande de reconsidérer le voyage (niveau 3 sur 4)')
    if uk:
        if uk[0] == 4: frases[0].append('o governo do Reino Unido desaconselha qualquer viagem a todo o país'); frases[1].append('the UK government advises against all travel to the whole country'); frases[2].append('el gobierno del Reino Unido desaconseja todo viaje a todo el país'); frases[3].append('le gouvernement du Royaume-Uni déconseille tout voyage dans l’ensemble du pays')
        elif uk[4]: frases[0].append('o governo do Reino Unido desaconselha qualquer viagem ao país que não seja essencial'); frases[1].append('the UK government advises against all but essential travel to the country'); frases[2].append('el gobierno del Reino Unido desaconseja todo viaje al país que no sea esencial'); frases[3].append('le gouvernement du Royaume-Uni déconseille tout voyage non essentiel dans le pays')
        else: frases[0].append('o governo do Reino Unido desaconselha viagens a partes do país'); frases[1].append('the UK government advises against travel to parts of the country'); frases[2].append('el gobierno del Reino Unido desaconseja viajar a partes del país'); frases[3].append('le gouvernement du Royaume-Uni déconseille de se rendre dans certaines parties du pays')
    j_ = [' e ', ' and ', ' y ', ' et ']
    maiu = lambda t: t[:1].upper() + t[1:]
    cur = MOT['p'].get(c); mo = list(cur['m']) if cur else []
    novos = [k for k in (eua[2] if eua else []) if k not in mo]
    # sinônimos que a WAS já cobre com termo mais exato não entram de novo
    PAR = {'conflito': ('guerra', 'risco', 'armados'), 'guerra': ('conflito',), 'saude': ('ebola',), 'instab': ('conflito', 'guerra', 'falta'), 'fronteira': ('conflito',)}
    novos = [k for k in novos if not any(q in mo for q in PAR.get(k, ()))]
    if not cur and not novos and uk: novos = uk[2]
    mo += novos
    def lista(ks, i):
        ns = [MOT['t'][k][i] for k in ks]; e = ' e ' if i == 2 and re.match(r'i(?!e)|hi(?!e)', ns[-1]) else j_[i]  # espanhol: "e" antes de i
        return ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + e + ns[-1]
    ROT = ['Motivo', 'Reason', 'Motivo', 'Motif']; ROTS = ['Motivos', 'Reasons', 'Motivos', 'Motifs']
    SEM = ['Motivo: a fonte oficial não detalha; veja no link.', 'Reason: not detailed by the official source; see the link.', 'Motivo: la fuente oficial no lo detalla; véalo en el enlace.', 'Motif : non précisé par la source officielle ; voir le lien.']
    dp = [': ', ': ', ': ', chr(160) + ': ']
    det = cur.get('d') if cur else None
    txt = []
    for i in range(4):
        fs_ = frases[i]
        # os textos longos já contam o que o Reino Unido diz: ali só falta a frase dos EUA, quando o texto não a traz
        if det and c in RASC: fs_ = [] if re.search(r'EUA|EE\. UU\.|\bUS\b|États-Unis|américain', det[i]) else frases[i][:1] if eua else []
        q = maiu(j_[i].join(fs_)) + '.' if fs_ else ''
        cab = (ROT if len(mo) == 1 else ROTS)[i] + dp[i] + lista(mo, i) + '.' if mo else SEM[i].replace(' :', chr(160) + ':').replace(' ;', chr(160) + ';')
        txt.append(' '.join(x for x in (cab, det[i] if det else '', q) if x))
    if mo: tit_ = [p_[i] + dp[i] + lista(mo[:3], i) for i in range(4)]
    else: tit_ = [f'Aviso de viagem: {p_[0]}', f'Travel advisory: {p_[1]}', f'Aviso de viaje: {p_[2]}', f'Avis aux voyageurs{chr(160)}: {p_[3]}']
    it = dict(id='aviso-' + c, src='avisos', t='aviso', g=g, p=[c], lat=None, lon=None, d=HOJE.isoformat(), ate=HOJE.isoformat(), tit=tit_, txt=txt, mot=mo, f=fr, rev=False)
    mudou = max([x[3] for x in (eua, uk) if x] or [''])
    it['u'] = mudou  # dia em que a própria fonte atualizou o aviso (29/12/2026)
    if not cur or novos or (mudou and mudou > cur['c']):
        REVM.append({'p': c, 'nome': p_[0], 'porque': 'país novo' if not cur else ('motivo novo: ' + ', '.join(novos) if novos else 'fonte mudou em ' + mudou), 'fontes': fr})
    r = CONF.get(c)
    if r and r.get('tit') and r.get('txt'):
        it.update(t='conflito', tit=r['tit'], txt=r['txt'], rev=True, revisado=r.get('revisado'))
        it['f'] = r.get('f', []) + fr
    elif g == 3:
        REV.append({'p': c, 'nome': p_[0], 'fontes': fr})
    ITENS.append(it)
if not AV and ('eua' in FALHA and 'reino-unido' in FALHA):
    ITENS.extend(ANT.get('avisos', []))

# ---------- título padrão: "País: o que acontece" em TODOS os cartões (pedido do Alberto, 23/12/2026 08h39) ----------
E_ = [' e ', ' and ', ' y ', ' et ']; DP = [': ', ': ', ': ', chr(160) + ': ']
MAR = {'al': ['Oceano Atlântico', 'Atlantic Ocean', 'Océano Atlántico', 'Océan Atlantique'], 'ep': ['Oceano Pacífico', 'Pacific Ocean', 'Océano Pacífico', 'Océan Pacifique']}
FIXO = re.compile(r'(Ebola|Lassa|Marburg|Nipah|Zika|Oropouche|Rift|Crimean|Middle East|Legionell|Hurricane|Kilauea|[A-Z]{2,})')
def onde(x):
    ps = x.get('p') or []
    if ps:
        r = []
        for i in range(4):
            ns = [pn(c, i) for c in ps]
            r.append(ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + E_[i] + ns[-1] if len(ns) <= 3 else ', '.join(ns[:3]) + [' e outros', ' and others', ' y otros', ' et d’autres'][i])
        return r
    if x.get('lug'): return x['lug']
    if x['t'] == 'ciclone': return MAR['al' if (x.get('id') or '').startswith('nhc-al') or (x.get('lon') is not None and -75 < x['lon'] < 20) else 'ep'] if x['src'] == 'nhc' else ['Mar aberto', 'Open sea', 'Mar abierto', 'Haute mer']
    if x.get('lat') is not None: return ['Mar aberto', 'Open sea', 'Mar abierto', 'Haute mer']
    return ['Vários países', 'Several countries', 'Varios países', 'Plusieurs pays']
for x in ITENS:
    if x['t'] in ('aviso', 'conflito') and x['src'] == 'avisos': continue
    base = [x['tit'], x['txt']]; o = onde(x); tit, txt = [], []
    for i in range(4):
        w = x['tit'][i]
        manter = FIXO.match(w) or (i == 1 and x['t'] in ('vulcao', 'ciclone'))  # em inglês, nome próprio primeiro: "Kilauea volcano active"
        tit.append(o[i] + DP[i] + (w if manter else w[:1].lower() + w[1:]))
        y = x['txt'][i]; lista_ = ', '.join(pn(c, i) for c in x.get('p') or [])
        txt.append(y[len(lista_) + 2:] if lista_ and y.startswith(lista_ + '. ') else y)
    x['b'], x['tit'], x['txt'] = base, tit, txt

# ---------- gravar ----------
ITENS.sort(key=lambda x: (-x['g'], x['t'] != 'conflito', x['t'] != 'aviso', x.get('d') or ''), reverse=False)
# dentro da mesma gravidade, os mais recentes primeiro
ITENS.sort(key=lambda x: (-x['g'], -(int((x.get('d') or '0000-00-00').replace('-', '')) if x['t'] not in ('aviso', 'conflito') else 0)))
for x in ITENS:
    x.pop('nome_doenca_en', None) if not x.get('nome_doenca_en') else None
porpais = {}
for x in ITENS:
    for c in x.get('p') or []:
        porpais[c] = max(porpais.get(c, 0), x['g'])
saida = {'v': 1, 'atualizado': AGORA.strftime('%Y-%m-%dT%H:%M:%SZ'), 'fontes_ok': OK, 'fontes_falha': FALHA,
         'n': len(ITENS), 'paises': porpais, 'itens': ITENS}
if len(ITENS) == 0 and ANT:
    sys.exit('nenhum item nesta rodada e havia itens antes: não publicado')
json.dump(saida, open(P('v1/alerta/alertas.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump({'atualizado': saida['atualizado'], 'sem_texto_revisado': REV, 'motivos_a_revisar': REVM,
           'doencas_sem_traducao': sorted({x.get('nome_doenca_en') for x in ITENS if x.get('nome_doenca_en')})},
          open(P('v1/alerta/revisao.json'), 'w'), ensure_ascii=False, indent=1)
log('total', len(ITENS), 'itens;', 'países com alerta:', len(porpais), '; fila de revisão:', len(REV), '; falhas:', FALHA)
