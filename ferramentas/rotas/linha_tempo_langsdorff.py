"""18/12/2026: item x-langsdorff na Linha do tempo (rota "Expedição Langsdorff", item técnico do dossiê 2210).
Grava em linha-do-tempo-dados.json (item), linha-do-tempo-detalhes.json (det) e linha-do-tempo-fr.json (FR por fnv1a32 do PT).
Depois rodar: python3 ferramentas/rotas_derivados.py langsdorff && python3 ferramentas/globo_tempo.py && python3 ferramentas/migrar_duplas/migrar.py
Textos: os da rota no Mapa da aventura (rotas-indice.json) e fatos do perfil barao-de-langsdorff. Desfazer: tirar 'x-langsdorff' dos 3 arquivos."""
import json
R = 'v1/linha-do-tempo/'
def fnv(s):
    h = 0x811c9dc5
    for b in s.encode(): h ^= b; h = (h * 16777619) & 0xffffffff
    return '%08x' % h
def salva(p, J): open(p, 'w').write(json.dumps(J, ensure_ascii=False, separators=(',', ':')))
rt = [r for r in json.load(open('v1/rotas-indice.json'))['rotas'] if r['id'] == 'langsdorff'][0]
L3 = lambda d: [d['pt'], d['en'], d['es']]
FR = {}
def T(d):
    FR[fnv(d['pt'])] = d['fr']; return L3(d)
lb = {'pt': 'Langsdorff · Do Tietê ao Amazonas', 'en': 'Langsdorff · From the Tietê to the Amazon', 'es': 'Langsdorff · Del Tietê al Amazonas', 'fr': 'Langsdorff · Du Tietê à l’Amazone'}
h = {'pt': 'A Expedição Langsdorff, do Tietê ao Amazonas', 'en': 'The Langsdorff Expedition, from the Tietê to the Amazon', 'es': 'La Expedición Langsdorff, del Tietê al Amazonas', 'fr': 'L’expédition Langsdorff, du Tietê à l’Amazone'}
lx = {'pt': 'Em 22 de junho de 1826, a expedição do cônsul russo Georg Heinrich von Langsdorff partiu de canoa de Porto Feliz, no rio Tietê, com cerca de 40 pessoas. Desceu o Tietê e o Paraná, subiu o Pardo, cruzou por terra até o Coxim, desceu o Taquari e o Paraguai e chegou a Cuiabá em 30 de janeiro de 1827.\n\nDepois de quase um ano em Mato Grosso, o grupo se dividiu. Riedel e Taunay seguiram pelo Guaporé, onde Taunay morreu afogado em janeiro de 1828. Langsdorff, Florence e Rubtsov desceram o Arinos, o Juruena e o Tapajós; perto do Salto Augusto, em maio de 1828, as febres derrubaram quase todos, e Langsdorff perdeu a memória e a razão. Chegaram a Santarém em 1º de julho de 1828, reencontraram o outro grupo em Belém e voltaram de navio ao Rio de Janeiro em 13 de março de 1829. Traçado aproximado.',
      'en': 'On 22 June 1826, the expedition of the Russian consul Georg Heinrich von Langsdorff set off by canoe from Porto Feliz, on the Tietê River, with about 40 people. It went down the Tietê and the Paraná, up the Pardo, overland to the Coxim, down the Taquari and the Paraguay, and reached Cuiabá on 30 January 1827.\n\nAfter almost a year in Mato Grosso, the group split. Riedel and Taunay followed the Guaporé, where Taunay drowned in January 1828. Langsdorff, Florence and Rubtsov went down the Arinos, the Juruena and the Tapajós; near Salto Augusto, in May 1828, fevers struck down almost everyone, and Langsdorff lost his memory and reason. They reached Santarém on 1 July 1828, met the other group in Belém and returned by ship to Rio de Janeiro on 13 March 1829. Approximate route.',
      'es': 'El 22 de junio de 1826, la expedición del cónsul ruso Georg Heinrich von Langsdorff partió en canoa de Porto Feliz, en el río Tietê, con unas 40 personas. Bajó el Tietê y el Paraná, subió el Pardo, cruzó por tierra hasta el Coxim, bajó el Taquari y el Paraguay y llegó a Cuiabá el 30 de enero de 1827.\n\nTras casi un año en Mato Grosso, el grupo se dividió. Riedel y Taunay siguieron por el Guaporé, donde Taunay murió ahogado en enero de 1828. Langsdorff, Florence y Rubtsov bajaron el Arinos, el Juruena y el Tapajós; cerca del Salto Augusto, en mayo de 1828, las fiebres abatieron a casi todos, y Langsdorff perdió la memoria y la razón. Llegaron a Santarém el 1 de julio de 1828, se reencontraron con el otro grupo en Belém y volvieron en barco a Río de Janeiro el 13 de marzo de 1829. Trazado aproximado.',
      'fr': 'Le 22 juin 1826, l’expédition du consul russe Georg Heinrich von Langsdorff partit en canoë de Porto Feliz, sur le Tietê, avec une quarantaine de personnes. Elle descendit le Tietê et le Paraná, remonta le Pardo, gagna le Coxim par voie de terre, descendit le Taquari et le Paraguay et atteignit Cuiabá le 30 janvier 1827.\n\nAprès près d’un an au Mato Grosso, le groupe se divisa. Riedel et Taunay suivirent le Guaporé, où Taunay se noya en janvier 1828. Langsdorff, Florence et Rubtsov descendirent l’Arinos, le Juruena et le Tapajós ; près du Salto Augusto, en mai 1828, les fièvres frappèrent presque tout le monde, et Langsdorff perdit la mémoire et la raison. Ils atteignirent Santarém le 1ᵉʳ juillet 1828, retrouvèrent l’autre groupe à Belém et rentrèrent en bateau à Rio de Janeiro le 13 mars 1829. Tracé approximatif.'}
item = {'id': 'x-langsdorff', 'y': 1825, 'lb': T(lb), 'y2': 1829.999, 'th': 'terras', 'imp': 3, 'k': 'rota', 't': T(rt['n']),
        'per': T(rt['per']), 'bb': rt['bb'], 'c': 'RT', 'th2': ['natureza']}
det = {'x': T(rt['txt']), 'quem': T(rt['quem']), 'dados': T(rt['dados']), 'g': [], 'h': [h[l] for l in ('pt', 'en', 'es', 'fr')],
       'img': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b204fcd4e42b160c252e5c0_langsdorff-florence-1827-busto-1600.webp',
       'imgo': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b204fcd4e42b160c252e5c0_langsdorff-florence-1827-busto-1600.webp',
       'cr': 'Hercule Florence / Public domain / Wikimedia Commons', 'fu': 'https://commons.wikimedia.org/wiki/File:Hercule_Florence_%E2%80%93_Langsdorff._(1827).jpg',
       'alt': 'Retrato em aquarela de Langsdorff, de frente: homem de meia-idade, cabelo grisalho, casaco escuro, colete e lenço claros',
       'l': [{'u': '/explorers/barao-de-langsdorff', 'n': T(rt['lk'])}], 'lx': [lx[l] for l in ('pt', 'en', 'es', 'fr')]}
FR[fnv(lx['pt'])] = lx['fr']; FR[fnv(h['pt'])] = h['fr']
p = R + 'linha-do-tempo-dados.json'; D = json.load(open(p))
D['itens'] = [i for i in D['itens'] if i['id'] != 'x-langsdorff']
pos = next(j for j, i in enumerate(D['itens']) if i['y'] > item['y']); D['itens'].insert(pos, item); salva(p, D)
p = R + 'linha-do-tempo-detalhes.json'; J = json.load(open(p)); J['det']['x-langsdorff'] = det; salva(p, J)
p = R + 'linha-do-tempo-fr.json'; J = json.load(open(p)); J['t'].update(FR); salva(p, J)
print('ok', pos, len(FR))
