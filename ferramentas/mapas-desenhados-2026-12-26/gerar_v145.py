"""Lotes 1 e 2 (26/12/2026). python3 -B gerar_v145.py [pasta de saída] (sem pasta: v1/mini/). Antes: junta.py, rotas_v145.py e textos_v145.py.
Sai: mini-mapa-v145 (de v144): 23 mapas novos, um mapa só no Richard Burton, quadro liso, francês igual às outras línguas (só o que é da pessoa).
     mini-mapa-reportagens-v7 (de v6): quadro liso.   mini-mapa-destinos-v89 (de v88): quadro liso também em português.
Não toca em nenhum arquivo que já existe. Prova de que o resto é igual: conferir_v145.py."""
import base64, copy, hashlib, json, math, os, re, sys
import textos_v145 as X
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(AQ, '..', '..', 'v1', 'mini') + '/'; SAI = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else V; L = X.L; N = '\u00a0'
le = lambda n: open(V + n + '.js', encoding='utf8', newline='').read()
D = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
class Src:
    def __init__(s, nome):
        s.t = le(nome); a = s.t.index('const CFG=') + 10; s.C, n = json.JSONDecoder().raw_decode(s.t[a:]); assert D(s.C) == s.t[a:a + n]; s.t = s.t[:a] + '\0CFG\0' + s.t[a + n:]
    def troca(s, a, b, n=1): assert s.t.count(a) == n, (s.t.count(a), a[:90]); s.t = s.t.replace(a, b)
    def grava(s, nome, cab):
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
    s.troca("montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on')})}", "montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}")
ESPERA = """// 26/12 (regra do Alberto, 19h06): toda figura que vira o mapa da WAS espera com o quadro liso, em todas as línguas; o desenho não aparece nem antes nem se o mapa falhar.
// Figura que NÃO vira mapa da WAS (mapa histórico ou de referência, sem configuração) não entra em FIGS e continua à vista; se a linha de espera do rodapé a escondeu, volta aqui.
FIGS.forEach(f=>f.classList.add('wmm-espera'));document.querySelectorAll('figure.wmm-espera').forEach(f=>{if(!FIGS.includes(f)) f.classList.remove('wmm-espera')});
"""
FAIXA = ("fig.classList.remove('wmm-on');falha(fig,cfg)})}", "if(M.box.__fw) M.box.__fw.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}")  # sem o MapLibre, no celular sobrava a faixa escura vazia da ficha
# ---------- os 23 ----------
COR = ['#ff5a4a', '#e3c463', '#7fc6ea', '#b48ef0']; LUGAR = {'pt': 'Lugar', 'en': 'Place', 'es': 'Lugar', 'fr': 'Lieu'}
APX = {'pt': ', traçado aproximado', 'en': ', approximate line', 'es': ', trazado aproximado', 'fr': ', tracé approximatif'}
RETA = {'pt': 'Traçado aproximado, em linha reta.', 'en': 'Approximate, straight line.', 'es': 'Trazado aproximado, en línea recta.', 'fr': 'Tracé approximatif, en ligne droite.'}
XY = {('ali-wallace', 'Ternate'): (127.355, .805), ('alonso-de-hojeda', 'Curaçao'): (-68.97, 12.17), ('alonso-de-hojeda', 'Cabo de la Vela'): (-72.14, 12.18), ('duarte-pacheco-pereira', 'Cochim'): (76.26, 9.96), ('duarte-pacheco-pereira', 'Brasil, 1498? (sem prova)'): (-44.0, -2.65), ('julio-c-tello', 'Paracas'): (-76.25, -13.85), ('odoric-of-pordenone', 'Ormuz'): (56.46, 27.07), ('te-rangi-hiroa', 'Samoa'): (188.25, -13.9), ('wally-herbert', 'Vesle Tavleøya, Svalbard'): (20.36, 80.82)}  # pontos que caíam na água, a poucos km do lugar
# nome de cada rota: (ponto de saída, ponto de chegada, ano) ou texto nas 4 línguas
ROT = {'ahmed-hassanein': [(0, 7, '1923')], 'alonso-de-hojeda': [{'pt': 'Viagem de 1499', 'en': 'Voyage of 1499', 'es': 'Viaje de 1499', 'fr': 'Voyage de 1499'}], 'auguste-mariette': [(0, 6, '')], 'duarte-pacheco-pereira': [(0, 3, '1503')], 'odoric-of-pordenone': [(0, 6, '')],
       'ootah-egingwah-seegloo-ooqueah': [{'pt': 'Etah → cabo Columbia → rumo ao norte, 1909', 'en': 'Etah → Cape Columbia → northward, 1909', 'es': 'Etah → cabo Columbia → hacia el norte, 1909', 'fr': 'Etah → cap Columbia → vers le nord, 1909'}], 'ralph-plaisted': [(1, 0, '1968')], 'shoqan-walikhanov': [(2, 4, '1858')], 'wally-herbert': [(0, 1, '1968–1969'), (1, 2, '1969')], 'wright-brothers': [(0, 1, '')]}
PLANO = {'annette-laming-emperaire', 'duarte-pacheco-pereira'}  # não cabem inteiros num lado do globo: abrem no Plano
ORDEM = {'alonso-de-hojeda': [1, 2, 3, 4, 5, 6, 0], 'ootah-egingwah-seegloo-ooqueah': [3, 2, 1, 0, 4], 'ralph-plaisted': [2, 1, 0]}  # a primeira ficha é a do começo da viagem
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
        a, b = XY.get((slug, p[2]), p[:2]); q = [round(a, 4), round(b, 4), {l: sp['pts'][l][i][2] for l in L}, 'cid', x['d'], lingua(x['x']) if x['x']['pt'] else None]
        if x['r'] is not None: q.append(x['r'])
        if (slug, i) in SK: q += [None] * (8 - len(q)) + [SK[slug, i]]
        while q[-1] is None: q.pop()
        e['pts'].append(q)
    if slug in ORDEM: e['pts'] = [e['pts'][i] for i in ORDEM[slug]]
    rs = TRACO.get(slug) or sp['rotas']; assert len(rs) == len(ROT.get(slug, [])), slug
    for j, (r, n) in enumerate(zip(rs, ROT.get(slug, []))):
        if isinstance(n, tuple): n = {l: re.sub(r' \(\d{4}\)', '', sp['pts'][l][n[0]][2]) + ' → ' + re.sub(r' \(\d{4}\)', '', sp['pts'][l][n[1]][2]) + (', ' + n[2] if n[2] else '') for l in L}
        g = {'c': COR[j], 't': 'line', 'p': [[round(x, 3), round(y, 3)] for x, y in r], 'n': {l: n[l] + APX[l] for l in L}, 'lg': n, 'd': lingua(T['rota']) or RETA}
        if slug in TRACO: g['cru'] = 1  # traço já pronto (mar e Nilo): só a curva leve, para não voltar a cortar terra
        e['lin'].append(g)
    xy = [q[:2] for q in e['pts']] + [q for g in e['lin'] for q in g['p']]
    if sp['proj'] == 'norte':
        lo = math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x, y in xy), sum(math.cos(math.radians(x)) for x, y in xy))); la = sum(y for x, y in xy) / len(xy); e.update(pol=1, globo=[round(lo, 1), round(min(85, max(la, 65)), 1)], gz=.8)
    else: e['bb'] = list(sp['bbox'])
    if 'pol' not in e and arco([x for x, y in xy]) > 180 or slug in PLANO: e['pl'] = 1  # mais de meio mundo: abre no Plano
    if not e['lin']: del e['lin']
    return e
# ---------- Burton: um mapa só ----------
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
    e = {**{k: v for k, v in a.items() if k != 'bb'}, 'pts': [], 'lin': a['lin'][:], 'tx': a['tx'] + b.get('tx', [])}
    for p, g in zip(a['pts'], grupo(a)): q = p + [None] * (6 - len(p)); e['pts'].append(q[:6] + [g])
    for p, pf, g in zip(b['pts'], f['pts'], grupo(b)): q = [une(x, y) for x, y in zip(p, pf)]; q += [None] * (6 - len(q)); e['pts'].append(q[:6] + [[x + na for x in g] if g != -1 else -1])
    for l, lf, c in zip(b['lin'], f['lin'], ['#9be15d', '#3fe0f0', '#ff8fb1', '#c792ea', '#f2f5f8', '#d4a373'], strict=True): e['lin'].append({**{k: une(v, lf.get(k)) for k, v in l.items()}, 'c': c})
    k = {'pt': 'As viagens de Richard Burton, 1853–1858 e 1867', 'en': 'Richard Burton’s journeys, 1853–1858 and 1867', 'es': 'Los viajes de Richard Burton, 1853–1858 y 1867', 'fr': 'Les voyages de Richard Burton, 1853–1858 et 1867'}
    e.update(kt=k, pl=1, bb=[-47, 48, -24, 32], cap={'pt': 'As viagens de Richard Burton: África e Arábia, de 1853 a 1858, e Brasil, em 1867. Mapa da WAS; locais e rotas aproximados.', 'en': 'Richard Burton’s journeys: Africa and Arabia, 1853 to 1858, and Brazil, 1867. Map by WAS; places and routes approximate.', 'es': 'Los viajes de Richard Burton: África y Arabia, de 1853 a 1858, y Brasil, en 1867. Mapa de la WAS; lugares y rutas aproximados.', 'fr': f'Les voyages de Richard Burton{N}: Afrique et Arabie, de 1853 à 1858, et Brésil, en 1867. Carte de la WAS{N}; lieux et itinéraires approximatifs.'},
      alt={'pt': 'Mapa com as rotas de Richard Burton até Meca, Harar e o Lago Tanganica, de 1853 a 1858, e no Brasil, do Rio de Janeiro à foz do São Francisco, em 1867', 'en': 'Map with Richard Burton’s routes to Mecca, Harar and Lake Tanganyika, 1853 to 1858, and in Brazil, from Rio de Janeiro to the mouth of the São Francisco, in 1867', 'es': 'Mapa con las rutas de Richard Burton hasta La Meca, Harar y el lago Tanganica, de 1853 a 1858, y en Brasil, de Río de Janeiro a la desembocadura del São Francisco, en 1867', 'fr': 'Carte des itinéraires de Richard Burton jusqu’à La Mecque, Harar et le lac Tanganyika, de 1853 à 1858, et au Brésil, de Rio de Janeiro à l’embouchure du São Francisco, en 1867'},
      vs=[{'n': {'pt': 'África e Arábia', 'en': 'Africa and Arabia', 'es': 'África y Arabia', 'fr': 'Afrique et Arabie'}, 'bb': a['bb'], 'r': 0}, {'n': {'pt': 'Brasil', 'en': 'Brazil', 'es': 'Brasil', 'fr': 'Brésil'}, 'bb': b['bb'], 'r': na}])
    if not e['tx']: del e['tx']
    C['richard-burton'] = [e, 'oculta']
if __name__ == '__main__':
    s = Src('mini-mapa-v144'); quadro(s); s.troca(*FAIXA); s.troca('(?:(?:en|es)\\/)?(explorers|aventureiros-e-exploradores)', '(?:(?:en|es|fr)\\/)?(explorers|aventureiros-e-exploradores)')
    s.troca("source:'ct',minzoom:(cfg.globo||cfg.pl)?0:3,", "source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:3,")  # de longe aparecia o nome sem a bolinha
    for k in X.T: assert k not in s.C; s.C[k] = [mapa(k)]
    burton(s.C)
    s.grava('mini-mapa-v145', 'mini-mapa-v145 (26/12/2026): = mini-mapa-v144 + (1) mapa da WAS em 23 exploradores que só tinham mapa desenhado (' + ', '.join(X.T) + '); (2) Richard Burton com um mapa só (África, Arábia e Brasil); (3) quadro liso: o mapa desenhado nunca aparece; se o mapa não abrir, caixa com aviso e botão; (4) a bolinha aparece junto com o nome também de longe; (5) em francês, o mapa do explorador mostra só o que é dele, como nas outras línguas. Mapas dos outros exploradores idênticos. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-v144.js.')
    s = Src('mini-mapa-reportagens-v6'); quadro(s); s.troca(*FAIXA)
    s.grava('mini-mapa-reportagens-v7', 'mini-mapa-reportagens-v7 (26/12/2026): = mini-mapa-reportagens-v6 + quadro liso: o mapa desenhado nunca aparece; se o mapa não abrir, caixa com aviso e botão. Mapas idênticos. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-reportagens-v6.js.')
    s = Src('mini-mapa-destinos-v88'); a = s.t.index('// v87: em en, es e fr o .svg antigo'); b = s.t.index('function inicia(fig)', a); s.t = s.t[:a] + ESPERA + s.t[b:]; a = s.t.index('// v83: a imagem reserva é um mapa?'); b = s.t.index('const temGL=', a); s.t = s.t[:a] + s.t[b:]; s.troca(*FAIXA); assert 'ehMapa' not in s.t and 'svgPt' not in s.t
    s.grava('mini-mapa-destinos-v89', 'mini-mapa-destinos-v89 (26/12/2026): SÓ para o modelo Destinos. = mini-mapa-destinos-v88 + quadro liso também em português: nos 123 guias com .svg antigo, o desenho ainda aparecia em português enquanto o mapa carregava e quando ele falhava. Mapas idênticos. Gerador e guia: ferramentas/mapas-desenhados-2026-12-26/ (gerar_v145.py, APLICAR.md). Desfazer: voltar para mini-mapa-destinos-v88.js.')
