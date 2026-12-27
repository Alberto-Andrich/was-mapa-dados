"""Camada "Guias de destino" do Mapa da aventura (24/12/2026): junta todos os guias publicados e grava v1/mapa-aventura/guias/guias-1-{pt,en,es,fr}.json.
Uso: python3 ferramentas/mapa/gerar_guias.py                  (rotina mapa-guias.yml: lê o CMS pela API, segredo WEBFLOW_TOKEN_CMS; não abre páginas)
     python3 ferramentas/mapa/gerar_guias.py --local x.json   (à mão, sem API: x.json = {"pt":[{id,fieldData}],...} e as categorias da fila do CMS)
Coordenada: só a que o próprio guia já traz (dados para o Google, "geo"; na falta, data-mm). Ponto fora do país não entra: vai para o log.
Alerta: a=2 "não viaje" (lista FORA de coleta.py, ou o guia abre com "Não vá", "Não é hora de visitar"...); a=1 cautela (lista ESCONDE ou alerta máximo no país). Com alerta, o resumo NÃO sai no arquivo.
Formato e plano: ferramentas/mapa/LEIA.md. Log: ferramentas/mapa/guias-log.txt.
Grava também v1/mapa-aventura/guias/fotos/{língua}-{0..15}.json (mapa v99): até 8 fotos por guia, as do corpo e as de ferramentas/fotos-guias/escolhidas/*.json; o mapa pede só o pedaço do guia aberto."""
import collections, glob, gzip, html, json, math, os, re, sys, time, unicodedata
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(RAIZ)
sys.dont_write_bytecode = True; sys.path.insert(0, 'ferramentas/guias')
import gerar_totais as GT  # api() e as categorias (sem alterar)
N = 1; LG = ('pt', 'en', 'es', 'fr'); W = 'https://was-mapa-dados.albertoandrich.workers.dev/'
COLETA = open('ferramentas/servicos/quando/coleta.py', encoding='utf-8').read()
FORA, ESCONDE = (set(re.search(k + r"=set\('([^']+)'", COLETA)[1].split()) for k in ('FORA', 'ESCONDE'))
LOC = json.loads(re.search(r'^LOC=(\{.*\})$', COLETA, re.M)[1].replace("'", '"'))
J = lambda p: json.load(open(p, encoding='utf-8'))
tx = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
CONT = {'f4da0caf1f775c104b6fbc06bc609dd1': 'sa', '238e0940e5cb58e657aef7cd81ef2c80': 'na', 'd52c4bb953694d98fa3dccaf1a298af1': 'af', '0a3cdd631394d6dfc8e90c02ad27061a': 'as',
        '8c4a3d02468585a110b74708155c59ae': 'eu', '001e999a9102628208e64ba8dbaa8d37': 'oc', 'b1781d39465414bac2f2d14da0d8927e': 'ca', '3dee4ad1453cb4ddf175fb591c7b9ac8': 'an'}
REG = {'sa': ('América do Sul', 'South America', 'América del Sur', 'Amérique du Sud'), 'na': ('América do Norte', 'North America', 'América del Norte', 'Amérique du Nord'), 'af': ('África', 'Africa', 'África', 'Afrique'),
       'as': ('Ásia', 'Asia', 'Asia', 'Asie'), 'eu': ('Europa', 'Europe', 'Europa', 'Europe'), 'oc': ('Oceania', 'Oceania', 'Oceanía', 'Océanie'), 'ca': ('América Central e Caribe', 'Central America and the Caribbean', 'América Central y Caribe', 'Amérique centrale et Caraïbes'),
       'an': ('Antártida', 'Antarctica', 'Antártida', 'Antarctique')}
# frase que abre o aviso no próprio guia: diz para não ir (vale como a=2 em guia novo, mesmo antes de alguém pôr em FORA)
NAOVA = {'pt': r'Não vá\b|Não viaje\b|Não é hora de visitar|Nossa sugestão é esperar|Hoje .{2,40} não recebe turistas|Hoje o parque está fechado', 'en': r'Do not go\b|Do not travel\b|This is not the time to visit|Our suggestion is to wait|We suggest waiting|Today .{2,40} cannot receive tourists|Today the park is closed',
         'es': r'No vaya\b|No viajes?\b|No es (?:el )?momento de|Nuestra sugerencia es esperar|Hoy .{2,40} no (?:puede recibir|recibe) turistas|Hoy el parque está cerrado', 'fr': r'N’y allez pas|Ne vous rendez pas|Ne voyagez pas|Ce n’est pas le moment|Nous suggérons d’attendre|Aujourd’hui, .{2,40} ne peut pas accueillir|Aujourd’hui, le parc est fermé'}
ALERTA = {'pt': r'⚠|Antes de planejar', 'en': r'⚠|Before you plan', 'es': r'⚠|Antes de planificar', 'fr': r'⚠|Avant de planifier'}
OFICIAL = r'EUA|EE\. ?UU|Estados Unidos|United States|\bUS\b|États-Unis|américain|Reino Unido|United Kingdom|Royaume-Uni'
GERAL = {1: ('Há avisos oficiais de viagem para a região deste lugar. Leia a parte de segurança do guia e confira o site do seu governo antes de decidir.', 'There are official travel advisories for the region of this place. Read the safety section of the guide and check your government’s website before you decide.',
             'Hay avisos oficiales de viaje para la región de este lugar. Lea la parte de seguridad de la guía y consulte el sitio de su gobierno antes de decidir.', 'Des avis officiels aux voyageurs concernent la région de ce lieu. Lisez la partie sécurité du guide et consultez le site de votre gouvernement avant de décider.'),
         2: ('Há governos que pedem para não viajar a este lugar ou à região onde ele fica. A WAS não recomenda a viagem agora. Os motivos e os avisos oficiais estão no guia.', 'Some governments advise against travel to this place or to the region around it. WAS does not recommend the trip now. The reasons and the official advisories are in the guide.',
             'Hay gobiernos que piden no viajar a este lugar o a la región donde está. La WAS no recomienda el viaje ahora. Los motivos y los avisos oficiales están en la guía.', 'Des gouvernements déconseillent de se rendre dans ce lieu ou dans sa région. La WAS ne recommande pas le voyage pour le moment. Les raisons et les avis officiels figurent dans le guide.')}

# ---------- país do ponto (Natural Earth 1:50m) ----------
PAIS = json.loads(gzip.open('ferramentas/mapa/paises-50m.json.gz').read())['p']; CENTRO = J('v1/alerta/paises-geo.json')['p']
JUNTO = {'gf': 'fr', 'gp': 'fr', 'mq': 'fr', 're': 'fr', 'yt': 'fr', 'bq': 'nl', 'sj': 'no'}
# mar aberto ou território em disputa, conferidos à mão: o ponto cai certo, mas longe de qualquer costa do país do guia
CONFERIDO = {'aitutaki-lagoon', 'bikini-atoll', 'bounty-bay-pitcairn', 'fernando-de-noronha-marine-national-park', 'rock-of-gibraltar', 'tubbataha-reefs-natural-park',  # ilhas pequenas demais para o Natural Earth 1:50m
             'great-barrier-reef-marine-park', 'drake-passage',  # mar aberto
             'bering-strait',  # as ilhas Diomedes, uma de cada país
             'western-sahara'}  # Dakhla; o Natural Earth corta o território na linha de separação
def abre(a):  # contorno que cruza a linha de 180 graus (Rússia, Fiji): segue em frente (181, 182…) em vez de pular para -180
    s = 0; r = list(a)
    for i in range(2, len(a), 2):
        d = a[i] - a[i - 2]; s += 360 if d < -180 else -360 if d > 180 else 0; r[i] = a[i] + s
    return r
PAIS = {c: [[abre(a) for a in pol] for pol in ps] for c, ps in PAIS.items()}
def dentro(x, y, a): return any(dentro1(x + s, y, a) for s in (0, 360, -360))
def dentro1(x, y, a):
    r = False; n = len(a); x1, y1 = a[n - 2], a[n - 1]
    for i in range(0, n, 2):
        x2, y2 = a[i], a[i + 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: r = not r
        x1, y1 = x2, y2
    return r
def km(x, y, x2, y2):
    a, b = math.radians(y), math.radians(y2); h = math.sin((b - a) / 2) ** 2 + math.cos(a) * math.cos(b) * math.sin(math.radians(x2 - x) / 2) ** 2
    return 12742 * math.asin(min(1, math.sqrt(h)))
def no_pais(cc, x, y):  # 0 = dentro; senão km até a costa ou fronteira mais perto
    if cc == 'aq': return 0 if y < -60 else km(x, y, x, -63)  # o contorno da Antártida fecha no polo e não serve para o teste
    m = 9e9
    for pol in PAIS.get(JUNTO.get(cc, cc), []):
        if dentro(x, y, pol[0]) and not any(dentro(x, y, b) for b in pol[1:]): return 0
        a = pol[0]
        for i in range(0, len(a), 2):
            if abs(a[i + 1] - y) < 6: m = min(m, km(x, y, a[i], a[i + 1]))
    if m > 9e8 and cc in CENTRO: m = km(x, y, *CENTRO[cc])
    return m
def de_quem(x, y): return next((c for c, ps in PAIS.items() if any(dentro(x, y, p[0]) and not any(dentro(x, y, b) for b in p[1:]) for p in ps)), None)

# ---------- partes do guia ----------
def ponto(b):
    h = html.unescape(b); m = re.search(r'"geo"\s*:\s*\{[^}]*?"latitude"\s*:\s*"?(-?[\d.]+)"?\s*,\s*"longitude"\s*:\s*"?(-?[\d.]+)', h)
    g = (float(m[2]), float(m[1])) if m else None
    m = re.search(r'"c":\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)', h) or re.search(r'"pts":\s*\[\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)', h)
    return g, (float(m[1]), float(m[2])) if m else None
def foto(b):
    """foto de abertura do guia com autor, licença e página do Commons; sem crédito, sem foto"""
    for fg in re.findall(r'<figure.*?</figure>', b, re.S):
        s = re.search(r'src=["\']' + re.escape(W) + r'(v1/leves(?:-h)?/[^"\']+?\.webp)', fg); c = re.search(r'<figcaption.*?</figcaption>', fg, re.S)
        if not s or not c or 'data-mm' in fg: continue
        fp = re.search(r'href=["\'](https://commons\.wikimedia\.org/wiki/File:[^"\']+)', c[0])
        cr = re.search(r'(?:Foto|Photo|Imagem|Image)\s*:\s*(.+?),\s*([^,]+?)\s*,?\s*(?:via|vía)\s+Wikimedia', tx(c[0]))
        if not cr or not fp: continue
        f = s[1]
        for t in ('-960', '-800'):
            q = re.sub(r'-(?:480|800|960|1600|2400)(\.webp)$', t + r'\1', f)
            if os.path.exists(q): f = q; break
        if os.path.exists(f): return {'f': f[3:], 'fa': cr[1], 'fl': cr[2], 'fp': html.unescape(fp[1]).split('/wiki/')[1]}
    return None
def medida(p):
    """largura e altura de um .webp, só pelo cabeçalho"""
    b = open(p, 'rb').read(40)
    if b[12:16] == b'VP8X': return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
    if b[12:16] == b'VP8 ': return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    if b[12:16] == b'VP8L': v = int.from_bytes(b[21:25], 'little'); return 1 + (v & 0x3fff), 1 + (v >> 14 & 0x3fff)
    return 0, 0
def tamanhos(base):
    """(foto pequena, largura da grande) entre as cópias que existem no repositório"""
    t = [x for x in (480, 800, 960, 1600, 2400) if os.path.exists(f'v1/{base}-{x}.webp')]
    if not t: return None, 0
    g = [x for x in t if x in (1600, 960, 800)]; return f'{base}-{t[0]}.webp', max(g) if g else t[-1]
CREDL = r'\s*(?:Foto|Fotos|Photo|Photos|Imagem|Image|Imagen|Montagem|Pintura|Desenho|Gravura|Painting|Drawing|Engraving|Grabado|Peinture|Dessin|Gravure)\s*:\s*'
def album(por, s, escolha, fora):
    """{língua: [[foto, largura da grande, legenda, crédito, página, texto para leitor de tela, foco x, foco y]]}: a capa primeiro, depois as que ficam melhor em pé"""
    achei = []; dados = {l: {} for l in LG}
    for l in LG:
        for fg in re.findall(r'<figure.*?</figure>', (por[l].get(s) or {}).get('corpo') or '', re.S):
            m = re.search(r'src=["\']' + re.escape(W) + r'v1/(leves(?:-h)?/[^"\']+?)-\d+\.webp', fg); c = re.search(r'<figcaption.*?</figcaption>', fg, re.S)
            if not m or not c or 'data-mm' in fg or 'ds-fig-map' in fg: continue
            t = tx(c[0]); z = list(re.finditer(CREDL, t))
            if not z: continue
            z = z[-1]; b = m[1]; h = re.search(r'href=["\'](https://commons\.wikimedia\.org/wiki/File:[^"\']+)', c[0]); a = re.search(r'alt=(["\'])(.*?)\1', fg, re.S)
            dados[l].setdefault(b, [t[:z.start()].strip(), re.sub(r'\s*,?\s*(?:via|vía)\s+(?:Wikimedia )?Commons\.?$', '', t[z.end():]).strip(' .'), html.unescape(h[1]).split('/wiki/')[1] if h else '', html.unescape(a[2]) if a else ''])
            if b not in achei: achei.append(b)
    o = []; foco = {z.get('chave'): (z.get('fx', 50), z.get('fy', 50)) for z in escolha}
    for i, b in enumerate(achei):
        f, g = tamanhos(b)
        if not f or os.path.basename(b) in fora: continue
        w, h = medida('v1/' + f); r = w / h if h else 9
        if i and r > 2.3: continue
        o.append((0 if not i else 1 if r < 1.25 else 2, i, f, g, {l: dados[l].get(b) or dados['pt'].get(b) or next(d[b] for d in dados.values() if b in d) for l in LG}, *foco.get(os.path.basename(b), (50, 50))))
    o.sort(key=lambda z: z[:2]); ja = {os.path.basename(b) for b in achei}
    for z in escolha:
        k = z.get('chave') or ''; f, g = tamanhos('leves-h/' + k)
        if not f or k in ja or not all((z.get('cred') or {}).get(l) for l in LG): continue
        n = lambda v: 50 if v is None else round(v * 100 if 0 <= v <= 1 else v)
        o.append((3, 0, f, g, {l: [(z.get('leg') or z.get('alt') or {}).get(l, ''), re.sub('^' + CREDL, '', z['cred'][l]), z.get('fp') or '', (z.get('alt') or {}).get(l, '')] for l in LG}, n(z.get('fx')), n(z.get('fy'))))
    return {l: [[f, g, *d[l], x, y] if (x, y) != (50, 50) else [f, g, *d[l]] for _, _, f, g, d, x, y in o[:8]] for l in LG}
def pedaco(s): return sum(map(ord, s)) % 16
def grava_fotos(por, slugs, log):
    esc = collections.defaultdict(list); fora = set()
    for p in sorted(glob.glob('ferramentas/fotos-guias/escolhidas/*.json')):
        try:
            for s, l in J(p).items(): esc[s] += l if isinstance(l, list) else []
        except Exception as e: log.append(f'  atenção fotos: {p} com erro, ignorado: {e}')
    try: fora = set(J('ferramentas/mapa/fotos-fora.json')['fora'])
    except FileNotFoundError: pass
    P = {l: [{} for _ in range(16)] for l in LG}; n = collections.Counter()
    for s in slugs:
        try: a = album(por, s, esc.get(s, []), fora)
        except Exception as e: log.append(f'  atenção fotos de {s}: {e}'); continue
        n['3 ou mais' if len(a['pt']) > 2 else '1 ou 2' if a['pt'] else 'nenhuma'] += 1
        for l in LG:
            if a[l]: P[l][pedaco(s)][s] = a[l]
    os.makedirs('v1/mapa-aventura/guias/fotos', exist_ok=True)
    for l in LG:
        for i, d in enumerate(P[l]):
            c = f'v1/mapa-aventura/guias/fotos/{l}-{i}.json'; t = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            if not os.path.exists(c) or open(c, encoding='utf-8').read() != t: open(c, 'w', encoding='utf-8').write(t)
    return 'fotos por guia: ' + str(dict(n))
def corta(t, n):
    if len(t) <= n: return t
    fr = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÝÉ¿¡])', t); o = ''
    for x in fr:
        if o and len(o) + len(x) + 1 > n: break
        o = (o + ' ' + x).strip()
    return o if len(o) <= n * 1.35 else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
def aviso(b, lg):
    """(diz para não ir?, texto do aviso escrito no guia)"""
    i = b.find('</section>'); ab = b[:i + 3500] if i > 0 else b[:9000]
    for p in re.findall(r'<(?:p|div)[^>]*>((?:(?!</?(?:p|div)[ >]).)*)</(?:p|div)>', ab, re.S):
        t = tx(p)
        if re.match(NAOVA[lg], t): return True, corta(t, 420)
        if re.match(ALERTA[lg], t): return False, corta(t.lstrip('⚠ '), 420)
    return False, ''

# ---------- fichas que já existem no mapa ----------
FICHAS = [('D', 'destaques', ''), ('C', 'cumes', ''), ('G', 'mergulho-trekking', 'merg'), ('T', 'mergulho-trekking', 'trek'), ('B', 'baleias', ''), ('P', 'camadas2', 'P'), ('L', 'camadas2', 'L'), ('X', 'camadas2', 'X'), ('K', 'camadas2', 'B2'),
          ('O', 'camadas2', 'O'), ('V', 'camadas2', 'E2'), ('Z', 'vulcoes', 'VU'), ('W', 'fauna-ativ', 'FA'), ('Q', 'fauna-ativ', 'AT'), ('H', 'naufragios', 'NF'), ('Y', 'cavernas', 'CV'), ('J', 'castelos', 'CS')]
def ultimo(n): return max(glob.glob(f'v1/mapa-aventura/mapa-{n}-v*.json'), key=lambda p: int(re.search(r'-v(\d+)\.json', p)[1]))
def fichas():
    for k, arq, ch in FICHAS:
        d = J(ultimo(arq)); d = d[ch] if ch else d
        for p in (d if isinstance(d, list) else d['pontos']): yield k, p
    for p in J('v1/mapa-expedicoes-was.json')['EW']['pontos']: yield 'U', p
sem = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('đ', 'd').replace('ð', 'd').replace('ø', 'o').replace('ł', 'l').replace('ß', 'ss').replace('æ', 'ae').replace('œ', 'oe').replace('ı', 'i')
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', sem(s)).strip('-')  # igual à do mapa
VAZIAS = set('''de da do das dos di del della la las le les el los o a os as of the and e y et en em no na nos nas du des l d in on at to para por entre com con sur sul norte leste oeste
parque parques park parc nacional national nationale nationaux provincial estadual state natural naturel reserva reserve refuge protegida area protected zona world heritage marinho marinha marine marino maritimo
ilha ilhas island islands isla islas ile iles arquipelago archipelago atol atoll monte mount mt montes mountain mountains montanha montanhas mont mts pico peak vulcao volcano volcan vulcoes volcanoes
lago lake lac rio river caverna cavernas cave caves cueva gruta grotte castelo castle fortaleza forte fort trilha trail track trekking trek caminho mergulho diving naufragio wreck ss hms uss
baia bay golfo gulf mar sea cabo cape peninsula deserto desert vale valley canyon canion cataratas falls floresta forest santuario sanctuary game cratera crater geleira glacier passagem passage estreito strait
campo base geografico magnetico geographic centro historico historic cidade city velha old balao baloes balloons balloon hot air observacao'''.split())
def nucleo(s): return frozenset(t for t in re.split(r'[^a-z0-9]+', sem(re.sub(r'\([^)]*\)', ' ', s))) if t and t not in VAZIAS and (len(t) > 2 or t.isdigit() or t == 'k2'))
# ligação que a regra acertaria ou perderia, conferida à mão: (camada, nome) -> guia ('' = não ligar)
A_MAO = {('C', 'Gasherbrum II'): '', ('W', 'Gorilas no Parque dos Vulcões'): 'volcanoes-national-park', ('N', 'Peak District National Park'): '', ('N', 'Serranía La Neblina National Park'): '', ('N', 'Bai Tu Long National Park'): '',
         ('N', 'Denali State Park'): '', ('N', 'Fort Niagara State Park'): '', ('N', 'National Marine Sanctuary of American Samoa'): '',
         ('C', 'Huascarán'): 'huascaran-cordillera-blanca', ('C', 'Alpamayo'): 'huascaran-cordillera-blanca', ('C', 'Pico da Bandeira'): 'caparao-national-park', ('C', 'Pico das Agulhas Negras'): 'itatiaia-national-park',
         ('C', 'Dedo de Deus'): 'serra-dos-orgaos-national-park', ('C', 'Eiger'): 'jungfrau-lauterbrunnen', ('G', 'Bonito e Lagoa Misteriosa'): 'bonito', ('G', 'Palau: Blue Corner'): 'rock-islands-palau',
         ('T', 'Vale do Pati'): 'chapada-diamantina-national-park', ('T', 'Tour du Mont Blanc'): 'mont-blanc-chamonix', ('T', 'Overland Track'): 'cradle-mountain-tasmania', ('T', 'Kalalau Trail'): 'na-pali-coast',
         ('T', 'Kungsleden'): 'abisko-national-park', ('T', 'Glaciar Baltoro e campo-base do K2'): 'k2', ('B', 'Geórgia do Sul'): 'grytviken', ('P', 'Geórgia do Sul'): 'grytviken', ('Z', 'Montanha do Pico'): 'mount-pico',
         ('W', 'Onças-pintadas no Pantanal'): 'pantanal-matogrossense-national-park', ('Q', 'Trilha do Rio do Boi'): 'aparados-da-serra-national-park', ('Q', 'Rafting no Zambeze'): 'victoria-falls', ('Q', 'Vallée Blanche'): 'mont-blanc-chamonix',
         ('H', 'Saint Christopher, em Ushuaia'): 'ushuaia', ('Y', 'Gruta do Lago Azul'): 'bonito', ('Y', 'Deer Cave e Sarawak Chamber'): 'gunung-mulu-national-park', ('J', 'Castillo San Felipe de Barajas'): 'cartagena-de-indias',
         ('D', 'Parque Marinho da Grande Barreira de Corais'): 'great-barrier-reef-marine-park'}
def ligar(k, nome, x, y, G, extra=()):
    if (k, nome) in A_MAO: return A_MAO[(k, nome)] if any(g['s'] == A_MAO[(k, nome)] for g in G) else None
    alvos = [n for n in {nucleo(nome), *map(nucleo, extra)} if n]; best = None
    for g in G:
        d = km(x, y, g['x'], g['y'])
        if d > 250: continue
        for a in alvos:
            for b in g['nuc']:
                if a == b: nota = 100 - d / 5
                elif a < b or b < a:
                    c = a & b; q = len(c) / len(a | b)
                    if d > 60 or q < .5 or max(map(len, c)) < 4: continue
                    nota = 50 * q - d / 5
                else: continue
                if best is None or nota > best[0]: best = (nota, g['s'])
    return best and best[1]

def le_api():
    its = {}
    for lg, loc in LOC.items():
        its[lg] = []; o = 0
        while True:
            r = GT.api(f'/collections/{GT.DEST}/items/live?cmsLocaleId={loc}&limit=100&offset={o}'); its[lg] += r['items']; o += 100
            if o >= r['pagination']['total']: break
            time.sleep(1.1)
    ids = {i['id']: i['fieldData']['slug'] for i in its['pt']}
    _, cats = GT.pela_api(ids); return its, cats

def main():
    log = []
    if '--local' in sys.argv: its = J(sys.argv[sys.argv.index('--local') + 1]); _, cats = GT.pela_fila('ferramentas/cms/fila/categorias-guias-1.json', J('ferramentas/guias/ids.json'))
    else: its, cats = le_api()
    idx = {e['p']: e['l'] for e in J('v1/busca/indice.json')['itens']}
    AL = J('v1/alerta/alertas.json'); NIVEL = AL['paises']; AV = {x['p'][0]: x for x in AL['itens'] if x['id'].startswith('aviso-')}
    DP = J('v1/alerta/destinos-paises.json')['d']; PN = J('v1/alerta/paises.json')['p']
    # ordem das categorias: a mais cheia primeiro
    CS = sorted(cats, key=lambda c: (-len(cats[c]), c)); de = collections.defaultdict(list)
    for i, c in enumerate(CS):
        for s in cats[c]: de[s].append(i)
    por = {lg: {i['fieldData']['slug']: i['fieldData'] for i in its[lg]} for lg in LG}; G = []; fora = []; usados = set(); conta = collections.Counter()
    for s, f in sorted(por['pt'].items()):
        b = f.get('corpo') or ''; geo, mm = ponto(b); xy = geo or mm; ps = DP.get(s) or [c.lower() for c in re.findall(r'"addressCountry"\s*:\s*"([A-Z]{2})"', html.unescape(b))]
        if not xy: fora.append((s, 'sem ponto no guia')); continue
        x, y = xy
        if not (-180 <= x <= 180 and -90 <= y <= 90): fora.append((s, f'coordenada impossível {xy}')); continue
        if not ps: fora.append((s, 'guia sem país')); continue
        d = min(no_pais(c, x, y) for c in ps)
        if d and s not in CONFERIDO:
            q = de_quem(x, y)
            if (q and d > 25) or d > 120: fora.append((s, f'ponto {xy} a {d:.0f} km de {ps}' + (f', dentro de {q}' if q else ', no mar'))); continue
            conta['a menos de 25 km da fronteira' if q else 'no mar, perto da costa'] += 1
        if geo and mm and km(*geo, *mm) > 80: log.append(f'  atenção {s}: ponto do Google e centro do mini mapa a {km(*geo, *mm):.0f} km')
        nv = max([NIVEL.get(c, 0) for c in ps] or [0]); nao = any(aviso((por[l].get(s) or {}).get('corpo') or '', l)[0] for l in LG); a = 2 if s in FORA or nao else 1 if s in ESCONDE or nv >= 3 else 0
        if nao and s not in FORA: log.append(f'  atenção {s}: o guia diz para não ir, mas não está em FORA (coleta.py)')
        ft = foto(b) or foto((por['en'].get(s) or {}).get('corpo') or ''); conta['sem foto com crédito'] += not ft
        g = {'s': s, 'x': round(x, 3), 'y': round(y, 3), 'a': a, 'ps': ps, 'c': de.get(s, []), 'ft': ft, 'r': CONT.get(f.get('continente')), 'l': {}}
        for l in LG:
            fl = por[l].get(s) or {}; cb = fl.get('corpo') or b; ix = (idx.get('/destinations/' + s) or {}).get(l) or ['', '', '', '']
            nm = (fl.get('name') or ix[2] or f.get('name') or s).split(' — ')[0].strip()
            kk = re.search(r'<div class=["\']dw-kicker["\']>(.*?)</div>', cb, re.S); kk = [z.strip() for z in tx(kk[1]).split('·')][1:] if kk else []
            o = {'n': nm, 'k': kk[0] if kk and len(kk) > 1 and len(kk[0]) < 40 else ''}
            if a:
                t = aviso(cb, l)[1] if (a == 2 or aviso(cb, l)[1]) else ''
                cc = max((c for c in ps if c in AV), key=lambda c: NIVEL.get(c, 0), default=None)
                if t: o['at'] = t
                # sem texto próprio, ou com texto que não cita governo nenhum: entra o aviso oficial do país
                if cc and (NIVEL.get(cc, 0) >= 3 or a == 1) and not re.search(OFICIAL, t): o['ac'] = cc; usados.add(cc)
                elif not t:
                    o['at'] = GERAL[a][LG.index(l)]
                    if a == 2 and cc: o['ac'] = cc; usados.add(cc)
            else: o['t'] = corta(tx(fl.get('resumo') or '') or ix[1], 280)
            g['l'][l] = o
        if not g['r']:  # continente vazio no CMS: último item do chapéu do guia
            z = re.search(r'<div class=["\']dw-kicker["\']>(.*?)</div>', b, re.S); z = tx(z[1]).split('·')[-1].strip() if z else ''
            g['r'] = next((r for r in REG if REG[r][0] == z), None)
        g['nuc'] = {nucleo(g['l'][l]['n']) for l in LG} | {nucleo(s.replace('-', ' '))}; g['nuc'].discard(frozenset()); G.append(g)
    # ---- fichas antigas que são o mesmo lugar ----
    lig = collections.defaultdict(dict); FI = list(fichas()); antes = set()
    for k, p in FI:
        w = [re.sub(r'^\w+:', '', p[c]).replace('_', ' ') for c in ('w', 'wt') if p.get(c)]
        s = ligar(k, p['n'], p['x'], p['y'], G, w)
        if s: lig[k][slug(p['n'])] = s
        if (p.get('al') or {}).get('cc'): usados.add(p['al']['cc'])
    areas = J(ultimo('areas-protegidas')); n = 0
    for z in areas:
        s = ligar('N', z[1], z[2], z[3], G, [re.sub(r'^\w+:', '', z[6]).replace('_', ' ')] if z[6] else [])
        if s: lig['N'][str(z[0])] = s
    velho = {}
    for l in LG:
        try: velho = J(f'v1/mapa-aventura/guias/guias-{N}-{l}.json')
        except FileNotFoundError: pass
        if velho and len(G) < .9 * len(velho['g']): sys.exit(f"{len(G)} guias contra {len(velho['g'])} de antes: não publicado")
    os.makedirs('v1/mapa-aventura/guias', exist_ok=True); mudou = []
    for i, l in enumerate(LG):
        o = {'v': N, 'cats': [[c, ((idx.get('/guias-de-destino/' + c) or {}).get(l) or ['', '', c])[2]] for c in CS], 'reg': {r: REG[r][i] for r in REG}, 'g': [], 'lig': {k: dict(sorted(v.items())) for k, v in sorted(lig.items())},
             'av': {c: {'t': AV[c]['txt'][i], 'd': AV[c]['d'], 'f': [[z['n'], z['u']] for z in AV[c]['f']]} for c in sorted(usados) if c in AV}}
        for g in G:
            q = {'s': g['s'], 'n': g['l'][l]['n'], 'x': g['x'], 'y': g['y'], 'p': ', '.join(PN[c]['n'][i] for c in g['ps'] if c in PN), 'r': g['r'], 'c': g['c']}
            q.update({k: v for k, v in g['l'][l].items() if v and k != 'n'}); q.update(g['ft'] or {})
            if g['a']: q['a'] = g['a']
            o['g'].append(q)
        c = f'v1/mapa-aventura/guias/guias-{N}-{l}.json'; t = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        if not os.path.exists(c) or open(c, encoding='utf-8').read() != t: open(c, 'w', encoding='utf-8').write(t); mudou.append(l)
    try: fts = grava_fotos(por, [g['s'] for g in G], log)
    except Exception as e: fts = f'fotos: erro, ficou o álbum anterior: {e}'
    cab = [fts, f'publicados {len(por["pt"])} | no mapa {len(G)} | fora do mapa {len(fora)}', 'alerta 2 (não viaje): %d | alerta 1 (cautela): %d' % tuple(sum(g['a'] == z for g in G) for z in (2, 1)), str(dict(conta)), 'sem categoria: ' + ', '.join(g['s'] for g in G if not g['c']),
           'fichas do mapa: %d | com guia: %d | áreas protegidas com guia: %d' % (len(FI), sum(len(v) for k, v in lig.items() if k != 'N'), len(lig['N']))]
    log = cab + ['fora do mapa:'] + [f'  {a}: {b}' for a, b in fora] + ['atenção:'] + log + ['ligações das fichas:'] + [f'  {k} {n} -> {s}' for k in sorted(lig) if k != 'N' for n, s in sorted(lig[k].items())]
    open('ferramentas/mapa/guias-log.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n'); print('\n'.join(cab)); print('fora:', fora, '| mudou:', mudou or 'nada')
if __name__ == '__main__': main()
