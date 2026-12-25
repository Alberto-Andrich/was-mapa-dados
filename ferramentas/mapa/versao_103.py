"""mapa-aventura-v103 (25/12/2026): avisos de viagem que faltavam na Jordânia, em Ruanda, nos Emirados e em Uganda. Fontes e vereditos: dossies/conferencia-seguranca/AVISOS-4-PAISES-APLICAR.md
Uso, na raiz do repositório: python3 ferramentas/mapa/versao_103.py            grava (nunca edita arquivo publicado; se o novo já existir com outro conteúdo, para; --refazer regrava ANTES da publicação)
                             python3 ferramentas/mapa/versao_103.py --testar   só confere o que está gravado
Grava mapa-destaques-v5.json, mapa-camadas2-v4.json, mapa-fauna-ativ-v5.json, mapa-aventura-v103.js e 3 mini-mapas: v142 (da v141), destinos-v86 (da v85) e reportagens-v5 (da v4).
FICHAS: Wadi Rum, Jordan Trail e Gorilas no Parque dos Vulcões ganham al com lv:1 (aviso LEVE): a caixa aparece, e "o que fazer" e os meses continuam, porque nenhum governo manda evitar esses lugares. Sem lv, vale a regra antiga: a caixa apaga os dois.
  Se o país do guia passar a alerta (campo "a" do guia), a regra antiga volta a valer sozinha.
BWINDI E KIBALE: o Canadá entra no texto de Uganda.
GUIAS: os cards vêm de guias-1-*.json, que a rotina mapa-guias.yml regrava todo dia; por isso a v103 completa na leitura (AV103), como a v102 fez com o Hunza: Petra e Jebel Jais ganham a caixa leve, o Mar Morto perde "agosto de 2026" e o aviso de Uganda ganha o Canadá. Mar Morto e Uganda só mudam se o texto for um dos conhecidos; se a origem já trouxer outro, nada acontece.
As 4 línguas ficam em al.t, dentro da ficha: os dicionários i18n/dados-v4 não mudam."""
import json, os, re, sys, hashlib, base64, subprocess
D = '2026-12-25'; LG = ('pt', 'en', 'es', 'fr'); P = 'v1/mapa-aventura/'
le = lambda p: json.load(open(p, encoding='utf-8'))
ler = lambda p: open(p, encoding='utf-8').read()
js = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
def fr(t): return dict(t, fr=re.sub(r' ([:;?!])', '\u00a0\\1', t['fr']))
def grava(p, s):
    if os.path.exists(p) and ler(p) != s and '--refazer' not in sys.argv: sys.exit(p + ' já existe com outro conteúdo')
    open(p, 'w', encoding='utf-8').write(s); print(p, len(s.encode()), sha(s))
def sha(s): return 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode()
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)

# ---- fontes ----
def F(eua, gb, ca): return [['U.S. Department of State', f'https://travel.state.gov/en/international-travel/travel-advisories/{eua}.html'], ['UK FCDO', f'https://www.gov.uk/foreign-travel-advice/{gb}'], ['Government of Canada', f'https://travel.gc.ca/destinations/{ca}']]
JO, RW, AE, UG = F('jordan', 'jordan', 'jordan'), F('rwanda', 'rwanda/regional-risks', 'rwanda'), F('united-arab-emirates', 'united-arab-emirates', 'united-arab-emirates'), F('uganda', 'uganda', 'uganda')
MM = [['U.S. Department of State, Jordan', JO[0][1]], ['U.S. Department of State, Israel', 'https://travel.state.gov/en/international-travel/travel-advisories/israel.html'], ['U.S. Department of State, West Bank', 'https://travel.state.gov/en/international-travel/travel-advisories/the-west-bank.html'],
      ['UK FCDO, Jordan', JO[1][1]], ['UK FCDO, Israel', 'https://www.gov.uk/foreign-travel-advice/israel'], ['Government of Canada, Jordan', JO[2][1]], ['Government of Canada, Israel and the West Bank', 'https://travel.gc.ca/destinations/israel-the-west-bank-and-the-gaza-strip']]
# ---- pedaços de texto ----
FIM = {'pt': ' Confirme com o seu governo, o seguro e a agência antes de pagar.', 'en': ' Check with your government, your insurer and your agency before you pay.', 'es': ' Confírmalo con tu gobierno, tu seguro y la agencia antes de pagar.', 'fr': ' Vérifiez auprès de votre gouvernement, de votre assurance et de l’agence avant de payer.'}
EJ = {'pt': 'Os Estados Unidos pedem para reconsiderar a viagem à Jordânia (nível 3 de 4), por terrorismo e conflito armado.', 'en': 'The United States says to reconsider travel to Jordan (level 3 of 4), because of terrorism and armed conflict.', 'es': 'Estados Unidos pide reconsiderar el viaje a Jordania (nivel 3 de 4), por terrorismo y conflicto armado.', 'fr': 'Les États-Unis demandent de reconsidérer tout voyage en Jordanie (niveau 3 sur 4), à cause du terrorisme et du conflit armé.'}
GJ = {'pt': ' O Reino Unido só desaconselha a faixa de 3 km junto da Síria, longe daqui, mas diz que há risco de ataques, de voos cancelados e de espaço aéreo fechado.', 'en': ' The United Kingdom advises against only the 3 km strip along the Syrian border, far from here, but says there is a risk of attacks, cancelled flights and closed airspace.', 'es': ' El Reino Unido solo desaconseja la franja de 3 km junto a Siria, lejos de aquí, pero dice que hay riesgo de ataques, de vuelos cancelados y de espacio aéreo cerrado.', 'fr': ' Le Royaume-Uni ne déconseille que la bande de 3 km le long de la Syrie, loin d’ici, mais signale un risque d’attaques, de vols annulés et d’espace aérien fermé.'}
AQ = {'pt': ' O Canadá pede muita cautela no país inteiro e atenção no porto e no aeroporto de Aqaba, por possível atividade de mísseis e drones.', 'en': ' Canada asks for a high degree of caution across the country and for vigilance around the port and the airport in Aqaba, because of possible missile and drone activity.', 'es': ' Canadá pide mucha cautela en todo el país y atención en el puerto y el aeropuerto de Áqaba, por posible actividad de misiles y drones.', 'fr': ' Le Canada demande une grande prudence dans tout le pays et de la vigilance près du port et de l’aéroport d’Aqaba, à cause d’une possible activité de missiles et de drones.'}
UQ = {'pt': ' O começo da trilha, em Um Qais, fica perto da fronteira com a Síria: o Reino Unido desaconselha qualquer viagem a menos de 3 km dela, e o Canadá, a menos de 5 km. Veja no mapa se a sua etapa entra nessa faixa. O Reino Unido também fala em risco de ataques, de voos cancelados e de espaço aéreo fechado.',
      'en': ' The start of the trail, at Um Qais, is near the border with Syria: the United Kingdom advises against all travel within 3 km of it, and Canada within 5 km. Check on the map whether your stage enters that strip. The United Kingdom also warns of a risk of attacks, cancelled flights and closed airspace.',
      'es': ' El inicio del sendero, en Um Qais, está cerca de la frontera con Siria: el Reino Unido desaconseja todo viaje a menos de 3 km de ella, y Canadá, a menos de 5 km. Mira en el mapa si tu etapa entra en esa franja. El Reino Unido también habla de riesgo de ataques, de vuelos cancelados y de espacio aéreo cerrado.',
      'fr': ' Le départ du sentier, à Um Qais, est proche de la frontière syrienne : le Royaume-Uni déconseille tout voyage à moins de 3 km de celle-ci, et le Canada à moins de 5 km. Vérifiez sur la carte si votre étape entre dans cette bande. Le Royaume-Uni signale aussi un risque d’attaques, de vols annulés et d’espace aérien fermé.'}
MA = {'pt': ' Eles falam em risco maior de terrorismo e crime na cidade de Ma’an e junto da rodovia 15, por onde passa a estrada de Amã para cá.', 'en': ' It describes a higher risk of terrorism and crime in the city of Ma’an and along Highway 15, on the road here from Amman.', 'es': ' Habla de más riesgo de terrorismo y delincuencia en la ciudad de Ma’an y junto a la carretera 15, por donde pasa el camino desde Amán.', 'fr': ' Ils évoquent un risque plus élevé de terrorisme et de criminalité dans la ville de Ma’an et le long de la route 15, sur le trajet depuis Amman.'}
CJ = {'pt': ' O Canadá pede muita cautela no país inteiro.', 'en': ' Canada asks for a high degree of caution across the country.', 'es': ' Canadá pide mucha cautela en todo el país.', 'fr': ' Le Canada demande une grande prudence dans tout le pays.'}
VU = {'pt': 'Os Estados Unidos pedem para reconsiderar a viagem a Ruanda (nível 3 de 4), por crime, distúrbios e saúde. Eles mandam não ir à faixa de 10 km da fronteira com o Congo, mas dizem que o parque fica fora dela. O Canadá pede muita cautela no trecho do parque junto a essa fronteira. O Reino Unido avisa do risco de ataques perto da fronteira com o Congo.',
      'en': 'The United States says to reconsider travel to Rwanda (level 3 of 4), because of crime, unrest and health. It says not to go to the 10 km strip along the border with the Congo, but says the park is outside it. Canada asks for a high degree of caution in the section of the park along that border. The United Kingdom warns of the risk of attacks near the border with the Congo.',
      'es': 'Estados Unidos pide reconsiderar el viaje a Ruanda (nivel 3 de 4), por delincuencia, disturbios y salud. Pide no ir a la franja de 10 km de la frontera con el Congo, pero dice que el parque queda fuera de ella. Canadá pide mucha cautela en el tramo del parque junto a esa frontera. El Reino Unido avisa del riesgo de ataques cerca de la frontera con el Congo.',
      'fr': 'Les États-Unis demandent de reconsidérer tout voyage au Rwanda (niveau 3 sur 4), à cause de la criminalité, des troubles et de la santé. Ils demandent de ne pas aller dans la bande de 10 km le long de la frontière du Congo, mais disent que le parc est en dehors. Le Canada demande une grande prudence dans la partie du parc qui longe cette frontière. Le Royaume-Uni signale un risque d’attaques près de la frontière du Congo.'}
JJ = {'pt': 'Os Estados Unidos pedem para reconsiderar a viagem aos Emirados (nível 3 de 4), por terrorismo e conflito armado, e contam que o Irã lançou mais de 2.000 mísseis e drones contra o país em março e abril de 2026. O Canadá pede muita cautela e diz que drones ainda chegam ao território ou são derrubados sobre ele. O Reino Unido não desaconselha a viagem, mas diz que a situação pode piorar de repente, com voos cancelados e espaço aéreo fechado.',
      'en': 'The United States says to reconsider travel to the UAE (level 3 of 4), because of terrorism and armed conflict, and says Iran launched more than 2,000 missiles and drones against the country in March and April 2026. Canada asks for a high degree of caution and says drones still reach the territory or are shot down over it. The United Kingdom does not advise against travel, but says the situation could get worse suddenly, with cancelled flights and closed airspace.',
      'es': 'Estados Unidos pide reconsiderar el viaje a los Emiratos (nivel 3 de 4), por terrorismo y conflicto armado, y cuenta que Irán lanzó más de 2.000 misiles y drones contra el país en marzo y abril de 2026. Canadá pide mucha cautela y dice que siguen llegando drones al territorio o que son derribados sobre él. El Reino Unido no desaconseja el viaje, pero dice que la situación puede empeorar de repente, con vuelos cancelados y espacio aéreo cerrado.',
      'fr': 'Les États-Unis demandent de reconsidérer tout voyage aux Émirats (niveau 3 sur 4), à cause du terrorisme et du conflit armé, et indiquent que l’Iran a lancé plus de 2 000 missiles et drones contre le pays en mars et avril 2026. Le Canada demande une grande prudence et dit que des drones atteignent encore le territoire ou sont abattus au-dessus. Le Royaume-Uni ne déconseille pas le voyage, mais dit que la situation peut s’aggraver soudainement, avec des vols annulés et un espace aérien fermé.'}
MORTO = {'pt': 'Alerta de viagem. O Mar Morto fica numa região de conflito. Os Estados Unidos põem a Jordânia, Israel e a Cisjordânia no nível 3, reconsidere a viagem, e Gaza no nível 4, não viaje. O Canadá pede para evitar viagens não essenciais a Israel e, fora trechos de duas estradas, qualquer viagem à Cisjordânia, onde ficam Qumran e o noroeste do lago. O Reino Unido não inclui as margens do lago nas áreas que desaconselha, pela nossa leitura do mapa, mas diz que há risco de ataques, de voos cancelados e de espaço aéreo fechado.',
         'en': 'Travel alert. The Dead Sea lies in a region of conflict. The United States puts Jordan, Israel and the West Bank at level 3, reconsider travel, and Gaza at level 4, do not travel. Canada says to avoid non-essential travel to Israel and, except on parts of two roads, all travel to the West Bank, where Qumran and the north-western shore lie. The United Kingdom does not include the shores of the lake in the areas it advises against, from our reading of the map, but says there is a risk of attacks, cancelled flights and closed airspace.',
         'es': 'Alerta de viaje. El Mar Muerto está en una región en conflicto. Estados Unidos pone a Jordania, Israel y Cisjordania en el nivel 3, reconsiderar el viaje, y a Gaza en el nivel 4, no viajar. Canadá pide evitar los viajes no esenciales a Israel y, salvo en tramos de dos carreteras, cualquier viaje a Cisjordania, donde están Qumrán y el noroeste del lago. El Reino Unido no incluye las orillas del lago en las zonas que desaconseja, según nuestra lectura del mapa, pero dice que hay riesgo de ataques, de vuelos cancelados y de espacio aéreo cerrado.',
         'fr': 'Alerte aux voyageurs. La mer Morte se trouve dans une région en conflit. Les États-Unis placent la Jordanie, Israël et la Cisjordanie au niveau 3, reconsidérer le voyage, et Gaza au niveau 4, ne pas voyager. Le Canada demande d’éviter les voyages non essentiels en Israël et, sauf sur des tronçons de deux routes, tout voyage en Cisjordanie, où se trouvent Qumrân et le nord-ouest du lac. Le Royaume-Uni n’inclut pas les rives du lac dans les zones qu’il déconseille, d’après notre lecture de la carte, mais signale un risque d’attaques, de vols annulés et d’espace aérien fermé.'}
CUG = {'pt': ('O Reino Unido não desaconselha viagens ao país', 'O Canadá pede para evitar viagens não essenciais ao país. O Reino Unido não desaconselha viagens ao país'),
       'en': ('The UK does not advise against travel to the country', 'Canada says to avoid non-essential travel to the country. The UK does not advise against travel to the country'),
       'es': ('El Reino Unido no desaconseja viajar al país', 'Canadá pide evitar los viajes no esenciales al país. El Reino Unido no desaconseja viajar al país'),
       'fr': ('Le Royaume-Uni ne déconseille pas les voyages dans le pays', 'Le Canada demande d’éviter les voyages non essentiels dans le pays. Le Royaume-Uni ne déconseille pas les voyages dans le pays')}
S = lambda *q: fr({l: ''.join(x[l] for x in q) for l in LG})
al = lambda t, f: {'cc': '', 'lv': 1, 'd': D, 't': t, 'f': f}
FICHAS = [('mapa-destaques-v4.json', 'mapa-destaques-v5.json', lambda d: d, {38: ('Área Protegida de Wadi Rum', S(EJ, GJ, AQ, FIM), JO)}),
          ('mapa-camadas2-v3.json', 'mapa-camadas2-v4.json', lambda d: d['L']['pontos'], {9: ('Jordan Trail', S(EJ, UQ, AQ, FIM), JO)}),
          ('mapa-fauna-ativ-v4.json', 'mapa-fauna-ativ-v5.json', lambda d: d['FA']['pontos'], {4: ('Gorilas-das-montanhas em Bwindi', None, UG), 5: ('Gorilas no Parque dos Vulcões', S(VU, FIM), RW), 6: ('Chimpanzés de Kibale', None, UG)})]
LEVES = {'petra': (S(EJ, MA, GJ, CJ, FIM), JO), 'jebel-jais': (S(JJ, FIM), AE)}

# ---- cards de guia, completados na leitura ----
def corta(t, n):  # igual a gerar_guias.py: é o corte que a rotina fará no alerta novo do guia
    if len(t) <= n: return t
    o = ''
    for x in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÝÉ¿¡])', t):
        if o and len(o) + len(x) + 1 > n: break
        o = (o + ' ' + x).strip()
    return o if len(o) <= n * 1.35 else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
VELHO = le('dossies/conferencia-seguranca/avisos-4-paises-2026-12-25.json')['mapa'][4]['antes']
def futuro(l):  # 1º parágrafo do alerta novo do guia do Mar Morto (fila do CMS), como a rotina o lerá
    i = next(x for x in le('ferramentas/cms/fila/avisos-4-paises-2026-12-25.json')['itens'] if x['slug'] == 'dead-sea' and x['lingua'] == l)
    return corta({'pt': 'Alerta de viagem. ', 'en': 'Travel alert. ', 'es': 'Alerta de viaje. ', 'fr': 'Alerte aux voyageurs. '}[l] + i['trocas'][0]['depois'].split('</p>')[0], 420)
def AV103():
    m = S(MORTO, FIM); tu = {'es': ('Confírmalo con tu gobierno, tu seguro', 'Confírmelo con su gobierno, su seguro')}; m['es'] = troca(m['es'], *tu['es'])  # o guia do Mar Morto trata por "usted"
    return {'lv': {s: al(t, f) for s, (t, f) in LEVES.items()}, 'mm': {l: [[VELHO[l], futuro(l)], m[l]] for l in LG}, 'mf': MM, 'ug': CUG, 'uf': UG[1:], 'd': D}
JS = [("GUI=gui;const M=", "av103(gui);GUI=gui;const M="),
      ("let GUI=null,GUIS={}", lambda: "const AV103=" + js(AV103()) + """;
function av103(g){try{if(!g||!g.g) return;const u=g.av&&g.av.ug,q=AV103.ug[LDAD],m=AV103.mm[LDAD];
  if(u&&q&&u.t.includes(q[0])&&!/Canad/.test(u.t)){u.t=u.t.replace(q[0],()=>q[1]);u.d=AV103.d;u.f=(u.f||[]).concat(AV103.uf.filter(x=>!(u.f||[]).some(y=>y[1]===x[1])))}
  g.g.forEach(x=>{const a=AV103.lv[x.s];if(a&&!x.a) x._lv={t:[a.t[LDAD]||a.t.pt],f:a.f,d:a.d};if(m&&x.s==='dead-sea'&&m[0].includes(x.at)){x.at=m[1];x._f=AV103.mf;x._d=AV103.d}})}catch(_){}}
let GUI=null,GUIS={}"""),
      # aviso leve (al.lv): mostra a caixa e mantém "o que fazer" e meses; com alerta no guia, vale a regra antiga
      ("const olha=(k,l)=>l.forEach(c=>{const g=guiaDe(k,c.n);", "const olha=(k,l)=>l.forEach(c=>{const g=guiaDe(k,c.n);if(c.al&&c.al.lv&&!(g&&(g.a||g._av))){c._al=avFicha(c.al);if(g&&!g._lv)g._lv=c._al;return}"),
      ("f:o?o.f:[],d:o?o.d:''}},", "f:o?o.f:g._f||[],d:o?o.d:g._d||''}},"),
      ("(p.a||p._av?avHtml(p.a?avGuia(p):p._av):'<p>'+esc(p.t)+'</p>')", "(p.a||p._av?avHtml(p.a?avGuia(p):p._av):(p._lv?avHtml(p._lv):'')+'<p>'+esc(p.t)+'</p>')"),
      ("(p.a||p._av?' · ⚠ '+TXG.av:'')", "(p.a||p._av||p._lv?' · ⚠ '+TXG.av:'')"), ("(r.g.a||r.g._av?' · ⚠ '+TXG.av:'')", "(r.g.a||r.g._av||r.g._lv?' · ⚠ '+TXG.av:'')")]
def camadas(s):
    for a, b, _, _ in FICHAS: s = troca(s, a, b)
    return s
def mapa(s):
    s = camadas(s)
    for a, b in JS: s = troca(s, a, b() if callable(b) else b)
    return s
def mini(s): return troca(camadas(s), 'if(!d.al&&d.meses&&', 'if((!d.al||d.al.lv)&&d.meses&&')
MINI = [('mini-mapa-v141', 'mini-mapa-v142'), ('mini-mapa-destinos-v85', 'mini-mapa-destinos-v86'), ('mini-mapa-reportagens-v4', 'mini-mapa-reportagens-v5')]

def gera():
    for a, b, pega, fs in FICHAS:
        d = le(P + a)
        for i, (n, t, f) in fs.items():
            o = pega(d)[i]; assert o['n'] == n, (i, o['n'])
            if t: assert 'al' not in o and o['fazer']; o['al'] = al(t, f)
            else: assert o['al']['cc'] == 'ug'; o['al'] = dict(o['al'], d=D, t={l: troca(o['al']['t'][l], *CUG[l]) for l in LG}, f=o['al']['f'] + f[1:])
        grava(P + b, js(d))
    grava(P + 'mapa-aventura-v103.js', '/* mapa-aventura-v103 (25/12/2026): = v102 + mapa-destaques-v5 (Wadi Rum), mapa-camadas2-v4 (Jordan Trail) e mapa-fauna-ativ-v5 (Vulcões, Bwindi e Kibale) com os avisos que faltavam, e avisos nos cards de guia de Petra, Jebel Jais, Mar Morto e Uganda (AV103). Aviso leve (al.lv) mostra a caixa sem apagar "o que fazer" e meses. Gerado por ferramentas/mapa/versao_103.py; LEIA: dossies/conferencia-seguranca/AVISOS-4-PAISES-APLICAR.md. Desfazer: voltar para mapa-aventura-v102.js. */\n' + mapa(ler(P + 'mapa-aventura-v102.js')))
    for base, nova in MINI:
        grava(f'v1/mini/{nova}.js', f'/* {nova} (25/12/2026): = {base} + mapa-destaques-v5, mapa-camadas2-v4 e mapa-fauna-ativ-v5 (avisos novos em Wadi Rum, Jordan Trail, Parque dos Vulcões, Bwindi e Kibale); aviso leve mantém os melhores meses. Gerador: ferramentas/mapa/versao_103.py. Desfazer: voltar para {base}.js. */\n' + mini(ler(f'v1/mini/{base}.js')))

def testa():
    for a, b, pega, fs in FICHAS:
        x, y = le(P + a), le(P + b); X, Y = pega(x), pega(y); assert len(X) == len(Y)
        mud = [i for i, (p, q) in enumerate(zip(X, Y)) if p != q]; assert mud == sorted(fs), mud
        for i in mud:
            p, q = X[i], Y[i]; assert {k for k in q if p.get(k) != q[k]} == {'al'} and {k: v for k, v in q.items() if k != 'al'} == {k: v for k, v in p.items() if k != 'al'}
            assert set(q['al']['t']) == set(LG) and len(q['al']['f']) == 3 and bool(q['al'].get('lv')) == bool(fs[i][1])
            for l in LG:
                t = q['al']['t'][l]; assert 'Canad' in t and '—' not in t and '  ' not in t, (i, l)
            print('ok', q['n'], {l: len(q['al']['t'][l]) for l in LG}); X[i] = q
        assert x == y  # fora dessas fichas, nada mudou no arquivo
    A = AV103()
    for l in LG:
        g = le(f'{P}guias/guias-1-{l}.json'); at = next(x['at'] for x in g['g'] if x['s'] == 'dead-sea'); assert at in A['mm'][l][0], ('Mar Morto: texto de origem mudou', l); assert CUG[l][0] in g['av']['ug']['t'], ('Uganda: texto de origem mudou', l)
        for t in [A['mm'][l][1]] + [v['t'][l] for v in A['lv'].values()]: assert 'Canad' in t and '—' not in t and '  ' not in t
    for base, nova in [('mapa-aventura/mapa-aventura-v102', 'mapa-aventura/mapa-aventura-v103')] + [('mini/' + p, 'mini/' + q) for p, q in MINI]:
        s, t = ler(f'v1/{base}.js'), ler(f'v1/{nova}.js'); c, r = t.split('\n', 1); assert c.startswith('/*') and c.endswith('*/') and r == (mapa if 'aventura' in nova else mini)(s) and not any(a in r for a, _, _, _ in FICHAS)
        if 'aventura' in nova: assert 'HUNZA102[LDAD]' in r and 'const HUNZA102=' in r
        subprocess.run(['node', '--check', f'v1/{nova}.js'], check=True); print('ok', nova, 'só as trocas previstas; sintaxe certa;', sha(t))
if '--testar' not in sys.argv: gera()
testa()
