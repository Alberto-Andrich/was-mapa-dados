"""Livros de e sobre Langsdorff para a Biblioteca (14/12/2026 19h20, Alberto aprovou "todos").
Unificados: a edição inglesa (Voyages and Travels) entra na ficha do original alemão (Bemerkungen), para não duplicar.
Já existia: viagem-fluvial-do-tiete-ao-amazonas (Hercule Florence) — só ligar ao perfil."""
import json
LG = '6b204fcd4e42b160c252e5f1'
CIEN = '9061f0b28f49b7c76d8cc55fe1f12d42'; SERT = '9f21f68aefa99a1f2322fd7c8468c6b6'
FOTO = {'fileId': '6b204fcd4e42b160c252e5c0', 'url': 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b204fcd4e42b160c252e5c0_langsdorff-florence-1827-busto-1600.webp'}
ALT = {'pt': 'Langsdorff em aquarela de Hercule Florence, 1827', 'en': 'Langsdorff in a watercolour by Hercule Florence, 1827', 'es': 'Langsdorff en una acuarela de Hercule Florence, 1827', 'fr': 'Langsdorff dans une aquarelle d’Hercule Florence, 1827'}
CRED = {'pt': 'Langsdorff por Hercule Florence, 1827. Domínio público, via Wikimedia Commons.', 'en': 'Langsdorff by Hercule Florence, 1827. Public domain, via Wikimedia Commons.', 'es': 'Langsdorff por Hercule Florence, 1827. Dominio público, vía Wikimedia Commons.', 'fr': 'Langsdorff par Hercule Florence, 1827. Domaine public, via Wikimedia Commons.'}
ATV = {'pt': 'expedição, canoagem, navegação', 'en': 'expedition, canoeing, sailing', 'es': 'expedición, canoa, navegación', 'fr': 'expédition, canoë, navigation'}
L = [
 dict(slug='bemerkungen-reise-um-die-welt', name='Bemerkungen auf einer Reise um die Welt', autor='Georg Heinrich von Langsdorff', ano='1812', sel='de* en', est=CIEN, ordem=60,
  pq={'pt': 'O relato do próprio Langsdorff sobre a volta ao mundo com Krusenstern, de 1803 a 1807, com Brasil, Japão, Alasca e Sibéria. Saiu também em inglês.',
      'en': 'Langsdorff’s own account of the voyage around the world with Krusenstern, 1803 to 1807: Brazil, Japan, Alaska and Siberia. Also published in English.',
      'es': 'El relato del propio Langsdorff sobre la vuelta al mundo con Krusenstern, de 1803 a 1807: Brasil, Japón, Alaska y Siberia. Salió también en inglés.',
      'fr': 'Le récit de Langsdorff lui-même sur le tour du monde avec Krusenstern, de 1803 à 1807 : Brésil, Japon, Alaska et Sibérie. Aussi publié en anglais.'},
  an={'pt': '<p>Publicado em Frankfurt em 1812, em dois volumes, o livro conta a primeira viagem russa ao redor do mundo vista pelo naturalista de bordo: a escala na Ilha de Santa Catarina, as Ilhas Marquesas, o Japão, Kamchatka, as Aleutas, Sitka e a ida a São Francisco no Juno, em 1806. Pouco depois saiu em inglês, com o título <em>Voyages and Travels in Various Parts of the World</em>. As duas edições estão em domínio público.</p>',
      'en': '<p>Published in Frankfurt in 1812 in two volumes, the book tells the story of the first Russian voyage around the world through the eyes of its naturalist: the call at Santa Catarina Island, the Marquesas, Japan, Kamchatka, the Aleutians, Sitka and the trip to San Francisco on the Juno in 1806. An English edition soon followed as <em>Voyages and Travels in Various Parts of the World</em>. Both editions are in the public domain.</p>',
      'es': '<p>Publicado en Fráncfort en 1812, en dos volúmenes, el libro cuenta el primer viaje ruso alrededor del mundo visto por el naturalista de a bordo: la escala en la isla de Santa Catarina, las Marquesas, Japón, Kamchatka, las Aleutianas, Sitka y el viaje a San Francisco en el Juno, en 1806. Poco después salió en inglés como <em>Voyages and Travels in Various Parts of the World</em>. Ambas ediciones son de dominio público.</p>',
      'fr': '<p>Publié à Francfort en 1812 en deux volumes, le livre raconte le premier voyage russe autour du monde vu par le naturaliste du bord : l’escale à l’île de Santa Catarina, les Marquises, le Japon, le Kamtchatka, les Aléoutiennes, Sitka et le voyage à San Francisco à bord du Juno, en 1806. Une édition anglaise suivit bientôt sous le titre <em>Voyages and Travels in Various Parts of the World</em>. Les deux éditions sont dans le domaine public.</p>'}),
 dict(slug='plantes-recueillies-voyage-russes', name='Plantes recueillies pendant le voyage des Russes autour du monde', autor='Georg Heinrich von Langsdorff e Friedrich Fischer', ano='1810', sel='fr*', est=CIEN, ordem=61,
  pq={'pt': 'As plantas coletadas por Langsdorff na primeira volta ao mundo russa, descritas com o botânico Friedrich Fischer.',
      'en': 'The plants Langsdorff collected on the first Russian voyage around the world, described with the botanist Friedrich Fischer.',
      'es': 'Las plantas que Langsdorff recogió en la primera vuelta al mundo rusa, descritas con el botánico Friedrich Fischer.',
      'fr': 'Les plantes recueillies par Langsdorff lors du premier tour du monde russe, décrites avec le botaniste Friedrich Fischer.'},
  an={'pt': '<p>Publicada em Tübingen em 1810, em francês, a obra reúne as plantas que Langsdorff coletou durante a expedição de Krusenstern. Parte do herbário se perdeu no rio Lena, na volta pela Sibéria. É um livro de botânica, mais para consulta do que para leitura corrida, e está em domínio público.</p>',
      'en': '<p>Published in Tübingen in 1810, in French, the work gathers the plants Langsdorff collected during Krusenstern’s expedition. Part of the herbarium was lost in the Lena River on the way back across Siberia. It is a botany book, more for reference than for reading straight through, and it is in the public domain.</p>',
      'es': '<p>Publicada en Tubinga en 1810, en francés, la obra reúne las plantas que Langsdorff recogió durante la expedición de Krusenstern. Parte del herbario se perdió en el río Lena, en el regreso por Siberia. Es un libro de botánica, más de consulta que de lectura seguida, y es de dominio público.</p>',
      'fr': '<p>Publié à Tübingen en 1810, en français, l’ouvrage réunit les plantes que Langsdorff recueillit pendant l’expédition de Krusenstern. Une partie de l’herbier se perdit dans la Léna, au retour par la Sibérie. C’est un livre de botanique, plus à consulter qu’à lire d’une traite, et il est dans le domaine public.</p>'}),
 dict(slug='os-diarios-de-langsdorff', name='Os diários de Langsdorff', autor='Georg Heinrich von Langsdorff; org. Danuzio Gil Bernardino da Silva', ano='1997', sel='pt', est=CIEN, ordem=62,
  pq={'pt': 'Os diários da expedição de 1824 a 1828, de Minas Gerais ao Juruena, em três volumes. Acesso aberto no SciELO Livros.',
      'en': 'The expedition diaries from 1824 to 1828, from Minas Gerais to the Juruena, in three volumes, in Portuguese. Open access on SciELO Books.',
      'es': 'Los diarios de la expedición de 1824 a 1828, de Minas Gerais al Juruena, en tres volúmenes, en portugués. Acceso abierto en SciELO Libros.',
      'fr': 'Les journaux de l’expédition de 1824 à 1828, du Minas Gerais au Juruena, en trois volumes, en portugais. En libre accès sur SciELO Livres.'},
  an={'pt': '<p>Editada pela Fiocruz e pela Associação Internacional de Estudos Langsdorff em 1997, a coleção traduz para o português os diários que ficaram um século esquecidos na Rússia. Os três volumes cobrem Rio de Janeiro e Minas Gerais, São Paulo e a viagem fluvial até o Juruena, onde as anotações param, em maio de 1828. A edição está em acesso aberto, com licença Creative Commons.</p>',
      'en': '<p>Published by Fiocruz and the International Association for Langsdorff Studies in 1997, the collection translates into Portuguese the diaries that lay forgotten in Russia for a century. The three volumes cover Rio de Janeiro and Minas Gerais, São Paulo and the river journey to the Juruena, where the entries stop in May 1828. The edition is open access under a Creative Commons licence.</p>',
      'es': '<p>Editada por la Fiocruz y la Asociación Internacional de Estudios Langsdorff en 1997, la colección traduce al portugués los diarios que quedaron un siglo olvidados en Rusia. Los tres volúmenes abarcan Río de Janeiro y Minas Gerais, São Paulo y el viaje fluvial hasta el Juruena, donde las anotaciones se detienen en mayo de 1828. La edición es de acceso abierto, con licencia Creative Commons.</p>',
      'fr': '<p>Publiée par la Fiocruz et l’Association internationale d’études Langsdorff en 1997, la collection traduit en portugais les journaux restés un siècle oubliés en Russie. Les trois volumes couvrent Rio de Janeiro et le Minas Gerais, São Paulo et le voyage fluvial jusqu’au Juruena, où les notes s’arrêtent en mai 1828. L’édition est en libre accès sous licence Creative Commons.</p>'}),
 dict(slug='viajando-com-langsdorff', name='Viajando com Langsdorff', autor='Barbara Freitag', ano='2013', sel='pt*', est=CIEN, ordem=63,
  pq={'pt': 'A socióloga Barbara Freitag refaz a história da expedição Langsdorff pelo interior do Brasil, de 1824 a 1829.',
      'en': 'The sociologist Barbara Freitag retells the story of the Langsdorff expedition through the Brazilian interior, 1824 to 1829. In Portuguese.',
      'es': 'La socióloga Barbara Freitag reconstruye la historia de la expedición Langsdorff por el interior de Brasil, de 1824 a 1829. En portugués.',
      'fr': 'La sociologue Barbara Freitag retrace l’histoire de l’expédition Langsdorff à l’intérieur du Brésil, de 1824 à 1829. En portugais.'},
  an={'pt': '<p>Publicado pelas Edições do Senado Federal em 2013, o livro acompanha a expedição organizada pelo barão, das primeiras viagens em Minas Gerais ao drama no Juruena, e o destino do material reunido pelos cientistas e artistas.</p>',
      'en': '<p>Published by the Brazilian Federal Senate’s press in 2013, the book follows the expedition organised by the baron, from the first journeys in Minas Gerais to the drama on the Juruena, and the fate of the material gathered by the scientists and artists.</p>',
      'es': '<p>Publicado por las Ediciones del Senado Federal de Brasil en 2013, el libro sigue la expedición organizada por el barón, desde los primeros viajes en Minas Gerais hasta el drama en el Juruena, y el destino del material reunido por científicos y artistas.</p>',
      'fr': '<p>Publié par les éditions du Sénat fédéral brésilien en 2013, le livre suit l’expédition organisée par le baron, des premiers voyages au Minas Gerais au drame du Juruena, et le destin du matériel réuni par les savants et les artistes.</p>'}),
 dict(slug='expedicao-langsdorff-ao-brasil-iconografia', name='Expedição Langsdorff ao Brasil, 1821–1829', autor='Rugendas, Taunay e Florence; textos de Boris Komissarov', ano='1988', sel='pt*', est=SERT, ordem=64, foto2=True,
  pq={'pt': 'Três volumes com os desenhos e aquarelas de Rugendas, Taunay e Florence guardados na Academia de Ciências da Rússia.',
      'en': 'Three volumes with the drawings and watercolours of Rugendas, Taunay and Florence kept at the Russian Academy of Sciences. In Portuguese.',
      'es': 'Tres volúmenes con los dibujos y acuarelas de Rugendas, Taunay y Florence guardados en la Academia de Ciencias de Rusia. En portugués.',
      'fr': 'Trois volumes avec les dessins et aquarelles de Rugendas, Taunay et Florence conservés à l’Académie des sciences de Russie. En portugais.'},
  an={'pt': '<p>Publicada em 1988 pela Edições Alumbramento, com textos do historiador russo Boris Komissarov, a coleção mostra pela primeira vez no Brasil a iconografia da expedição: o volume 1 é de Rugendas, o 2 de Taunay e o 3 de Florence.</p>',
      'en': '<p>Published in 1988 by Edições Alumbramento, with texts by the Russian historian Boris Komissarov, the collection showed in Brazil for the first time the expedition’s images: volume 1 is Rugendas, volume 2 Taunay and volume 3 Florence.</p>',
      'es': '<p>Publicada en 1988 por Edições Alumbramento, con textos del historiador ruso Boris Komissarov, la colección mostró por primera vez en Brasil la iconografía de la expedición: el volumen 1 es de Rugendas, el 2 de Taunay y el 3 de Florence.</p>',
      'fr': '<p>Publiée en 1988 par Edições Alumbramento, avec des textes de l’historien russe Boris Komissarov, la collection montra pour la première fois au Brésil l’iconographie de l’expédition : le volume 1 est consacré à Rugendas, le 2 à Taunay et le 3 à Florence.</p>'}),
 dict(slug='komissarov-grigori-ivanovich-langsdorf', name='Grigori Ivanovich Langsdorf', autor='Boris Komissarov', ano='1975', sel='ru*', est=CIEN, ordem=65,
  pq={'pt': 'A biografia de Langsdorff escrita pelo historiador que mais estudou o arquivo da expedição. Em russo.',
      'en': 'The biography of Langsdorff by the historian who studied the expedition archive most closely. In Russian.',
      'es': 'La biografía de Langsdorff escrita por el historiador que más estudió el archivo de la expedición. En ruso.',
      'fr': 'La biographie de Langsdorff par l’historien qui a le plus étudié les archives de l’expédition. En russe.'},
  an={'pt': '<p>Publicada em Leningrado em 1975, pela editora Nauka, a biografia de Boris Komissarov é a base de boa parte dos estudos sobre Langsdorff. Komissarov depois colaborou nas edições brasileiras da iconografia e dos diários.</p>',
      'en': '<p>Published in Leningrad in 1975 by Nauka, Boris Komissarov’s biography underpins much of the research on Langsdorff. Komissarov later worked on the Brazilian editions of the iconography and the diaries.</p>',
      'es': '<p>Publicada en Leningrado en 1975 por la editorial Nauka, la biografía de Boris Komissarov es la base de buena parte de los estudios sobre Langsdorff. Komissarov colaboró después en las ediciones brasileñas de la iconografía y de los diarios.</p>',
      'fr': '<p>Publiée à Leningrad en 1975 par les éditions Nauka, la biographie de Boris Komissarov fonde une grande partie des études sur Langsdorff. Komissarov a ensuite collaboré aux éditions brésiliennes de l’iconographie et des journaux.</p>'}),
]
TAU = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/A_partida_da_Expedi__o_Langsdorff__no_Rio_Tiet_-24b84be9-1600.webp'
def fd(b, l):
    f = {'name': b['name'], 'slug': b['slug'], 'publicar': True, 'nome-completo': b['name'], 'autor-es': b['autor'], 'ano': b['ano'], 'indicado-por': 'WAS',
         'estante': b['est'], 'por-que-ler': b['pq'][l], 'edicao-em-portugues': b['sel'], 'exploradores-ligados': [LG],
         'foto-do-card-livre': dict(FOTO, alt=ALT[l]), 'credito-da-foto-do-card': CRED[l], 'ordem-na-estante': b['ordem'],
         'link-do-card': '/explorers/barao-de-langsdorff', 'atividades': ATV[l], 'analise': b['an'][l], 'tem-capa-do-livro': False}
    if b.get('foto2'):
        f['foto-do-card-livre'] = {'url': TAU, 'alt': {'pt': 'Porto Feliz, no Tietê, aguada de Adrien Taunay, 1826', 'en': 'Porto Feliz on the Tietê, wash drawing by Adrien Taunay, 1826', 'es': 'Porto Feliz, en el Tietê, aguada de Adrien Taunay, 1826', 'fr': 'Porto Feliz, sur le Tietê, lavis d’Adrien Taunay, 1826'}[l]}
        f['credito-da-foto-do-card'] = {'pt': 'Adrien Taunay, 1826. Domínio público, via Wikimedia Commons.', 'en': 'Adrien Taunay, 1826. Public domain, via Wikimedia Commons.', 'es': 'Adrien Taunay, 1826. Dominio público, vía Wikimedia Commons.', 'fr': 'Adrien Taunay, 1826. Domaine public, via Wikimedia Commons.'}[l]
    return f
if __name__ == '__main__':
    json.dump([fd(b, 'pt') for b in L], open('/tmp/livros-pt.json', 'w'), ensure_ascii=False)
    print(len(L))
