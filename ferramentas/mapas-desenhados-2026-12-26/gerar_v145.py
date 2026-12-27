"""Lotes 1 e 2 (26/12/2026). python3 -B gerar_v145.py [pasta de saída] (sem pasta: v1/mini/). Antes: junta.py, rotas_v145.py e textos_v145.py.
Sai: mini-mapa-v145 (de v144): 23 mapas novos, um mapa só no Richard Burton, as 29 etapas numeradas no de Flávio Leão (sai o infográfico), quadro liso, francês igual às outras línguas (só o que é da pessoa).
     mini-mapa-reportagens-v7 (de v6): quadro liso + Cambridge Bay e Costa Rica (hoje na v68, no rodapé da página).
     mini-mapa-expedicoes-v1 (código da v145): só os mapas das expedições históricas, para o modelo delas não carregar os 400 perfis.   mini-mapa-destinos-v89 (de v88): quadro liso também em português.
Não toca em nenhum arquivo que já existe. Prova de que o resto é igual: conferir_v145.py."""
import base64, copy, hashlib, json, math, os, re, subprocess, sys
import textos_v145 as X
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(AQ, '..', '..', 'v1', 'mini') + '/'; SAI = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else V; L = X.L; N = '\u00a0'
TR = json.load(open(os.path.join(AQ, '..', 'respostas-1944-2026-12-26', 'trocas-v1.json')))  # respostas do Alberto, 26/12, 19h44: Waldemar Niclevicz só com o ano; altitude do voo do Aconcágua
def respostas(s, arquivo):
    v = [x for x in TR if x['arquivo_hoje'] == f'v1/mini/{arquivo}.js']; assert len(v) == 8, len(v); t = D(s.C)
    for x in v:
        a = x['antes'] if x.get('re') else re.escape(x['antes']); t, n = re.subn(a, lambda m: x['depois'], t); assert n == x['vezes'], (arquivo, x['tarefa'], n)
    s.C = json.loads(t)
le = lambda n: open(V + n + '.js', encoding='utf8', newline='').read()
D = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
class Src:
    def __init__(s, nome):
        s.t = le(nome); a = s.t.index('const CFG=') + 10; s.C, n = json.JSONDecoder().raw_decode(s.t[a:]); assert D(s.C) == s.t[a:a + n]; s.t = s.t[:a] + '\0CFG\0' + s.t[a + n:]
    def troca(s, a, b, n=1): assert s.t.count(a) == n, (s.t.count(a), a[:90]); s.t = s.t.replace(a, b)
    def grava(s, nome, cab):
        s.troca('.wmm-f h3{margin:0;font-size:21px;line-height:1.15;color:#fff;font-weight:700}', '.wmm-f h3{margin:0;font-size:21px;line-height:1.15;color:#fff;font-weight:700}.wmm-lat .wmm-f h3{padding-right:46px}')  # título comprido passava por baixo do botão de tela cheia
        o = ('/* ' + cab + ' */\n' + s.t.replace('\0CFG\0', D(s.C))).encode(); assert not (SAI == V and os.path.exists(V + nome + '.js') and '--refaz' not in sys.argv), nome + ' já existe'
        open(SAI + nome + '.js', 'wb').write(o); print(nome, len(o), 'sha384-' + base64.b64encode(hashlib.sha384(o).digest()).decode())
# ---------- quadro liso ----------
CSS = '''.ds-fig-map.wmm-on>img,.dw-fig-map.wmm-on>img{display:none}
/* quadro liso (destinos-v83; em todos desde 26/12/2026): o desenho nunca aparece; no lugar, um quadro liso do tamanho do mapa e, se o mapa não abrir, a caixa .wmm-nao */
.wmm-espera>img,.wmm-espera>:not(.wmm) img,.wmm-falha>img,.wmm-falha>:not(.wmm) img,.wmm-falha>figcaption{display:none!important}
'''
def quadro(s):  # o mesmo código da destinos-v88, para quem ainda não tem
    m = le('mini-mapa-destinos-v88'); peg = lambda a, b: m[m.index(a):m.index(b, m.index(a))]
    s.troca(" 'Carregando o mapa…':[", peg(" 'O mapa interativo não abriu neste aparelho.':[", " 'Carregando o mapa…':[") + " 'Carregando o mapa…':[")
    s.troca('.ds-fig-map.wmm-on>img,.dw-fig-map.wmm-on>img{display:none}\n', CSS + peg('.wmm-espera:not(.wmm-on)::before{', '.dw-fig-map.wmm-on,.ds-fig-map.wmm-on{'))
    s.troca("  if(img){const pi=document.createElement('img');pi.className='wmm-poster'", "  if(img&&!fig.classList.contains('wmm-espera')){const pi=document.createElement('img');pi.className='wmm-poster'")
    s.troca("if(img&&img.alt){const sr=document.createElement('span');sr.className='wmm-sr';sr.textContent=img.alt;", "const desc=lo(cfg.alt)||(img&&(img.getAttribute('data-mapa-alt')||img.alt));if(desc){const sr=document.createElement('span');sr.className='wmm-sr';sr.textContent=desc;")
    s.troca("const kk=M.fig.querySelector('.wmm-key');if(kk) kk.remove()});\n}", "const kk=M.fig.querySelector('.wmm-key');if(kk) kk.remove();falha(M.fig,cfg)});\n}")
    s.troca("function inicia(fig){let cfg;try{cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)}catch(e){return}", peg('const temGL=', "// v83: o mapa não abriu.") + peg('// v83: o mapa não abriu.', '// v87: em en, es e fr').replace('Reserva que é mapa volta a aparecer; reserva que não é vira a caixa', 'No lugar dele, a caixa') + ESPERA + "function inicia(fig){let cfg;try{cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)}catch(e){falha(fig);return}")
    s.troca("  if(!cfg||!cfg.k||!CAMF[cfg.k]) return;\n  const M=MiniMapa(fig,cfg);", "  if(!cfg||!cfg.k||!CAMF[cfg.k]||!temGL()){falha(fig,cfg);return}\n  const M=MiniMapa(fig,cfg);")
    if FAIXA[1].replace(';falha(fig,cfg)', '') in s.t: return s.troca(FAIXA[1].replace(';falha(fig,cfg)', ''), FAIXA[1])  # aventureiros: já tirava a faixa vazia
    s.troca("montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on')})}", "montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}")
ESPERA = """// 26/12 (regra do Alberto, 19h06): toda figura que vira o mapa da WAS espera com o quadro liso, em todas as línguas; o desenho não aparece nem antes nem se o mapa falhar.
// Figura que NÃO vira mapa da WAS (mapa histórico ou de referência, sem configuração) não entra em FIGS e continua à vista; se a linha de espera do rodapé a escondeu, volta aqui.
FIGS.forEach(f=>f.classList.add('wmm-espera'));document.querySelectorAll('figure.wmm-espera').forEach(f=>{if(!FIGS.includes(f)) f.classList.remove('wmm-espera')});
"""
SAI_PONTO = {('jean-philippe-lauer', 'Alexandria')}  # estava no desenho, mas nem o perfil nem as fontes abertas ligam Lauer a Alexandria
FAIXA = ("fig.classList.remove('wmm-on');falha(fig,cfg)})}", "if(M.box.__fw) M.box.__fw.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}")  # sem o MapLibre, no celular sobrava a faixa escura vazia da ficha
# ---------- os 23 ----------
COR = ['#ff5a4a', '#e3c463', '#7fc6ea', '#b48ef0']; LUGAR = {'pt': 'Lugar', 'en': 'Place', 'es': 'Lugar', 'fr': 'Lieu'}
APX = {'pt': ', traçado aproximado', 'en': ', approximate line', 'es': ', trazado aproximado', 'fr': ', tracé approximatif'}
RETA = {'pt': 'Traçado aproximado, em linha reta.', 'en': 'Approximate, straight line.', 'es': 'Trazado aproximado, en línea recta.', 'fr': 'Tracé approximatif, en ligne droite.'}
XY = {('ali-wallace', 'Ternate'): (127.355, .805), ('alonso-de-hojeda', 'Curaçao'): (-68.97, 12.17), ('alonso-de-hojeda', 'Cabo de la Vela'): (-72.14, 12.18), ('duarte-pacheco-pereira', 'Cochim'): (76.26, 9.96), ('duarte-pacheco-pereira', 'Brasil, 1498? (sem prova)'): (-44.0, -2.65), ('julio-c-tello', 'Paracas'): (-76.25, -13.85), ('odoric-of-pordenone', 'Ormuz'): (56.46, 27.07), ('te-rangi-hiroa', 'Samoa'): (188.25, -13.9), ('wally-herbert', 'Vesle Tavleøya, Svalbard'): (20.36, 80.82), ('wally-herbert', 'Point Barrow, Alasca'): (-156.48, 71.386)}  # pontos que caíam na água, a poucos km do lugar
# nome de cada rota: (ponto de saída, ponto de chegada, ano) ou texto nas 4 línguas
ROT = {'ahmed-hassanein': [(0, 7, '1923')], 'alonso-de-hojeda': [{'pt': 'Viagem de 1499', 'en': 'Voyage of 1499', 'es': 'Viaje de 1499', 'fr': 'Voyage de 1499'}], 'auguste-mariette': [(0, 6, '')], 'duarte-pacheco-pereira': [(0, 3, '1503')], 'odoric-of-pordenone': [(0, 6, '')],
       'ootah-egingwah-seegloo-ooqueah': [{'pt': 'Etah → cabo Columbia → rumo ao norte, 1909', 'en': 'Etah → Cape Columbia → northward, 1909', 'es': 'Etah → cabo Columbia → hacia el norte, 1909', 'fr': 'Etah → cap Columbia → vers le nord, 1909'}], 'ralph-plaisted': [(1, 0, '1968')], 'shoqan-walikhanov': [(2, 4, '1858')], 'wally-herbert': [{'pt': 'Até o Polo Norte, 1968–1969', 'en': 'To the North Pole, 1968–1969', 'es': 'Hasta el Polo Norte, 1968–1969', 'fr': 'Jusqu’au pôle Nord, 1968–1969'}, {'pt': 'Do Polo a Svalbard, 1969', 'en': 'From the Pole to Svalbard, 1969', 'es': 'Del Polo a Svalbard, 1969', 'fr': 'Du pôle au Svalbard, 1969'}], 'wright-brothers': [(0, 1, '')]}
LG = {'ootah-egingwah-seegloo-ooqueah': ('Rumo ao norte, 1909', 'Northward, 1909', 'Hacia el norte, 1909', 'Vers le nord, 1909'), 'ralph-plaisted': ('Até o Polo Norte, 1968', 'To the North Pole, 1968', 'Hasta el Polo Norte, 1968', 'Jusqu’au pôle Nord, 1968')}  # rótulo curto, para caber no pé da ficha
PLANO = {'annette-laming-emperaire', 'duarte-pacheco-pereira', 'odoric-of-pordenone'}  # não cabem inteiros num lado do globo: abrem no Plano
ORDEM = {'alonso-de-hojeda': [1, 2, 3, 4, 5, 6, 0], 'ootah-egingwah-seegloo-ooqueah': [3, 2, 1, 0, 4], 'ralph-plaisted': [2, 1, 0]}  # a primeira ficha é a do começo da viagem
BB = {'jean-philippe-lauer': [30.7, 31.8, 29.6, 30.3], 'khaemwaset': [30.85, 31.55, 29.68, 30.09]}  # os pontos ficam a poucos km um do outro
GLOBO = {'te-rangi-hiroa': ([-155, -8], .15)}  # o Pacífico inteiro, também no celular
SK = {('ralph-plaisted', 1): -999}  # este rótulo escolhe lugar primeiro (senão some embaixo do polo)
TRACO = json.load(open(AQ + '/rotas-v145.json')); TXT = json.load(open(AQ + '/textos-v145.json')); P = X.perfis()
fr = lambda t: re.sub(r' (?=[:;!?»])', N, re.sub(r'« ', '«' + N, t))
def lingua(o): return o and {l: fr(o[l]) if l == 'fr' else o[l] for l in L}
def arco(xs):
    xs = sorted({((x + 180) % 360 + 360) % 360 - 180 for x in xs}); g = [b - a for a, b in zip(xs, xs[1:])] + [xs[0] + 360 - xs[-1]]; return 360 - max(g)
def mapa(slug):
    mp = P[slug]['mapa']; sp = mp['spec']; T = TXT[slug]; pt = sp['pts']['pt']
    t = {l: mp['h2'][l].split(': ', 1)[-1].split(' : ', 1)[-1].split(N + ': ', 1)[-1] for l in L}; t = {l: t[l][0].upper() + t[l][1:] for l in L}
    e = {'k': 'V', 'nm': 1, 'kt': lingua(t), 'pts': [], 'lin': [], 'tk': LUGAR, 'mg': 1}
    for i, (p, x) in enumerate(zip(pt, T['pts'])):
        if (slug, p[2]) in SAI_PONTO: continue
        a, b = XY.get((slug, p[2]), p[:2]); q = [round(a, 4), round(b, 4), {l: sp['pts'][l][i][2] for l in L}, 'cid', x['d'], lingua(x['x']) if x['x']['pt'] else None]
        if x['r'] is not None: q.append(x['r'])
        if (slug, i) in SK: q += [None] * (8 - len(q)) + [SK[slug, i]]
        while q[-1] is None: q.pop()
        e['pts'].append(q)
    if slug in ORDEM: e['pts'] = [e['pts'][i] for i in ORDEM[slug]]
    rs = TRACO.get(slug) or sp['rotas']; assert len(rs) == len(ROT.get(slug, [])), slug
    for j, (r, n) in enumerate(zip(rs, ROT.get(slug, []))):
        if isinstance(n, tuple): n = {l: re.sub(r' \(\d{4}\)', '', sp['pts'][l][n[0]][2]) + ' → ' + re.sub(r' \(\d{4}\)', '', sp['pts'][l][n[1]][2]) + (', ' + n[2] if n[2] else '') for l in L}
        curto = LG.get(slug)
        g = {'c': COR[j], 't': 'line', 'p': [[round(x, 3), round(y, 3)] for x, y in r], 'n': {l: n[l] + APX[l] for l in L}, 'lg': dict(zip(L, curto)) if curto else n, 'd': lingua(T['rota']) or RETA}
        if slug in TRACO: g['cru'] = 1  # traço já pronto (mar e Nilo): só a curva leve, para não voltar a cortar terra
        e['lin'].append(g)
    xy = [q[:2] for q in e['pts']] + [q for g in e['lin'] for q in g['p']]
    if sp['proj'] == 'norte':
        lo = math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x, y in xy), sum(math.cos(math.radians(x)) for x, y in xy))); la = sum(y for x, y in xy) / len(xy); e.update(pol=1, globo=[round(lo, 1), round(min(85, max(la, 65)), 1)], gz=.8)
    elif slug in GLOBO: e['globo'], e['gz'] = GLOBO[slug]
    else: e['bb'] = BB.get(slug) or list(sp['bbox'])
    if 'pol' not in e and arco([x for x, y in xy]) > 180 or slug in PLANO: e['pl'] = 1  # mais de meio mundo: abre no Plano
    if not e['lin']: del e['lin']
    return e
# ---------- Burton: um mapa só ----------
# em que rota do Brasil entra cada lugar, pelo texto da página (pela distância, Ouro Preto, Sabará e Lagoa Santa caíam na ida do Rio às minas)
BRASIL = [[0], [0], [0], [0], [0], [0, 1], [1], [2], [2], [3], [2], [2], [2], [2], [2, 4], [4, 5], [5], [5]]
CURTO = [('Medina e Meca, 1853', 'Medina and Mecca, 1853', 'Medina y La Meca, 1853', 'Médine et La Mecque, 1853'), ('Harar, 1855',) * 4, ('Lago Tanganica, 1857–1858', 'Lake Tanganyika, 1857–1858', 'Lago Tanganica, 1857–1858', 'Lac Tanganyika, 1857–1858'), ('Speke, 1858',) * 4, ('Do Rio às minas, 1867', 'Rio to the mines, 1867', 'De Río a las minas, 1867', 'De Rio aux mines, 1867'), ('Ouro Preto, 1867',) * 4, ('De jangada, 1867', 'By raft, 1867', 'En balsa, 1867', 'En radeau, 1867'), ('Diamantina, 1867',) * 4, ('Até Piranhas, 1867', 'To Piranhas, 1867', 'Hasta Piranhas, 1867', 'Jusqu’à Piranhas, 1867'), ('Até o mar, 1867', 'To the sea, 1867', 'Hasta el mar, 1867', 'Jusqu’à la mer, 1867')]
def burton(C):
    BR = {l: X.html.unescape(re.search(r"data-mm='([^']+)'", X.corpos()['richard-burton'][l])[1]) for l in ('pt', 'fr')}; BR = {l: json.loads(v) for l, v in BR.items()}
    a = copy.deepcopy(C['richard-burton']); assert isinstance(a, dict); b = BR['pt']; f = BR['fr']; na = len(a['lin'])
    def grupo(cfg):  # a mesma conta do mapa (gruposC): em que rotas cada ponto entra
        bb = cfg['bb']; lim = min(1.5, max(.05, math.hypot(bb[1] - bb[0], bb[3] - bb[2]) * .04)); o = []
        for p in cfg['pts']:
            us = []
            for ri, l in enumerate(cfg['lin']):
                q = l['p']; d = min(math.degrees(math.acos(min(1, math.sin(y * math.pi / 180) * math.sin(p[1] * math.pi / 180) + math.cos(y * math.pi / 180) * math.cos(p[1] * math.pi / 180) * math.cos((x - p[0]) * math.pi / 180)))) for i in range(len(q)) for s in range(6 if i < len(q) - 1 else 1) for x, y in [[q[i][k] + ((q[i + 1][k] - q[i][k]) * s / 6 if s else 0) for k in (0, 1)]])
                if d < lim: us.append(ri)
            o.append(us or -1)
        return o
    def une(x, y):  # textos do Brasil: o francês vem da versão francesa da própria página
        if isinstance(x, dict) and 'pt' in x: return {**x, 'fr': y.get('fr') or x.get('fr') or x['pt']} if isinstance(y, dict) else x
        return x
    e = {**{k: v for k, v in a.items() if k != 'bb'}, 'pts': [], 'lin': copy.deepcopy(a['lin']), 'tx': a['tx'] + b.get('tx', [])}
    for p, g in zip(a['pts'], grupo(a)): q = p + [None] * (6 - len(p)); e['pts'].append(q[:6] + [g])
    for p, pf, g in zip(b['pts'], f['pts'], BRASIL): q = [une(x, y) for x, y in zip(p, pf)]; q += [None] * (6 - len(q)); e['pts'].append(q[:6] + [[x + na for x in g] if g != -1 else -1])
    for l, lf, c in zip(b['lin'], f['lin'], ['#9be15d', '#3fe0f0', '#ff8fb1', '#c792ea', '#f2f5f8', '#d4a373'], strict=True): e['lin'].append({**{k: une(v, lf.get(k)) for k, v in l.items()}, 'c': c})
    for p in e['pts']:  # nomes e anos iguais em todas as línguas, que estavam sem o francês
        for c in p:
            if isinstance(c, dict) and 'pt' in c and not c.get('fr'): assert c['pt'] in ('1853', '1855', 'Zeila', 'Harar', 'Berbera', 'Bagamoyo', 'Tabora (Kazeh)', 'Ujiji', 'Mwanza'), c; c['fr'] = c['pt'].replace('Zeila', 'Zeilah')
    for l, c in zip(e['lin'], CURTO, strict=True): l['lg'] = dict(zip(L, c))
    k = {'pt': 'As viagens de Richard Burton, 1853–1858 e 1867', 'en': 'Richard Burton’s journeys, 1853–1858 and 1867', 'es': 'Los viajes de Richard Burton, 1853–1858 y 1867', 'fr': 'Les voyages de Richard Burton, 1853–1858 et 1867'}
    e.update(kt=k, pl=1, bb=[-72, 48, -24, 32], cap={'pt': 'As viagens de Richard Burton: África e Arábia, de 1853 a 1858, e Brasil, em 1867. Mapa da WAS; locais e rotas aproximados.', 'en': 'Richard Burton’s journeys: Africa and Arabia, 1853 to 1858, and Brazil, 1867. Map by WAS; places and routes approximate.', 'es': 'Los viajes de Richard Burton: África y Arabia, de 1853 a 1858, y Brasil, en 1867. Mapa de la WAS; lugares y rutas aproximados.', 'fr': f'Les voyages de Richard Burton{N}: Afrique et Arabie, de 1853 à 1858, et Brésil, en 1867. Carte de la WAS{N}; lieux et itinéraires approximatifs.'},
      alt={'pt': 'Mapa com as rotas de Richard Burton até Meca, Harar e o Lago Tanganica, de 1853 a 1858, e no Brasil, do Rio de Janeiro à foz do São Francisco, em 1867', 'en': 'Map with Richard Burton’s routes to Mecca, Harar and Lake Tanganyika, 1853 to 1858, and in Brazil, from Rio de Janeiro to the mouth of the São Francisco, in 1867', 'es': 'Mapa con las rutas de Richard Burton hasta La Meca, Harar y el lago Tanganica, de 1853 a 1858, y en Brasil, de Río de Janeiro a la desembocadura del São Francisco, en 1867', 'fr': 'Carte des itinéraires de Richard Burton jusqu’à La Mecque, Harar et le lac Tanganyika, de 1853 à 1858, et au Brésil, de Rio de Janeiro à l’embouchure du São Francisco, en 1867'},
      vs=[{'n': {'pt': 'África e Arábia', 'en': 'Africa and Arabia', 'es': 'África y Arabia', 'fr': 'Afrique et Arabie'}, 'bb': a['bb'], 'r': 0}, {'n': {'pt': 'Brasil', 'en': 'Brazil', 'es': 'Brasil', 'fr': 'Brésil'}, 'bb': b['bb'], 'r': na}])
    if not e['tx']: del e['tx']
    C['richard-burton'] = [e, 'oculta']
# ---------- Flávio Leão: as 29 etapas do infográfico (flavio-leao-info-etapas) dentro do mapa ----------
# número: (data, de, até), lido no infográfico em português
ETAPAS = {1: ('15 jun. 2011', 'Macabello', 'Itatiaia'), 2: ('16 jun. 2011', 'Itatiaia', 'Cachoeira do Campo'), 3: ('16 ago. 2011', 'Cachoeira do Campo', 'Glaura'), 4: ('17 ago. 2011', 'Glaura', 'Acuruí'), 5: ('18 ago. 2011', 'Acuruí', 'Rio Acima'), 6: ('19 ago. 2011', 'Rio Acima', 'Honório Bicalho'), 7: ('5 set. 2011', 'Honório Bicalho', 'Sabará'), 8: ('6 set. 2011', 'Sabará', 'Morro Vermelho'), 9: ('20 set. 2011', 'Morro Vermelho', 'Caeté'), 10: ('21 set. 2011', 'Caeté', 'Barão de Cocais'),
          11: ('18 out. 2011', 'Itatiaia', 'Ouro Preto'), 12: ('19 out. 2011', 'Ouro Preto', 'Mariana'), 13: ('26 out. 2011', 'Mariana', 'Bento Rodrigues'), 14: ('27 out. 2011', 'Bento Rodrigues', 'Santa Rita Durão'), 15: ('28 out. 2011', 'Santa Rita Durão', 'Catas Altas'), 16: ('2 fev. 2012', 'Catas Altas', 'Santa Bárbara'), 17: ('3 fev. 2012', 'Santa Bárbara', 'Barão de Cocais'), 18: ('4 fev. 2012', 'Barão de Cocais', 'Cocais'), 19: ('5 fev. 2012', 'Cocais', 'Bom Jesus do Amparo'), 20: ('6 fev. 2012', 'Bom Jesus do Amparo', 'Ipoema'),
          21: ('24 fev. 2012', 'Ipoema', 'Senhora do Carmo'), 22: ('26 fev. 2012', 'Senhora do Carmo', 'Itambé do Mato Dentro'), 23: ('8 maio 2012', 'Itambé do Mato Dentro', 'Morro do Pilar'), 24: ('11 maio 2012', 'Morro do Pilar', 'Conceição do Mato Dentro'), 25: ('13 maio 2012', 'Conceição do Mato Dentro', 'Córregos'), 26: ('14 maio 2012', 'Córregos', 'Itapanhoacanga'), 27: ('22 maio 2012', 'Itapanhoacanga', 'Serro'), 28: ('24 maio 2012', 'Serro', 'Milho Verde'), 29: ('25 maio 2012', 'Milho Verde', 'Diamantina')}
ETQ = {'pt': 'Etapa {} de 29: ', 'en': 'Stage {} of 29: ', 'es': 'Etapa {} de 29: ', 'fr': 'Étape {} sur 29' + N + ': '}
def flavio(C):
    e = C['flavio-leao'] = copy.deepcopy(C['flavio-leao']); feitas = set(); acha = {}
    et = lambda n, l: ETQ[l].format(n) + ETAPAS[n][1] + ' → ' + ETAPAS[n][2] + '.'
    for p in e['pts']:
        x = p[5]; m = re.search(r'(?:^|\s)Etapa: (.+)$', x['pt'])
        if not m: continue
        ns = []
        for tr in m[1].split('; '):
            v = tr.split(' → '); n = [k for k, (d, a, b) in ETAPAS.items() if (a, b) == (v[0], v[-1])]; assert len(n) == 1, tr; n = n[0]; ns.append(n)
            assert ETAPAS[n][0] in p[4]['pt'] or p[4]['pt'].replace(' e ', ' ').count(ETAPAS[n][0][:-5]), (n, p[4]); assert p[2]['pt'].split(' (')[0] in (ETAPAS[n][2], 'Raposos'), (n, p[2])
        for l in L:
            r = re.sub(r'(?:^|\s)(?:Etapa|Stage|Étape)\u00a0?: .+$', '', x[l]); q = ' '.join(et(n, l) for n in ns)
            if p[2]['pt'] == 'Raposos': q = q.replace(' → Sabará', ' → Raposos → Sabará')
            x[l] = q + (' ' + r if r else '')
        feitas |= set(ns); acha[p[2]['pt']] = x
    it = acha['Itatiaia (Ouro Branco)']; mais = {'pt': ' Daqui ele voltou a partir em 18 de outubro de 2011, para a etapa 11.', 'en': ' From here he set out again on 18 October 2011, for stage 11.', 'es': ' De aquí volvió a partir el 18 de octubre de 2011, para la etapa 11.', 'fr': ' Il repartit d’ici le 18 octobre 2011, pour l’étape 11.'}
    for l in L: it[l] += mais[l]
    op = next(p for p in e['pts'] if p[2]['pt'] == 'Ouro Preto')[5]; vel = {'pt': 'Em outubro de 2011, foi o começo do Caminho dos Diamantes.', 'en': 'In October 2011 it was the start of the Diamond Trail.', 'es': 'En octubre de 2011 fue el comienzo del Camino de los Diamantes.', 'fr': 'En octobre 2011, ce fut le départ du Chemin des diamants.'}; dt = {'pt': ', em 18 de outubro de 2011.', 'en': ', on 18 October 2011.', 'es': ', el 18 de octubre de 2011.', 'fr': ', le 18 octobre 2011.'}
    for l in L: assert op[l].endswith(vel[l]); op[l] = op[l][:-len(vel[l])] + et(11, l)[:-1] + dt[l]
    feitas.add(11); assert feitas == set(ETAPAS), set(ETAPAS) - feitas
    rs = next(p for p in e['pts'] if p[2]['pt'] == 'Raul Soares')[5]; assert rs['es'] == 'Ciudad minera donde nació Flávio Leão.'; rs['es'] = 'Ciudad de Minas Gerais donde nació Flávio Leão.'
    for i, tr in ((3, {'pt': ('dez etapas, de', 'etapas 1 a 10, de'), 'en': ('ten stages, from', 'stages 1 to 10, from'), 'es': ('diez etapas, del', 'etapas 1 a 10, del'), 'fr': ('dix étapes, du', 'étapes 1 à 10, du')}), (4, {'pt': ('Dezenove etapas, de', 'Etapas 11 a 29, de'), 'en': ('Nineteen stages, from', 'Stages 11 to 29, from'), 'es': ('Diecinueve etapas, del', 'Etapas 11 a 29, del'), 'fr': ('Dix-neuf étapes, du', 'Étapes 11 à 29, du')})):
        for l in L: d = e['lin'][i]['d']; assert d[l].count(tr[l][0]) == 1, (i, l); d[l] = d[l].replace(*tr[l])
    
    for i in (3, 4): e['lin'][i]['cru'] = 1  # a suavização forte tirava a linha de cima das vilas (Sabará, Morro Vermelho e Caeté ficam a poucos km)
    e['px'] = 1; e['esc'] = 'img[src*="flavio-leao-info-etapas"]'
    assert [v['n']['pt'] for v in e['vs']] == ['Estrada Real', 'Diamantes', 'Santiago e Portugal']
    for v, r in zip(e['vs'], (2, 4, 0)): v['r'] = r  # cada botão abre também a ficha da caminhada dele: em "Diamantes", as etapas 11 a 29 (antes a ficha ficava em Saint-Jean-Pied-de-Port, na França)
def tabela_vale(s):  # cfg.px: a tabela do script vale mais do que o data-mm da página; cfg.esc: figuras que o mapa substitui (voltam se o mapa não abrir)
    s.troca("cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)", "const ct=cfgDe(fig.__mmi);cfg=fig.hasAttribute('data-mm')&&!(ct&&ct.px)?JSON.parse(fig.getAttribute('data-mm')):ct")
    s.troca("function inicia(fig){let cfg;", "// cfg.esc (26/12): figura que o mapa da WAS substitui sai da página; se o mapa não abrir, volta\nconst TROCA=v=>{const c=cfgDe(0);if(c&&c.esc) document.querySelectorAll(c.esc).forEach(i=>{const g=i.closest('figure');if(g) g.style.display=v})};TROCA('none');\nfunction inicia(fig){let cfg;")
    a = s.t.index('function falha('); b = s.t.index('{', a) + 1; s.t = s.t[:b] + "TROCA('');" + s.t[b:]
# ---------- expedições históricas: só os mapas delas ----------
FR = {'Constantinopla': 'Constantinople', 'Cochim': 'Cochin', 'Nome, Alasca': 'Nome, Alaska', 'Mali (Niani)': 'Mali (Niani)'}
def expedicoes():
    js = "global.window={};global.location={pathname:'/x'};global.document={querySelectorAll:()=>[],querySelector:()=>null,addEventListener(){},readyState:'complete'};require(process.argv[1]);process.stdout.write(JSON.stringify(window.WAS_EXP_MM))"
    M = json.loads(subprocess.run(['node', '-e', js, os.path.abspath(V + '../site/wasexphistmapas-1.11.0.js')], capture_output=True, text=True, check=True).stdout)
    def w(v):
        if isinstance(v, list): [w(x) for x in v]
        elif isinstance(v, dict):
            if isinstance(v.get('pt'), str):
                if not v.get('fr'): v['fr'] = FR.get(v['pt'], v['pt'])
                assert v.get('en') and v.get('es'), v
            else: [w(x) for x in v.values()]
    w(M); return M
if __name__ == '__main__':
    s = Src('mini-mapa-v144'); respostas(s, 'mini-mapa-v144'); quadro(s); s.troca(*FAIXA); s.troca('(?:(?:en|es)\\/)?(explorers|aventureiros-e-exploradores)', '(?:(?:en|es|fr)\\/)?(explorers|aventureiros-e-exploradores)')
    s.troca("source:'ct',minzoom:(cfg.globo||cfg.pl)?0:3,", "source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:3,")  # de longe aparecia o nome sem a bolinha
    for k in X.T: assert k not in s.C; s.C[k] = [mapa(k)]
    burton(s.C); flavio(s.C); tabela_vale(s); COD = s.t; TODOS = s.C
    s.grava('mini-mapa-v145', 'mini-mapa-v145 (26/12/2026): = mini-mapa-v144 + (1) mapa da WAS em 23 exploradores que só tinham mapa desenhado (' + ', '.join(X.T) + '); (2) Richard Burton com um mapa só (África, Arábia e Brasil) e Flávio Leão com as 29 etapas numeradas no mapa (o infográfico com o traçado sai da página; volta se o mapa não abrir); (3) quadro liso: o mapa desenhado nunca aparece; se o mapa não abrir, caixa com aviso e botão; (4) a bolinha aparece junto com o nome também de longe; (5) em francês, o mapa do explorador mostra só o que é dele, como nas outras línguas; (6) respostas do Alberto (26/12, 19h44): Waldemar Niclevicz só com o ano de nascimento e a altitude do voo no Aconcágua (7.000 m segundo o piloto; o cume tem 6.961 m). Mapas dos outros idênticos. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-v144.js.')
    s.t = COD; s.C = expedicoes()
    s.grava('mini-mapa-expedicoes-v1', 'mini-mapa-expedicoes-v1 (26/12/2026): SÓ para o modelo Expedições históricas. Código da mini-mapa-v145 só com os ' + str(len(s.C)) + ' mapas de v1/site/wasexphistmapas-1.11.0.js (dados iguais, com o francês que faltava em nomes e anos), em vez de carregar os 400 perfis. Quadro liso: o mapa desenhado nunca aparece. Aceita também o data-mm da página. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para a linha anterior do rodapé (backup).')
    s = Src('mini-mapa-reportagens-v6'); quadro(s); s.troca(*FAIXA)
    for k in ('cambridge-bay', 'costa-rica'): assert k not in s.C; s.C[k] = TODOS[k]
    s.grava('mini-mapa-reportagens-v7', 'mini-mapa-reportagens-v7 (26/12/2026): = mini-mapa-reportagens-v6 + quadro liso: o mapa desenhado nunca aparece; se o mapa não abrir, caixa com aviso e botão; + os mapas de Cambridge Bay e Costa Rica, iguais aos da mini-mapa-v144 (as duas páginas usavam a v68 no rodapé). Os outros 14 idênticos. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-reportagens-v6.js.')
    s = Src('mini-mapa-destinos-v88'); respostas(s, 'mini-mapa-destinos-v88'); a = s.t.index('// v87: em en, es e fr o .svg antigo'); b = s.t.index('function inicia(fig)', a); s.t = s.t[:a] + ESPERA + s.t[b:]; a = s.t.index('// v83: a imagem reserva é um mapa?'); b = s.t.index('const temGL=', a); s.t = s.t[:a] + s.t[b:]; s.troca(*FAIXA); assert 'ehMapa' not in s.t and 'svgPt' not in s.t
    s.grava('mini-mapa-destinos-v89', 'mini-mapa-destinos-v89 (26/12/2026): SÓ para o modelo Destinos. = mini-mapa-destinos-v88 + quadro liso também em português: nos 123 guias com .svg antigo, o desenho ainda aparecia em português enquanto o mapa carregava e quando ele falhava + respostas do Alberto (26/12, 19h44): Waldemar Niclevicz só com o ano de nascimento e a altitude do voo no Aconcágua (7.000 m segundo o piloto; o cume tem 6.961 m). O resto dos mapas idêntico. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-destinos-v88.js.')
    s = Src('mini-mapa-aventureiros-v5'); respostas(s, 'mini-mapa-aventureiros-v5'); quadro(s); s.troca('(?:(?:en|es)\\/)?(explorers|aventureiros-e-exploradores)', '(?:(?:en|es|fr)\\/)?(explorers|aventureiros-e-exploradores)')
    s.grava('mini-mapa-aventureiros-v6', 'mini-mapa-aventureiros-v6 (26/12/2026): SÓ para o modelo Aventureiros. = v5 + quadro liso (o mapa desenhado nunca aparece; se o mapa não abrir, caixa com aviso e botão); em francês, só o que é da pessoa, como nas outras línguas; + respostas do Alberto (26/12, 19h44): Waldemar Niclevicz só com o ano de nascimento e a altitude do voo no Aconcágua (7.000 m segundo o piloto; o cume tem 6.961 m). O resto dos mapas idêntico. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-aventureiros-v5.js.')
