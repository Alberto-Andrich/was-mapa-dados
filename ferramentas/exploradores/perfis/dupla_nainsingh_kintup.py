# Parte comum da dupla Nain Singh + Kintup (18/12/2026, chat "WAS Inicial 19"). Regra das duplas (Alberto, 17/12 11h28):
# cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro.
# Substitui, para o futuro, o perfil conjunto antigo /explorers/nain-singh-and-kintup (Heróis Invisíveis), que fica no ar
# enquanto as referências a ele (lista dos Heróis Invisíveis, Home, busca) não forem migradas.
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Nain Singh Rawat" e "Kinthup"; texto do perfil conjunto antigo
# da WAS (13/12/2026: Trotter 1877, Waller 1990, Whipple Museum, Bailey 1914).
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('Os pânditas: o Tibete medido em segredo', 'The pundits: Tibet measured in secret',
       'Los pandits: el Tíbet medido en secreto', 'Les pandits : le Tibet mesuré en secret')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'kintup' (no perfil de Nain Singh) ou 'nainsingh' (no perfil de Kintup)."""
    n = '[[Nain Singh|/explorers/nain-singh]]' if outro == 'nainsingh' else 'Nain Singh'
    k = '[[Kintup|/explorers/kintup]]' if outro == 'kintup' else 'Kintup'
    return dict(id='panditas', foto=1, h2=H2, ps=L(
        ['No século XIX, o Tibete estava fechado aos estrangeiros, e o Grande Levantamento Trigonométrico da Índia britânica não tinha como pôr os seus topógrafos lá dentro. Em 1862, o capitão Thomas Montgomerie, em Dehradun, teve a ideia de treinar homens dos Himalaias, que conheciam a língua e os costumes, para atravessar a fronteira disfarçados de comerciantes e peregrinos e medir tudo em segredo. Os relatórios os chamavam por códigos e iniciais; na Europa ficaram conhecidos como “pânditas”.',
         f'{n} foi o primeiro e o mais célebre deles. Aprendeu a dar passos sempre iguais e a contá-los num rosário budista de 100 contas, em vez de 108, e a esconder as notas num moinho de orações. Nas viagens de 1865 a 1875, mediu a posição de Lhasa e seguiu por centenas de quilômetros o alto curso do Tsangpo, o grande rio que corre para leste pelo sul do Tibete.',
         f'Restava saber para onde ia o Tsangpo depois de sumir nos desfiladeiros do leste: seria o mesmo rio que chega à Índia como Brahmaputra? Essa pergunta coube, anos depois, a {k}, um alfaiate de Sikkim que não sabia ler nem escrever. Os dois nunca viajaram juntos, mas, um no alto do rio e o outro no baixo, deixaram resolvido o enigma do Tsangpo, quase sempre sem que os seus nomes aparecessem nos mapas.'],
        ['In the 19th century Tibet was closed to foreigners, and the Great Trigonometrical Survey of British India had no way of getting its surveyors inside. In 1862 Captain Thomas Montgomerie, in Dehradun, had the idea of training men from the Himalayas, who knew the language and the customs, to cross the border disguised as traders and pilgrims and measure everything in secret. The reports called them by codes and initials; in Europe they became known as the “pundits”.',
         f'{n} was the first and the most famous of them. He learned to take paces that were always the same and to count them on a Buddhist rosary of 100 beads instead of 108, and to hide his notes in a prayer wheel. On his journeys of 1865 to 1875 he measured the position of Lhasa and followed for hundreds of kilometres the upper course of the Tsangpo, the great river that flows east across southern Tibet.',
         f'What remained was to find out where the Tsangpo went after it vanished into the gorges of the east: was it the same river that reaches India as the Brahmaputra? Years later that question fell to {k}, a tailor from Sikkim who could neither read nor write. The two never travelled together, but, one on the upper river and the other on the lower, they left the riddle of the Tsangpo solved, almost always without their names appearing on the maps.'],
        ['En el siglo XIX, el Tíbet estaba cerrado a los extranjeros, y el Gran Levantamiento Trigonométrico de la India británica no tenía cómo meter allí a sus topógrafos. En 1862, el capitán Thomas Montgomerie, en Dehradun, tuvo la idea de entrenar a hombres del Himalaya, que conocían la lengua y las costumbres, para cruzar la frontera disfrazados de comerciantes y peregrinos y medirlo todo en secreto. Los informes los llamaban por códigos e iniciales; en Europa se les conoció como “pandits”.',
         f'{n} fue el primero y el más célebre de ellos. Aprendió a dar pasos siempre iguales y a contarlos en un rosario budista de 100 cuentas, en lugar de 108, y a esconder las notas en un molino de oración. En sus viajes de 1865 a 1875 midió la posición de Lhasa y siguió durante cientos de kilómetros el curso alto del Tsangpo, el gran río que corre hacia el este por el sur del Tíbet.',
         f'Faltaba saber adónde iba el Tsangpo después de desaparecer en los desfiladeros del este: ¿era el mismo río que llega a la India como Brahmaputra? Esa pregunta le tocó, años después, a {k}, un sastre de Sikkim que no sabía leer ni escribir. Los dos nunca viajaron juntos, pero, uno en el curso alto del río y el otro en el bajo, dejaron resuelto el enigma del Tsangpo, casi siempre sin que sus nombres aparecieran en los mapas.'],
        ['Au XIXe siècle, le Tibet était fermé aux étrangers, et le Grand Relevé trigonométrique de l’Inde britannique n’avait aucun moyen d’y faire entrer ses topographes. En 1862, le capitaine Thomas Montgomerie, à Dehradun, eut l’idée de former des hommes de l’Himalaya, qui connaissaient la langue et les coutumes, pour passer la frontière déguisés en marchands et en pèlerins et tout mesurer en secret. Les rapports les désignaient par des codes et des initiales ; en Europe, on les appela les « pandits ».',
         f'{n} fut le premier et le plus célèbre d’entre eux. Il apprit à faire des pas toujours égaux et à les compter sur un chapelet bouddhiste de 100 grains au lieu de 108, et à cacher ses notes dans un moulin à prières. Lors de ses voyages de 1865 à 1875, il mesura la position de Lhassa et suivit sur des centaines de kilomètres le cours supérieur du Tsangpo, le grand fleuve qui coule vers l’est à travers le sud du Tibet.',
         f'Restait à savoir où allait le Tsangpo après avoir disparu dans les gorges de l’est : était-ce le même fleuve qui arrive en Inde sous le nom de Brahmapoutre ? Des années plus tard, cette question revint à {k}, un tailleur du Sikkim qui ne savait ni lire ni écrire. Les deux hommes ne voyagèrent jamais ensemble mais, l’un sur le cours supérieur et l’autre sur le cours inférieur, ils laissèrent résolue l’énigme du Tsangpo, presque toujours sans que leurs noms figurent sur les cartes.']))


# Certezas comuns aos dois perfis.
CONF_PANDITAS = L('O Grande Levantamento Trigonométrico treinou, a partir de 1862, exploradores dos Himalaias para mapear o Tibete em segredo, com passos contados em rosários de 100 contas e notas escondidas em moinhos de orações.',
                  'From 1862 the Great Trigonometrical Survey trained explorers from the Himalayas to map Tibet in secret, with paces counted on rosaries of 100 beads and notes hidden in prayer wheels.',
                  'A partir de 1862, el Gran Levantamiento Trigonométrico entrenó a exploradores del Himalaya para cartografiar el Tíbet en secreto, con pasos contados en rosarios de 100 cuentas y notas escondidas en molinos de oración.',
                  'À partir de 1862, le Grand Relevé trigonométrique forma des explorateurs de l’Himalaya pour cartographier le Tibet en secret, avec des pas comptés sur des chapelets de 100 grains et des notes cachées dans des moulins à prières.')
ESPEC_NOMES = L('Que os pânditas tenham ficado à sombra porque os relatórios os tratavam por códigos e porque o mérito dos mapas ia para os oficiais que os publicavam. É uma explicação comum, mas cada caso tem as suas razões.',
                'That the pundits stayed in the shadows because the reports referred to them by codes and because the credit for the maps went to the officers who published them. It is a common explanation, but each case has its own reasons.',
                'Que los pandits quedaran en la sombra porque los informes los nombraban por códigos y porque el mérito de los mapas iba a los oficiales que los publicaban. Es una explicación común, pero cada caso tiene sus razones.',
                'Que les pandits soient restés dans l’ombre parce que les rapports les désignaient par des codes et que le mérite des cartes revenait aux officiers qui les publiaient. C’est une explication courante, mais chaque cas a ses raisons.')

# Lugares comuns (posições aproximadas).
LH = (91.10, 29.65)   # Lhasa
DD = (78.03, 30.32)   # Dehradun (sede do Survey)

# Foto da seção conjunta (a mesma nos dois perfis): mapa de época de Henry Trotter (1877).
FOTO_DUPLA = dict(alt=L('Mapa antigo em tons claros do sul do Tibete, com a linha da rota de Nain Singh, os lagos e as montanhas desenhados a traço',
                        'Old pale-toned map of southern Tibet, with the line of Nain Singh’s route and the lakes and mountains drawn in ink',
                        'Mapa antiguo en tonos claros del sur del Tíbet, con la línea de la ruta de Nain Singh y los lagos y las montañas dibujados a tinta',
                        'Carte ancienne aux tons clairs du sud du Tibet, avec la ligne de l’itinéraire de Nain Singh, les lacs et les montagnes dessinés à l’encre'),
                  cap=L('Mapa da viagem de Nain Singh pelo Grande Tibete, de Ladakh a Assam (1873–75), publicado por Henry Trotter em 1877. Domínio público, via Wikimedia Commons.',
                        'Map of Nain Singh’s journey through Great Tibet, from Ladakh to Assam (1873–75), published by Henry Trotter in 1877. Public domain, via Wikimedia Commons.',
                        'Mapa del viaje de Nain Singh por el Gran Tíbet, de Ladakh a Assam (1873–75), publicado por Henry Trotter en 1877. Dominio público, vía Wikimedia Commons.',
                        'Carte du voyage de Nain Singh à travers le Grand Tibet, du Ladakh à l’Assam (1873–75), publiée par Henry Trotter en 1877. Domaine public, via Wikimedia Commons.'))
CRED_DUPLA = dict(txt=L('Mapa da viagem de Nain Singh, Henry Trotter, 1877. Domínio público.', 'Map of Nain Singh’s journey, Henry Trotter, 1877. Public domain.',
                        'Mapa del viaje de Nain Singh, Henry Trotter, 1877. Dominio público.', 'Carte du voyage de Nain Singh, Henry Trotter, 1877. Domaine public.'),
                  arquivo='Map illustrating the journey of the Pundit Nain Singh through Great Tibet from Ladákh to Assam.tif')

CAT = dict(cat_id='75fa537366d532796c7205be5c4d0f79', categorias='Desertos e grandes travessias, Montanhas',
           cat_nome=L('Desertos e grandes travessias', 'Deserts and great crossings', 'Desiertos y grandes travesías', 'Déserts et grandes traversées'))
