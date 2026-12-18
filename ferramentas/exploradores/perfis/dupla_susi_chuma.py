# Parte comum da dupla Susi + Chuma (18/12/2026, chat "WAS Inicial 20"). Regra das duplas (Alberto, 17/12 11h28):
# cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro.
# Substitui, para o futuro, o perfil conjunto antigo /explorers/susi-and-chuma (Heróis Invisíveis), que fica no ar
# enquanto as referências a ele (lista dos Heróis Invisíveis, Home, busca) não forem migradas.
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Chuma and Susi" (id perfil-wp-chuma no workflow
# hemeroteca-busca.yml), que cita Waller (ed.), The Last Journals of David Livingstone (1874), Stanley (1872), Pettitt (2007)
# e Ross (2002); texto do perfil conjunto antigo da WAS (13/12/2026).
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('A última viagem de Livingstone e a travessia até o mar', 'Livingstone’s last journey and the crossing to the sea',
       'El último viaje de Livingstone y la travesía hasta el mar', 'Le dernier voyage de Livingstone et la traversée jusqu’à la mer')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'chuma' (no perfil de Susi) ou 'susi' (no perfil de Chuma)."""
    s = '[[Susi|/explorers/abdullah-susi]]' if outro == 'susi' else 'Susi'
    c = '[[Chuma|/explorers/james-chuma]]' if outro == 'chuma' else 'Chuma'
    return dict(id='travessia', foto=1, stats=1, h2=H2, ps=L(
        [f'Em 1866, David Livingstone partiu de Zanzibar para procurar as nascentes do Nilo. Quase todos os que começaram a viagem foram embora ao longo dos anos; {s} e {c} ficaram até o fim. Estavam em Ujiji, no lago Tanganica, quando Henry Morton Stanley chegou, em 1871, e seguiram com Livingstone quando Stanley partiu. Nos pântanos do Bangweulu, em 1873, carregavam o explorador doente nos braços para atravessar os rios e, por fim, numa liteira.',
         f'No fim de abril de 1873, o grupo chegou à aldeia do chefe Chitambo, em Ilala, na atual Zâmbia. Livingstone morreu nessa noite. {s} e {c} reuniram todos para abrir e listar as caixas dele e foram escolhidos por unanimidade para chefiar a caravana. O coração foi enterrado ao pé de uma árvore mvula, numa cerimônia cristã; o corpo foi seco durante duas semanas e envolvido num cilindro de casca de árvore.',
         'Começou então uma caminhada de mais de 1.600 km até o litoral, com doenças, uma luta numa aldeia que lhes negou passagem e a recusa ao pedido do britânico Verney Lovett Cameron, perto de Tabora, de enterrar o corpo ali. Em fevereiro de 1874, chegaram a Bagamoyo, na atual Tanzânia, de onde o corpo seguiu para Londres. Os dois chegaram depois do funeral na Abadia de Westminster, mas, durante quatro meses, ajudaram Horace Waller a preparar os últimos diários de Livingstone e receberam a medalha da Real Sociedade Geográfica.'],
        [f'In 1866 David Livingstone set out from Zanzibar to look for the sources of the Nile. Almost everyone who began the journey left over the years; {s} and {c} stayed to the end. They were at Ujiji, on Lake Tanganyika, when Henry Morton Stanley arrived in 1871, and went on with Livingstone when Stanley left. In the Bangweulu swamps, in 1873, they carried the sick explorer in their arms across the rivers and, in the end, on a litter.',
         f'At the end of April 1873 the party reached the village of chief Chitambo, in Ilala, in today’s Zambia. Livingstone died that night. {s} and {c} gathered everyone to open and list his boxes and were chosen unanimously to lead the caravan. The heart was buried at the foot of a mvula tree, in a Christian ceremony; the body was dried for two weeks and wrapped in a cylinder of bark.',
         'Then began a walk of more than 1,600 km to the coast, with illness, a fight at a village that refused them passage and the refusal of the request by the Briton Verney Lovett Cameron, near Tabora, to bury the body there. In February 1874 they reached Bagamoyo, in today’s Tanzania, from where the body went on to London. The two arrived after the funeral in Westminster Abbey, but for four months they helped Horace Waller prepare Livingstone’s last journals and received the medal of the Royal Geographical Society.'],
        [f'En 1866, David Livingstone partió de Zanzíbar para buscar las fuentes del Nilo. Casi todos los que empezaron el viaje se fueron con los años; {s} y {c} se quedaron hasta el final. Estaban en Ujiji, en el lago Tanganica, cuando llegó Henry Morton Stanley, en 1871, y siguieron con Livingstone cuando Stanley se marchó. En los pantanos del Bangweulu, en 1873, cargaban en brazos al explorador enfermo para cruzar los ríos y, al final, en una litera.',
         f'A finales de abril de 1873, el grupo llegó a la aldea del jefe Chitambo, en Ilala, en la actual Zambia. Livingstone murió esa noche. {s} y {c} reunieron a todos para abrir y listar sus cajas y fueron elegidos por unanimidad para dirigir la caravana. El corazón se enterró al pie de un árbol mvula, en una ceremonia cristiana; el cuerpo se secó durante dos semanas y se envolvió en un cilindro de corteza.',
         'Empezó entonces una caminata de más de 1.600 km hasta la costa, con enfermedades, una pelea en una aldea que les negó el paso y el rechazo al pedido del británico Verney Lovett Cameron, cerca de Tabora, de enterrar allí el cuerpo. En febrero de 1874 llegaron a Bagamoyo, en la actual Tanzania, desde donde el cuerpo siguió a Londres. Los dos llegaron después del funeral en la Abadía de Westminster, pero durante cuatro meses ayudaron a Horace Waller a preparar los últimos diarios de Livingstone y recibieron la medalla de la Real Sociedad Geográfica.'],
        [f'En 1866, David Livingstone partit de Zanzibar à la recherche des sources du Nil. Presque tous ceux qui avaient commencé le voyage partirent au fil des années ; {s} et {c} restèrent jusqu’au bout. Ils étaient à Ujiji, sur le lac Tanganyika, quand Henry Morton Stanley arriva, en 1871, et continuèrent avec Livingstone quand Stanley repartit. Dans les marais du Bangweulu, en 1873, ils portaient l’explorateur malade dans leurs bras pour traverser les rivières et, à la fin, sur une litière.',
         f'À la fin d’avril 1873, le groupe atteignit le village du chef Chitambo, à Ilala, dans l’actuelle Zambie. Livingstone mourut cette nuit-là. {s} et {c} réunirent tout le monde pour ouvrir et inventorier ses caisses et furent choisis à l’unanimité pour diriger la caravane. Le cœur fut enterré au pied d’un arbre mvula, lors d’une cérémonie chrétienne ; le corps fut séché pendant deux semaines et enveloppé dans un cylindre d’écorce.',
         'Commença alors une marche de plus de 1 600 km jusqu’à la côte, avec des maladies, un combat dans un village qui leur refusait le passage et le refus de la demande du Britannique Verney Lovett Cameron, près de Tabora, d’enterrer le corps sur place. En février 1874, ils atteignirent Bagamoyo, dans l’actuelle Tanzanie, d’où le corps partit pour Londres. Les deux hommes arrivèrent après les funérailles à l’abbaye de Westminster, mais pendant quatre mois ils aidèrent Horace Waller à préparer les derniers carnets de Livingstone et reçurent la médaille de la Royal Geographical Society.']))


# Números da seção conjunta (iguais nos dois perfis).
STATS = [[L('7 anos', '7 years', '7 años', '7 ans'), L('na última viagem de Livingstone, de 1866 a 1873', 'on Livingstone’s last journey, from 1866 to 1873', 'en el último viaje de Livingstone, de 1866 a 1873', 'dans le dernier voyage de Livingstone, de 1866 à 1873')],
         [L('+1.600 km', '+1,600 km', '+1.600 km', '+1 600 km'), L('de Chitambo a Bagamoyo, com o corpo', 'from Chitambo to Bagamoyo, with the body', 'de Chitambo a Bagamoyo, con el cuerpo', 'de Chitambo à Bagamoyo, avec le corps')],
         [L('~9 meses', '~9 months', '~9 meses', '~9 mois'), L('de maio de 1873 a fevereiro de 1874', 'from May 1873 to February 1874', 'de mayo de 1873 a febrero de 1874', 'de mai 1873 à février 1874')],
         [L('4 meses', '4 months', '4 meses', '4 mois'), L('ajudando a editar os últimos diários, em 1874', 'helping to edit the last journals, in 1874', 'ayudando a editar los últimos diarios, en 1874', 'à aider à éditer les derniers carnets, en 1874')]]

# Certezas comuns aos dois perfis.
CONF_DUPLA = L('Susi e Chuma estiveram com Livingstone de 1866 até a morte dele, em Chitambo, por volta de 1º de maio de 1873; foram escolhidos para chefiar a caravana, levaram o corpo e os papéis até Bagamoyo, aonde chegaram em fevereiro de 1874, e receberam a medalha da Real Sociedade Geográfica em 22 de junho de 1874.',
               'Susi and Chuma were with Livingstone from 1866 until his death at Chitambo, around 1 May 1873; they were chosen to lead the caravan, carried the body and the papers to Bagamoyo, which they reached in February 1874, and received the medal of the Royal Geographical Society on 22 June 1874.',
               'Susi y Chuma estuvieron con Livingstone desde 1866 hasta su muerte, en Chitambo, hacia el 1 de mayo de 1873; fueron elegidos para dirigir la caravana, llevaron el cuerpo y los papeles hasta Bagamoyo, adonde llegaron en febrero de 1874, y recibieron la medalla de la Real Sociedad Geográfica el 22 de junio de 1874.',
               'Susi et Chuma furent avec Livingstone de 1866 jusqu’à sa mort, à Chitambo, vers le 1er mai 1873 ; ils furent choisis pour diriger la caravane, portèrent le corps et les papiers jusqu’à Bagamoyo, qu’ils atteignirent en février 1874, et reçurent la médaille de la Royal Geographical Society le 22 juin 1874.')
NAO_DUPLA = L('A distância exata e o número de pessoas do grupo: as fontes falam em mais de mil milhas e em algo entre 60 e 80 pessoas, mas o trajeto real não foi medido.',
              'The exact distance and the size of the party: the sources speak of more than a thousand miles and of something between 60 and 80 people, but the actual route was never measured.',
              'La distancia exacta y el número de personas del grupo: las fuentes hablan de más de mil millas y de entre 60 y 80 personas, pero el trayecto real nunca se midió.',
              'La distance exacte et le nombre de personnes du groupe : les sources parlent de plus de mille milles et de 60 à 80 personnes, mais le trajet réel n’a jamais été mesuré.')
ESPEC_DUPLA = L('O peso de cada um na decisão de levar o corpo: os livros ingleses costumam destacar Susi e Chuma, mas a decisão foi coletiva e incluiu outros, como Jacob Wainwright, que escreveu as cartas do grupo, e mulheres como a cozinheira Halima.',
                'The weight of each in the decision to carry the body: English books tend to single out Susi and Chuma, but the decision was collective and included others, such as Jacob Wainwright, who wrote the party’s letters, and women such as the cook Halima.',
                'El peso de cada uno en la decisión de llevar el cuerpo: los libros ingleses suelen destacar a Susi y Chuma, pero la decisión fue colectiva e incluyó a otros, como Jacob Wainwright, que escribió las cartas del grupo, y a mujeres como la cocinera Halima.',
                'Le poids de chacun dans la décision de porter le corps : les livres anglais mettent souvent en avant Susi et Chuma, mais la décision fut collective et associa d’autres personnes, comme Jacob Wainwright, qui écrivit les lettres du groupe, et des femmes comme la cuisinière Halima.')

# Lugares comuns (posições aproximadas).
CH = (30.33, -12.27)   # Chitambo, Ilala (memorial de Livingstone)
UJ = (29.68, -4.91)    # Ujiji
TA = (32.80, -5.02)    # Tabora (Unyanyembe; Kwihara fica perto)
BA = (38.90, -6.44)    # Bagamoyo
ZA = (39.19, -6.16)    # Zanzibar
# Caminho aproximado do corpo, de Chitambo a Bagamoyo (passando por Tabora).
CAMINHO = [CH, (30.9, -11.0), (31.4, -9.3), (31.9, -7.4), TA, (34.0, -5.6), (35.7, -6.2), (37.3, -6.5), BA]
BBOX = [27.5, 43.5, -18.8, -3.2]

# Foto da seção conjunta (a mesma nos dois perfis).
FOTO_DUPLA = dict(alt=L('Gravura antiga em preto e branco de dois homens africanos de paletó escuro, um ajoelhado à esquerda e outro sentado à direita, ao lado de uma mesa coberta por uma bandeira, com livros, cadernos, mapas, uma espada e um fuzil',
                        'Old black-and-white engraving of two African men in dark jackets, one kneeling on the left and the other seated on the right, beside a table draped with a flag and holding books, notebooks, maps, a sword and a rifle',
                        'Grabado antiguo en blanco y negro de dos hombres africanos con chaqueta oscura, uno arrodillado a la izquierda y otro sentado a la derecha, junto a una mesa cubierta por una bandera, con libros, cuadernos, mapas, una espada y un fusil',
                        'Gravure ancienne en noir et blanc de deux hommes africains en veste sombre, l’un agenouillé à gauche et l’autre assis à droite, à côté d’une table couverte d’un drapeau, avec des livres, des carnets, des cartes, une épée et un fusil'),
                  cap=L('Susi e Chuma com objetos de Livingstone, entre eles os diários e a bandeira que cobriu o caixão, em 1874. Gravura a partir de foto de Allen and Co., Nottingham. Wellcome Collection, CC BY 4.0.',
                        'Susi and Chuma with Livingstone’s belongings, among them the journals and the flag that covered the coffin, in 1874. Engraving from a photograph by Allen and Co., Nottingham. Wellcome Collection, CC BY 4.0.',
                        'Susi y Chuma con objetos de Livingstone, entre ellos los diarios y la bandera que cubrió el ataúd, en 1874. Grabado a partir de una foto de Allen and Co., Nottingham. Wellcome Collection, CC BY 4.0.',
                        'Susi et Chuma avec des objets de Livingstone, dont les carnets et le drapeau qui recouvrit le cercueil, en 1874. Gravure d’après une photographie d’Allen and Co., Nottingham. Wellcome Collection, CC BY 4.0.'))
CRED_DUPLA = dict(txt=L('Susi e Chuma com objetos de Livingstone, gravura a partir de foto de Allen and Co. Wellcome Collection, CC BY 4.0.',
                        'Susi and Chuma with Livingstone’s belongings, engraving from a photograph by Allen and Co. Wellcome Collection, CC BY 4.0.',
                        'Susi y Chuma con objetos de Livingstone, grabado a partir de una foto de Allen and Co. Wellcome Collection, CC BY 4.0.',
                        'Susi et Chuma avec des objets de Livingstone, gravure d’après une photographie d’Allen and Co. Wellcome Collection, CC BY 4.0.'),
                  arquivo="David Livingtone's followers, Susi and Chuma, pictured with Wellcome V0018859.jpg")
IMG_DUPLA = 'David_Livingtone_s_followers__Susi_and_Chuma__pictured_with_-a6c91f47'

CAT = dict(cat_id='75fa537366d532796c7205be5c4d0f79', categorias='Desertos e grandes travessias, Rios e grandes descidas',
           cat_nome=L('Desertos e grandes travessias', 'Deserts and great crossings', 'Desiertos y grandes travesías', 'Déserts et grandes traversées'))
