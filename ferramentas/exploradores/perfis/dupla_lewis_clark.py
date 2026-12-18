# Parte comum da dupla Meriwether Lewis + William Clark (18/12/2026, chat "WAS Inicial 15"). Regra das duplas
# (Alberto, 17/12 11h28): cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro.
# Substitui, para o futuro, o perfil conjunto antigo /explorers/lewis-and-clark (item 6b08999bd0d61c886b5440c2), que fica
# no ar enquanto as referências a ele (Neste dia, Laços, rotas, linha do tempo, mini mapa) não forem migradas.
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Lewis and Clark Expedition", "Meriwether Lewis", "William Clark",
# "Sacagawea"; texto do perfil conjunto antigo da WAS (expedição de 1804–1806).
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('A dupla: o Corpo de Descoberta, 1804–1806', 'The partnership: the Corps of Discovery, 1804–1806',
       'La pareja: el Cuerpo de Descubrimiento, 1804–1806', 'Le duo : le Corps de la découverte, 1804–1806')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'clark' (no perfil de Lewis) ou 'lewis' (no perfil de Clark)."""
    l = '[[Meriwether Lewis|/explorers/meriwether-lewis]]' if outro == 'lewis' else 'Meriwether Lewis'
    c = '[[William Clark|/explorers/william-clark]]' if outro == 'clark' else 'William Clark'
    return dict(id='dupla', foto=1, h2=H2, ps=L(
        [f'Em 1803 os Estados Unidos compraram da França a Louisiana, um território enorme a oeste do rio Mississippi. O presidente Thomas Jefferson queria saber o que havia ali e se era possível ir pelos rios até o Pacífico. Escolheu para a missão o seu secretário, {l}, que convidou para dividir o comando um antigo colega do Exército, {c}. Lewis cuidava da ciência; Clark, dos mapas e dos barcos.',
         'O Corpo de Descoberta saiu de Camp Dubois, perto de St. Louis, em 14 de maio de 1804, rio Missouri acima. Passou o inverno no Fort Mandan, onde entraram na expedição Toussaint Charbonneau e a jovem shoshone Sacagawea, que logo teve um filho, Jean Baptiste. Em 1805 o grupo cruzou as Montanhas Rochosas com os cavalos dos shoshone, cujo chefe, Cameahwait, era irmão de Sacagawea, e foi acolhido pelo povo nez perce do outro lado.',
         'Em novembro de 1805 viram o oceano Pacífico e passaram o inverno no Fort Clatsop. Para escolher o lugar, os capitães fizeram uma votação em que também votaram York, homem escravizado por Clark, e Sacagawea. Na volta, em 1806, os dois se separaram por algumas semanas, Lewis pelo rio Marias e Clark pelo Yellowstone, e chegaram juntos a St. Louis em 23 de setembro de 1806. Em 28 meses, só um homem morreu, o sargento Charles Floyd, de doença.'],
        [f'In 1803 the United States bought Louisiana from France, a huge territory west of the Mississippi. President Thomas Jefferson wanted to know what was there and whether it was possible to travel by river to the Pacific. For the mission he chose his secretary, {l}, who invited a former Army colleague, {c}, to share the command. Lewis looked after the science; Clark, the maps and the boats.',
         'The Corps of Discovery left Camp Dubois, near St. Louis, on 14 May 1804, heading up the Missouri. It spent the winter at Fort Mandan, where Toussaint Charbonneau and the young Shoshone woman Sacagawea joined the expedition; she soon had a son, Jean Baptiste. In 1805 the party crossed the Rocky Mountains with horses from the Shoshone, whose chief, Cameahwait, was Sacagawea’s brother, and was taken in by the Nez Perce people on the other side.',
         'In November 1805 they saw the Pacific Ocean and spent the winter at Fort Clatsop. To choose the site, the captains held a vote in which York, a man enslaved by Clark, and Sacagawea also voted. On the way back, in 1806, the two split up for a few weeks, Lewis along the Marias River and Clark along the Yellowstone, and reached St. Louis together on 23 September 1806. In 28 months only one man died, Sergeant Charles Floyd, of illness.'],
        [f'En 1803 Estados Unidos compró a Francia la Luisiana, un territorio enorme al oeste del río Misisipi. El presidente Thomas Jefferson quería saber qué había allí y si era posible llegar por los ríos hasta el Pacífico. Eligió para la misión a su secretario, {l}, que invitó a compartir el mando a un antiguo compañero del Ejército, {c}. Lewis se ocupaba de la ciencia; Clark, de los mapas y los barcos.',
         'El Cuerpo de Descubrimiento salió de Camp Dubois, cerca de San Luis, el 14 de mayo de 1804, río Misuri arriba. Pasó el invierno en el Fort Mandan, donde se unieron a la expedición Toussaint Charbonneau y la joven shoshone Sacagawea, que pronto tuvo un hijo, Jean Baptiste. En 1805 el grupo cruzó las Montañas Rocosas con los caballos de los shoshone, cuyo jefe, Cameahwait, era hermano de Sacagawea, y fue acogido por el pueblo nez percé al otro lado.',
         'En noviembre de 1805 vieron el océano Pacífico y pasaron el invierno en el Fort Clatsop. Para elegir el lugar, los capitanes hicieron una votación en la que también votaron York, hombre esclavizado por Clark, y Sacagawea. En el regreso, en 1806, los dos se separaron unas semanas, Lewis por el río Marias y Clark por el Yellowstone, y llegaron juntos a San Luis el 23 de septiembre de 1806. En 28 meses solo murió un hombre, el sargento Charles Floyd, de enfermedad.'],
        [f'En 1803, les États-Unis achetèrent à la France la Louisiane, un immense territoire à l’ouest du Mississippi. Le président Thomas Jefferson voulait savoir ce qu’il y avait là et s’il était possible d’aller par les rivières jusqu’au Pacifique. Il choisit pour la mission son secrétaire, {l}, qui invita un ancien camarade de l’armée, {c}, à partager le commandement. Lewis s’occupait de la science ; Clark, des cartes et des bateaux.',
         'Le Corps de la découverte quitta Camp Dubois, près de Saint-Louis, le 14 mai 1804, en remontant le Missouri. Il passa l’hiver à Fort Mandan, où Toussaint Charbonneau et la jeune Shoshone Sacagawea rejoignirent l’expédition ; elle eut bientôt un fils, Jean Baptiste. En 1805, le groupe franchit les montagnes Rocheuses avec les chevaux des Shoshones, dont le chef, Cameahwait, était le frère de Sacagawea, et fut accueilli de l’autre côté par le peuple nez-percé.',
         'En novembre 1805, ils virent l’océan Pacifique et passèrent l’hiver à Fort Clatsop. Pour choisir le lieu, les capitaines organisèrent un vote auquel prirent part aussi York, homme réduit en esclavage par Clark, et Sacagawea. Au retour, en 1806, les deux hommes se séparèrent quelques semaines, Lewis par la rivière Marias et Clark par la Yellowstone, et arrivèrent ensemble à Saint-Louis le 23 septembre 1806. En 28 mois, un seul homme mourut, le sergent Charles Floyd, de maladie.']))


# Certezas comuns aos dois perfis.
CONF_EXP = L('A expedição saiu de perto de St. Louis em 14 de maio de 1804, chegou ao Pacífico em novembro de 1805 e voltou a St. Louis em 23 de setembro de 1806. Foi a primeira expedição oficial dos Estados Unidos a cruzar o continente e voltar.',
             'The expedition left near St. Louis on 14 May 1804, reached the Pacific in November 1805 and returned to St. Louis on 23 September 1806. It was the first official United States expedition to cross the continent and come back.',
             'La expedición salió de cerca de San Luis el 14 de mayo de 1804, llegó al Pacífico en noviembre de 1805 y volvió a San Luis el 23 de septiembre de 1806. Fue la primera expedición oficial de Estados Unidos en cruzar el continente y volver.',
             'L’expédition partit des environs de Saint-Louis le 14 mai 1804, atteignit le Pacifique en novembre 1805 et revint à Saint-Louis le 23 septembre 1806. Ce fut la première expédition officielle des États-Unis à traverser le continent et à en revenir.')
NAO_FLOYD = L('A causa da morte do sargento Charles Floyd, em agosto de 1804: a explicação mais aceita é apendicite com peritonite, mas é um diagnóstico feito muito depois, pelos sintomas descritos nos diários.',
              'The cause of Sergeant Charles Floyd’s death in August 1804: the most accepted explanation is appendicitis with peritonitis, but it is a diagnosis made much later, from the symptoms described in the journals.',
              'La causa de la muerte del sargento Charles Floyd, en agosto de 1804: la explicación más aceptada es apendicitis con peritonitis, pero es un diagnóstico hecho mucho después, por los síntomas descritos en los diarios.',
              'La cause de la mort du sergent Charles Floyd, en août 1804 : l’explication la plus admise est une appendicite avec péritonite, mais c’est un diagnostic posé bien plus tard, d’après les symptômes décrits dans les journaux.')
ESPEC_AJUDA = L('Muitos historiadores acham que, sem os cavalos dos shoshone e a comida e as canoas dos nez perce, a expedição não teria passado das montanhas. É uma hipótese razoável, mas impossível de provar.',
                'Many historians think that without the Shoshone horses and the food and canoes of the Nez Perce, the expedition would not have got past the mountains. It is a reasonable hypothesis, but impossible to prove.',
                'Muchos historiadores creen que, sin los caballos de los shoshone y la comida y las canoas de los nez percé, la expedición no habría pasado las montañas. Es una hipótesis razonable, pero imposible de probar.',
                'Beaucoup d’historiens pensent que, sans les chevaux des Shoshones et la nourriture et les canots des Nez-Percés, l’expédition n’aurait pas franchi les montagnes. C’est une hypothèse raisonnable, mais impossible à prouver.')

# Lugares comuns (posições aproximadas) e a rota de ida (St. Louis → Fort Clatsop), simplificada.
SL = (-90.20, 38.63)    # St. Louis
FM = (-101.27, 47.30)   # Fort Mandan
FC = (-123.88, 46.13)   # Fort Clatsop
ROTA = [SL, (-94.6, 39.1), (-95.9, 41.4), (-96.4, 42.5), (-100.35, 44.37), FM, (-104.0, 47.98), (-108.5, 47.6),
        (-111.3, 47.5), (-111.55, 45.9), (-113.45, 44.97), (-114.1, 46.75), (-114.58, 46.63), (-116.26, 46.48),
        (-117.02, 46.42), (-119.04, 46.23), (-121.18, 45.6), (-122.7, 45.6), (-123.83, 46.19), FC]

# Foto da seção conjunta (a mesma nos dois perfis) e o crédito dela.
FOTO_DUPLA = dict(alt=L('Pintura de canoas num rio largo e enevoado: indígenas numa canoa à esquerda e homens da expedição em outra, à direita, com penhascos e floresta ao fundo',
                  'Painting of canoes on a wide, misty river: Native Americans in a canoe on the left and men of the expedition in another on the right, with cliffs and forest behind',
                  'Pintura de canoas en un río ancho y brumoso: indígenas en una canoa a la izquierda y hombres de la expedición en otra, a la derecha, con acantilados y bosque al fondo',
                  'Peinture de canots sur un large fleuve brumeux : des Amérindiens dans un canot à gauche et des hommes de l’expédition dans un autre, à droite, avec des falaises et une forêt au fond'),
            cap=L('Lewis e Clark no baixo rio Columbia, pintura de Charles Marion Russell, 1905. Domínio público, via Wikimedia Commons.',
                  'Lewis and Clark on the Lower Columbia, painting by Charles Marion Russell, 1905. Public domain, via Wikimedia Commons.',
                  'Lewis y Clark en el bajo río Columbia, pintura de Charles Marion Russell, 1905. Dominio público, vía Wikimedia Commons.',
                  'Lewis et Clark sur le bas Columbia, peinture de Charles Marion Russell, 1905. Domaine public, via Wikimedia Commons.'))
CRED_DUPLA = dict(txt=L('Lewis e Clark no baixo rio Columbia, Charles Marion Russell, 1905. Domínio público.', 'Lewis and Clark on the Lower Columbia, Charles Marion Russell, 1905. Public domain.', 'Lewis y Clark en el bajo río Columbia, Charles Marion Russell, 1905. Dominio público.', 'Lewis et Clark sur le bas Columbia, Charles Marion Russell, 1905. Domaine public.'),
                arquivo='Lewis and clark-expedition.jpg')

CAT = dict(cat_id='3ca7ba1b1cf47e2951658d73e2dd0901', categorias='Rios e grandes descidas',
           cat_nome=L('Rios e grandes descidas', 'Rivers and great descents', 'Ríos y grandes descensos', 'Fleuves et grandes descentes'))
