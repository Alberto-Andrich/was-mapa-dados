# Parte comum da dupla Bertrand Piccard + Brian Jones (18/12/2026, chat "WAS Inicial 05"). Regra das duplas (Alberto, 17/12
# 11h28): cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro; a foto da seção
# muda: a gôndola no perfil de Piccard, os dois juntos em 1999 no perfil de Jones.
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Brian Jones (aeronaut)", "Bertrand Piccard", "Breitling Orbiter";
# Wikipédia (fr) "Bertrand Piccard"; Scientific American ("Riding High", 1999); Smithsonian (National Air and Space Museum);
# Time (1999); Country Life; Guinness World Records (notícia de 20/5/2026 sobre o documentário "The Balloonists").
# Critério da distância: a FAI homologou 40.814 km (o círculo medido para o recorde); o balão percorreu 45.755 km no total.
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('A dupla: a primeira volta ao mundo em balão, sem escalas', 'The partnership: the first non-stop balloon flight around the world',
       'La pareja: la primera vuelta al mundo en globo, sin escalas', 'Le duo : le premier tour du monde en ballon, sans escale')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'jones' (no perfil de Piccard) ou 'piccard' (no perfil de Jones)."""
    b = '[[Bertrand Piccard|/explorers/bertrand-piccard]]' if outro == 'piccard' else 'Bertrand Piccard'
    j = '[[Brian Jones|/explorers/brian-jones]]' if outro == 'jones' else 'Brian Jones'
    return dict(id='dupla', foto=1, h2=H2, ps=L(
        [f'O suíço {b} já tinha tentado duas vezes dar a volta ao mundo em balão, em 1997 e 1998, sem conseguir. O inglês {j}, veterano da Força Aérea Real e instrutor de balonismo, coordenava a construção da gôndola do Breitling Orbiter 3 na Cameron Balloons, em Bristol, e era piloto reserva. Pouco antes da partida, virou o copiloto.',
         'O Breitling Orbiter 3 era um balão do tipo Rozière, com uma célula de hélio dentro de um envelope de ar quente, com 55 metros de altura quando cheio. Os dois decolaram de Château-d’Œx, nos Alpes suíços, na manhã de 1º de março de 1999, e se revezaram dia e noite numa cabine pressurizada do tamanho de um carro pequeno.',
         'O vento levou o balão para o sudoeste, sobre o Mediterrâneo e o norte da África, e depois para o leste: Ásia, Pacífico, América Central e Atlântico. Na travessia do Pacífico, a corrente de jato demorou a ajudar e o gás ficou perto do fim. Em 20 de março de 1999 eles cruzaram de novo, sobre a Mauritânia, o meridiano que tinham escolhido como linha de largada logo no começo do voo, e completaram a volta. No dia seguinte pousaram no deserto do Egito, a cerca de 80 km de Mut, no oásis de Dakhla.',
         'Foram 19 dias, 21 horas e 47 minutos no ar, a primeira volta ao mundo em balão sem escalas. Os dois ganharam juntos o Troféu Harmon, a Medalha Hubbard e a Medalha de Ouro da FAI, e escreveram juntos o livro “The Greatest Adventure” (1999). A gôndola está exposta no Centro Udvar-Hazy, do Museu Nacional do Ar e do Espaço, perto de Washington.'],
        [f'The Swiss {b} had already tried twice to fly around the world by balloon, in 1997 and 1998, without success. The Englishman {j}, a Royal Air Force veteran and ballooning instructor, was overseeing the construction of the Breitling Orbiter 3 gondola at Cameron Balloons, in Bristol, and was a reserve pilot. Shortly before the launch, he became the co-pilot.',
         'Breitling Orbiter 3 was a Rozière balloon, with a helium cell inside a hot-air envelope, standing 55 metres tall when inflated. The two lifted off from Château-d’Œx, in the Swiss Alps, on the morning of 1 March 1999, and took turns day and night in a pressurised cabin the size of a small car.',
         'The wind carried the balloon south-west, over the Mediterranean and North Africa, and then east: Asia, the Pacific, Central America and the Atlantic. Over the Pacific, the jet stream was slow to help and the fuel ran low. On 20 March 1999 they crossed again, over Mauritania, the meridian they had chosen as their start line early in the flight, and completed the circle. The next day they landed in the Egyptian desert, about 80 km from Mut, in the Dakhla Oasis.',
         'They spent 19 days, 21 hours and 47 minutes in the air: the first non-stop balloon flight around the world. Together they won the Harmon Trophy, the Hubbard Medal and the FAI Gold Air Medal, and together they wrote the book “The Greatest Adventure” (1999). The gondola is on display at the Udvar-Hazy Center of the National Air and Space Museum, near Washington.'],
        [f'El suizo {b} ya había intentado dos veces dar la vuelta al mundo en globo, en 1997 y 1998, sin lograrlo. El inglés {j}, veterano de la Real Fuerza Aérea e instructor de globo, coordinaba la construcción de la góndola del Breitling Orbiter 3 en Cameron Balloons, en Bristol, y era piloto de reserva. Poco antes de la salida, pasó a ser el copiloto.',
         'El Breitling Orbiter 3 era un globo de tipo Rozière, con una célula de helio dentro de una envoltura de aire caliente, de 55 metros de altura una vez inflado. Los dos despegaron de Château-d’Œx, en los Alpes suizos, en la mañana del 1 de marzo de 1999, y se turnaron día y noche en una cabina presurizada del tamaño de un coche pequeño.',
         'El viento llevó el globo hacia el suroeste, sobre el Mediterráneo y el norte de África, y después hacia el este: Asia, el Pacífico, América Central y el Atlántico. Sobre el Pacífico, la corriente en chorro tardó en ayudar y el combustible quedó cerca del final. El 20 de marzo de 1999 cruzaron de nuevo, sobre Mauritania, el meridiano que habían elegido como línea de salida al comienzo del vuelo, y completaron la vuelta. Al día siguiente aterrizaron en el desierto de Egipto, a unos 80 km de Mut, en el oasis de Dajla.',
         'Fueron 19 días, 21 horas y 47 minutos en el aire: la primera vuelta al mundo en globo sin escalas. Los dos ganaron juntos el Trofeo Harmon, la Medalla Hubbard y la Medalla de Oro de la FAI, y escribieron juntos el libro “The Greatest Adventure” (1999). La góndola se exhibe en el Centro Udvar-Hazy del Museo Nacional del Aire y del Espacio, cerca de Washington.'],
        [f'Le Suisse {b} avait déjà tenté deux fois de faire le tour du monde en ballon, en 1997 et 1998, sans succès. L’Anglais {j}, ancien de la Royal Air Force et instructeur de ballon, supervisait la construction de la nacelle du Breitling Orbiter 3 chez Cameron Balloons, à Bristol, et était pilote de réserve. Peu avant le départ, il devint le copilote.',
         'Le Breitling Orbiter 3 était un ballon de type Rozière, avec une cellule d’hélium à l’intérieur d’une enveloppe d’air chaud, haut de 55 mètres une fois gonflé. Les deux hommes décollèrent de Château-d’Œx, dans les Alpes suisses, le matin du 1er mars 1999, et se relayèrent jour et nuit dans une cabine pressurisée de la taille d’une petite voiture.',
         'Le vent emporta le ballon vers le sud-ouest, au-dessus de la Méditerranée et de l’Afrique du Nord, puis vers l’est : l’Asie, le Pacifique, l’Amérique centrale et l’Atlantique. Au-dessus du Pacifique, le courant-jet tarda à les porter et le combustible vint à manquer. Le 20 mars 1999, ils repassèrent, au-dessus de la Mauritanie, le méridien choisi comme ligne de départ au début du vol, et bouclèrent le tour. Le lendemain, ils se posèrent dans le désert égyptien, à environ 80 km de Mout, dans l’oasis de Dakhla.',
         'Ils passèrent 19 jours, 21 heures et 47 minutes en l’air : le premier tour du monde en ballon sans escale. Ensemble, ils reçurent le trophée Harmon, la médaille Hubbard et la médaille d’or de la FAI, et ensemble ils écrivirent le livre « The Greatest Adventure » (1999). La nacelle est exposée au Centre Udvar-Hazy du Musée national de l’air et de l’espace, près de Washington.']))


# Certezas comuns aos dois perfis.
CONF_VOO = L('A primeira volta ao mundo em balão sem escalas: decolagem em Château-d’Œx em 1º de março de 1999, volta completa sobre a Mauritânia em 20 de março e pouso no Egito em 21 de março, com 19 dias, 21 horas e 47 minutos de voo.',
             'The first non-stop balloon flight around the world: lift-off from Château-d’Œx on 1 March 1999, circle completed over Mauritania on 20 March and landing in Egypt on 21 March, after 19 days, 21 hours and 47 minutes of flight.',
             'La primera vuelta al mundo en globo sin escalas: despegue en Château-d’Œx el 1 de marzo de 1999, vuelta completa sobre Mauritania el 20 de marzo y aterrizaje en Egipto el 21 de marzo, tras 19 días, 21 horas y 47 minutos de vuelo.',
             'Le premier tour du monde en ballon sans escale : décollage de Château-d’Œx le 1er mars 1999, tour bouclé au-dessus de la Mauritanie le 20 mars et atterrissage en Égypte le 21 mars, après 19 jours, 21 heures et 47 minutes de vol.')
NAO_LINHA = L('A longitude exata da linha de chegada: a Wikipédia dá 9°12′ O; a Scientific American, em 1999, deu 9°27′ O.',
              'The exact longitude of the finish line: Wikipedia gives 9°12′ W; Scientific American, in 1999, gave 9°27′ W.',
              'La longitud exacta de la línea de llegada: la Wikipedia da 9°12′ O; Scientific American, en 1999, dio 9°27′ O.',
              'La longitude exacte de la ligne d’arrivée : Wikipédia indique 9°12′ O ; Scientific American, en 1999, donnait 9°27′ O.')
CRIT_DIST = L('A distância do voo depende do critério. A FAI homologou 40.814 km, medidos sobre o percurso considerado para o recorde. O balão, com todas as voltas que o vento impôs até o pouso, percorreu 45.755 km. As duas cifras aparecem nas fontes.',
              'The distance of the flight depends on the yardstick. The FAI ratified 40,814 km, measured along the course used for the record. The balloon, with every detour the wind forced on it until landing, travelled 45,755 km. Both figures appear in the sources.',
              'La distancia del vuelo depende del criterio. La FAI homologó 40.814 km, medidos sobre el recorrido considerado para el récord. El globo, con todos los rodeos que impuso el viento hasta el aterrizaje, recorrió 45.755 km. Las dos cifras aparecen en las fuentes.',
              'La distance du vol dépend du critère. La FAI a homologué 40 814 km, mesurés sur le parcours retenu pour le record. Le ballon, avec tous les détours imposés par le vent jusqu’à l’atterrissage, a parcouru 45 755 km. Les deux chiffres figurent dans les sources.')

# Lugares do voo de 1999 (posições aproximadas).
CH = (7.13, 46.47)    # Château-d’Œx
MAU = (-9.45, 20.5)   # linha de largada/chegada sobre a Mauritânia (9°12′ ou 9°27′ O, conforme a fonte; aproximado)
EG = (28.9, 26.2)     # pouso, a cerca de 80 km de Mut (oásis de Dakhla)
