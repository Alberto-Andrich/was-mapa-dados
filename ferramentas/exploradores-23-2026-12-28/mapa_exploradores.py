"""Os 23 no mapa dos Grandes exploradores: nascimentos.json, fichas/fichas.json e fichas/vida.json. Só soma.
  python3 -B ferramentas/exploradores-23-2026-12-28/mapa_exploradores.py            grava os 23 registros em saida/mapa-exploradores-23.json e confere
  ... mapa_exploradores.py aplicar [N|A|C|D|NACD]    soma aos 3 arquivos de ferramentas/mapa-exploradores (depois: workflow "Mapa: exploradores")
  ... mapa_exploradores.py desfazer [LOTES]          tira só os destes lotes"""
import json, os, sys
import comum, mapas
from ajustes import L, I
from comum import LG
A = comum.R + '/ferramentas/mapa-exploradores'; ARQ = dict(nasc=A + '/nascimentos.json', fichas=A + '/fichas/fichas.json', vida=A + '/fichas/vida.json'); CONS = '2026-12-28'
NS = comum.nomes(comum.quais()); Ps = comum.carrega(NS); S = {n: Ps[n]['slug'] for n in NS}
def r(prec, pais, lon, lat, ponto, lugar, nota=None, frase=None): return dict(precisao=prec, pais=pais, lon=lon, lat=lat, ponto=ponto, lugar=L(*lugar), nota=L(*nota) if nota else None, frase=frase)
APR = ('Aldeia pequena: o ponto é aproximado.', 'A small village: the point is approximate.', 'Aldea pequeña: el punto es aproximado.', 'Petit village : le point est approximatif.')
def pp(pt, en, es, fr): return (pt, en, es, fr)
N = {
 'haeckel': r('cidade', 'de', 13.06, 52.40, 'geonames', pp('Potsdam, Alemanha', 'Potsdam, Germany', 'Potsdam, Alemania', 'Potsdam, Allemagne')),
 'maclay': r('cidade', 'ru', 33.30, 58.40, 'aproximado', pp('Rojdestvenskoie, Novgorod, Rússia', 'Rozhdestvenskoye, Novgorod, Russia', 'Rozhdéstvenskoye, Nóvgorod, Rusia', 'Rojdestvenskoïe, Novgorod, Russie'), APR),
 'serpa': r('cidade', 'pt', -8.09, 41.07, 'geonames', pp('Cinfães, Portugal', 'Cinfães, Portugal', 'Cinfães, Portugal', 'Cinfães, Portugal')),
 'capelo': r('cidade', 'pt', -8.90, 38.57, 'geonames', pp('Palmela, Portugal', 'Palmela, Portugal', 'Palmela, Portugal', 'Palmela, Portugal')),
 'ivens': r('cidade', 'pt', -25.67, 37.74, 'geonames', pp('Ponta Delgada, Açores, Portugal', 'Ponta Delgada, Azores, Portugal', 'Ponta Delgada, Azores, Portugal', 'Ponta Delgada, Açores, Portugal')),
 'lacondamine': r('cidade', 'fr', 2.35, 48.86, 'geonames', pp('Paris, França', 'Paris, France', 'París, Francia', 'Paris, France')),
 'maupertuis': r('cidade', 'fr', -2.02, 48.65, 'geonames', pp('Saint-Malo, França', 'Saint-Malo, France', 'Saint-Malo, Francia', 'Saint-Malo, France')),
 'hooker': r('cidade', 'gb', 1.50, 52.34, 'geonames', pp('Halesworth, Inglaterra', 'Halesworth, England', 'Halesworth, Inglaterra', 'Halesworth, Angleterre')),
 'catonthompson': r('cidade', 'gb', -0.13, 51.51, 'geonames', pp('Londres, Inglaterra', 'London, England', 'Londres, Inglaterra', 'Londres, Angleterre')),
 'agassiz': r('cidade', 'ch', 7.08, 46.95, 'geonames', pp('Môtier, Suíça', 'Môtier, Switzerland', 'Môtier, Suiza', 'Môtier, Suisse')),
 'hartt': r('cidade', 'ca', -66.64, 45.96, 'geonames', pp('Fredericton, New Brunswick, Canadá', 'Fredericton, New Brunswick, Canada', 'Fredericton, Nuevo Brunswick, Canadá', 'Fredericton, Nouveau-Brunswick, Canada')),
 'muller': r('cidade', 'de', 11.09, 50.94, 'geonames', pp('Windischholzhausen, Turíngia, Alemanha', 'Windischholzhausen, Thuringia, Germany', 'Windischholzhausen, Turingia, Alemania', 'Windischholzhausen, Thuringe, Allemagne')),
 'chagas': r('cidade', 'br', -44.83, -20.70, 'geonames', pp('Fazenda perto de Oliveira, Minas Gerais, Brasil', 'Farm near Oliveira, Minas Gerais, Brazil', 'Hacienda cerca de Oliveira, Minas Gerais, Brasil', 'Ferme près d’Oliveira, Minas Gerais, Brésil')),
 'habeler': r('cidade', 'at', 11.86, 47.17, 'geonames', pp('Mayrhofen, Tirol, Áustria', 'Mayrhofen, Tyrol, Austria', 'Mayrhofen, Tirol, Austria', 'Mayrhofen, Tyrol, Autriche')),
 'kellas': r('cidade', 'gb', -2.10, 57.15, 'geonames', pp('Aberdeen, Escócia', 'Aberdeen, Scotland', 'Aberdeen, Escocia', 'Aberdeen, Écosse')),
 'roosevelt': r('pais', 'us', None, None, None, pp('Estados Unidos', 'United States', 'Estados Unidos', 'États-Unis'), pp('As fontes que lemos não dão a cidade.', 'The sources we read do not give the city.', 'Las fuentes que leímos no dan la ciudad.', 'Les sources que nous avons lues ne donnent pas la ville.'), ('nos Estados Unidos', 'in the United States', 'en Estados Unidos', 'aux États-Unis')),
 'meggers': r('cidade', 'us', -77.04, 38.90, 'geonames', pp('Washington, Estados Unidos', 'Washington, United States', 'Washington, Estados Unidos', 'Washington, États-Unis')),
 'uhle': r('cidade', 'de', 13.74, 51.05, 'geonames', pp('Dresden, Alemanha', 'Dresden, Germany', 'Dresde, Alemania', 'Dresde, Allemagne')),
 'kane': r('cidade', 'us', -75.16, 39.95, 'geonames', pp('Filadélfia, Estados Unidos', 'Philadelphia, United States', 'Filadelfia, Estados Unidos', 'Philadelphie, États-Unis')),
 'hayes': r('regiao', 'us', -75.75, 39.97, 'regiao', pp('Condado de Chester, Pensilvânia, Estados Unidos', 'Chester County, Pennsylvania, United States', 'Condado de Chester, Pensilvania, Estados Unidos', 'Comté de Chester, Pennsylvanie, États-Unis'), pp('Só se conhece o condado: o ponto fica no centro dele.', 'Only the county is known: the point is at its centre.', 'Solo se conoce el condado: el punto está en su centro.', 'On ne connaît que le comté : le point est en son centre.'), ('no condado de Chester, na Pensilvânia, Estados Unidos', 'in Chester County, Pennsylvania, United States', 'en el condado de Chester, Pensilvania, Estados Unidos', 'dans le comté de Chester, en Pennsylvanie, États-Unis')),
 'delong': r('cidade', 'us', -74.01, 40.71, 'geonames', pp('Nova York, Estados Unidos', 'New York, United States', 'Nueva York, Estados Unidos', 'New York, États-Unis')),
 'finney': r('cidade', 'us', -117.16, 32.72, 'geonames', pp('San Diego, Califórnia, Estados Unidos', 'San Diego, California, United States', 'San Diego, California, Estados Unidos', 'San Diego, Californie, États-Unis')),
 'bretz': r('cidade', 'us', -85.21, 42.93, 'geonames', pp('Saranac, Michigan, Estados Unidos', 'Saranac, Michigan, United States', 'Saranac, Míchigan, Estados Unidos', 'Saranac, Michigan, États-Unis'))}
N['chagas']['frase'] = ('numa fazenda perto de Oliveira, em Minas Gerais, Brasil', 'on a farm near Oliveira, Minas Gerais, Brazil', 'en una hacienda cerca de Oliveira, Minas Gerais, Brasil', 'dans une ferme près d’Oliveira, dans le Minas Gerais, au Brésil')
PRE = {'pt': 'Nasceu ', 'en': 'Born ', 'es': 'Nació ', 'fr': 'Né'}
DE, RU, PT, FR_, GB, US, BR, CH, PL, CU, CN = (L(*x) for x in (('Alemanha', 'Germany', 'Alemania', 'Allemagne'), ('Rússia', 'Russia', 'Rusia', 'Russie'), ('Portugal',) * 4, ('França', 'France', 'Francia', 'France'), ('Reino Unido', 'United Kingdom', 'Reino Unido', 'Royaume-Uni'), ('Estados Unidos', 'United States', 'Estados Unidos', 'États-Unis'), ('Brasil', 'Brazil', 'Brasil', 'Brésil'), ('Suíça', 'Switzerland', 'Suiza', 'Suisse'), ('Polônia', 'Poland', 'Polonia', 'Pologne'), ('Cuba',) * 4, ('China', 'China', 'China', 'Chine')))
def m(ano, lugar, pais, aprox=False): return dict(ano=ano, aprox=aprox, lugar=lugar, pais=pais)
RIO = L('Rio de Janeiro', 'Rio de Janeiro', 'Río de Janeiro', 'Rio de Janeiro'); LIS = L('Lisboa', 'Lisbon', 'Lisboa', 'Lisbonne')
FI = {  # ano de nascimento, morte (None = vivo), grande feito (até 105 letras em português)
 'haeckel': (1834, m(1919, L('Jena', 'Jena', 'Jena', 'Iéna'), DE), L('Descreveu milhares de radiolários e criou a palavra ecologia; foi também racista', 'Described thousands of radiolarians and coined the word ecology; he was also a racist', 'Describió miles de radiolarios y creó la palabra ecología; fue también racista', 'Décrivit des milliers de radiolaires et créa le mot écologie ; il fut aussi raciste')),
 'maclay': (1846, m(1888, L('São Petersburgo', 'St Petersburg', 'San Petersburgo', 'Saint-Pétersbourg'), RU), L('Viveu perto dos papuas da baía Astrolabe e contestou que fossem outra espécie', 'Lived near the Papuans of Astrolabe Bay and disputed that they were another species', 'Vivió cerca de los papúes de la bahía Astrolabe y rebatió que fueran otra especie', 'Vécut près des Papous de la baie de l’Astrolabe et contesta qu’ils fussent une autre espèce')),
 'serpa': (1846, m(1900, LIS, PT), L('Foi de Benguela a Durban, de 1877 a 1879', 'Went from Benguela to Durban, from 1877 to 1879', 'Fue de Benguela a Durban, de 1877 a 1879', 'Alla de Benguela à Durban, de 1877 à 1879')),
 'capelo': (1841, m(1917, LIS, PT), L('Estudou o rio Cuango e foi com Ivens de Angola a Moçambique, em 1884 e 1885', 'Studied the Cuango River and went with Ivens from Angola to Mozambique, in 1884 and 1885', 'Estudió el río Cuango y fue con Ivens de Angola a Mozambique, en 1884 y 1885', 'Étudia le Cuango et alla avec Ivens d’Angola au Mozambique, en 1884 et 1885')),
 'ivens': (1850, m(1898, L('Oeiras', 'Oeiras', 'Oeiras', 'Oeiras'), PT), L('Desenhou a travessia de Angola a Moçambique, feita com Capelo em 1884 e 1885', 'Drew the crossing from Angola to Mozambique, made with Capelo in 1884 and 1885', 'Dibujó la travesía de Angola a Mozambique, hecha con Capelo en 1884 y 1885', 'Dessina la traversée de l’Angola au Mozambique, faite avec Capelo en 1884 et 1885')),
 'lacondamine': (1701, m(1774, L('Paris', 'Paris', 'París', 'Paris'), FR_), L('Mediu o meridiano nos Andes e desceu o Amazonas em 1743', 'Measured the meridian in the Andes and went down the Amazon in 1743', 'Midió el meridiano en los Andes y bajó el Amazonas en 1743', 'Mesura le méridien dans les Andes et descendit l’Amazone en 1743')),
 'maupertuis': (1698, m(1759, L('Basileia', 'Basel', 'Basilea', 'Bâle'), CH), L('Chefiou a expedição que mediu um grau do meridiano na Lapônia, em 1736 e 1737', 'Led the expedition that measured a degree of the meridian in Lapland, in 1736 and 1737', 'Dirigió la expedición que midió un grado del meridiano en Laponia, en 1736 y 1737', 'Dirigea l’expédition qui mesura un degré du méridien en Laponie, en 1736 et 1737')),
 'hooker': (1817, m(1911, L('Sunningdale', 'Sunningdale', 'Sunningdale', 'Sunningdale'), GB), L('Estudou plantas da beira da Antártica ao Himalaia, com coletores Lepcha', 'Studied plants from the edge of Antarctica to the Himalaya, with Lepcha collectors', 'Estudió plantas del borde de la Antártida al Himalaya, con recolectores lepcha', 'Étudia les plantes du bord de l’Antarctique à l’Himalaya, avec des collecteurs lepcha')),
 'catonthompson': (1888, m(1985, I('Broadway'), GB), L('Confirmou em 1929, camada por camada, que o Grande Zimbábue é obra africana', 'Confirmed in 1929, layer by layer, that Great Zimbabwe is an African work', 'Confirmó en 1929, capa por capa, que el Gran Zimbabue es obra africana', 'Confirma en 1929, couche par couche, que le Grand Zimbabwe est une œuvre africaine')),
 'agassiz': (1807, m(1873, I('Cambridge, Massachusetts'), US), L('Tornou conhecida a ideia da era do gelo; foi também um racista declarado', 'Made the idea of the ice age known; he was also an avowed racist', 'Dio a conocer la idea de la edad de hielo; fue también un racista declarado', 'Fit connaître l’idée de l’âge de glace ; il fut aussi un raciste déclaré')),
 'hartt': (1840, m(1878, RIO, BR), L('Mostrou que a geleira que Agassiz via na Amazônia não existiu', 'Showed that the glacier Agassiz saw in the Amazon never existed', 'Mostró que el glaciar que Agassiz veía en la Amazonia no existió', 'Montra que le glacier qu’Agassiz voyait en Amazonie n’a pas existé')),
 'muller': (1822, m(1897, I('Blumenau'), BR), L('Testou as ideias de Darwin no litoral de Santa Catarina e lhes deu provas', 'Tested Darwin’s ideas on the coast of Santa Catarina and gave them evidence', 'Probó las ideas de Darwin en la costa de Santa Catarina y les dio pruebas', 'Mit à l’épreuve les idées de Darwin sur la côte du Santa Catarina et leur apporta des preuves')),
 'chagas': (1879, m(1934, RIO, BR), L('Descobriu, no sertão de Minas, uma doença, o seu parasita e o inseto que a transmite', 'Discovered, in the backlands of Minas, a disease, its parasite and the insect that spreads it', 'Descubrió, en el interior de Minas, una enfermedad, su parásito y el insecto que la transmite', 'Découvrit, dans l’intérieur du Minas, une maladie, son parasite et l’insecte qui la transmet')),
 'habeler': (1942, None, L('Chegou ao cume do Everest em 1978, com Messner, sem oxigênio engarrafado', 'Reached the summit of Everest in 1978, with Messner, without bottled oxygen', 'Llegó a la cumbre del Everest en 1978, con Messner, sin oxígeno embotellado', 'Atteignit le sommet de l’Everest en 1978, avec Messner, sans oxygène en bouteille')),
 'kellas': (1868, m(1921, L('Perto de Kampa Dzong, Tibete', 'Near Kampa Dzong, Tibet', 'Cerca de Kampa Dzong, Tíbet', 'Près de Kampa Dzong, Tibet'), CN), L('Previu, em 1920, que uma pessoa podia chegar ao cume do Everest', 'Predicted, in 1920, that a person could reach the summit of Everest', 'Previó, en 1920, que una persona podía llegar a la cumbre del Everest', 'Prédit, en 1920, qu’on pouvait atteindre le sommet de l’Everest')),
 'roosevelt': (1946, None, L('Datou, na Pedra Pintada, gente que vivia da floresta amazônica no fim da era do gelo', 'Dated, at Pedra Pintada, people who lived off the Amazon forest at the end of the ice age', 'Dató, en Pedra Pintada, gente que vivía de la selva amazónica al final de la era del hielo', 'Data, à Pedra Pintada, des gens qui vivaient de la forêt amazonienne à la fin de l’âge glaciaire')),
 'meggers': (1921, m(2012, None, None), L('Fez, com Clifford Evans, a primeira cronologia da foz do Amazonas', 'Drew up, with Clifford Evans, the first chronology of the mouth of the Amazon', 'Hizo, con Clifford Evans, la primera cronología de la desembocadura del Amazonas', 'Établit, avec Clifford Evans, la première chronologie de l’embouchure de l’Amazone')),
 'uhle': (1856, m(1944, L('Loben, hoje Lubliniec', 'Loben, now Lubliniec', 'Loben, hoy Lubliniec', 'Loben, aujourd’hui Lubliniec'), PL), L('Montou a primeira cronologia do Peru antes dos incas', 'Built the first chronology of Peru before the Incas', 'Montó la primera cronología del Perú antes de los incas', 'Établit la première chronologie du Pérou avant les Incas')),
 'kane': (1820, m(1857, L('Havana', 'Havana', 'La Habana', 'La Havane'), CU), L('Abriu para os americanos o caminho do estreito de Smith rumo ao norte', 'Opened for the Americans the way north through Smith Sound', 'Abrió para los estadounidenses el camino del estrecho de Smith hacia el norte', 'Ouvrit aux Américains la voie du détroit de Smith vers le nord')),
 'hayes': (1832, m(1881, L('Nova York', 'New York', 'Nueva York', 'New York'), US), L('Buscou o mar aberto do polo numa expedição própria, de 1860 a 1861', 'Sought the open polar sea on his own expedition, from 1860 to 1861', 'Buscó el mar abierto del polo en una expedición propia, de 1860 a 1861', 'Chercha la mer libre du pôle lors de sa propre expédition, de 1860 à 1861')),
 'delong': (1844, m(1881, L('Delta do Lena, Sibéria', 'Lena Delta, Siberia', 'Delta del Lena, Siberia', 'Delta de la Léna, Sibérie'), RU), L('Comandou a deriva do Jeannette, de 1879 a 1881', 'Commanded the drift of the Jeannette, from 1879 to 1881', 'Comandó la deriva del Jeannette, de 1879 a 1881', 'Commanda la dérive de la Jeannette, de 1879 à 1881')),
 'finney': (1933, m(2017, I('Honolulu'), US), L('Ajudou a criar a canoa Hōkūleʻa e foi nela de Maui ao Taiti, em 1976', 'Helped to create the canoe Hōkūleʻa and sailed in her from Maui to Tahiti, in 1976', 'Ayudó a crear la canoa Hōkūleʻa y fue en ella de Maui a Tahití, en 1976', 'Aida à créer la pirogue Hōkūleʻa et alla à son bord de Maui à Tahiti, en 1976')),
 'bretz': (1882, m(1981, I('Homewood, Illinois'), US), L('Mostrou que enchentes gigantescas esculpiram o leste do estado de Washington', 'Showed that gigantic floods carved the east of Washington State', 'Mostró que inundaciones gigantescas esculpieron el este del estado de Washington', 'Montra que des crues gigantesques sculptèrent l’est de l’État de Washington'))}
# lugares da vida: até 6 pontos do mapa do perfil (mapas.py), sem repetir o lugar de nascimento nem lugar em que a pessoa não esteve
VI = {'haeckel': [0, 1, 2, 4, 5, 6], 'maclay': [0, 1, 2, 3, 4, 5], 'serpa': [0, 1, 2, 3, 5, 6], 'capelo': [0, 1, 3, 4, 7], 'ivens': [0, 1, 4, 5, 7], 'lacondamine': [0, 1, 2, 3, 5, 6], 'maupertuis': [0, 1, 3, 4], 'hooker': [1, 2, 3, 4], 'catonthompson': [0, 1, 2, 3, 4, 5],
      'agassiz': [0, 1, 3, 4, 5, 6], 'hartt': [0, 1, 3, 4, 5], 'muller': [0, 1, 2, 3], 'chagas': [1, 2, 3, 4], 'habeler': [1, 2, 3, 4, 5, 6], 'kellas': [1, 2, 3, 4, 5], 'roosevelt': [0, 1, 2, 3], 'meggers': [1, 2, 3, 4], 'uhle': [0, 1, 2, 4, 5, 6],
      'kane': [0, 1, 2, 4, 5], 'hayes': [1, 2, 3], 'delong': [0, 1, 2, 3, 4, 5], 'finney': [0, 1, 2, 4, 5, 6], 'bretz': [0, 1, 2]}
EM = {'pt': 'em ', 'en': 'in ', 'es': 'en ', 'fr': ' à '}
def nb(o): return {l: (v.replace(' :', '\u00a0:').replace(' ;', '\u00a0;') if l == 'fr' else v) for l, v in o.items()} if isinstance(o, dict) and set(o) == set(LG) else o
def frase(n):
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
    return o | dict(fonte=[dict(titulo=f"Perfil novo da WAS e LEITURA.md, em ferramentas/{comum.CFG['pastas'][n]}", url='', diz=Ps[n]['fatos'][1]['pt'])], consulta=CONS, confirmacao='forte')
def ficha(n): a, mo, fe = FI[n]; assert str(a) in Ps[n]['fatos'][1]['pt'] and (mo is None or str(mo['ano']) in Ps[n]['fatos'][2]['pt']), n; return dict(nasc_ano=a, nasc_aprox=False, morte=mo, vivo=mo is None, feito=nb(fe))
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
    else: os.makedirs(comum.S, exist_ok=True); json.dump(NOVO, open(comum.S + '/mapa-exploradores-23.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(modo or 'proposta em saida/mapa-exploradores-23.json', '| registros', len(X['nasc']['itens']), '| fichas', len(X['fichas']), '| com lugares', len(X['vida']))
    os.chdir(comum.R); a = sys.argv; sys.argv = ['x']; sys.path.insert(0, 'ferramentas/mapa-exploradores')
    import gerar_exploradores as G2
    er = [e for e in G2.conferir(X['nasc']['itens']) if e[0] in novos]; print('conferência dos novos:', er or 'sem erro')
    print('\n'.join(q['frase']['fr'] + ' | ' + q['frase']['pt'] for q in NOVO['nasc']))
