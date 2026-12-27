"""Releitura de segurança dos 11 guias do México (26/12/2026). Monta ferramentas/cms/fila/seguranca-mexico-2026-12-26.json. Nada é gravado no site.
Texto de partida: o mais novo de cada guia, pelo ../avisos-2026-12-26/base.py (cópias do cms-gravar e das galerias + filas gravadas depois).
Uso: python3 -B monta.py [cópia .json.gz do gravar.py em teste]   (com a cópia, refaz a fila sobre o texto real do CMS)
Fontes e datas de cada frase: fontes.csv. Teste: python3 -B testes.py"""
import json, os, re, sys, tempfile
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
sys.path.insert(0, R + '/ferramentas/releitura-guias/avisos-2026-12-26'); import base as B
N = '\u00a0'; LS = B.LS; NOME = 'seguranca-mexico-2026-12-26'
GUIAS = ['pico-de-orizaba', 'palenque', 'barranca-del-cobre', 'teotihuacan', 'iztaccihuatl-popocatepetl', 'mariposa-monarca', 'laguna-san-ignacio']  # os que mudam
SEM_MUDANCA = ['sac-actun', 'monte-alban-oaxaca', 'chichen-itza-and-yucatan-cenotes', 'sotano-de-las-golondrinas']
US, UK, UR, CA = 'https://travel.state.gov/en/international-travel/travel-advisories/mexico.html', 'https://www.gov.uk/foreign-travel-advice/mexico', 'https://www.gov.uk/foreign-travel-advice/mexico/regional-risks', 'https://travel.gc.ca/destinations/mexico'
UNO = 'https://www.unotv.com/estados/puebla/excursion-en-el-pico-de-orizaba-termina-con-dos-mujeres-heridas-asi-fue-su-rescate-en-puebla/'
NM = 'https://www.nmas.com.mx/puebla/seguridad/accidentes/mujer-alpinista-rescatada-con-fractura-pico-de-orizaba-volcan-citlaltepetl-puebla/'
link = lambda u, t: f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a></p>'
FONTE = {  # título de cada fonte nas 4 línguas
 US: ['Departamento de Estado dos EUA: México, níveis por estado (29/05/2026), consultado em 26/12/2026', 'U.S. Department of State: Mexico, levels by state (29/05/2026), checked on 26/12/2026', 'Departamento de Estado de EE. UU.: México, niveles por estado (29/05/2026), consultado el 26/12/2026', 'Département d’État des États-Unis : Mexique, niveaux par État (29/05/2026), consulté le 26/12/2026'],
 UK: ['Governo do Reino Unido: áreas desaconselhadas no México (24/11/2026), consultado em 26/12/2026', 'UK Government: areas advised against in Mexico (24/11/2026), checked on 26/12/2026', 'Gobierno del Reino Unido: zonas desaconsejadas en México (24/11/2026), consultado el 26/12/2026', 'Gouvernement du Royaume-Uni : zones déconseillées au Mexique (24/11/2026), consulté le 26/12/2026'],
 UR: ['Governo do Reino Unido: riscos por região no México (24/11/2026), consultado em 26/12/2026', 'UK Government: regional risks in Mexico (24/11/2026), checked on 26/12/2026', 'Gobierno del Reino Unido: riesgos por región en México (24/11/2026), consultado el 26/12/2026', 'Gouvernement du Royaume-Uni : risques par région au Mexique (24/11/2026), consulté le 26/12/2026'],
 CA: ['Governo do Canadá: México, avisos por região (03/12/2026), consultado em 26/12/2026', 'Government of Canada: Mexico, regional advisories (03/12/2026), checked on 26/12/2026', 'Gobierno de Canadá: México, avisos por región (03/12/2026), consultado el 26/12/2026', 'Gouvernement du Canada : Mexique, avis par région (03/12/2026), consulté le 26/12/2026'],
 UNO: ['Uno TV (imprensa): duas montanhistas resgatadas na face sul (23/11/2026)', 'Uno TV (press): two climbers rescued on the south face (23/11/2026)', 'Uno TV (prensa): dos montañistas rescatadas en la cara sur (23/11/2026)', 'Uno TV (presse) : deux alpinistes secourues sur la face sud (23/11/2026)'],
 NM: ['N+ (imprensa): resgate de 20 de dezembro e conselhos a montanhistas (21/12/2026)', 'N+ (press): the 20 December rescue and advice for climbers (21/12/2026)', 'N+ (prensa): rescate del 20 de diciembre y consejos a montañistas (21/12/2026)', 'N+ (presse) : le secours du 20 décembre et des conseils aux alpinistes (21/12/2026)'],
}
# guia: (fontes novas, endereço da fonte que hoje abre a lista ou antes da qual elas entram)
LISTA = {'pico-de-orizaba': [US, UR, UNO, NM], 'palenque': [CA], 'barranca-del-cobre': [US, UR, CA], 'teotihuacan': [UR], 'iztaccihuatl-popocatepetl': [US, UR], 'mariposa-monarca': [US, UR], 'laguna-san-ignacio': [US, UK]}
DEPOIS_DE = {'palenque': 'https://www.gov.uk/foreign-travel-advice/mexico/warnings-and-insurance', 'teotihuacan': 'https://www.gov.uk/foreign-travel-advice/mexico/warnings-and-insurance'}
EDOMEX = [  # Estado do México: mesma informação em três guias
 'No Estado do México, pede cuidado nas viagens: relata assalto à mão armada no transporte público e roubo de veículos na estrada',
 'In the State of Mexico it asks travellers to take care: it reports armed robbery on public transport and vehicle theft on the highway',
 'En el Estado de México pide cuidado al viajar: informa de asaltos a mano armada en el transporte público y robo de vehículos en la carretera',
 'Dans l’État de Mexico, il demande de la prudence en voyage : il signale des vols à main armée dans les transports publics et des vols de véhicules sur la route']
T = {}  # T[guia] = [pt, en, es, fr], cada um lista de (antes, depois)
T['pico-de-orizaba'] = [
 [('por crime e grupos armados (29 de maio de 2026). O Reino Unido não desaconselha nenhum dos dois estados (24 de novembro de 2026).',
   'por terrorismo e crime, e não deixam seus funcionários ir de uma cidade a outra depois de escurecer (29 de maio de 2026). O Reino Unido não desaconselha nenhum dos dois estados, mas pede muita cautela em Veracruz: relata mais incidentes de segurança e bloqueios ilegais frequentes nas estradas (24 de novembro de 2026).'),
  ('registre a subida com o operador ou com o socorro de montanha local.',
   'registre a subida com o operador ou com o socorro de montanha local. Deixe com essa pessoa a rota e a hora de volta, e baixe o mapa no celular, sem depender do sinal. O socorro pode demorar: leve agasalho para uma espera longa. A imprensa mexicana noticiou dois acidentes recentes. Em novembro de 2026, duas montanhistas caíram na face sul, a uns 5.300 m. Em 20 de dezembro, outra se feriu acima de 5.000 m e teve sinais de hipotermia, e o resgate levou mais de oito horas.')],
 [('because of crime and armed groups (29 May 2026). The United Kingdom does not advise against either state (24 November 2026).',
   'because of terrorism and crime, and does not let its staff travel between cities after dark (29 May 2026). The United Kingdom does not advise against either state, but asks for great caution in Veracruz: it reports more security incidents and frequent illegal roadblocks (24 November 2026).'),
  ('register your climb with your operator or the local mountain rescue.',
   'register your climb with your operator or the local mountain rescue. Leave your route and return time with that person, and download the map to your phone, so as not to depend on a signal. Help can take a long time: carry warm clothes for a long wait. The Mexican press reported two recent accidents. In November 2026 two climbers fell on the south face, at about 5,300 m. On 20 December another was hurt above 5,000 m and showed signs of hypothermia, and the rescue took more than eight hours.')],
 [('por delincuencia y grupos armados (29 de mayo de 2026). El Reino Unido no desaconseja ninguno de los dos estados (24 de noviembre de 2026).',
   'por terrorismo y delincuencia, y no deja que sus funcionarios vayan de una ciudad a otra después de anochecer (29 de mayo de 2026). El Reino Unido no desaconseja ninguno de los dos estados, pero pide mucha cautela en Veracruz: informa de más incidentes de seguridad y de bloqueos ilegales frecuentes en las carreteras (24 de noviembre de 2026).'),
  ('registra el ascenso con tu operador o con el rescate de montaña local.',
   'registra el ascenso con tu operador o con el rescate de montaña local. Deja a esa persona la ruta y la hora de regreso, y descarga el mapa en el celular, para no depender de la señal. El rescate puede tardar: lleva abrigo para una espera larga. La prensa mexicana informó de dos accidentes recientes. En noviembre de 2026, dos montañistas cayeron en la cara sur, a unos 5.300 m. El 20 de diciembre, otra se lesionó por encima de los 5.000 m y tuvo signos de hipotermia, y el rescate tardó más de ocho horas.')],
 [('à cause de la criminalité et de groupes armés (29 mai 2026). Le Royaume-Uni ne déconseille aucun des deux États (24 novembre 2026).',
   'à cause du terrorisme et de la criminalité, et ne laissent pas leurs agents aller d’une ville à l’autre après la tombée de la nuit (29 mai 2026). Le Royaume-Uni ne déconseille aucun des deux États, mais demande une grande prudence dans le Veracruz : il signale davantage d’incidents de sécurité et des barrages illégaux fréquents sur les routes (24 novembre 2026).'),
  ('déclarez votre ascension à votre opérateur ou au secours en montagne local.',
   f'déclarez votre ascension à votre opérateur ou au secours en montagne local. Laissez à cette personne l’itinéraire et l’heure de retour, et téléchargez la carte sur le téléphone pour ne pas dépendre du réseau. Les secours peuvent tarder : emportez des vêtements chauds pour une longue attente. La presse mexicaine a signalé deux accidents récents. En novembre 2026, deux alpinistes sont tombées sur la face sud, à environ 5{N}300{N}m. Le 20 décembre, une autre s’est blessée au-dessus de 5{N}000{N}m et a montré des signes d’hypothermie, et le secours a pris plus de huit heures.')]]
LI = '</li><li class="ds-li">'
T['palenque'] = [
 [('É o caminho mais simples.', 'É o caminho mais simples. Escolha um horário de dia: os Estados Unidos não deixam seus funcionários ir de uma cidade a outra depois de escurecer (29 de maio de 2026). Por ali também há bloqueios ilegais nas estradas: leia a parte de Segurança.'),
  ('por disputa entre grupos criminosos.', 'por disputa entre grupos criminosos.' + LI + 'Villahermosa fica em outro estado, Tabasco. Os Estados Unidos o põem no nível 2, cautela maior, por terrorismo e crime (29 de maio de 2026). O Reino Unido não o desaconselha, mas pede muita cautela: relata mais incidentes de segurança e bloqueios ilegais frequentes nas estradas (24 de novembro de 2026). O Canadá pede para evitar viagem não essencial a Chiapas, mas abre exceção, entre outras, para a cidade e as ruínas de Palenque e para a rodovia 186 até elas (3 de dezembro de 2026). Viaje de dia e leia o aviso do seu governo antes de ir.')],
 [('It is the simplest way.', 'It is the simplest way. Choose a daytime departure: the United States does not let its staff travel between cities after dark (29 May 2026). There are illegal roadblocks on this side too: read the Safety section.'),
  ('where criminal groups are fighting.', 'where criminal groups are fighting.' + LI + 'Villahermosa is in another state, Tabasco. The United States puts it at level 2, increased caution, for terrorism and crime (29 May 2026). The United Kingdom does not advise against it, but asks for great caution: it reports more security incidents and frequent illegal roadblocks (24 November 2026). Canada says to avoid non-essential travel to Chiapas, but makes exceptions, among them the town and ruins of Palenque and Highway 186 to reach them (3 December 2026). Travel by day and read your government’s advice before you go.')],
 [('Es el camino más sencillo.', 'Es el camino más sencillo. Elige un horario de día: Estados Unidos no deja que sus funcionarios vayan de una ciudad a otra después de anochecer (29 de mayo de 2026). Por ahí también hay bloqueos ilegales en las carreteras: lee la parte de Seguridad.'),
  ('donde pelean grupos criminales.', 'donde pelean grupos criminales.' + LI + 'Villahermosa está en otro estado, Tabasco. Estados Unidos lo pone en el nivel 2, mayor precaución, por terrorismo y delincuencia (29 de mayo de 2026). El Reino Unido no lo desaconseja, pero pide mucha cautela: informa de más incidentes de seguridad y de bloqueos ilegales frecuentes en las carreteras (24 de noviembre de 2026). Canadá pide evitar los viajes no esenciales a Chiapas, pero hace excepción, entre otras, con la ciudad y las ruinas de Palenque y con la carretera 186 para llegar a ellas (3 de diciembre de 2026). Viaja de día y lee el aviso de tu gobierno antes de ir.')],
 [('C’est le plus simple.', 'C’est le plus simple. Choisissez un départ de jour : les États-Unis ne laissent pas leurs agents aller d’une ville à l’autre après la tombée de la nuit (29 mai 2026). De ce côté aussi, il y a des barrages illégaux sur les routes : lisez la partie Sécurité.'),
  ('que se disputent des groupes criminels.', 'que se disputent des groupes criminels.' + LI + 'Villahermosa est dans un autre État, le Tabasco. Les États-Unis le placent au niveau 2, prudence accrue, pour terrorisme et criminalité (29 mai 2026). Le Royaume-Uni ne le déconseille pas, mais demande une grande prudence : il signale davantage d’incidents de sécurité et des barrages illégaux fréquents sur les routes (24 novembre 2026). Le Canada demande d’éviter tout voyage non essentiel au Chiapas, mais fait exception, entre autres, pour la ville et les ruines de Palenque et pour la route 186 qui y mène (3 décembre 2026). Voyagez de jour et lisez l’avis de votre gouvernement avant de partir.')]]
T['barranca-del-cobre'] = [
 [('Urique, Batopilas e Basaseachi ficam de fora. Se puder, espere.', 'Urique, Batopilas e Basaseachi ficam de fora. O Canadá só abre exceção para a cidade de Chihuahua (03/12/2026). Se puder, espere.'),
  ('Urique, Batopilas e Basaseachi não estão entre as exceções. Se for,', 'Urique, Batopilas e Basaseachi não estão entre as exceções. O Canadá é mais rígido que o Reino Unido: pede para evitar viagem não essencial a todo o estado, e a única exceção é a cidade de Chihuahua (3 de dezembro de 2026). A página canadense não cita o trem nem Creel. Como Creel e parte da linha ficam no estado, a WAS entende que o aviso vale também ali. No cânion, o Reino Unido pede para não andar sozinho, não sair da trilha turística e terminar tudo com luz do dia (24 de novembro de 2026). Se for,')],
 [('Urique, Batopilas and Basaseachi are not among them. If you can, wait.', 'Urique, Batopilas and Basaseachi are not among them. Canada makes an exception only for Chihuahua city (3 December 2026). If you can, wait.'),
  ('Urique, Batopilas and Basaseachi are not among the exceptions. If you go,', 'Urique, Batopilas and Basaseachi are not among the exceptions. Canada is stricter than the United Kingdom: it says to avoid non-essential travel to the whole state, and the only exception is Chihuahua city (3 December 2026). The Canadian page does not mention the train or Creel. As Creel and part of the line are in the state, WAS takes the advice to apply there too. In the canyon, the United Kingdom asks visitors not to walk alone, not to leave the tourist trail and to finish everything in daylight (24 November 2026). If you go,')],
 [('Urique, Batopilas y Basaseachi quedan fuera. Si puedes, espera.', 'Urique, Batopilas y Basaseachi quedan fuera. Canadá solo hace excepción con la ciudad de Chihuahua (03/12/2026). Si puedes, espera.'),
  ('Urique, Batopilas y Basaseachi no están entre las excepciones. Si vas,', 'Urique, Batopilas y Basaseachi no están entre las excepciones. Canadá es más estricto que el Reino Unido: pide evitar los viajes no esenciales a todo el estado, y la única excepción es la ciudad de Chihuahua (3 de diciembre de 2026). La página canadiense no menciona el tren ni Creel. Como Creel y parte de la línea están en el estado, la WAS entiende que el aviso vale también allí. En el cañón, el Reino Unido pide no caminar solo, no salir del sendero turístico y terminar todo con luz de día (24 de noviembre de 2026). Si vas,')],
 [('Urique, Batopilas et Basaseachi n’en font pas partie. Si vous le pouvez, attendez.', 'Urique, Batopilas et Basaseachi n’en font pas partie. Le Canada ne fait exception que pour la ville de Chihuahua (03/12/2026). Si vous le pouvez, attendez.'),
  ('Urique, Batopilas et Basaseachi ne font pas partie des exceptions. Si vous y allez,', 'Urique, Batopilas et Basaseachi ne font pas partie des exceptions. Le Canada est plus strict que le Royaume-Uni : il demande d’éviter tout voyage non essentiel dans tout l’État, et la seule exception est la ville de Chihuahua (3 décembre 2026). La page canadienne ne mentionne ni le train ni Creel. Comme Creel et une partie de la ligne se trouvent dans l’État, la WAS considère que l’avis s’y applique aussi. Dans le canyon, le Royaume-Uni demande de ne pas marcher seul, de ne pas quitter le sentier touristique et de tout finir de jour (24 novembre 2026). Si vous y allez,')]]
T['teotihuacan'] = [
 [('mas não esse estado nem a capital (24 de novembro de 2026).', f'mas não esse estado nem a capital. {EDOMEX[0]} (24 de novembro de 2026). Vá e volte de dia e leia o aviso do seu governo antes de ir.')],
 [('but not this state or the capital (24 November 2026).', f'but not this state or the capital. {EDOMEX[1]} (24 November 2026). Go and come back by day, and read your government’s advice before you go.')],
 [('pero no ese estado ni la capital (24 de noviembre de 2026).', f'pero no ese estado ni la capital. {EDOMEX[2]} (24 de noviembre de 2026). Ve y vuelve de día, y lee el aviso de tu gobierno antes de ir.')],
 [('mais ni cet État ni la capitale (24 novembre 2026).', f'mais ni cet État ni la capitale. {EDOMEX[3]} (24 novembre 2026). Faites l’aller et le retour de jour, et lisez l’avis de votre gouvernement avant de partir.')]]
T['iztaccihuatl-popocatepetl'] = [
 [('O Reino Unido não desaconselha nenhum dos três (24 de novembro de 2026).', f'O Reino Unido não desaconselha nenhum dos três. {EDOMEX[0]} (24 de novembro de 2026).')],
 [('The United Kingdom does not advise against any of the three (24 November 2026).', f'The United Kingdom does not advise against any of the three. {EDOMEX[1]} (24 November 2026).')],
 [('El Reino Unido no desaconseja ninguno de los tres (24 de noviembre de 2026).', f'El Reino Unido no desaconseja ninguno de los tres. {EDOMEX[2]} (24 de noviembre de 2026).')],
 [('Le Royaume-Uni ne déconseille aucun des trois (24 novembre 2026).', f'Le Royaume-Uni ne déconseille aucun des trois. {EDOMEX[3]} (24 novembre 2026).')]]
T['mariposa-monarca'] = [
 [('com registro de sequestros: vá e volte de dia.', 'com registro de sequestros. O Reino Unido não desaconselha esse estado, mas relata assalto à mão armada no transporte público e roubo de veículos na estrada (24 de novembro de 2026). Vá e volte de dia.')],
 [('and mentions kidnappings: go and come back by day.', 'and mentions kidnappings. The United Kingdom does not advise against this state, but reports armed robbery on public transport and vehicle theft on the highway (24 November 2026). Go and come back by day.')],
 [('con registro de secuestros: ve y vuelve de día.', 'con registro de secuestros. El Reino Unido no desaconseja ese estado, pero informa de asaltos a mano armada en el transporte público y robo de vehículos en la carretera (24 de noviembre de 2026). Ve y vuelve de día.')],
 [('et signalent des enlèvements : faites l’aller et le retour de jour.', 'et signalent des enlèvements. Le Royaume-Uni ne déconseille pas cet État, mais signale des vols à main armée dans les transports publics et des vols de véhicules sur la route (24 novembre 2026). Faites l’aller et le retour de jour.')]]
T['laguna-san-ignacio'] = [
 [('que os Estados Unidos põem no nível 3, reconsidere a viagem (29/05/2026).', 'que os Estados Unidos põem no nível 3, reconsidere a viagem (29/05/2026). O Reino Unido só aceita viagem essencial a Tijuana e a Tecate, também na estrada entre as duas. Em Tijuana, abre exceção para a conexão no aeroporto sem sair da área de embarque, a ponte Cross Border Xpress e o caminho até a fronteira pela rodovia 1D, com pedágio, e pela Vía Rápida (24/11/2026).')],
 [('which the United States puts at level 3, reconsider travel (29 May 2026).', 'which the United States puts at level 3, reconsider travel (29 May 2026). The United Kingdom accepts only essential travel to Tijuana and Tecate, including the road between them. In Tijuana it makes exceptions for airside transit at the airport, the Cross Border Xpress bridge and the way to the border on toll road 1D and the Vía Rápida (24 November 2026).')],
 [('que Estados Unidos pone en el nivel 3, reconsidera el viaje (29/05/2026).', 'que Estados Unidos pone en el nivel 3, reconsidera el viaje (29/05/2026). El Reino Unido solo acepta viajes esenciales a Tijuana y a Tecate, también en la carretera entre las dos. En Tijuana hace excepción con la conexión en el aeropuerto sin salir de la zona de embarque, el puente Cross Border Xpress y el camino a la frontera por la autopista de cuota 1D y la Vía Rápida (24/11/2026).')],
 [('que les États-Unis placent au niveau 3, reconsidérez votre voyage (29/05/2026).', 'que les États-Unis placent au niveau 3, reconsidérez votre voyage (29/05/2026). Le Royaume-Uni n’admet que les voyages essentiels à Tijuana et à Tecate, y compris sur la route entre les deux. À Tijuana, il fait exception pour le transit à l’aéroport sans quitter la zone d’embarquement, le pont Cross Border Xpress et le trajet jusqu’à la frontière par l’autoroute à péage 1D et la Vía Rápida (24/11/2026).')]]

MOTIVO = [('por crime e grupos armados (29 de maio de 2026).', 'por terrorismo e crime (29 de maio de 2026).'),  # o aviso dos EUA diz terrorism and crime
 ('because of crime and armed groups (29 May 2026).', 'because of terrorism and crime (29 May 2026).'),
 ('por delincuencia y grupos armados (29 de mayo de 2026).', 'por terrorismo y delincuencia (29 de mayo de 2026).'),
 ('à cause de la criminalité et de groupes armés (29 mai 2026).', 'à cause du terrorisme et de la criminalité (29 mai 2026).')]
for _g in ('iztaccihuatl-popocatepetl', 'laguna-san-ignacio'):
    for _n in range(4): T[_g][_n].append(MOTIVO[_n])

def atual(guias, copia=()):
    """Corpo de hoje, sem tocar no base.json do outro trabalho."""
    a, g, argv = B.A, B.guias, sys.argv
    with tempfile.TemporaryDirectory() as d:
        B.A, B.guias, sys.argv = d, (lambda: guias), ['base.py', *copia]; out = sys.stdout; sys.stdout = open(os.devnull, 'w')
        try: B.main()
        finally: sys.stdout.close(); sys.stdout = out; B.A, B.guias, sys.argv = a, g, argv
        return json.load(open(d + '/base.json'))

def pares(g, n, c):
    ps = []
    for a, d in T[g][n]:  # o francês mistura espaço comum e espaço fixo: acha o trecho com os dois e usa o que está na página
        m = re.findall(re.escape(a).replace('\\ ', f'[ {N}]'), c); assert len(m) == 1, (g, LS[n], len(m), a[:80])
        i = d.find(a); fim = a if i >= 0 else None
        if LS[n] == 'fr': d = re.sub(' ([:;?!])', N + r'\1', d)
        if fim: a2 = re.sub(' ([:;?!])', N + r'\1', a) if LS[n] == 'fr' else a; assert d.count(a2) == 1; d = d.replace(a2, m[0])
        ps.append((m[0], d))
    novas = ''.join(link(u, re.sub(' ([:;])', N + r'\1', FONTE[u][n]) if LS[n] == 'fr' else FONTE[u][n]) for u in LISTA[g])
    if g in DEPOIS_DE: m = re.search(r'<p class="dw-small"><a href="' + re.escape(DEPOIS_DE[g]) + r'"[^>]*>[^<]*</a></p>', c); ps.append((m[0], m[0] + novas))
    else: i = c.rindex('</h2><p class="dw-p">', 0, c.index('<p class="dw-small"><a href=')); m = re.search(r'<p class="dw-small"><a href="[^"]+"', c[i:]); ps.append((m[0], novas + m[0]))
    return ps

if __name__ == '__main__':
    base = atual(GUIAS, sys.argv[1:]); itens = []
    for g in GUIAS:
        for n, l in enumerate(LS):
            c = base[g]['l'][l]['corpo']; ps = pares(g, n, c); novo = c
            for a, d in ps:
                assert c.count(a) == 1 and novo.count(a) == 1, (g, l, c.count(a), a[:80]); assert a != d and not re.search('[—–]', d.replace(a, '')), (g, l, d[:60]); novo = novo.replace(a, d)
            itens.append({'id': base[g]['id'], 'cmsLocaleId': B.LOC[l], 'slug': g, 'lingua': l, 'antes_sha256': {'corpo': B.h(c)}, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in ps]})
    json.dump({'colecao': B.COL, 'aviso': 'Releitura de seguranca do Mexico, 26/12/2026: avisos que faltavam, com data. Ver ferramentas/releitura-guias/mexico-2026-12-26/. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <copia do teste>; gravar so com PODE GRAVAR. Se a trava recusar por causa das galerias, refazer: monta.py <copia do teste>.', 'itens': itens}, open(f'{R}/ferramentas/cms/fila/{NOME}.json', 'w'), ensure_ascii=False, indent=1)
    print(NOME, len(itens), 'itens', sum(len(i['trocas']) for i in itens), 'trocas')
