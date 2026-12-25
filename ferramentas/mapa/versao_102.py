"""mapa-aventura-v102 (25/12/2026): Canadá (estrada e fronteira com a China), Reino Unido (fronteira) e Estados Unidos (Khyber Pakhtunkhwa) nas 5 fichas de cumes do Paquistão e na do Glaciar Baltoro; resumo novo no card do guia do Vale de Hunza. Fontes e vereditos: dossies/conferencia-seguranca/CANADA-GB-APLICAR.md
Uso, na raiz do repositório: python3 ferramentas/mapa/versao_102.py            grava (nunca edita arquivo publicado; se o novo já existir com outro conteúdo, para; --refazer regrava ANTES da publicação)
                             python3 ferramentas/mapa/versao_102.py --testar   só confere o que está gravado
Grava mapa-cumes-v5.json, mapa-mergulho-trekking-v4.json, mapa-aventura-v102.js e 3 mini-mapas: v141, destinos-v85 e reportagens-v4.
EXPLORADORES: o v141 sai do v140 (lote W78: niede-guidon e keish-skookum-jim). --base-exploradores=N muda a base.
HUNZA: o texto do card vem de guias-1-*.json, que a rotina mapa-guias.yml regrava todo dia a partir do CMS. Um guias-2 parado congelaria todos os guias; por isso a v102 troca só o texto antigo, letra por letra, na leitura. Quando a rotina trouxer o resumo novo, a troca deixa de agir sozinha.
As 4 línguas ficam em al.t, dentro da ficha: os dicionários i18n/dados-v4 não mudam."""
import json, os, sys, hashlib, base64, subprocess
D = '2026-12-25'; LG = ('pt', 'en', 'es', 'fr'); P = 'v1/mapa-aventura/'
BE = next((a.split('=')[1] for a in sys.argv if a.startswith('--base-exploradores=')), '140')
le = lambda p: json.load(open(p, encoding='utf-8'))
ler = lambda p: open(p, encoding='utf-8').read()
js = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
def frn(s):
    import re
    return re.sub(r' ([:;?!])', '\u00a0\\1', s)
def grava(p, s):
    if os.path.exists(p) and ler(p) != s and '--refazer' not in sys.argv: sys.exit(p + ' já existe com outro conteúdo')
    open(p, 'w', encoding='utf-8').write(s); print(p, len(s.encode()), 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)

# ---- textos: cada pedaço é (antes, depois), e o "antes" tem de existir uma vez, letra por letra, no texto da v4 ----
EUA = {'pt': ('Os Estados Unidos pedem para reconsiderar a ida ao Paquistão.', 'Os Estados Unidos pedem para reconsiderar a ida ao Paquistão e para não viajar à província de Khyber Pakhtunkhwa, por onde a estrada do Caracórum passa.'),
       'en': ('The United States says to reconsider travel to Pakistan.', 'The United States says to reconsider travel to Pakistan and not to travel to Khyber Pakhtunkhwa, a province the Karakoram Highway runs through.'),
       'es': ('Estados Unidos pide reconsiderar el viaje a Pakistán.', 'Estados Unidos pide reconsiderar el viaje a Pakistán y no viajar a la provincia de Khyber Pakhtunkhwa, por donde pasa la carretera del Karakórum.'),
       'fr': ('Les États-Unis demandent de reconsidérer tout voyage au Pakistan.', 'Les États-Unis demandent de reconsidérer tout voyage au Pakistan et de ne pas se rendre dans la province de Khyber Pakhtunkhwa, que la route du Karakoram traverse.')}
CAN = {'pt': 'O Canadá também diz para não ir por estrada a Gilgit-Baltistan, %s, e a página não abre exceção para as estradas internas. ',
       'en': 'Canada also says not to travel by road to Gilgit-Baltistan, %s, and its page makes no exception for roads inside the region. ',
       'es': 'Canadá también pide no ir por carretera a Gilgit-Baltistán, %s, y su página no hace excepción para las carreteras internas. ',
       'fr': 'Le Canada demande aussi de ne pas se rendre par la route au Gilgit-Baltistan, %s, et sa page ne prévoit pas d’exception pour les routes à l’intérieur de la région. '}
CHI = {'pt': 'Ele desaconselha ainda qualquer viagem a menos de 10 km da fronteira com a China, e %s fica nessa fronteira. O Reino Unido diz que estrangeiros não podem ir a menos de 16 km dela, fora das passagens oficiais. ',
       'en': 'It also advises against all travel within 10 km of the border with China, and %s stands on that border. The United Kingdom says foreigners may not go within 16 km of it, except at official crossings. ',
       'es': 'También desaconseja todo viaje a menos de 10 km de la frontera con China, y %s está en esa frontera. El Reino Unido dice que los extranjeros no pueden acercarse a menos de 16 km de ella, salvo en los pasos oficiales. ',
       'fr': 'Il déconseille aussi tout voyage à moins de 10 km de la frontière avec la Chine, et %s se trouve sur cette frontière. Le Royaume-Uni dit que les étrangers ne peuvent pas s’en approcher à moins de 16 km, sauf aux points de passage officiels. '}
REG = {'K2': {'pt': 'a região do K2', 'en': 'the region where K2 lies', 'es': 'la región del K2', 'fr': 'la région du K2'},
       '': {'pt': 'a região desta montanha no Paquistão', 'en': 'the region of Pakistan where this mountain lies', 'es': 'la región de Pakistán donde está esta montaña', 'fr': 'la région du Pakistan où se trouve cette montagne'}}
QUE = {'K2': {'pt': 'o K2', 'en': 'K2', 'es': 'el K2', 'fr': 'le K2'}, '': {'pt': 'esta montanha', 'en': 'this mountain', 'es': 'esta montaña', 'fr': 'cette montagne'}}
# "sem aviso" / "sans prévenir" dizia mais que o inglês e que a fonte britânica ("at short notice")
VOO = {'pt': ('os horários mudam sem aviso', 'os horários mudam em cima da hora'), 'en': None, 'es': ('los horarios cambian sin aviso', 'los horarios cambian a última hora'), 'fr': ('les horaires changent sans prévenir', 'les horaires changent au dernier moment')}
FIM = {'pt': ('Confira o aviso do seu governo e a licença com uma agência registrada antes de pagar.', 'Antes de pagar, confirme a viagem com o seu governo e com o seguro, e a licença com uma agência registrada.'),
       'en': ('Check your government’s advice, and the permit with a registered agency, before you pay.', 'Before you pay, check the trip with your government and your insurer, and the permit with a registered agency.'),
       'es': ('Consulta el aviso de tu gobierno y el permiso con una agencia registrada antes de pagar.', 'Antes de pagar, consulta el viaje con tu gobierno y con tu seguro, y el permiso con una agencia registrada.'),
       'fr': ('Consultez l’avis de votre gouvernement, et vérifiez le permis auprès d’une agence enregistrée, avant de payer.', 'Avant de payer, vérifiez le voyage auprès de votre gouvernement et de votre assurance, et le permis auprès d’une agence enregistrée.')}
FICHAS = {8: ('K2', 1), 15: ('Nanga Parbat', 0), 17: ('Gasherbrum I', 1), 18: ('Broad Peak', 1), 19: ('Gasherbrum II', 1)}  # 1 = o cume fica na fronteira com a China
FONTES = ['https://www.gov.uk/foreign-travel-advice/pakistan', 'https://travel.gc.ca/destinations/pakistan', 'https://travel.state.gov/en/international-travel/travel-advisories/pakistan.html']

def novo(nome, china, l, t):
    k = 'K2' if nome == 'K2' else ''
    t = troca(t, EUA[l][0], CAN[l] % REG[k][l] + (CHI[l] % QUE[k][l] if china else '') + EUA[l][1])
    if VOO[l]: t = troca(t, *VOO[l])
    t = troca(t, *FIM[l]); return frn(t) if l == 'fr' else t

# a regra dos 16 km está na página de riscos regionais, não na principal: entra como 4a fonte nas 4 fichas de fronteira
REGIONAL = ['UK FCDO, regional risks', 'https://www.gov.uk/foreign-travel-advice/pakistan/regional-risks']
MINI = [(f'mini-mapa-v{BE}', 'mini-mapa-v141'), ('mini-mapa-destinos-v84', 'mini-mapa-destinos-v85'), ('mini-mapa-reportagens-v3', 'mini-mapa-reportagens-v4')]
A, B = 'mapa-cumes-v4.json', 'mapa-cumes-v5.json'
MA, MB, BT = 'mapa-mergulho-trekking-v3.json', 'mapa-mergulho-trekking-v4.json', 16  # trek, ficha 16 = Glaciar Baltoro e campo-base do K2
ESP = {'niede-guidon', 'keish-skookum-jim'}
# card do Vale de Hunza: [texto antigo, texto novo]; o novo é o resumo da fila do CMS avisos-gilgit-2026-12-25.json
HUNZA = json.loads(r'''{
 "pt": [
  "Os EUA pedem para reconsiderar viagens ao Paquistão (nível 3). O Reino Unido não lista Hunza, mas é contra toda viagem na estrada entre Mansehra e Chilas. O caminho que evita esse trecho é voar de Islamabad a Gilgit, com dias de folga. Vá em abril, maio ou outubro.",
  "Os EUA pedem para reconsiderar viagens ao Paquistão (nível 3). O Reino Unido e o Canadá são contra toda viagem na estrada entre Mansehra e Chilas. O Canadá também pede para não ir por estrada a Gilgit-Baltistan, a região de Hunza. Leia os avisos antes de planejar."
 ],
 "en": [
  "The US says to reconsider travel to Pakistan (level 3). The UK does not list Hunza, but advises against all travel on the road between Mansehra and Chilas. The way to avoid that stretch is to fly from Islamabad to Gilgit, with days to spare. Go in April, May or October.",
  "The US says to reconsider travel to Pakistan (level 3). The UK and Canada advise against all travel on the road between Mansehra and Chilas. Canada also says not to go by road to Gilgit-Baltistan, the region where Hunza lies. Read the advisories before you plan."
 ],
 "es": [
  "EE. UU. pide reconsiderar los viajes a Pakistán (nivel 3). El Reino Unido no cita Hunza, pero desaconseja todo viaje por la carretera entre Mansehra y Chilas. Para evitar ese tramo hay que volar de Islamabad a Gilgit, con días de margen. Ve en abril, mayo u octubre.",
  "EE. UU. pide reconsiderar los viajes a Pakistán (nivel 3). El Reino Unido y Canadá desaconsejan todo viaje por la carretera entre Mansehra y Chilas. Canadá también pide no ir por carretera a Gilgit-Baltistan, la región de Hunza. Lee los avisos antes de planear."
 ],
 "fr": [
  "Les États-Unis conseillent de reconsidérer tout voyage au Pakistan (niveau 3). Le Royaume-Uni ne cite pas Hunza, mais déconseille toute la route entre Mansehra et Chilas. Pour l’éviter, prenez l’avion d’Islamabad à Gilgit, avec des jours de marge.",
  "Les États-Unis conseillent de reconsidérer tout voyage au Pakistan (niveau 3). Le Royaume-Uni et le Canada déconseillent toute la route entre Mansehra et Chilas. Le Canada demande aussi de ne pas aller par la route au Gilgit-Baltistan, la région de Hunza. Lisez les avis avant de planifier."
 ]
}''')
GUIAS = lambda l: f'{P}guias/guias-1-{l}.json'
JA, JB = 'GUI=gui;const M=', "if(gui&&gui.g)gui.g.forEach(x=>{const h=HUNZA102[LDAD];if(h&&x.s==='hunza-valley'&&x.t===h[0])x.t=h[1]});GUI=gui;const M="
JD, JE = 'let GUI=null,GUIS={}', 'const HUNZA102=' + js(HUNZA) + ';\nlet GUI=null,GUIS={}'
def mapa(s): return troca(troca(troca(troca(s, A, B), MA, MB), JA, JB), JD, JE)
def mini(s): return troca(troca(s, A, B), MA, MB)

def gera():
    d = le(P + A)
    for i, (n, china) in FICHAS.items():
        o = d['pontos'][i]; assert o['n'] == n and [u for _, u in o['al']['f']] == FONTES and o['fazer'] == '' and o['meses'] == [], n
        o['al'] = dict(o['al'], d=D, t={l: novo(n, china, l, o['al']['t'][l]) for l in LG}, f=o['al']['f'] + ([REGIONAL] if china else []))
    grava(P + B, js(d))
    # Baltoro: na v101 já dizia a frase da estrada do Canadá; o texto passa a ser, letra por letra, o do K2 acima
    m = le(P + MA); o = m['trek']['pontos'][BT]; assert o['n'] == 'Glaciar Baltoro e campo-base do K2' and o['al'].get('pr') == 1 and [u for _, u in o['al']['f']] == FONTES
    v4 = le(P + A)['pontos'][8]['al']['t']
    for l in LG:  # o texto atual tem de ser o do K2 na v4 mais a frase da estrada, sem outra diferença
        c = {'pt': 'O Canadá também diz para não ir por estrada a Gilgit-Baltistan, a região do K2. ', 'en': 'Canada also says not to travel by road to Gilgit-Baltistan, the region where K2 lies. ', 'es': 'Canadá también pide no ir por carretera a Gilgit-Baltistán, la región del K2. ', 'fr': 'Le Canada demande aussi de ne pas se rendre par la route au Gilgit-Baltistan, la région du K2. '}[l]
        assert troca(o['al']['t'][l], c, '') == v4[l], l
    k2 = d['pontos'][8]['al']; o['al'] = dict(o['al'], d=D, t=k2['t'], f=k2['f'])
    grava(P + MB, js(m))
    grava(P + 'mapa-aventura-v102.js', '/* mapa-aventura-v102 (25/12/2026): = v101 + mapa-cumes-v5 (K2, Nanga Parbat, Gasherbrum I e II e Broad Peak: avisos do Canadá, do Reino Unido e dos Estados Unidos que faltavam), mapa-mergulho-trekking-v4 (o mesmo no Glaciar Baltoro) e resumo novo no card do Vale de Hunza (HUNZA102). Gerado por ferramentas/mapa/versao_102.py; LEIA: dossies/conferencia-seguranca/CANADA-GB-APLICAR.md. Desfazer: voltar para mapa-aventura-v101.js. */\n' + mapa(ler(P + 'mapa-aventura-v101.js')))
    for base, nova in MINI:
        grava(f'v1/mini/{nova}.js', f'/* {nova} (25/12/2026): = {base} + mapa-cumes-v5 e mapa-mergulho-trekking-v4 (avisos novos nas 5 fichas de cumes do Paquistão e no Glaciar Baltoro). Gerador: ferramentas/mapa/versao_102.py. Desfazer: voltar para {base}.js. */\n' + mini(ler(f'v1/mini/{base}.js')))

def testa():
    a, b = le(P + A), le(P + B); assert {k: v for k, v in a.items() if k != 'pontos'} == {k: v for k, v in b.items() if k != 'pontos'}
    assert len(a['pontos']) == len(b['pontos']); mud = [i for i, (x, y) in enumerate(zip(a['pontos'], b['pontos'])) if x != y]; assert mud == sorted(FICHAS), mud
    for i in mud:
        x, y = a['pontos'][i], b['pontos'][i]; assert {k for k in y if x.get(k) != y[k]} == {'al'} and list(x) == list(y)
        assert {k for k in y['al'] if x['al'].get(k) != y['al'][k]} == ({'d', 't', 'f'} if FICHAS[i][1] else {'d', 't'}) and set(y['al']['t']) == set(LG)
        for l in LG:
            t = y['al']['t'][l]; assert t != x['al']['t'][l] and '—' not in t and '  ' not in t
            assert ('Gilgit-Balt' in t) and ('Khyber' in t) and (('10 km' in t and '16 km' in t) == bool(FICHAS[i][1])), (i, l)
        print('ok', y['n'], {l: len(y['al']['t'][l]) for l in LG})
    a, b = le(P + MA), le(P + MB); x, y = a['trek']['pontos'][BT], b['trek']['pontos'][BT]
    assert {k for k in y if x.get(k) != y[k]} == {'al'} and {k for k in y['al'] if x['al'].get(k) != y['al'][k]} == {'t', 'f'} and y['al']['pr'] == 1
    k2 = le(P + B)['pontos'][8]['al']; assert y['al']['t'] == k2['t'] and y['al']['f'] == k2['f'] and '10 km' in y['al']['t']['pt']
    a['trek']['pontos'][BT] = y; assert a == b; print('ok', y['n'], '= texto do K2; nada mais mudou na camada')
    for l in LG: assert set(HUNZA) == set(LG) and HUNZA[l][0] != HUNZA[l][1] and 'Canad' in HUNZA[l][1]
    t = ler('v1/mini/mini-mapa-v141.js'); assert all(f'"{e}":' in t for e in ESP); print('ok mini-mapa-v141 contém', sorted(ESP), 'base v' + BE)
    for base, nova in [('mapa-aventura/mapa-aventura-v101', 'mapa-aventura/mapa-aventura-v102')] + [('mini/' + p, 'mini/' + q) for p, q in MINI]:
        s, t = ler(f'v1/{base}.js'), ler(f'v1/{nova}.js'); c, r = t.split('\n', 1); assert c.startswith('/*') and c.endswith('*/') and r == (mapa if 'aventura' in nova else mini)(s) and A not in r and MA not in r
        subprocess.run(['node', '--check', f'v1/{nova}.js'], check=True); print('ok', nova, 'só as trocas previstas; sintaxe certa')
if '--testar' not in sys.argv: gera()
testa()
