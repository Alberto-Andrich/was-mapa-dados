"""mini-mapa-v147.js = mini-mapa-v146.js + só o mapa do perfil karl-weyprecht. Não muda nenhum outro byte.
Uso, na raiz:  python3 -B ferramentas/exploradores/weyprecht-2026-12-27/gerar_v147.py [conferir]
Sem argumento, grava v1/mini/mini-mapa-v147.js (não escreve por cima; apagar antes para refazer). 'conferir' só prova o que está gravado."""
import base64, hashlib, json, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); V0, V1 = (f'{R}/v1/mini/mini-mapa-v{n}.js' for n in (146, 147))
SLUG = 'karl-weyprecht'; LG = ('pt', 'en', 'es', 'fr')
T = lambda *v: dict(zip(LG, (v[0], v[1], v[2], v[3].replace(' :', '\u00a0:'))))
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
# geometria: a mesma do Mapa da aventura, v1/mapa-rotas-v3.json, sem mudar nenhum ponto
rt = next(r for r in json.load(open(R + '/v1/mapa-rotas-v3.json', encoding='utf-8'))['rotas'] if r['id'] == 'payer-tegetthoff')
v = [list(p) for p in rt['pts']]; n1, n2, n3 = [q[1] for q in rt['pc']]; assert n1 + n2 + n3 == len(v)
ida, deriva, volta = v[:n1], v[n1:n1 + n2], v[n1 + n2:]; PRESO, NAVIO, RESGATE = [62.5, 76.4], [58.9, 79.85], [52.6, 73.3]
assert ida[-1] == deriva[0] == PRESO and deriva[-1] == volta[0] == NAVIO and RESGATE in volta
APR = T(' Traçado aproximado.', ' Approximate route.', ' Trazado aproximado.', ' Tracé approximatif.')
def lin(n, lg, c, t, p, d): return {'n': n, 'lg': lg, 'c': c, 't': t, 'p': p, 'cru': 1, 'd': {l: d[l] + APR[l] for l in LG}}
LIN = [
 lin(T('Tegetthoff, de Tromsø ao gelo (julho e agosto de 1872)', 'Tegetthoff, from Tromsø to the ice (July and August 1872)', 'Tegetthoff, de Tromsø al hielo (julio y agosto de 1872)', 'Tegetthoff, de Tromsø aux glaces (juillet et août 1872)'),
  T('De Tromsø ao gelo, 1872', 'Tromsø to the ice, 1872', 'De Tromsø al hielo, 1872', 'De Tromsø aux glaces, 1872'), '#ffd23f', 'line', ida,
  T('Weyprecht comandava o navio, com 24 homens a bordo. Procuravam a Passagem Nordeste.', 'Weyprecht commanded the ship, with 24 men on board. They were looking for the Northeast Passage.', 'Weyprecht comandaba el barco, con 24 hombres a bordo. Buscaban el Paso del Noreste.', 'Weyprecht commandait le navire, avec 24 hommes à bord. Ils cherchaient le passage du Nord-Est.')),
 lin(T('À deriva no gelo (1872–1873)', 'Adrift in the ice (1872–1873)', 'A la deriva en el hielo (1872–1873)', 'Dérive dans les glaces (1872–1873)'),
  T('À deriva, 1872–1873', 'Adrift, 1872–1873', 'A la deriva, 1872–1873', 'Dérive, 1872–1873'), '#7fe0ff', 'dash', deriva,
  T('Preso no gelo, o navio virou um posto de observação do magnetismo, do tempo e das auroras.', 'Locked in the ice, the ship became a post for observing magnetism, weather and auroras.', 'Atrapado en el hielo, el barco se convirtió en un puesto de observación del magnetismo, del tiempo y de las auroras.', 'Pris dans les glaces, le navire devint un poste d’observation du magnétisme, du temps et des aurores.')),
 lin(T('A volta, a pé e de barco (20 de maio a 24 de agosto de 1874), e Vardø', 'The return, on foot and by boat (20 May to 24 August 1874), and Vardø', 'La vuelta, a pie y en bote (20 de mayo a 24 de agosto de 1874), y Vardø', 'Le retour, à pied et en canot (20 mai au 24 août 1874), et Vardø'),
  T('A volta, 1874', 'The return, 1874', 'La vuelta, 1874', 'Le retour, 1874'), '#ff9a3c', 'dash', volta,
  T('Foram 96 dias, primeiro puxando os botes sobre o gelo e depois no mar aberto, até os pescadores russos.', 'It took 96 days, first hauling the boats over the ice and then on the open sea, until they met Russian fishermen.', 'Fueron 96 días, primero tirando de los botes sobre el hielo y después en mar abierto, hasta los pescadores rusos.', 'Il fallut 96 jours, d’abord en tirant les canots sur la glace, puis en mer libre, jusqu’aux pêcheurs russes.'))]
I = lambda x: T(x, x, x, x)
PTS = [  # [lng, lat, nome, tipo, data, texto, rotas]
 [8.65, 49.87, I('Darmstadt'), 'cid', T('8 de setembro de 1838', '8 September 1838', '8 de septiembre de 1838', '8 septembre 1838'),
  T('Lugar do nascimento, segundo a maioria das fontes. Duas delas dizem König, hoje Bad König, a cerca de 30 km dali.', 'Place of birth, according to most sources. Two of them say König, now Bad König, about 30 km away.', 'Lugar de nacimiento, según la mayoría de las fuentes. Dos de ellas dicen König, hoy Bad König, a unos 30 km de allí.', 'Lieu de naissance, selon la plupart des sources. Deux d’entre elles disent König, aujourd’hui Bad König, à environ 30 km de là.'), -1],
 [13.85, 44.87, T('Pola (Pula)', 'Pola (Pula)', 'Pola (Pula)', 'Pola (Pula)'), 'cid', T('Março de 1866', 'March 1866', 'Marzo de 1866', 'Mars 1866'),
  T('De Pola, ele escreveu ao geógrafo August Petermann e se ofereceu para uma viagem ao Ártico.', 'From Pola he wrote to the geographer August Petermann and offered himself for a voyage to the Arctic.', 'Desde Pola escribió al geógrafo August Petermann y se ofreció para un viaje al Ártico.', 'De Pola, il écrivit au géographe August Petermann et se proposa pour un voyage dans l’Arctique.'), -1],
 [16.1, 43.17, T('Lissa (Vis)', 'Lissa (Vis)', 'Lissa (Vis)', 'Lissa (Vis)'), 'cid', T('20 de julho de 1866', '20 July 1866', '20 de julio de 1866', '20 juillet 1866'),
  T('Batalha naval entre a Áustria e a Itália. Weyprecht era o oficial de navegação do encouraçado Drache. Ponto aproximado.', 'Naval battle between Austria and Italy. Weyprecht was navigation officer of the ironclad Drache. Approximate point.', 'Batalla naval entre Austria e Italia. Weyprecht era el oficial de navegación del acorazado Drache. Punto aproximado.', 'Bataille navale entre l’Autriche et l’Italie. Weyprecht était officier de navigation du cuirassé Drache. Point approximatif.'), -1],
 [18.96, 69.65, I('Tromsø'), 'cid', T('1871 e julho de 1872', '1871 and July 1872', '1871 y julio de 1872', '1871 et juillet 1872'),
  T('Daqui saíram o Isbjørn, na viagem de teste de 1871, e o Tegetthoff, em 1872.', 'From here sailed the Isbjørn, on the trial voyage of 1871, and the Tegetthoff, in 1872.', 'De aquí salieron el Isbjørn, en el viaje de prueba de 1871, y el Tegetthoff, en 1872.', 'D’ici partirent l’Isbjørn, pour le voyage d’essai de 1871, et le Tegetthoff, en 1872.'), [0]],
 [*PRESO, T('Preso no gelo', 'Trapped\nin the ice', 'Atrapado\nen el hielo', 'Pris dans\nles glaces'), 'cid', T('Agosto de 1872', 'August 1872', 'Agosto de 1872', 'Août 1872'),
  T('O gelo se fechou em volta do Tegetthoff ao norte de Nova Zembla. O navio nunca mais navegou.', 'The ice closed around the Tegetthoff north of Novaya Zemlya. The ship never sailed again.', 'El hielo se cerró alrededor del Tegetthoff al norte de Nueva Zembla. El barco nunca volvió a navegar.', 'Les glaces se refermèrent autour du Tegetthoff au nord de la Nouvelle-Zemble. Le navire ne navigua plus jamais.'), [0, 1]],
 [*NAVIO, T('Terra de Francisco José', 'Franz Josef Land', 'Tierra de Francisco José', 'Terre\nFrançois-Joseph'), 'cid', T('30 de agosto de 1873 a 20 de maio de 1874', '30 August 1873 to 20 May 1874', '30 de agosto de 1873 a 20 de mayo de 1874', '30 août 1873 au 20 mai 1874'),
  T('A deriva trouxe o navio até ilhas que não estavam nos mapas. Ele parou perto da ilha Wilczek e foi deixado ali.', 'The drift brought the ship to islands that were on no map. It stopped near Wilczek Island and was left there.', 'La deriva llevó el barco hasta islas que no estaban en los mapas. Se detuvo cerca de la isla Wilczek y quedó allí.', 'La dérive amena le navire jusqu’à des îles absentes des cartes. Il s’arrêta près de l’île Wilczek et y fut laissé.'), [1, 2]],
 [*RESGATE, T('Resgate em Nova Zembla', 'Rescue off Novaya Zemlya', 'Rescate en Nueva Zembla', 'Sauvetage en\nNouvelle-Zemble'), 'cid', T('24 de agosto de 1874', '24 August 1874', '24 de agosto de 1874', '24 août 1874'),
  T('Pescadores russos encontraram os 23 homens depois de 96 dias. Posição aproximada.', 'Russian fishermen found the 23 men after 96 days. Approximate position.', 'Pescadores rusos encontraron a los 23 hombres después de 96 días. Posición aproximada.', 'Des pêcheurs russes trouvèrent les 23 hommes après 96 jours. Position approximative.'), [2]],
 [31.1, 70.37, I('Vardø'), 'cid', T('Setembro de 1874', 'September 1874', 'Septiembre de 1874', 'Septembre 1874'),
  T('A escuna russa Nikolai deixou a tripulação neste porto da Noruega.', 'The Russian schooner Nikolai left the crew at this port in Norway.', 'La goleta rusa Nikolai dejó a la tripulación en este puerto de Noruega.', 'La goélette russe Nikolai déposa l’équipage dans ce port de Norvège.'), [2]],
 [15.44, 47.07, I('Graz'), 'cid', T('18 de setembro de 1875', '18 September 1875', '18 de septiembre de 1875', '18 septembre 1875'),
  T('Aqui ele propôs que vários países medissem o Ártico ao mesmo tempo, em estações fixas.', 'Here he proposed that several countries measure the Arctic at the same time, from fixed stations.', 'Aquí propuso que varios países midieran el Ártico al mismo tiempo, en estaciones fijas.', 'Ici, il proposa que plusieurs pays mesurent l’Arctique en même temps, dans des stations fixes.'), -1],
 [9.99, 53.55, T('Hamburgo', 'Hamburg', 'Hamburgo', 'Hambourg'), 'cid', T('Outubro de 1879', 'October 1879', 'Octubre de 1879', 'Octobre 1879'),
  T('Uma conferência criou a Comissão Polar Internacional, que preparou o Ano Polar de 1882 e 1883.', 'A conference created the International Polar Commission, which prepared the Polar Year of 1882 and 1883.', 'Una conferencia creó la Comisión Polar Internacional, que preparó el Año Polar de 1882 y 1883.', 'Une conférence créa la Commission polaire internationale, qui prépara l’Année polaire de 1882 et 1883.'), -1],
 [9.0, 49.68, I('Michelstadt'), 'cid', T('29 de março de 1881', '29 March 1881', '29 de marzo de 1881', '29 mars 1881'),
  T('Morreu aqui, aos 42 anos, levado pelo irmão médico. Está enterrado em Bad König, a poucos quilômetros.', 'He died here, aged 42, brought by his brother, a doctor. He is buried in Bad König, a few kilometres away.', 'Murió aquí, a los 42 años, llevado por su hermano médico. Está enterrado en Bad König, a pocos kilómetros.', 'Il mourut ici, à 42 ans, amené par son frère médecin. Il est enterré à Bad König, à quelques kilomètres.'), -1]]
CAP = T('Toque no mapa para mover e aproximar. Traçado aproximado, não serve para navegação. Mapa: WAS, sobre Natural Earth e OpenStreetMap.', 'Tap the map to pan and zoom. Approximate route, not for navigation. Map: WAS, based on Natural Earth and OpenStreetMap.', 'Toca el mapa para moverlo y acercarlo. Trazado aproximado, no sirve para la navegación. Mapa: WAS, sobre Natural Earth y OpenStreetMap.', 'Touchez la carte pour la déplacer et zoomer. Tracé approximatif, ne convient pas à la navigation. Carte : WAS, d’après Natural Earth et OpenStreetMap.')
MAPA = {'k': 'P', 'ord': 1, 'nm': 1, 'pol': 1, 'globo': [27, 65], 'gz': 1.2, 'gzc': 3.2, 'tk': T('Lugar', 'Place', 'Lugar', 'Lieu'),
 'kt': T('Karl Weyprecht, 1838–1881', 'Karl Weyprecht, 1838–1881', 'Karl Weyprecht, 1838–1881', 'Karl Weyprecht, 1838–1881'),
 'vs': [{'n': T('Tudo', 'Everything', 'Todo', 'Tout'), 'bb': [2, 68, 42, 81]}, {'n': T('No gelo', 'In the ice', 'En el hielo', 'Dans les glaces'), 'bb': [12.0, 66.0, 68.6, 80.6]}, {'n': T('Na Europa', 'In Europe', 'En Europa', 'En Europe'), 'bb': [5.5, 20, 42.4, 54.4]}],
 'pts': PTS, 'lin': LIN, 'cap': CAP}
CAB = '/* mini-mapa-v147 (27/12/2026): = mini-mapa-v146 + só o mapa do perfil novo karl-weyprecht. Código e outros mapas iguais. Gerador e guia: ferramentas/exploradores/weyprecht-2026-12-27/ (gerar_v147.py, LEIA.md). Desfazer: voltar para mini-mapa-v146.js. */\n'

def partes(s): a = s.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(s[a:]); return a, a + n, C
def conferir():
    a, b = open(V0, encoding='utf-8').read(), open(V1, encoding='utf-8').read(); _, _, C0 = partes(a); _, _, C1 = partes(b)
    e = f',"{SLUG}":' + J(MAPA); assert b.startswith(CAB) and b.count(e) == 1
    assert b[len(CAB):].replace(e, '', 1) == a, 'sobrou diferença'                      # sem o cabeçalho e a entrada, igual byte por byte
    assert set(C1) - set(C0) == {SLUG} and all(C1[k] == C0[k] for k in C0)
    r = subprocess.run(['node', '--check', V1], capture_output=True, text=True); assert r.returncode == 0, r.stderr
    print('v147 = v146 +', SLUG, '| páginas', len(C0), '->', len(C1), '| node --check ok |', os.path.getsize(V1), 'bytes'); print('sha384-' + base64.b64encode(hashlib.sha384(open(V1, 'rb').read()).digest()).decode())
if __name__ == '__main__':
    if 'conferir' not in sys.argv:
        if os.path.exists(V1): raise SystemExit('v1/mini/mini-mapa-v147.js já existe: não escrevo por cima')
        s = open(V0, encoding='utf-8').read(); _, fim, C = partes(s); assert SLUG not in C and s[fim - 1] == '}'
        open(V1, 'w', encoding='utf-8', newline='').write(CAB + s[:fim - 1] + f',"{SLUG}":' + J(MAPA) + s[fim - 1:])
    conferir()
