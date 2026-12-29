"""Os 22 no mapa dos Grandes exploradores: nascimentos.json, fichas/fichas.json e fichas/vida.json. Só soma. Na raiz:
  python3 -B ferramentas/integra-perfis-2026-12-29/mapa_exploradores.py                 grava a proposta em saida/mapa-exploradores-22.json e confere
  ... mapa_exploradores.py aplicar [P|L|H|PH|PLH]     soma aos 3 arquivos de ferramentas/mapa-exploradores (depois: workflow "Mapa: exploradores")
  ... mapa_exploradores.py desfazer [letras]          tira só os destes lotes"""
import json, os, sys
import comum, mapas
from comum import LG
def L(*x): return dict(zip(LG, x))
def I(x): return L(*[x] * 4)
A = comum.R + '/ferramentas/mapa-exploradores'; ARQ = dict(nasc=A + '/nascimentos.json', fichas=A + '/fichas/fichas.json', vida=A + '/fichas/vida.json'); CONS = comum.DATA
NS = comum.nomes(comum.quais()); Ps = comum.carrega(NS); S = {n: Ps[n]['slug'] for n in NS}
def r(prec, pais, lon, lat, ponto, lugar, nota=None, frase=None): return dict(precisao=prec, pais=pais, lon=lon, lat=lat, ponto=ponto, lugar=L(*lugar), nota=L(*nota) if nota else None, frase=frase)
def pp(pt, en, es, fr): return (pt, en, es, fr)
SEM = pp('As fontes que lemos não dão a cidade.', 'The sources we read do not give the city.', 'Las fuentes que leímos no dan la ciudad.', 'Les sources que nous avons lues ne donnent pas la ville.')
N = {
 'morize': r('cidade', 'fr', 4.84, 47.02, 'geonames', pp('Beaune, França', 'Beaune, France', 'Beaune, Francia', 'Beaune, France')),
 'price': r('cidade', 'br', -53.81, -29.68, 'geonames', pp('Santa Maria, Rio Grande do Sul, Brasil', 'Santa Maria, Rio Grande do Sul, Brazil', 'Santa Maria, Rio Grande do Sul, Brasil', 'Santa Maria, Rio Grande do Sul, Brésil')),
 'walcott': r('cidade', 'us', -75.29, 43.11, 'geonames', pp('New York Mills, estado de Nova York, Estados Unidos', 'New York Mills, New York State, United States', 'New York Mills, estado de Nueva York, Estados Unidos', 'New York Mills, État de New York, États-Unis')),
 'brown': r('cidade', 'us', -95.69, 38.82, 'geonames', pp('Carbondale, Kansas, Estados Unidos', 'Carbondale, Kansas, United States', 'Carbondale, Kansas, Estados Unidos', 'Carbondale, Kansas, États-Unis')),
 'janssen': r('cidade', 'fr', 2.35, 48.86, 'geonames', pp('Paris, França', 'Paris, France', 'París, Francia', 'Paris, France')),
 'clack': r('cidade', 'gb', -2.24, 53.48, 'geonames', pp('Manchester, Inglaterra', 'Manchester, England', 'Mánchester, Inglaterra', 'Manchester, Angleterre')),
 'sullivan': r('cidade', 'us', -74.17, 40.92, 'geonames', pp('Paterson, Nova Jersey, Estados Unidos', 'Paterson, New Jersey, United States', 'Paterson, Nueva Jersey, Estados Unidos', 'Paterson, New Jersey, États-Unis')),
 'lambton': r('regiao', 'gb', -1.40, 54.30, 'regiao', pp('Crosby Grange, Yorkshire, Inglaterra', 'Crosby Grange, Yorkshire, England', 'Crosby Grange, Yorkshire, Inglaterra', 'Crosby Grange, Yorkshire, Angleterre'), pp('Fazenda no norte de Yorkshire: o ponto é aproximado.', 'A farm in north Yorkshire: the point is approximate.', 'Granja en el norte de Yorkshire: el punto es aproximado.', 'Une ferme du nord du Yorkshire : le point est approximatif.')),
 'angrita': r('disputado', 'np', 86.65, 27.83, 'aproximado', pp('Khumbu, Nepal', 'Khumbu, Nepal', 'Khumbu, Nepal', 'Khumbu, Népal'), pp('As fontes dão povoados vizinhos: Yillajung, Thame ou Thamo.', 'The sources give neighbouring villages: Yillajung, Thame or Thamo.', 'Las fuentes dan pueblos vecinos: Yillajung, Thame o Thamo.', 'Les sources donnent des villages voisins : Yillajung, Thame ou Thamo.'), pp('no Khumbu, no Nepal', 'in the Khumbu, Nepal', 'en el Khumbu, Nepal', 'dans le Khumbu, au Népal')),
 'yeda': r('cidade', 'br', -38.48, -12.97, 'geonames', pp('Salvador, Bahia, Brasil', 'Salvador, Bahia, Brazil', 'Salvador, Bahía, Brasil', 'Salvador, Bahia, Brésil')),
 'kimeu': r('cidade', 'ke', 37.62, -1.80, 'geonames', pp('Makueni, Quênia', 'Makueni, Kenya', 'Makueni, Kenia', 'Makueni, Kenya')),
 'maryleakey': r('cidade', 'gb', -0.13, 51.51, 'geonames', pp('Londres, Inglaterra', 'London, England', 'Londres, Inglaterra', 'Londres, Angleterre')),
 'parkinson': r('cidade', 'gb', -3.19, 55.95, 'geonames', pp('Edimburgo, Escócia', 'Edinburgh, Scotland', 'Edimburgo, Escocia', 'Édimbourg, Écosse')),
 'balugani': r('cidade', 'it', 11.34, 44.49, 'geonames', pp('Bolonha, Itália', 'Bologna, Italy', 'Bolonia, Italia', 'Bologne, Italie')),
 'zain': r('disputado', 'in', 85.14, 25.61, 'geonames', pp('Patna, Índia', 'Patna, India', 'Patna, India', 'Patna, Inde'), pp('Ele assinava como natural de Patna. Não há registro do nascimento.', 'He signed himself as a native of Patna. There is no record of his birth.', 'Firmaba como natural de Patna. No hay registro de su nacimiento.', 'Il signait comme natif de Patna. Il n’existe pas de trace de sa naissance.'), pp('provavelmente em Patna, na Índia', 'probably in Patna, India', 'probablemente en Patna, India', 'probablement à Patna, en Inde')),
 'govindoo': r('desconhecido', None, None, None, None, pp('Sul da Índia, onde trabalhou', 'Southern India, where he worked', 'Sur de la India, donde trabajó', 'Sud de l’Inde, où il travailla'), pp('Não se sabe onde nasceu. Falava telugo, língua do sul da Índia.', 'His birthplace is unknown. He spoke Telugu, a language of southern India.', 'No se sabe dónde nació. Hablaba telugu, lengua del sur de la India.', 'On ignore où il naquit. Il parlait télougou, langue du sud de l’Inde.')),
 'keiga': r('cidade', 'jp', 129.88, 32.75, 'geonames', pp('Nagasaki, Japão', 'Nagasaki, Japan', 'Nagasaki, Japón', 'Nagasaki, Japon')),
 'sakeouse': r('regiao', 'gl', -52.5, 68.8, 'regiao', pp('Sul da baía de Disko, Groenlândia', 'Southern Disko Bay, Greenland', 'Sur de la bahía de Disko, Groenlandia', 'Sud de la baie de Disko, Groenland'), pp('Só se conhece a região. O ponto é aproximado.', 'Only the region is known. The point is approximate.', 'Solo se conoce la región. El punto es aproximado.', 'On ne connaît que la région. Le point est approximatif.'), pp('no sul da baía de Disko, na Groenlândia', 'in southern Disko Bay, Greenland', 'en el sur de la bahía de Disko, Groenlandia', 'au sud de la baie de Disko, au Groenland')),
 'freire': r('desconhecido', None, None, None, None, pp('Lisboa, onde começou a trabalhar', 'Lisbon, where he began to work', 'Lisboa, donde empezó a trabajar', 'Lisbonne, où il commença à travailler'), pp('Não achamos o lugar do nascimento nas fontes abertas.', 'We did not find the place of birth in open sources.', 'No hallamos el lugar de nacimiento en fuentes abiertas.', 'Nous n’avons pas trouvé le lieu de naissance dans les sources ouvertes.')),
 'gould': r('cidade', 'gb', 1.42, 51.34, 'geonames', pp('Ramsgate, Inglaterra', 'Ramsgate, England', 'Ramsgate, Inglaterra', 'Ramsgate, Angleterre')),
 'breton': r('cidade', 'gb', -0.13, 51.51, 'geonames', pp('Londres, Inglaterra', 'London, England', 'Londres, Inglaterra', 'Londres, Angleterre')),
 'hopkins': r('pais', 'gb', None, None, None, pp('Inglaterra', 'England', 'Inglaterra', 'Angleterre'), SEM, pp('na Inglaterra', 'in England', 'en Inglaterra', 'en Angleterre'))}
# francês com país ou região: "à Beaune, en France"
N['lambton']['frase'] = pp('em Crosby Grange, em Yorkshire, na Inglaterra', 'at Crosby Grange, Yorkshire, England', 'en Crosby Grange, en Yorkshire, Inglaterra', 'à Crosby Grange, dans le Yorkshire, en Angleterre')
FEITA = {'govindoo': pp('Não se sabe onde nasceu.', 'His birthplace is unknown.', 'No se sabe dónde nació.', 'On ignore où il naquit.'), 'freire': pp('Lugar de nascimento não encontrado.', 'Birthplace not found.', 'Lugar de nacimiento no encontrado.', 'Lieu de naissance non trouvé.')}
PRE = {'pt': 'Nasceu ', 'en': 'Born ', 'es': 'Nació ', 'fr': 'Né'}
FR_, GB, US, BR, CA_, IN, KE, NP, ET, JP, ID, BB = (L(*x) for x in (('França', 'France', 'Francia', 'France'), ('Reino Unido', 'United Kingdom', 'Reino Unido', 'Royaume-Uni'), ('Estados Unidos', 'United States', 'Estados Unidos', 'États-Unis'), ('Brasil', 'Brazil', 'Brasil', 'Brésil'), ('Canadá', 'Canada', 'Canadá', 'Canada'), ('Índia', 'India', 'India', 'Inde'), ('Quênia', 'Kenya', 'Kenia', 'Kenya'), ('Nepal', 'Nepal', 'Nepal', 'Népal'), ('Etiópia', 'Ethiopia', 'Etiopía', 'Éthiopie'), ('Japão', 'Japan', 'Japón', 'Japon'), ('Indonésia', 'Indonesia', 'Indonesia', 'Indonésie'), ('Barbados', 'Barbados', 'Barbados', 'Barbade')))
def m(ano, lugar, pais, aprox=False): return dict(ano=ano, aprox=aprox, lugar=lugar, pais=pais)
DESC = L('desconhecida', 'unknown', 'desconocida', 'inconnue')
RIO = L('Rio de Janeiro', 'Rio de Janeiro', 'Río de Janeiro', 'Rio de Janeiro'); NAI = L('Nairóbi', 'Nairobi', 'Nairobi', 'Nairobi')
FI = {  # nascimento (número, texto ou (ano, aprox)), morte (None = vivo), grande feito (até 105 letras em português)
 'morize': (1860, m(1930, RIO, BR), L('Chefiou a comissão brasileira no eclipse de Sobral, em 1919', 'Led the Brazilian commission at the Sobral eclipse, in 1919', 'Dirigió la comisión brasileña en el eclipse de Sobral, en 1919', 'Dirigea la commission brésilienne lors de l’éclipse de Sobral, en 1919')),
 'price': (1905, m(1980, RIO, BR), L('Recolheu o Staurikosaurus e reuniu uma grande coleção de dinossauros do Brasil', 'Collected Staurikosaurus and gathered a great collection of Brazilian dinosaurs', 'Recogió el Staurikosaurus y reunió una gran colección de dinosaurios de Brasil', 'Recueillit le Staurikosaurus et réunit une grande collection de dinosaures du Brésil')),
 'walcott': (1850, m(1927, I('Washington'), US), L('Achou os fósseis de Burgess, no Canadá, em 1909', 'Found the Burgess Shale fossils, in Canada, in 1909', 'Halló los fósiles de Burgess, en Canadá, en 1909', 'Trouva les fossiles de Burgess, au Canada, en 1909')),
 'brown': (1873, m(1963, L('Nova York', 'New York', 'Nueva York', 'New York'), US), L('Escavou em 1902 os ossos que deram nome ao Tyrannosaurus rex', 'Dug up in 1902 the bones that gave Tyrannosaurus rex its name', 'Excavó en 1902 los huesos que dieron nombre al Tyrannosaurus rex', 'Fouilla en 1902 les os qui donnèrent son nom au Tyrannosaurus rex')),
 'janssen': (1824, m(1907, I('Meudon'), FR_), L('Mostrou, em 1868, como estudar as labaredas do Sol sem esperar um eclipse', 'Showed, in 1868, how to study the Sun’s flames without waiting for an eclipse', 'Mostró, en 1868, cómo estudiar las llamaradas del Sol sin esperar un eclipse', 'Montra, en 1868, comment étudier les flammes du Soleil sans attendre une éclipse')),
 'clack': (1947, m(2020, None, None), L('Achou na Groenlândia, em 1987, os esqueletos do Acanthostega, que tinha oito dedos', 'Found in Greenland, in 1987, the skeletons of Acanthostega, which had eight fingers', 'Halló en Groenlandia, en 1987, los esqueletos del Acanthostega, que tenía ocho dedos', 'Trouva au Groenland, en 1987, les squelettes de l’Acanthostega, qui avait huit doigts')),
 'sullivan': (1951, None, L('Primeira pessoa a ir ao espaço e ao ponto mais fundo do mar', 'First person to go to space and to the deepest point of the sea', 'Primera persona en ir al espacio y al punto más profundo del mar', 'Première personne à aller dans l’espace et au point le plus profond de la mer')),
 'lambton': ((1756, True), m(1823, I('Hinganghat'), IN), L('Começou em 1802 a grande triangulação da Índia', 'Began in 1802 the great triangulation of India', 'Empezó en 1802 la gran triangulación de la India', 'Commença en 1802 la grande triangulation de l’Inde')),
 'angrita': (1948, m(2020, L('Katmandu', 'Kathmandu', 'Katmandú', 'Katmandou'), NP), L('Subiu o Everest no inverno sem oxigênio engarrafado, em 1987', 'Climbed Everest in winter without bottled oxygen, in 1987', 'Subió el Everest en invierno sin oxígeno embotellado, en 1987', 'Gravit l’Everest en hiver sans oxygène en bouteille, en 1987')),
 'yeda': (1936, None, L('Mostrou o peso das línguas bantas no português do Brasil', 'Showed the weight of the Bantu languages in Brazilian Portuguese', 'Mostró el peso de las lenguas bantúes en el portugués de Brasil', 'Montra le poids des langues bantoues dans le portugais du Brésil')),
 'kimeu': ((1938, True), m(2022, NAI, KE), L('Achou o primeiro pedaço do menino de Turkana, em 1984', 'Found the first piece of the Turkana Boy, in 1984', 'Halló el primer trozo del niño de Turkana, en 1984', 'Trouva le premier morceau du garçon du Turkana, en 1984')),
 'maryleakey': (1913, m(1996, NAI, KE), L('Dirigiu as escavações de Olduvai e o estudo das pegadas de Laetoli', 'Directed the Olduvai excavations and the study of the Laetoli footprints', 'Dirigió las excavaciones de Olduvai y el estudio de las huellas de Laetoli', 'Dirigea les fouilles d’Olduvai et l’étude des empreintes de Laetoli')),
 'parkinson': ((1745, True), m(1771, L('No oceano Índico, a bordo do Endeavour', 'In the Indian Ocean, aboard the Endeavour', 'En el océano Índico, a bordo del Endeavour', 'Dans l’océan Indien, à bord de l’Endeavour'), None), L('Desenhou plantas, gente e praias do Pacífico na primeira viagem de Cook', 'Drew the plants, people and shores of the Pacific on Cook’s first voyage', 'Dibujó plantas, gente y playas del Pacífico en el primer viaje de Cook', 'Dessina plantes, gens et rivages du Pacifique lors du premier voyage de Cook')),
 'balugani': (1737, m(1771, I('Gondar'), ET, True), L('Desenhou a Etiópia e foi à nascente do Nilo Azul, em 1770', 'Drew Ethiopia and went to the source of the Blue Nile, in 1770', 'Dibujó Etiopía y fue a la fuente del Nilo Azul, en 1770', 'Dessina l’Éthiopie et alla à la source du Nil Bleu, en 1770')),
 'zain': (DESC, m(DESC, None, None), L('Principal artista do álbum Impey, 326 pinturas de história natural feitas em Calcutá', 'Leading artist of the Impey Album, 326 natural history paintings made in Calcutta', 'Principal artista del álbum Impey, 326 pinturas de historia natural hechas en Calcuta', 'Principal artiste de l’album Impey, 326 peintures d’histoire naturelle faites à Calcutta')),
 'govindoo': (DESC, m(DESC, None, None), L('Desenhou plantas do sul da Índia para Robert Wight, de cerca de 1845 a 1853', 'Drew the plants of southern India for Robert Wight, from about 1845 to 1853', 'Dibujó plantas del sur de la India para Robert Wight, de cerca de 1845 a 1853', 'Dessina les plantes du sud de l’Inde pour Robert Wight, de 1845 environ à 1853')),
 'keiga': (1786, m(1860, None, None, True), L('Fez mais de mil desenhos da história natural e da vida do Japão para Siebold', 'Made more than a thousand drawings of Japan’s natural history and daily life for Siebold', 'Hizo más de mil dibujos de la historia natural y la vida de Japón para Siebold', 'Fit plus de mille dessins de l’histoire naturelle et de la vie du Japon pour Siebold')),
 'sakeouse': (1797, m(1819, L('Edimburgo ou Leith', 'Edinburgh or Leith', 'Edimburgo o Leith', 'Édimbourg ou Leith'), GB), L('Abriu e desenhou o encontro da expedição de John Ross com os inughuit, em 1818', 'Opened and drew the meeting of John Ross’s expedition with the Inughuit, in 1818', 'Abrió y dibujó el encuentro de la expedición de John Ross con los inughuit, en 1818', 'Ouvrit et dessina la rencontre de l’expédition de John Ross avec les Inughuit, en 1818')),
 'freire': (1760, m(L('1844 ou 1847', '1844 or 1847', '1844 o 1847', '1844 ou 1847'), None, None), L('Desenhou a Amazônia na Viagem Filosófica, de 1783 a 1792', 'Drew the Amazon on the Philosophical Journey, from 1783 to 1792', 'Dibujó la Amazonia en el Viaje Filosófico, de 1783 a 1792', 'Dessina l’Amazonie lors du Voyage philosophique, de 1783 à 1792')),
 'gould': (1804, m(1841, L('Inglaterra', 'England', 'Inglaterra', 'Angleterre'), GB), L('Desenhou os tentilhões do livro do Beagle e mais de 600 pranchas de aves', 'Drew the finches of the Beagle book and more than 600 bird plates', 'Dibujó los pinzones del libro del Beagle y más de 600 láminas de aves', 'Dessina les pinsons du livre du Beagle et plus de 600 planches d’oiseaux')),
 'breton': (1849, m(1923, None, BB), L('Copiou em cores os murais de Chichén Itzá e de Teotihuacán', 'Copied in colour the murals of Chichén Itzá and Teotihuacan', 'Copió en color los murales de Chichén Itzá y de Teotihuacán', 'Copia en couleurs les peintures murales de Chichén Itzá et de Teotihuacán')),
 'hopkins': (1838, m(1919, L('Londres', 'London', 'Londres', 'Londres'), GB), L('Pintou de dentro da canoa os remadores do comércio de peles do Canadá', 'Painted from inside the canoe the paddlers of Canada’s fur trade', 'Pintó desde la canoa a los remeros del comercio de pieles de Canadá', 'Peignit depuis le canoë les pagayeurs de la traite des fourrures au Canada'))}
# lugares da vida: pontos de mapas.py em que a pessoa esteve, sem o de nascimento quando nele nada mais aconteceu (Price não esteve no Araripe nem na Paraíba segundo o perfil; Yeda, em Ouro Preto)
VI = {'morize': [0, 1, 2, 3, 4], 'price': [0, 1, 2], 'walcott': [1, 2, 3, 4], 'brown': [1, 2, 3, 4, 5], 'janssen': [0, 1, 2, 3, 4, 5], 'clack': [1, 2, 3, 4], 'sullivan': [1, 2, 3, 4], 'lambton': [0, 1, 3, 4, 5], 'angrita': [1, 2, 3, 4, 5], 'yeda': [1, 3, 4, 5],
      'kimeu': [1, 2, 3, 4, 5, 6], 'maryleakey': [0, 1, 2, 3, 4, 5], 'parkinson': [1, 2, 3, 4, 5], 'balugani': [1, 2, 3, 4], 'zain': [1], 'govindoo': [0], 'keiga': [0, 1, 2], 'sakeouse': [1, 2], 'freire': [0, 1, 2, 3, 4], 'gould': [1, 2, 3], 'breton': [0, 1, 2, 3, 4], 'hopkins': [0, 1, 2]}
EM = {'pt': 'em ', 'en': 'in ', 'es': 'en ', 'fr': ' à '}
def nb(o): return {l: (v.replace(' :', '\u00a0:').replace(' ;', '\u00a0;') if l == 'fr' else v) for l, v in o.items()} if isinstance(o, dict) and set(o) == set(LG) else o
def frase(n):
    if n in FEITA: return L(*FEITA[n])
    x = N[n]; f = Ps[n]['genero'] == 'f'; pre = dict(PRE, fr='Née' if f else 'Né')
    if x['frase']: return {l: pre[l] + (' ' if l == 'fr' else '') + x['frase'][i] + '.' for i, l in enumerate(LG)}
    return {l: pre[l] + EM[l] + x['lugar'][l] + '.' for l in LG}
def reg(n):
    x = N[n]; o = dict(slug=S[n], precisao=x['precisao'])
    if x['pais']: o['pais'] = x['pais']
    o.update(lon=x['lon'], lat=x['lat'])
    if x['ponto']: o['ponto'] = x['ponto']
    o.update(lugar=x['lugar'], frase=nb(frase(n)))
    if x['nota']: o['nota'] = nb(x['nota'])
    return o | dict(fonte=[dict(titulo='Perfil novo da WAS e FONTES.md, em ferramentas/' + os.path.basename(comum.ART if n in comum.LOTES['H'] else comum.PES), url='', diz=Ps[n]['fatos'][1]['pt'])], consulta=CONS, confirmacao='segunda' if n in ('price', 'angrita') else 'forte')
def ficha(n):
    a, mo, fe = FI[n]; a, ap = a if isinstance(a, tuple) else (a, False); f1, f2 = Ps[n]['fatos'][1]['pt'], Ps[n]['fatos'][2]['pt']
    if isinstance(a, int): assert str(a) in f1, (n, f1)
    if mo and isinstance(mo['ano'], int): assert str(mo['ano']) in f2, (n, f2)
    if not mo: assert f2.startswith('Viv'), n
    return dict(nasc_ano=a, nasc_aprox=ap, morte=mo, vivo=mo is None, feito=nb(fe))
def vida(n): pts = mapas.monta(n, Ps[n])['pts']; return [dict(lon=pts[i][0], lat=pts[i][1], nome=pts[i][2], data=pts[i][4], texto=pts[i][5]) for i in VI[n]]
NOVO = dict(nasc=[reg(n) for n in NS], fichas={S[n]: ficha(n) for n in NS}, vida={S[n]: vida(n) for n in NS})
for n in NS: assert len(FI[n][2]['pt']) <= 105, n
if __name__ == '__main__':
    modo = next((a for a in sys.argv[1:] if a in ('aplicar', 'desfazer')), ''); J = lambda p: json.load(open(p, encoding='utf-8')); X = {k: J(p) for k, p in ARQ.items()}; T = {k: open(p, encoding='utf-8').read() for k, p in ARQ.items()}
    novos = set(S.values()); X['nasc']['itens'] = [r_ for r_ in X['nasc']['itens'] if r_['slug'] not in novos]; [X[k].pop(s, None) for k in ('fichas', 'vida') for s in novos]
    if modo != 'desfazer': X['nasc']['itens'] = sorted(X['nasc']['itens'] + NOVO['nasc'], key=lambda q: q['slug']); X['fichas'] = dict(sorted({**X['fichas'], **NOVO['fichas']}.items())); X['vida'] = dict(sorted({**X['vida'], **NOVO['vida']}.items()))
    if isinstance(X['nasc'].get('n'), int): X['nasc']['n'] = len(X['nasc']['itens'])
    if modo:  # mesmo formato de cada arquivo: nascimentos com um registro por linha; os outros dois, recuo de 1
        ca = json.dumps({k: v for k, v in X['nasc'].items() if k != 'itens'}, ensure_ascii=False, separators=(',', ':'))[:-1]
        open(ARQ['nasc'], 'w', encoding='utf-8').write(ca + ',"itens":[\n' + ',\n'.join(json.dumps(q, ensure_ascii=False) for q in X['nasc']['itens']) + '\n]}' + ('\n' if T['nasc'].endswith('\n') else ''))
        for k in ('fichas', 'vida'): open(ARQ[k], 'w', encoding='utf-8').write(json.dumps(X[k], ensure_ascii=False, indent=1 if '\n' in T[k][:50] else None, separators=None if '\n' in T[k][:50] else (',', ':')) + ('\n' if T[k].endswith('\n') else ''))
    else: os.makedirs(comum.S, exist_ok=True); json.dump(NOVO, open(comum.S + '/mapa-exploradores-22.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(modo or 'proposta em saida/mapa-exploradores-22.json', '| registros', len(X['nasc']['itens']), '| fichas', len(X['fichas']), '| com lugares', len(X['vida']))
    os.chdir(comum.R); a = sys.argv; sys.argv = ['x']; sys.path.insert(0, 'ferramentas/mapa-exploradores')
    import gerar_exploradores as G2
    er = [e for e in G2.conferir(X['nasc']['itens']) if e[0] in novos]; print('conferência dos novos:', er or 'sem erro')
    print('\n'.join(q['frase']['fr'] + ' | ' + q['frase']['pt'] for q in NOVO['nasc']))
