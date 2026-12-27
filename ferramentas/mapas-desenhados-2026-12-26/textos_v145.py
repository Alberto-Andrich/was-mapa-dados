"""Data e texto da ficha de cada ponto dos 23 mapas novos. python3 -B textos_v145.py (depois de junta.py) -> textos-v145.json.
Quase nada é escrito aqui (exceções: PROPRIO, no fim das tabelas, com a fonte em FONTES-V145.md): cada item aponta o começo de uma frase do perfil publicado em português; as outras línguas são a MESMA frase do perfil naquela língua (mesmo bloco, mesma posição).
'@' antes = linha da ficha do perfil (Nascimento, Morte...): sai com o rótulo. '#' antes = parágrafo que fica junto do mapa. As datas são as que a página dá."""
import glob, html, importlib.util, json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQ, '..', '..'); L = ('pt', 'en', 'es', 'fr'); sys.dont_write_bytecode = True
MES = {'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split(), 'en': 'January February March April May June July August September October November December'.split(), 'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(), 'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()}
def data(v):
    if v is None: return None
    m = re.fullmatch(r'(\d+)-(\d\d)(?:-(\d\d))?', v)
    if not m: return {l: v for l in L}  # ano, período ou "c. ano": igual nas 4 línguas
    a, me, d = m[1], int(m[2]) - 1, m[3] and int(m[3])
    return {l: {'pt': (f"{d}{'º' if d == 1 else ''} de " if d else '') + f'{MES[l][me]} de {a}', 'en': (f'{d} ' if d else '') + f'{MES[l][me]} {a}', 'es': (f'{d} de ' if d else '') + f'{MES[l][me]} de {a}', 'fr': (f"{d}{'er' if d == 1 else ''} " if d else '') + f'{MES[l][me]} {a}'}[l] for l in L}
T = {
 'ahmed-hassanein': [('1923-01', ['Em janeiro de 1923 ele partiu']), ('1923', ['#A rota de 1923']), ('1923', ['#A rota de 1923']), ('1923', ['Em Kufra, observou']), ('1923', ['Arkenu apareceu', '#Uweinat fica no encontro']), ('1923-05', ['Hassanein passou por terras']), ('1923-06-19', ['Em 19 de junho entraram']), ('1923', ['Dali seguiram até El Obeid', 'Hassanein voltou ao Cairo'])],
 'al-biruni': [('997-05-24', ['Em 24 de maio de 997', 'Biruni o observou em Kath']), (None, ['#Os lugares da vida']), (None, ['#Os lugares da vida']), ('1017', ['Nasceu na Corásmia']), (None, ['Mediu a altura de uma colina']), (None, ['#Varanasi, na Índia'])],
 'ali-wallace': [('1855', ['Em 1855 o inglês']), ('1862-02', ['Em fevereiro de 1862']), ('1855–1862', ['De dezembro de 1855']), ('1855–1862', ['De dezembro de 1855']), (None, ['Ali tinha se casado']), ('1858-10', ['Foi ele quem trouxe']), ('1855–1862', ['De dezembro de 1855']), ('1855–1862', ['De dezembro de 1855'])],
 'alonso-de-hojeda': [(None, ['Morreu pobre em Santo Domingo']), ('1499', ['Seguiu a costa para oeste']), ('1499', ['Passou por Curaçao']), ('1499-08-24', ['Passou por Curaçao']), ('1499', ['Seguiu a costa para oeste']), ('1509–1510', ['Em Turbaco, o povo', 'De la Cosa e cerca']), ('1509–1510', ['No golfo de Urabá'])],
 'annette-laming-emperaire': [(None, ['Ela olhava para a parede']), ('1951', ['O marido, o arqueólogo', 'A partir de 1951']), (None, ['No Brasil, trabalhava']), ('1974–1975', ['No abrigo Lapa Vermelha'])],
 'auguste-mariette': [('1850', ['Em 1850, o Louvre mandou']), ('1863-10', ['O museu de Bulaq, bairro']), (None, ['Ele abriu frentes']), ('1850–1851', ['Achou o Serapeum']), (None, ['Ele abriu frentes']), ('1859-02', ['Em fevereiro de 1859']), (None, ['Ele abriu frentes'])],
 'dorothy-garrod': [('1925', ['Em 1925, por conselho', 'Ali achou, em pedaços']), ('1939-05', ['Em maio de 1939 Cambridge']), ('1929–1934', ['De 1929 a 1934 Garrod', '#Antes de planejar']), ('1928', ['No mesmo ano escavou']), (None, ['Aposentada, ainda voltou', '#Antes de planejar']), ('1928', ['Em 1928 foi ao Curdistão', '#Antes de planejar'])],
 'duarte-pacheco-pereira': [('1503', ['Em 1503 foi para a Índia']), ('1519', ['Em 1519 virou capitão']), ('1488', ['Em 1488 estava doente']), ('1504', ['Comandou a defesa', 'Quando a frota voltou']), (None, ['#O ponto no Brasil'])],
 'emil-racovita': [(None, ['@15 de novembro de 1868']), ('1920', ['Fundou o instituto']), ('1940', ['Em 1940, um acordo', 'Racoviță, com mais de 70']), (None, ['Racoviță primeiro se formou']), ('1897–1899', ['Foi o biólogo do Belgica']), (None, ['De volta, virou vice-diretor']), ('1904', ['Em 1904, num cruzeiro', 'Ali Racoviță recolheu'])],
 'ida-pfeiffer': [(None, ['@14 de outubro de 1797', '@Noite de 27']), (None, ['Foi e voltou, e o diário', 'Com esse dinheiro foi']), ('1846', ['Em 1846 tomou um navio', 'No Rio de Janeiro a escravidão']), (None, ['Seguiu para o Chile']), (None, ['Seguiu para o Chile']), (None, ['Seguiu para o Chile']), (None, ['Subiu rios de canoa']), (None, ['Em Sumatra quis ver', 'Homens armados a cercaram']), ('1857', ['Em 1857 foi a Madagascar', 'A rainha descobriu'])],
 'jean-philippe-lauer': [('1926', ['Chegou a Saqqara em 1926', '#Quase toda a vida']), ('1926', ['Em 1926, recém-formado']), (None, [])],
 'julio-c-tello': [(None, ['Formou-se em medicina']), (None, ['De 1917 até o fim']), ('1919', ['Em 1919 ele cruzou']), ('1925-07', ['Em julho de 1925 chegou']), (None, ['A cultura nasca veio'])],
 'khaemwaset': [(None, ['#De Mênfis, Khaemwaset']), (None, ['Na face sul da pirâmide', 'Foi gravado uns mil']), (None, ['Serviu ao deus Ptah']), (None, ['Há textos dele em Unas'])],
 'leo-africanus': [('1492', ['Al-Hasan ibn Muhammad al-Wazzan nasceu', 'A cidade caiu em 1492']), (None, ['A cidade caiu em 1492', 'Ali ele estudou']), ('c. 1510', ['Por volta de 1510']), (None, ['Em Gao, descreve']), ('1518', ['Na volta de uma missão']), (None, ['O mais provável é que']), ('1518–1520', ['Foi capturado em 1518']), ('1518', ['Na volta de uma missão'])],
 'odoric-of-pordenone': [(None, ['Entrou jovem para', 'Por volta de 1318']), (None, ['Passou por Constantinopla']), (None, ['Passou por Constantinopla']), (None, ['Em Thane, perto', 'Odorico recolheu os ossos']), (None, ['Seguiu de porto em porto'], 0), (None, ['Na China, desembarcou']), ('c. 1324–1327', ['Em Khanbaliq, a Pequim'])],
 'ootah-egingwah-seegloo-ooqueah': [('1909-04', ['Os quatro estavam', '#O ponto exato aonde']), ('1909-03-01', ['A marcha saiu do cabo']), (None, ['Robert Peary percebeu', 'Nas expedições de 1905']), (None, ['Os inughuit vivem']), ('1955', ['Ootah morreu em Qaanaaq'])],
 'radhanath-sikdar': [('1852', ['#Em 1852, Waugh estava']), ('1852', ['#Em 1852, Waugh estava', 'Radhanath nasceu em Calcutá']), (None, ['O Everest, que os calculistas', 'Sikdar talvez nunca']), (None, ['O Kangchenjunga, que se'])],
 'ralph-plaisted': [('1968-04-19', ['Quatro homens chegaram']), ('1968-03', ['Em março de 1968 o grupo']), ('1967-03', ['A primeira tentativa saiu'])],
 'shoqan-walikhanov': [(None, ['Aos onze anos entrou']), (None, ['@Novembro de 1835']), ('1858', ['Em 28 de junho de 1858']), ('1856', ['Em 1856 ele foi com']), ('1858–1859', ['Esteve em Kashgar entre', '#Kashgar fica hoje'])],
 'te-rangi-hiroa': [('1927', ['Em 1927, com uns cinquenta']), (None, ['Percorreu Samoa']), ('1926', ['Aitutaki, nas Ilhas Cook']), (None, ['Percorreu Samoa']), (None, ['#Havaí, Rapa Nui']), (None, ['@Provavelmente em outubro'])],
 'wally-herbert': [('1968-02-21', ['Em 21 de fevereiro de 1968']), ('1969-04', ['Chegaram ao Polo Norte']), ('1969-05-29', ['Em 29 de maio, Gill']), (None, ['#Qaanaaq é a região'])],
 'wright-brothers': [(None, ['#Dayton era a casa']), ('1903-12-17', ['O primeiro voo de 17', '#Kitty Hawk, o campo']), ('1908-09-17', ['Em 17 de setembro, em Fort Myer', 'O tenente Thomas']), ('1908-08-08', ['A dúvida acabou']), (None, ['#Em Le Mans e em Pau'])],
 'zakaria-goneim': [('1954-06-26', ['Em 1951 voltou a Saqqara', 'Em 26 de junho de 1954']), ('1934', ['Tirou o diploma']), ('1949', ['Em 1949 encontrou']), (None, ['Depois trabalhou mais de dez'])]}
# frase do parágrafo junto do mapa que explica o traçado: vira o texto da ficha da rota
ROTA = {'ahmed-hassanein': ['A linha é simplificada'], 'alonso-de-hojeda': ['A linha mostra'], 'auguste-mariette': ['A linha segue'], 'duarte-pacheco-pereira': ['A linha mostra'], 'odoric-of-pordenone': ['A linha mostra', 'A volta foi por terra'], 'ootah-egingwah-seegloo-ooqueah': ['A linha mostra', 'O ponto exato'], 'ralph-plaisted': ['A linha vermelha'], 'shoqan-walikhanov': ['A linha da caravana'], 'wally-herbert': ['A linha é simplificada']}
# fichas reescritas em 26/12 (a frase do perfil, fora do parágrafo, ficava sem sentido ou se repetia): os mesmos fatos do perfil; Siwa e Jalo, do AramcoWorld. Fontes em FONTES-V145.md
Q = lambda pt, en, es, fr: {'pt': pt, 'en': en, 'es': es, 'fr': fr}
_AW = lambda pt, en, es, fr: Q(f'Um dos lugares por onde Ali passou com Wallace entre dezembro de 1855 e fevereiro de 1862{pt}.', f'One of the places Ali travelled through with Wallace between December 1855 and February 1862{en}.', f'Uno de los lugares por donde Ali pasó con Wallace entre diciembre de 1855 y febrero de 1862{es}.', f'L’un des lieux où Ali passa avec Wallace entre décembre 1855 et février 1862{fr}.')
PROPRIO = {
 ('ahmed-hassanein', 1): Q('Oásis do Egito por onde a caravana passou antes de Jaghbub.', 'Oasis in Egypt that the caravan passed through before Jaghbub.', 'Oasis de Egipto por donde la caravana pasó antes de Jaghbub.', 'Oasis d’Égypte où la caravane passa avant Jaghbub.'),
 ('ahmed-hassanein', 2): Q('Oásis da Líbia, na rota das caravanas entre Jaghbub e Kufra.', 'Oasis in Libya, on the caravan route between Jaghbub and Kufra.', 'Oasis de Libia, en la ruta de las caravanas entre Jaghbub y Kufra.', 'Oasis de Libye, sur la route des caravanes entre Jaghbub et Koufra.'),
 ('ali-wallace', 2): _AW('', '', '', ''), ('ali-wallace', 3): _AW(', na ilha de Celebes', ', on the island of Celebes', ', en la isla de Célebes', ', sur l’île de Célèbes'),
 ('ali-wallace', 6): _AW('', '', '', ''), ('ali-wallace', 7): _AW(', na Nova Guiné', ', in New Guinea', ', en Nueva Guinea', ', en Nouvelle-Guinée'),
 ('annette-laming-emperaire', 0): Q('Nas pinturas daqui, ela olhava para a parede inteira, e não para um bicho de cada vez. Na tese de 1957, concluiu que as paredes eram composições pensadas.', 'With the paintings here she looked at the whole wall, not at one animal at a time. In her 1957 thesis she concluded that the walls were planned compositions.', 'En las pinturas de aquí miraba la pared entera, y no un animal cada vez. En su tesis de 1957 concluyó que las paredes eran composiciones pensadas.', 'Devant les peintures d’ici, elle regardait la paroi entière, et non un animal à la fois. Dans sa thèse de 1957, elle conclut que les parois étaient des compositions pensées.'),
 ('ida-pfeiffer', 1): Q('Pagou a viagem à Islândia com o dinheiro do primeiro livro, o diário da ida a Jerusalém.', 'She paid for her journey to Iceland with the money from her first book, the diary of her trip to Jerusalem.', 'Pagó el viaje a Islandia con el dinero de su primer libro, el diario de su ida a Jerusalén.', 'Elle paya son voyage en Islande avec l’argent de son premier livre, le journal de son voyage à Jérusalem.'),
 ('radhanath-sikdar', 2): Q('Os calculistas o conheciam só como Pico XV. Sikdar talvez nunca o tenha visto.', 'The computers knew it only as Peak XV. Sikdar may never have seen it.', 'Los calculistas lo conocían solo como Pico XV. Sikdar quizá nunca lo vio.', 'Les calculateurs ne le connaissaient que comme le pic XV. Sikdar ne l’a peut-être jamais vu.'),
 ('radhanath-sikdar', 3): Q('Era tido como a maior montanha do mundo antes da conta do Pico XV.', 'It was taken for the highest mountain in the world before Peak XV was calculated.', 'Se tenía por la montaña más alta del mundo antes del cálculo del Pico XV.', 'Il passait pour la plus haute montagne du monde avant le calcul du pic XV.'),
 ('wright-brothers', 1): Q('Nas dunas daqui, os irmãos fizeram mais de mil voos de planador. Em 17 de dezembro de 1903, foram quatro voos com motor. No primeiro, Orville ficou 12 segundos no ar.', 'On the dunes here the brothers made more than a thousand glider flights. On 17 December 1903 they made four powered flights. On the first, Orville stayed in the air for 12 seconds.', 'En las dunas de aquí, los hermanos hicieron más de mil vuelos en planeador. El 17 de diciembre de 1903 hicieron cuatro vuelos con motor. En el primero, Orville estuvo 12 segundos en el aire.', 'Sur les dunes d’ici, les frères firent plus de mille vols en planeur. Le 17 décembre 1903, ils firent quatre vols à moteur. Au premier, Orville resta 12 secondes en l’air.'),
 ('ahmed-hassanein', 'rota'): Q('De Sollum, no Mediterrâneo, a El Obeid, no Sudão, pelo que hoje é Egito, Líbia, Chade e Sudão. A linha é simplificada.', 'From Sollum, on the Mediterranean, to El Obeid, in Sudan, across what are now Egypt, Libya, Chad and Sudan. The line is simplified.', 'De Sollum, en el Mediterráneo, a El Obeid, en Sudán, por lo que hoy son Egipto, Libia, Chad y Sudán. La línea está simplificada.', 'De Sollum, sur la Méditerranée, à El Obeid, au Soudan, à travers l’Égypte, la Libye, le Tchad et le Soudan actuels. Le tracé est simplifié.'),
 ('shoqan-walikhanov', 'rota'): Q('Partiu com uma caravana de mercadores em 28 de junho de 1858, cruzou as montanhas e chegou a Kashgar em outubro. A linha é aproximada.', 'He left with a merchant caravan on 28 June 1858, crossed the mountains and reached Kashgar in October. The line is approximate.', 'Partió con una caravana de mercaderes el 28 de junio de 1858, cruzó las montañas y llegó a Kashgar en octubre. La línea es aproximada.', 'Il partit avec une caravane de marchands le 28 juin 1858, franchit les montagnes et atteignit Kachgar en octobre. Le tracé est approximatif.')}
def limpa(b): return re.sub(r' +([,.])', r'\1', re.sub(r'[ \t\r\n]+', ' ', html.unescape(re.sub('<[^>]+>', ' ', b)))).strip()
def frases(b): return re.split(r'(?<=[.!?])(?<!\b[A-HJ-Z]\.)(?<!\bDr\.)[\s\u00a0]+(?=[A-ZÀ-Ý“«¿¡0-9"‘’\'—(])', b)
def blocos(t): return [frases(limpa(b)) for b in re.findall(r"<(?:p\b[^>]*|li\b[^>]*|figcaption\b[^>]*)>(.*?)</(?:p|li|figcaption)>", t, re.S)]
def fatos(t): return [(limpa(a), limpa(b)) for a, b in re.findall(r"<div class='dw-fact-l'>(.*?)</div><div class='dw-fact-v'>(.*?)</div>", t, re.S)]
def perfis():
    B = os.path.join(AQ, '..', 'exploradores'); out = {}
    for f in sorted(glob.glob(B + '/lote-*/*.py')):
        m = re.search(r"['\"]?slug['\"]?\s*[:=]\s*['\"]([a-z0-9-]+)", open(f, encoding='utf8').read())
        if m and m[1] in T:
            sys.path.insert(0, os.path.dirname(f)); sp = importlib.util.spec_from_file_location('m_' + m[1].replace('-', '_'), f); md = importlib.util.module_from_spec(sp); sp.loader.exec_module(md); sys.path.pop(0); out[m[1]] = md.P
    assert set(out) == set(T); return out
def corpos():
    S = {}
    for f in glob.glob(os.path.join(RAIZ, 'ferramentas/exploradores/categorias/base*.json')):
        for i, e in json.load(open(f)).items(): S[i] = e['s']
    return {S.get(i, e['slug']): {l: e['L'][l]['corpo'] for l in e['L']} for i, e in json.load(open('/tmp/w/itens.json'))['exploradores'].items()}
def acha(C, s, ini, onde=None):
    B = {l: blocos(C[s][l]) for l in L}
    if ini[0] == '@':
        F = {l: fatos(C[s][l]) for l in L}; assert len({len(v) for v in F.values()}) == 1, s; k = [i for i, (a, b) in enumerate(F['pt']) if b.startswith(ini[1:])]; assert len(k) == 1, (s, ini)
        return {l: F[l][k[0]][0] + ('\u00a0: ' if l == 'fr' else ': ') + F[l][k[0]][1] + ('' if F[l][k[0]][1].endswith('.') else '.') for l in L}
    ini = ini.lstrip('#'); assert len({len(v) for v in B.values()}) == 1, s; k = [(i, j) for i, b in enumerate(B['pt']) for j, f in enumerate(b) if f.startswith(ini)]; assert k, (s, ini)
    i, j = k[0]; assert len({len(B[l][i]) for l in L}) == 1, (s, ini, 'frases desiguais', [B[l][i] for l in L]); return {l: B[l][i][j] for l in L}
if __name__ == '__main__':
    C = corpos(); P = perfis(); O = {}
    for s, v in T.items():
        n = P[s]['mapa']['spec']['pts']['pt']; assert len(n) == len(v), (s, len(n), len(v)); O[s] = {'pts': [], 'rota': None}
        for p, x in zip(n, v):
            fr = [acha(C, s, i) for i in x[1]]; tx = {l: ' '.join(f[l] for f in fr) for l in L}
            for l in L:
                if len(tx[l]) > 280: print('LONGO', s, p[2], l, len(tx[l]))
            tx = PROPRIO.get((s, len(O[s]['pts'])), tx); O[s]['pts'].append({'d': data(x[0]), 'x': tx, 'r': x[2] if len(x) > 2 else None})
        if (s, 'rota') in PROPRIO: O[s]['rota'] = PROPRIO[s, 'rota']
        elif s in ROTA: O[s]['rota'] = {l: ' '.join(acha(C, s, i)[l] for i in ROTA[s]) for l in L}
    json.dump(O, open(os.path.join(AQ, 'textos-v145.json'), 'w'), ensure_ascii=False, indent=0); print(len(O), 'mapas,', sum(len(v['pts']) for v in O.values()), 'pontos')
