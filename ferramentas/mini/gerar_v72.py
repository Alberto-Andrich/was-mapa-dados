"""Gera v1/mini/mini-mapa-v72.js a partir da v71 (14/12/2026). Perfil de Gustavo Ziller (dossiê editorial):
cada marcador diz o status (cume, tentativa, trekking, treino), Annapurna como trekking ao Campo Base (2013, não cume),
Denali como tentativa sem cume (2017), Everest com data (23/5/2021), novo ponto da Serra do Curral. Código igual ao da v71."""
import json, sys, copy
src = open('v1/mini/mini-mapa-v71.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:])
fim += a
def t(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
g = CFG['gustavo-ziller']
P = {p[2]['pt']: p for p in g['pts']}
def put(n, sub, desc):
    p = P[n]
    while len(p) < 6: p.append(None)
    p[4] = sub; p[5] = desc
put('Belo Horizonte', t('Origem', 'Home town', 'Origen', 'Origines'),
    t('Onde Gustavo nasceu e construiu a carreira na comunicação e na tecnologia.', 'Where Gustavo was born and built his career in communications and technology.', 'Donde nació Gustavo e hizo carrera en la comunicación y la tecnología.', 'Là où Gustavo est né et a fait carrière dans la communication et les technologies.'))
put('Dedo de Deus', t('Treino, 2016', 'Training, 2016', 'Entrenamiento, 2016', 'Entraînement, 2016'),
    t('Na Serra dos Órgãos (RJ), escalada de treino do projeto 7 Cumes, em agosto de 2016.', 'In the Serra dos Órgãos (Rio de Janeiro), a training climb for the 7 Cumes project, in August 2016.', 'En la Serra dos Órgãos (Río de Janeiro), escalada de entrenamiento del proyecto 7 Cumes, en agosto de 2016.', 'Dans la Serra dos Órgãos (RJ), ascension d’entraînement du projet 7 Cumes, en août 2016.'))
P['Santuário do Annapurna'][2] = t('Campo Base do Annapurna', 'Annapurna Base Camp', 'Campo Base del Annapurna', 'Camp de base de l’Annapurna')
put('Santuário do Annapurna', t('Trekking, 2013', 'Trek, 2013', 'Caminata, 2013', 'Trek, 2013'),
    t('Caminhada até o Campo Base do Annapurna, no Nepal, em 2013 (não o cume do Annapurna I). A viagem virou o livro Escalando Sonhos.', 'A trek to Annapurna Base Camp, in Nepal, in 2013 (not the summit of Annapurna I). The journey became the book Escalando Sonhos.', 'Caminata hasta el Campo Base del Annapurna, en Nepal, en 2013 (no la cumbre del Annapurna I). El viaje se convirtió en el libro Escalando Sonhos.', 'Trek jusqu’au camp de base de l’Annapurna, au Népal, en 2013 (pas le sommet de l’Annapurna I). Ce voyage est devenu le livre Escalando Sonhos.'))
put('Aconcágua', t('Cume, 15/2/2015', 'Summit, 15 Feb 2015', 'Cumbre, 15/2/2015', 'Sommet, 15/2/2015'),
    t('O primeiro cume do projeto 7 Cumes, pela rota Normal. Virou o livro Aconcágua (2016).', 'The first summit of the 7 Cumes project, by the Normal route. It became the book Aconcágua (2016).', 'La primera cumbre del proyecto 7 Cumes, por la ruta Normal. Se convirtió en el libro Aconcágua (2016).', 'Le premier sommet du projet 7 Cumes, par la voie normale. Il est devenu le livre Aconcágua (2016).'))
put('Kilimanjaro', t('Cume, 20/6/2015', 'Summit, 20 Jun 2015', 'Cumbre, 20/6/2015', 'Sommet, 20/6/2015'),
    t('O teto da África, segundo cume do projeto 7 Cumes. Virou o livro Kilimanjaro (2017).', 'The roof of Africa, the second summit of the 7 Cumes project. It became the book Kilimanjaro (2017).', 'El techo de África, segunda cumbre del proyecto 7 Cumes. Se convirtió en el libro Kilimanjaro (2017).', 'Le toit de l’Afrique, deuxième sommet du projet 7 Cumes. Il est devenu le livre Kilimanjaro (2017).'))
put('Elbrus', t('Cume, 12/9/2015', 'Summit, 12 Sep 2015', 'Cumbre, 12/9/2015', 'Sommet, 12/9/2015'),
    t('O ponto mais alto da Europa, no Cáucaso russo: o terceiro cume do projeto.', 'The highest point in Europe, in the Russian Caucasus: the project’s third summit.', 'El punto más alto de Europa, en el Cáucaso ruso: la tercera cumbre del proyecto.', 'Le point culminant de l’Europe, dans le Caucase russe : le troisième sommet du projet.'))
put('Denali', t('Tentativa, 2017', 'Attempt, 2017', 'Intento, 2017', 'Tentative, 2017'),
    t('A montanha mais alta da América do Norte, no Alasca. A equipe voltou do acampamento alto, antes do cume, por causa do tempo.', 'The highest mountain in North America, in Alaska. The team turned back from high camp, before the summit, because of the weather.', 'La montaña más alta de América del Norte, en Alaska. El equipo regresó desde el campamento alto, antes de la cumbre, por el mal tiempo.', 'Le point culminant de l’Amérique du Nord, en Alaska. L’équipe a fait demi-tour au camp d’altitude, avant le sommet, à cause de la météo.'))
put('Maciço Vinson', t('Cume, até 2019', 'Summit, by 2019', 'Cumbre, hasta 2019', 'Sommet, avant 2019'),
    t('O ponto mais alto da Antártica. O cume está na lista de brasileiros no Vinson e na quinta temporada da série, exibida em 2019.', 'The highest point in Antarctica. The summit is in the list of Brazilians on Vinson and in the series’ fifth season, broadcast in 2019.', 'El punto más alto de la Antártida. La cumbre figura en la lista de brasileños en el Vinson y en la quinta temporada de la serie, emitida en 2019.', 'Le point culminant de l’Antarctique. Le sommet figure dans la liste des Brésiliens au Vinson et dans la cinquième saison de la série, diffusée en 2019.'))
put('Everest', t('Cume, 23/5/2021', 'Summit, 23 May 2021', 'Cumbre, 23/5/2021', 'Sommet, 23/5/2021'),
    t('Cume com Gabriel Tarso: o 26º brasileiro na lista do ge e, segundo a imprensa mineira, o primeiro mineiro no topo do mundo.', 'Summit with Gabriel Tarso: the 26th Brazilian in ge’s list and, according to the press in Minas Gerais, the first climber from the state on top of the world.', 'Cumbre con Gabriel Tarso: el 26.º brasileño en la lista de ge y, según la prensa de Minas Gerais, el primer montañista del estado en la cima del mundo.', 'Sommet avec Gabriel Tarso : le 26e Brésilien de la liste de ge et, selon la presse du Minas Gerais, le premier alpiniste de l’État sur le toit du monde.'))
g['pts'].append([-43.93, -19.965, t('Serra do Curral', 'Serra do Curral', 'Serra do Curral', 'Serra do Curral'), 'poi',
    t('Instituto Serra do Curral', 'Instituto Serra do Curral', 'Instituto Serra do Curral', 'Instituto Serra do Curral'),
    t('Gustavo está entre os fundadores do Instituto Serra do Curral e, em 2024, era o diretor-presidente, à frente da recuperação da Trilha da Crista.', 'Gustavo is one of the founders of the Instituto Serra do Curral and, in 2024, was its president, leading the restoration of the Trilha da Crista.', 'Gustavo es uno de los fundadores del Instituto Serra do Curral y, en 2024, era su director-presidente, al frente de la recuperación de la Trilha da Crista.', 'Gustavo compte parmi les fondateurs de l’Instituto Serra do Curral et en était le président en 2024, à la tête de la restauration de la Trilha da Crista.')])
code = src[fim:]
head = src[:a].replace('/* WAS · mini mapa interativo · v71 (14/12/2026)', '/* WAS · mini mapa interativo · v72 (14/12/2026): = v71 + marcadores com status no perfil de Gustavo Ziller. v71 (14/12/2026)', 1)
open('v1/mini/mini-mapa-v72.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + code)
print('ok', len(g['pts']))
