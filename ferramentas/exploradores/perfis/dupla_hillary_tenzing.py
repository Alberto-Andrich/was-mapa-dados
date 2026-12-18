# Parte comum da dupla Edmund Hillary + Tenzing Norgay (18/12/2026, chat "WAS Inicial 10"). Regra das duplas
# (Alberto, 17/12 11h28): cada pessoa tem o seu perfil, com uma seção conjunta de texto igual nos dois e um link para o outro.
# Substitui, para o futuro, o perfil conjunto antigo /explorers/hillary-and-tenzing (item 6b0855ec189f4eeea850792f), que fica
# no ar enquanto as referências a ele (Neste dia, Laços, rotas, linha do tempo, mini mapa) não forem migradas (LEIA ## 32).
# Fontes desta parte (lidas em 18/12/2026): Wikipédia (en) "Edmund Hillary" e "Tenzing Norgay"; texto do perfil conjunto
# antigo da WAS (expedição de 1953). Quem pisou primeiro: os dois disseram por anos "juntos"; a autobiografia de Tenzing
# (Man of Everest / Tiger of the Snows, 1955, escrita com James Ramsey Ullman) diz que Hillary pisou primeiro.
def L(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}

H2 = L('A dupla: o cume do Everest, 29 de maio de 1953', 'The partnership: the summit of Everest, 29 May 1953',
       'La pareja: la cima del Everest, 29 de mayo de 1953', 'Le duo : le sommet de l’Everest, 29 mai 1953')


def secao(outro):
    """Seção conjunta. Texto visível igual nos dois perfis; só o nome da outra pessoa vira link.
    outro = 'tenzing' (no perfil de Hillary) ou 'hillary' (no perfil de Tenzing)."""
    h = '[[Edmund Hillary|/explorers/edmund-hillary]]' if outro == 'hillary' else 'Edmund Hillary'
    t = '[[Tenzing Norgay|/explorers/tenzing-norgay]]' if outro == 'tenzing' else 'Tenzing Norgay'
    return dict(id='dupla', foto=1, h2=H2, ps=L(
        [f'Em 1953, a expedição britânica chefiada pelo coronel John Hunt levou ao Everest centenas de carregadores e toneladas de equipamento. Entre os alpinistas estavam o neozelandês {h}, apicultor, e o sherpa {t}, que já tinha ido à montanha mais vezes que qualquer outra pessoa. Em 26 de maio, a primeira dupla, Tom Bourdillon e Charles Evans, chegou ao Cume Sul, mas teve de voltar. Era a vez dos dois.',
         'Eles passaram a noite de 28 de maio numa barraca minúscula a cerca de 8.500 metros. De manhã, as botas de Hillary estavam congeladas e ele teve de esquentá-las no fogareiro. Subiram pela aresta do cume e venceram um paredão de rocha e gelo de uns 12 metros, que hoje se chama Degrau Hillary. Às 11h30 de 29 de maio de 1953, estavam no ponto mais alto da Terra.',
         'Ficaram uns 15 minutos lá em cima. Hillary fotografou Tenzing com a piqueta erguida, cheia de bandeiras. Tenzing deixou no cume doces e um pequeno lápis como oferenda à montanha, que os sherpas chamam de Chomolungma. A notícia chegou a Londres em 2 de junho, dia da coroação da rainha Elizabeth II. Por anos, os dois disseram apenas que tinham chegado juntos. Em 1955, a autobiografia de Tenzing contou que Hillary deu o último passo primeiro.'],
        [f'In 1953 the British expedition led by Colonel John Hunt took hundreds of porters and tons of equipment to Everest. Among the climbers were the New Zealand beekeeper {h} and the Sherpa {t}, who had already been to the mountain more often than anyone else. On 26 May the first pair, Tom Bourdillon and Charles Evans, reached the South Summit but had to turn back. It was the two men’s turn.',
         'They spent the night of 28 May in a tiny tent at about 8,500 metres. In the morning Hillary’s boots were frozen and he had to thaw them over the stove. They climbed the summit ridge and overcame a wall of rock and ice about 12 metres high, now called the Hillary Step. At 11.30 a.m. on 29 May 1953 they stood on the highest point on Earth.',
         'They stayed about 15 minutes at the top. Hillary photographed Tenzing holding up his ice axe, hung with flags. Tenzing left sweets and a small pencil on the summit as an offering to the mountain, which the Sherpas call Chomolungma. The news reached London on 2 June, the day of Queen Elizabeth II’s coronation. For years the two said only that they had arrived together. In 1955 Tenzing’s autobiography revealed that Hillary took the last step first.'],
        [f'En 1953, la expedición británica dirigida por el coronel John Hunt llevó al Everest cientos de porteadores y toneladas de equipo. Entre los alpinistas estaban el neozelandés {h}, apicultor, y el sherpa {t}, que ya había ido a la montaña más veces que nadie. El 26 de mayo, la primera pareja, Tom Bourdillon y Charles Evans, llegó a la Cima Sur, pero tuvo que volver. Era el turno de los dos.',
         'Pasaron la noche del 28 de mayo en una tienda diminuta a unos 8.500 metros. Por la mañana, las botas de Hillary estaban congeladas y tuvo que calentarlas en el hornillo. Subieron por la arista de la cumbre y superaron una pared de roca y hielo de unos 12 metros, que hoy se llama Escalón Hillary. A las 11.30 del 29 de mayo de 1953 estaban en el punto más alto de la Tierra.',
         'Se quedaron unos 15 minutos arriba. Hillary fotografió a Tenzing con el piolet en alto, lleno de banderas. Tenzing dejó en la cima dulces y un lápiz pequeño como ofrenda a la montaña, que los sherpas llaman Chomolungma. La noticia llegó a Londres el 2 de junio, día de la coronación de la reina Isabel II. Durante años, los dos dijeron solo que habían llegado juntos. En 1955, la autobiografía de Tenzing contó que Hillary dio el último paso primero.'],
        [f'En 1953, l’expédition britannique dirigée par le colonel John Hunt emmena à l’Everest des centaines de porteurs et des tonnes de matériel. Parmi les alpinistes figuraient le Néo-Zélandais {h}, apiculteur, et le sherpa {t}, qui était déjà allé sur la montagne plus souvent que quiconque. Le 26 mai, la première cordée, Tom Bourdillon et Charles Evans, atteignit le sommet Sud mais dut redescendre. C’était au tour des deux hommes.',
         'Ils passèrent la nuit du 28 mai dans une minuscule tente vers 8 500 mètres. Au matin, les chaussures de Hillary étaient gelées et il dut les réchauffer sur le réchaud. Ils gravirent l’arête sommitale et franchirent une paroi de rocher et de glace d’environ 12 mètres, appelée aujourd’hui le ressaut Hillary. À 11 h 30, le 29 mai 1953, ils étaient au point le plus haut de la Terre.',
         'Ils restèrent environ 15 minutes au sommet. Hillary photographia Tenzing brandissant son piolet orné de drapeaux. Tenzing laissa au sommet des bonbons et un petit crayon, en offrande à la montagne que les sherpas appellent Chomolungma. La nouvelle parvint à Londres le 2 juin, jour du couronnement de la reine Élisabeth II. Pendant des années, les deux hommes dirent seulement qu’ils étaient arrivés ensemble. En 1955, l’autobiographie de Tenzing révéla que Hillary avait fait le dernier pas le premier.']))


# Certezas comuns aos dois perfis.
CONF_CUME = L('Hillary e Tenzing chegaram ao cume do Everest em 29 de maio de 1953, por volta das 11h30, com a expedição britânica de John Hunt. Foram as primeiras pessoas a chegar lá com subida confirmada.',
              'Hillary and Tenzing reached the summit of Everest on 29 May 1953, at about 11.30 a.m., with John Hunt’s British expedition. They were the first people confirmed to have got there.',
              'Hillary y Tenzing llegaron a la cima del Everest el 29 de mayo de 1953, hacia las 11.30, con la expedición británica de John Hunt. Fueron las primeras personas en llegar allí con ascenso confirmado.',
              'Hillary et Tenzing atteignirent le sommet de l’Everest le 29 mai 1953, vers 11 h 30, avec l’expédition britannique de John Hunt. Ce furent les premières personnes dont l’arrivée là-haut est confirmée.')
NAO_PRIMEIRO = L('Quem pisou primeiro no cume: depende de quem conta. Por anos os dois disseram "juntos", como uma equipe. A autobiografia de Tenzing (1955) diz que Hillary pisou primeiro; Hillary, nos seus relatos, preferiu descrever a chegada como um esforço conjunto.',
                 'Who stepped onto the summit first: it depends on who tells it. For years both said "together", as a team. Tenzing’s autobiography (1955) says Hillary stepped up first; Hillary, in his own accounts, preferred to describe the arrival as a joint effort.',
                 'Quién pisó primero la cima: depende de quién lo cuente. Durante años los dos dijeron "juntos", como un equipo. La autobiografía de Tenzing (1955) dice que Hillary pisó primero; Hillary, en sus relatos, prefirió describir la llegada como un esfuerzo conjunto.',
                 'Qui a posé le pied le premier au sommet : cela dépend de qui raconte. Pendant des années, tous deux dirent « ensemble », comme une équipe. L’autobiographie de Tenzing (1955) dit que Hillary passa le premier ; Hillary, dans ses récits, préféra décrire l’arrivée comme un effort commun.')
ESPEC_MALLORY = L('Se George Mallory e Andrew Irvine chegaram ao cume em 1924, antes de morrer na montanha, ninguém sabe. É especulação: não há prova, e o primeiro cume confirmado continua sendo o de 1953.',
                  'Whether George Mallory and Andrew Irvine reached the summit in 1924, before dying on the mountain, nobody knows. It is speculation: there is no proof, and the first confirmed summit is still that of 1953.',
                  'Si George Mallory y Andrew Irvine llegaron a la cima en 1924, antes de morir en la montaña, nadie lo sabe. Es especulación: no hay prueba, y la primera cima confirmada sigue siendo la de 1953.',
                  'Personne ne sait si George Mallory et Andrew Irvine atteignirent le sommet en 1924, avant de mourir sur la montagne. C’est une spéculation : il n’y a aucune preuve, et le premier sommet confirmé reste celui de 1953.')

# Lugares comuns (posições aproximadas).
EV = (86.925, 27.988)   # Everest
TB = (86.764, 27.836)   # Tengboche

# Foto da seção conjunta (a mesma nos dois perfis) e o crédito dela.
FOTO_DUPLA = dict(alt=L('Foto antiga em preto e branco: dois alpinistas sorrindo lado a lado, com óculos de neve na testa, roupas de frio e máscaras de oxigênio no peito',
                  'Old black-and-white photo: two climbers smiling side by side, with snow goggles on their foreheads, cold-weather clothing and oxygen masks on their chests',
                  'Foto antigua en blanco y negro: dos alpinistas sonriendo lado a lado, con gafas de nieve en la frente, ropa de abrigo y máscaras de oxígeno en el pecho',
                  'Photo ancienne en noir et blanc : deux alpinistes souriant côte à côte, lunettes de glacier sur le front, vêtements chauds et masques à oxygène sur la poitrine'),
            cap=L('Hillary (à esquerda) e Tenzing depois do cume, em 1953. Foto do acervo de Jamling Tenzing Norgay, filho de Tenzing, CC BY-SA 3.0, via Wikimedia Commons.',
                  'Hillary (left) and Tenzing after the summit, in 1953. Photo from the collection of Jamling Tenzing Norgay, Tenzing’s son, CC BY-SA 3.0, via Wikimedia Commons.',
                  'Hillary (a la izquierda) y Tenzing después de la cima, en 1953. Foto del archivo de Jamling Tenzing Norgay, hijo de Tenzing, CC BY-SA 3.0, vía Wikimedia Commons.',
                  'Hillary (à gauche) et Tenzing après le sommet, en 1953. Photo de la collection de Jamling Tenzing Norgay, fils de Tenzing, CC BY-SA 3.0, via Wikimedia Commons.'))
CRED_DUPLA = dict(txt=L('Hillary e Tenzing, 1953. Acervo de Jamling Tenzing Norgay. CC BY-SA 3.0.', 'Hillary and Tenzing, 1953. Collection of Jamling Tenzing Norgay. CC BY-SA 3.0.', 'Hillary y Tenzing, 1953. Archivo de Jamling Tenzing Norgay. CC BY-SA 3.0.', 'Hillary et Tenzing, 1953. Collection de Jamling Tenzing Norgay. CC BY-SA 3.0.'),
                arquivo='Edmund Hillary and Tenzing Norgay.jpg')
