# Parte comum da dupla Walter Harper + Hudson Stuck (18/12/2026, chat "WAS Inicial 18"). Regra das duplas
# (Alberto, 17/12 11h28): cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro.
# Substitui, para o futuro, o perfil conjunto antigo /explorers/harper-and-stuck (item 6b08a2d63285b40fa1932856), que fica
# no ar enquanto as referências a ele (Neste dia, rotas, linha do tempo, Recordes, busca, mini mapa) não forem migradas.
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Walter Harper" e "Hudson Stuck"; texto do perfil conjunto antigo da WAS.
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('A dupla: a primeira subida do Denali, 1913', 'The partnership: the first ascent of Denali, 1913',
       'La pareja: la primera ascensión al Denali, 1913', 'Le duo : la première ascension du Denali, 1913')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'stuck' (no perfil de Harper) ou 'harper' (no perfil de Stuck)."""
    h = '[[Walter Harper|/explorers/walter-harper]]' if outro == 'harper' else 'Walter Harper'
    s = '[[Hudson Stuck|/explorers/hudson-stuck]]' if outro == 'stuck' else 'Hudson Stuck'
    return dict(id='dupla', foto=1, h2=H2, ps=L(
        [f'Em 1913, o arcediago {s}, que sonhava havia anos com o Denali, montou uma expedição pequena: o guia Harry Karstens, que dividia com ele o comando; o missionário Robert Tatum, cozinheiro do grupo; e o jovem {h}, seu intérprete e condutor de trenó. Dois adolescentes gwich’in da escola da missão, John Fredson e Esaias George, cuidaram do acampamento-base e dos cães. Em 1910, mineiros de Fairbanks tinham chegado ao Pico Norte, mais baixo; o cume principal, o Pico Sul, continuava intocado.',
         'A expedição saiu de Nenana em 17 de março, com dois trenós e 14 cães, e levou oito dias até Eureka, nas minas de Kantishna. Subiu a geleira Muldrow, cheia de fendas, sobreviveu a um incêndio na barraca e passou três semanas abrindo degraus na crista hoje chamada Karstens, revirada por um terremoto no ano anterior. Em 6 de junho, o grupo armou o último acampamento, a cerca de 5.500 metros.',
         'Em 7 de junho saíram às 4 da manhã. À 1h30 da tarde, Harper, que ia na frente abrindo a trilha, pisou no cume, seguido por Karstens, Tatum e Stuck. Ficaram uma hora e meia no alto, mediram a pressão e a temperatura para calcular a altitude e ergueram uma bandeira que Tatum costurou com lenços de seda, além de uma cruz. A descida até o acampamento-base levou só dois dias, e em 20 de junho estavam de volta em Tanana, três meses depois da partida.'],
        [f'In 1913 Archdeacon {s}, who had dreamed of Denali for years, put together a small expedition: the guide Harry Karstens, who shared the command with him; the missionary Robert Tatum, the party’s cook; and the young {h}, his interpreter and dog driver. Two Gwich’in teenagers from the mission school, John Fredson and Esaias George, looked after the base camp and the dogs. In 1910 miners from Fairbanks had reached the lower North Peak; the main summit, the South Peak, was still untouched.',
         'The expedition left Nenana on 17 March with two sleds and 14 dogs, and took eight days to reach Eureka, in the Kantishna mines. It climbed the crevasse-filled Muldrow Glacier, survived a tent fire and spent three weeks cutting steps up the ridge now called Karstens Ridge, which an earthquake had shattered the year before. On 6 June the party set up its last camp, at about 5,500 metres.',
         'On 7 June they left at 4 in the morning. At 1:30 in the afternoon Harper, who was in front breaking trail, stepped onto the summit, followed by Karstens, Tatum and Stuck. They spent an hour and a half on top, measured pressure and temperature to work out the altitude, and raised a flag that Tatum had sewn from silk handkerchiefs, as well as a cross. The descent to base camp took only two days, and on 20 June they were back in Tanana, three months after setting out.'],
        [f'En 1913, el archidiácono {s}, que soñaba desde hacía años con el Denali, formó una expedición pequeña: el guía Harry Karstens, que compartía con él el mando; el misionero Robert Tatum, cocinero del grupo; y el joven {h}, su intérprete y conductor de trineo. Dos adolescentes gwich’in de la escuela de la misión, John Fredson y Esaias George, cuidaron del campamento base y de los perros. En 1910, unos mineros de Fairbanks habían llegado al Pico Norte, más bajo; la cumbre principal, el Pico Sur, seguía intacta.',
         'La expedición salió de Nenana el 17 de marzo, con dos trineos y 14 perros, y tardó ocho días en llegar a Eureka, en las minas de Kantishna. Subió el glaciar Muldrow, lleno de grietas, sobrevivió a un incendio en la tienda y pasó tres semanas abriendo escalones en la arista hoy llamada Karstens, destrozada por un terremoto el año anterior. El 6 de junio, el grupo montó el último campamento, a unos 5.500 metros.',
         'El 7 de junio salieron a las 4 de la mañana. A la 1.30 de la tarde, Harper, que iba delante abriendo huella, pisó la cumbre, seguido por Karstens, Tatum y Stuck. Pasaron una hora y media arriba, midieron la presión y la temperatura para calcular la altitud y alzaron una bandera que Tatum había cosido con pañuelos de seda, además de una cruz. El descenso hasta el campamento base llevó solo dos días, y el 20 de junio estaban de vuelta en Tanana, tres meses después de la partida.'],
        [f'En 1913, l’archidiacre {s}, qui rêvait depuis des années du Denali, forma une petite expédition : le guide Harry Karstens, qui partageait avec lui le commandement ; le missionnaire Robert Tatum, cuisinier du groupe ; et le jeune {h}, son interprète et conducteur de traîneau. Deux adolescents gwich’in de l’école de la mission, John Fredson et Esaias George, s’occupèrent du camp de base et des chiens. En 1910, des mineurs de Fairbanks avaient atteint le pic Nord, plus bas ; le sommet principal, le pic Sud, restait vierge.',
         'L’expédition quitta Nenana le 17 mars, avec deux traîneaux et 14 chiens, et mit huit jours pour atteindre Eureka, dans les mines de Kantishna. Elle remonta le glacier Muldrow, plein de crevasses, survécut à un incendie de tente et passa trois semaines à tailler des marches sur l’arête appelée aujourd’hui Karstens, bouleversée par un séisme l’année précédente. Le 6 juin, le groupe installa son dernier camp, à environ 5 500 mètres.',
         'Le 7 juin, ils partirent à 4 heures du matin. À 13 h 30, Harper, qui ouvrait la trace en tête, posa le pied au sommet, suivi de Karstens, Tatum et Stuck. Ils restèrent une heure et demie en haut, mesurèrent la pression et la température pour calculer l’altitude et hissèrent un drapeau que Tatum avait cousu avec des mouchoirs de soie, ainsi qu’une croix. La descente jusqu’au camp de base ne prit que deux jours, et le 20 juin ils étaient de retour à Tanana, trois mois après le départ.']))


# Certezas comuns aos dois perfis.
CONF_EXP = L('A expedição saiu de Nenana em 17 de março de 1913 e chegou ao cume sul do Denali, o ponto mais alto da América do Norte, em 7 de junho de 1913. Walter Harper foi o primeiro a pisar no alto, seguido por Harry Karstens, Robert Tatum e Hudson Stuck.',
             'The expedition left Nenana on 17 March 1913 and reached the south summit of Denali, the highest point in North America, on 7 June 1913. Walter Harper was the first to stand on top, followed by Harry Karstens, Robert Tatum and Hudson Stuck.',
             'La expedición salió de Nenana el 17 de marzo de 1913 y llegó a la cumbre sur del Denali, el punto más alto de América del Norte, el 7 de junio de 1913. Walter Harper fue el primero en pisar la cima, seguido por Harry Karstens, Robert Tatum y Hudson Stuck.',
             'L’expédition quitta Nenana le 17 mars 1913 et atteignit le sommet sud du Denali, le point culminant de l’Amérique du Nord, le 7 juin 1913. Walter Harper fut le premier au sommet, suivi de Harry Karstens, Robert Tatum et Hudson Stuck.')
NAO_MASTRO = L('A subida dos mineiros de 1910 ao Pico Norte foi posta em dúvida por muito tempo. A principal confirmação é o relato de Stuck, que contou ter visto de binóculo, em 1913, o mastro que eles deixaram lá.',
               'The 1910 miners’ climb of the North Peak was doubted for a long time. The main confirmation is Stuck’s account: he said that in 1913 he saw through binoculars the pole they had left there.',
               'La subida de los mineros de 1910 al Pico Norte fue puesta en duda durante mucho tiempo. La principal confirmación es el relato de Stuck, que contó haber visto con prismáticos, en 1913, el mástil que dejaron allí.',
               'L’ascension du pic Nord par les mineurs de 1910 a longtemps été mise en doute. La principale confirmation est le récit de Stuck, qui raconta avoir vu à la jumelle, en 1913, le mât qu’ils y avaient laissé.')
ESPEC_EQUIPE = L('Muitos acham que, sem a experiência de Harper com neve, gelo e cães e sem a carne caçada por John Fredson no acampamento-base, a expedição não teria chegado ao cume. É uma hipótese razoável, mas impossível de provar.',
                 'Many people think that without Harper’s experience with snow, ice and dogs, and without the meat John Fredson hunted at base camp, the expedition would not have reached the summit. It is a reasonable hypothesis, but impossible to prove.',
                 'Muchos creen que, sin la experiencia de Harper con la nieve, el hielo y los perros, y sin la carne que John Fredson cazaba en el campamento base, la expedición no habría llegado a la cumbre. Es una hipótesis razonable, pero imposible de probar.',
                 'Beaucoup pensent que, sans l’expérience de Harper de la neige, de la glace et des chiens, et sans la viande chassée par John Fredson au camp de base, l’expédition n’aurait pas atteint le sommet. C’est une hypothèse raisonnable, mais impossible à prouver.')

# Lugares comuns (posições aproximadas) e a rota de 1913 (Nenana → Eureka de trenó; Muldrow e crista Karstens até o cume), simplificada.
NE = (-149.09, 64.56)   # Nenana
DE = (-151.01, 63.07)   # cume do Denali
FY = (-145.27, 66.56)   # Fort Yukon
ROTA = [NE, (-149.9, 64.7), (-150.9, 64.75), (-151.2, 64.4), (-151.0, 64.0), (-150.98, 63.53), (-150.7, 63.42),
        (-150.8, 63.25), (-150.95, 63.13), DE]

# Foto da seção conjunta (a mesma nos dois perfis) e o crédito dela.
FOTO_DUPLA = dict(alt=L('Foto antiga em tom sépia de uma grande parede de gelo e rocha, com um acampamento de barracas, cães e trenós na neve, em primeiro plano',
                  'Old sepia photo of a great wall of ice and rock, with a camp of tents, dogs and sleds on the snow in the foreground',
                  'Foto antigua en tono sepia de una gran pared de hielo y roca, con un campamento de tiendas, perros y trineos sobre la nieve en primer plano',
                  'Photo ancienne sépia d’une grande paroi de glace et de roche, avec un camp de tentes, de chiens et de traîneaux sur la neige au premier plan'),
            cap=L('A grande cascata de gelo, de quase 1.200 metros, por onde a geleira Harper desce para a geleira Muldrow, e um acampamento da expedição de 1913. Foto publicada no livro The Ascent of Denali, de Hudson Stuck. Domínio público, via Wikimedia Commons.',
                  'The great icefall, nearly 1,200 metres high, where the Harper Glacier drops into the Muldrow Glacier, and a camp of the 1913 expedition. Photo published in Hudson Stuck’s book The Ascent of Denali. Public domain, via Wikimedia Commons.',
                  'La gran cascada de hielo, de casi 1.200 metros, por donde el glaciar Harper desciende al glaciar Muldrow, y un campamento de la expedición de 1913. Foto publicada en el libro The Ascent of Denali, de Hudson Stuck. Dominio público, vía Wikimedia Commons.',
                  'La grande chute de glace, haute de près de 1 200 mètres, par laquelle le glacier Harper descend vers le glacier Muldrow, et un camp de l’expédition de 1913. Photo publiée dans le livre The Ascent of Denali, de Hudson Stuck. Domaine public, via Wikimedia Commons.'))
CRED_DUPLA = dict(txt=L('Acampamento da expedição de 1913 abaixo de uma parede de gelo, foto publicada em The Ascent of Denali, de Hudson Stuck. Domínio público.',
                        'Camp of the 1913 expedition below an ice wall, photo published in The Ascent of Denali, by Hudson Stuck. Public domain.',
                        'Campamento de la expedición de 1913 bajo una pared de hielo, foto publicada en The Ascent of Denali, de Hudson Stuck. Dominio público.',
                        'Camp de l’expédition de 1913 sous une paroi de glace, photo publiée dans The Ascent of Denali, de Hudson Stuck. Domaine public.'),
                  arquivo='Ascent of McKinley 01.jpg')

CAT = dict(cat_id='a634eb561b2de3972adfc227807dad19', categorias='Montanhas',
           cat_nome=L('Montanhas', 'Mountains', 'Montañas', 'Montagnes'))
