# Leitura: Habeler, Kellas, Roosevelt, Meggers e Uhle (28/12/2026)
Segunda leitura, por quem não escreveu. As fontes principais foram reabertas com o WebFetch, que devolve resumo e trechos curtos, não o texto inteiro. O que ficou só em trecho de busca está marcado em cada item e nas dúvidas do fim.

## Veredito
- **Peter Habeler: PODE.** Uma frase entre aspas estava emendada e virou paráfrase.
- **Alexander Kellas: PODE.** Tinha um erro de fato, corrigido: quem subiu o Pauhunri com ele foram Sona e um irmão de Tuny, não Tuny.
- **Anna Curtenius Roosevelt: PODE.** Idades de Taperinha corrigidas e resposta dela às críticas contada por inteiro.
- **Betty Meggers: PODE.** Era o texto com mais afirmações sem apoio nas fontes; corrigidas ou retiradas.
- **Max Uhle: PODE.** Entraram os colegas bolivianos e equatorianos com nome.
- **Subir juntos:** Habeler com Kellas, Roosevelt com Meggers. Uhle pode ir sozinho.
- O veredito é do texto. **As fotos não foram vistas** e seguem a conferir em FOTOS.md. Duas legendas de crédito ainda dizem "a conferir": o autor da foto de Kampa Dzong (Kellas) e a situação do retrato nos Estados Unidos (Uhle). Resolver antes de publicar.

## Tamanho (corpo das seções, contado pelo conferir.py)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| Habeler, antes / depois | 673 / 679 | 739 / 746 | 713 / 719 | 722 / 725 |
| Kellas, antes / depois | 695 / 741 | 764 / 808 | 737 / 779 | 730 / 769 |
| Roosevelt, antes / depois | 645 / 682 | 670 / 711 | 684 / 719 | 694 / 727 |
| Meggers, antes / depois | 623 / 645 | 663 / 682 | 661 / 688 | 667 / 690 |
| Uhle, antes / depois | 682 / 747 | 719 / 779 | 686 / 749 | 735 / 791 |

conferir.py: "sem erros" nos cinco, depois das correções.

## Correções feitas

### habeler.py: frase entre aspas emendada: o original em alemão é mais longo e tem outra ordem. Virou paráfrase com atribuição
Fonte: Habeler, Das Ziel ist der Gipfel, trecho da editora Tyrolia, p. 8, reaberta
- antes: “Escalar depressa”, escreveu, “significava segurança.”
  - depois: Para ele, escreveu, velocidade era segurança.
- antes: “Climbing fast”, he wrote, “meant safety.”
  - depois: To him, he wrote, speed was safety.
- antes: “Escalar deprisa”, escribió, “significaba seguridad.”
  - depois: Para él, escribió, la velocidad era seguridad.
- antes: « Grimper vite, écrivit-il, voulait dire la sécurité. »
  - depois: Pour lui, écrivit-il, la vitesse était une sécurité.

### habeler.py: não há mais frase citada no texto
Fonte: consequência da correção acima
- antes: As frases citadas são tradução nossa.
  - depois: (retirado)
- antes: The quotations are our translation.
  - depois: (retirado)
- antes: Las frases citadas son traducción nuestra.
  - depois: (retirado)
- antes: Les phrases citées sont traduites par nous.
  - depois: (retirado)

### habeler.py: primeiros europeus: a fonte fala do El Capitan, não de Yosemite inteiro; e a afirmação passa a ter dono
Fonte: Piolets d’Or, prêmio de 2026 (pioletsdor.net), reaberta
- antes: Foram os primeiros europeus a fazer uma das grandes paredes de Yosemite.
  - depois: Segundo os Piolets d’Or, nenhum europeu tinha subido antes uma grande parede dali.
- antes: They were the first Europeans to climb one of Yosemite’s big walls.
  - depois: According to the Piolets d’Or, no European had climbed a big wall there before.
- antes: Fueron los primeros europeos en escalar una de las grandes paredes de Yosemite.
  - depois: Según los Piolets d’Or, ningún europeo había escalado antes una gran pared de allí.
- antes: Ils furent les premiers Européens à escalader une des grandes parois du Yosemite.
  - depois: Selon les Piolets d’or, aucun Européen n’y avait encore gravi de grande paroi.

### habeler.py: primeiro estilo alpino num pico de 8 mil metros: o relato de 1976 não diz isso; quem diz são os textos posteriores
Fonte: Piolets d’Or, prêmio de 2026 (pioletsdor.net), reaberta; American Alpine Journal, 1976, reaberta
- antes: Foi a primeira vez que um pico dessa altura foi subido
  - depois: É tida como a primeira vez que um pico dessa altura foi subido
- antes: It was the first time a peak that high had been climbed
  - depois: It is regarded as the first time a peak that high was climbed
- antes: Fue la primera vez que un pico de esa altura se subió
  - depois: Se considera la primera vez que un pico de esa altura se subió
- antes: C’était la première fois qu’une cime de cette hauteur était gravie
  - depois: On y voit la première fois qu’une cime de cette hauteur fut gravie

### habeler.py: duração da subida: a conta de oito horas é do chefe da expedição; a base de dados guarda outra, de cinco horas e meia
Fonte: American Alpine Journal, 1979, W. Nairz (americanalpineclub.org/publications/aaj/asia-nepal-mount-everest-austrian-expedition/) e espelho da Himalayan Database, reabertas
- antes: saíram do colo de manhã e levaram umas oito horas.
  - depois: saíram do colo de manhã e, segundo Nairz, levaram umas oito horas.
- antes: left the col in the morning and took about eight hours.
  - depois: left the col in the morning and, according to Nairz, took about eight hours.
- antes: salieron del collado por la mañana y tardaron unas ocho horas.
  - depois: salieron del collado por la mañana y, según Nairz, tardaron unas ocho horas.
- antes: quittèrent le col le matin et mirent environ huit heures.
  - depois: quittèrent le col le matin et mirent, selon Nairz, environ huit heures.

### habeler.py: a mesma dúvida entra na lista do que não se sabe
Fonte: espelho da Himalayan Database, reaberta em parte
- antes: relatos da época falam em meio-dia.
  - depois: relatos da época falam em meio-dia. A duração também varia, de cinco horas e meia a oito.
- antes: reports from the time say noon.
  - depois: reports from the time say noon. The length of the climb varies too, from five and a half hours to eight.
- antes: relatos de la época hablan de mediodía.
  - depois: relatos de la época hablan de mediodía. La duración también varía, de cinco horas y media a ocho.
- antes: des récits de l’époque parlent de midi.
  - depois: des récits de l’époque parlent de midi. La durée varie aussi, de cinq heures et demie à huit.

### habeler.py: “sem campos”: houve um campo mais baixo e um bivaque; o que não houve foi a fila de campos
Fonte: American Alpine Journal, 1976, reaberta
- antes: sem cordas fixas e sem campos.
  - depois: sem cordas fixas e sem uma fila de campos.
- antes: without an army, fixed ropes or camps.
  - depois: without an army, fixed ropes or a chain of camps.
- antes: sin cuerdas fijas y sin campamentos.
  - depois: sin cuerdas fijas y sin una cadena de campamentos.
- antes: sans cordes fixes et sans camps.
  - depois: sans cordes fixes et sans chaîne de camps.

### habeler.py: pessoa viva: não dizer “última subida”
Fonte: Piolets d’Or, prêmio de 2026 (pioletsdor.net), reaberta
- antes: entre a primeira e a última subida da parede norte do Eiger
  - depois: entre as duas subidas da parede norte do Eiger, em 1974 e 2017
- antes: between his first and last climbs of the Eiger’s north face
  - depois: between his two climbs of the Eiger’s north face, in 1974 and 2017
- antes: entre la primera y la última subida de la cara norte del Eiger
  - depois: entre las dos subidas de la cara norte del Eiger, en 1974 y 2017
- antes: entre sa première et sa dernière ascension de la face nord de l’Eiger
  - depois: entre ses deux ascensions de la face nord de l’Eiger, en 1974 et 2017

### kellas.py: ERRO DE FATO: quem subiu o Pauhunri com Kellas foi Sona e um irmão de Tuny, não Tuny. As nuvens estavam abaixo do cume, e o acampamento subiu antes da segunda tentativa
Fonte: Kellas, Alpine Journal, 1912, reaberta (“Sona and Tuny’s brother”)
- antes: Com eles, subiu o Sentinel Peak em maio, o Chomo Yummo em julho e, entre os dois, o Pauhunri. Na primeira tentativa, o vento os fez voltar. No dia seguinte chegaram ao cume e ficaram uns 35 minutos entre as nuvens.
  - depois: Com os dois, subiu o Sentinel Peak em maio e o Chomo Yummo em julho. No meio veio o Pauhunri, com Sona e um irmão de Tuny, que Kellas não chamou pelo nome. Na primeira tentativa, o vento os fez voltar. Mudaram o acampamento para mais alto e, no dia seguinte, estavam no cume. Ficaram uns 35 minutos, com as nuvens lá embaixo.
- antes: With them he climbed Sentinel Peak in May, Chomo Yummo in July and, between the two, Pauhunri. On the first attempt the wind turned them back. The next day they reached the summit and stayed some 35 minutes among the clouds.
  - depois: With the two of them he climbed Sentinel Peak in May and Chomo Yummo in July. In between came Pauhunri, with Sona and a brother of Tuny’s, whom Kellas did not name. On the first attempt the wind turned them back. They moved the camp higher and, the next day, were on the summit. They stayed some 35 minutes, with the clouds below them.
- antes: Con ellos subió el Sentinel Peak en mayo, el Chomo Yummo en julio y, entre los dos, el Pauhunri. En el primer intento, el viento los hizo volver. Al día siguiente llegaron a la cumbre y se quedaron unos 35 minutos entre las nubes.
  - depois: Con los dos subió el Sentinel Peak en mayo y el Chomo Yummo en julio. En medio llegó el Pauhunri, con Sona y un hermano de Tuny, a quien Kellas no llamó por su nombre. En el primer intento, el viento los hizo volver. Subieron el campamento y, al día siguiente, estaban en la cumbre. Se quedaron unos 35 minutos, con las nubes allá abajo.
- antes: Avec eux, il gravit le Sentinel Peak en mai, le Chomo Yummo en juillet et, entre les deux, le Pauhunri. À la première tentative, le vent les fit reculer. Le lendemain, ils atteignirent le sommet et y restèrent environ 35 minutes dans les nuages.
  - depois: Avec tous deux, il gravit le Sentinel Peak en mai et le Chomo Yummo en juillet. Entre-temps vint le Pauhunri, avec Sona et un frère de Tuny, que Kellas ne nomma pas. À la première tentative, le vent les fit reculer. Ils montèrent le camp plus haut et, le lendemain, ils étaient au sommet. Ils y restèrent environ 35 minutes, les nuages à leurs pieds.

### kellas.py: a mesma correção na lista do confirmado
Fonte: Kellas, Alpine Journal, 1912, reaberta (“Sona and Tuny’s brother”)
- antes: subiu o Pauhunri, no Sikkim, com um grupo de sherpas.
  - depois: subiu o Pauhunri, no Sikkim, com dois sherpas: Sona e um irmão de Tuny.
- antes: he climbed Pauhunri, in Sikkim, with a group of Sherpas.
  - depois: he climbed Pauhunri, in Sikkim, with two Sherpas: Sona and a brother of Tuny’s.
- antes: subió el Pauhunri, en Sikkim, con un grupo de sherpas.
  - depois: subió el Pauhunri, en Sikkim, con dos sherpas: Sona y un hermano de Tuny.
- antes: il gravit le Pauhunri, au Sikkim, avec un groupe de sherpas.
  - depois: il gravit le Pauhunri, au Sikkim, avec deux sherpas : Sona et un frère de Tuny.

### kellas.py: o irmão de Tuny entra entre os nomes que faltam
Fonte: Kellas, Alpine Journal, 1912, reaberta (“Sona and Tuny’s brother”)
- antes: Temos só a grafia que Kellas usou.
  - depois: Temos só a grafia que Kellas usou. Do irmão de Tuny, nem o nome.
- antes: We have only the spelling Kellas used.
  - depois: We have only the spelling Kellas used. Of Tuny’s brother, not even a name.
- antes: Solo tenemos la grafía que usó Kellas.
  - depois: Solo tenemos la grafía que usó Kellas. Del hermano de Tuny, ni el nombre.
- antes: Nous n’avons que la graphie employée par Kellas.
  - depois: Nous n’avons que la graphie employée par Kellas. Du frère de Tuny, pas même un nom.

### kellas.py: Sona e Tuny não saíram “quase no fim”: seguiram com ele para o Garhwal, em 27 de julho
Fonte: Kellas, Alpine Journal, 1912, reaberta (“Sona and Tuny’s brother”)
- antes: foram com ele quase até o fim.
  - depois: seguiram depois com ele para o Garhwal.
- antes: were with him almost to the end.
  - depois: then went on with him to Garhwal.
- antes: fueron con él casi hasta el final.
  - depois: siguieron después con él hacia el Garhwal.
- antes: restèrent avec lui presque jusqu’au bout.
  - depois: le suivirent ensuite au Garhwal.

### kellas.py: a opinião sobre Sona é de Kellas (“rather a pessimist”) e passa a ser dita como dele
Fonte: Kellas, Alpine Journal, 1912, reaberta (“Sona and Tuny’s brother”)
- antes: Sona via sempre o lado ruim das coisas.
  - depois: A Sona, chamou de pessimista.
- antes: Sona always saw the bad side of things.
  - depois: Sona he called a pessimist.
- antes: Sona veía siempre el lado malo de las cosas.
  - depois: A Sona lo llamó pesimista.
- antes: Sona voyait toujours le mauvais côté des choses.
  - depois: Sona, à ses yeux, était un pessimiste.

### kellas.py: publicação: houve uma versão em francês em 1921; o original em inglês é que esperou até 2001
Fonte: Rodway e Windsor, Himalayan Journal, e J. West, Springer, reabertas
- antes: O texto ficou no arquivo e só saiu inteiro em 2001.
  - depois: Uma versão em francês, cheia de erros, saiu em 1921. O original ficou no arquivo até 2001.
- antes: The text stayed in the archive and was published in full only in 2001.
  - depois: A French version, full of errors, came out in 1921. The original stayed in the archive until 2001.
- antes: El texto se quedó en el archivo y solo salió completo en 2001.
  - depois: Una versión en francés, llena de errores, salió en 1921. El original se quedó en el archivo hasta 2001.
- antes: Le texte resta aux archives et ne parut en entier qu’en 2001.
  - depois: Une version française, pleine d’erreurs, parut en 1921. L’original resta aux archives jusqu’en 2001.

### kellas.py: na carta a Wollaston, a ideia era um grupo acampado cerca de um mês, não ele sozinho
Fonte: J. Woolf, Royal Scottish Geographical Society, 2022, reaberta
- antes: Queria passar um mês inteiro perto dos 7 mil metros só para ver o que acontecia com o corpo.
  - depois: Propôs que um grupo acampasse cerca de um mês perto dos 7 mil metros, para ver o que acontecia com o corpo.
- antes: He wanted to spend a whole month near 7,000 metres just to see what happened to the body.
  - depois: He proposed that a group should camp for about a month near 7,000 metres, to see what happened to the body.
- antes: Quería pasar un mes entero cerca de los 7.000 metros solo para ver qué le pasaba al cuerpo.
  - depois: Propuso que un grupo acampara cerca de un mes a unos 7.000 metros, para ver qué le pasaba al cuerpo.
- antes: Il voulait passer un mois entier près de 7 000 mètres, rien que pour voir ce qui arrivait au corps.
  - depois: Il proposa qu’un groupe campe environ un mois près de 7 000 mètres, pour voir ce qui arrivait au corps.

### kellas.py: enterro: Mallory não diz “abalados”; diz que os quatro estavam sentados numa grande pedra. A coroa de flores está na mesma fonte
Fonte: J. Woolf, Royal Scottish Geographical Society, 2022, reaberta
- antes: Mallory conta que quatro dos sherpas que tinham trabalhado com ele acompanharam o enterro, abalados.
  - depois: Mallory conta que quatro sherpas que já tinham escalado com ele ouviram a cerimônia sentados numa grande pedra. Eles fizeram uma coroa de flores para o túmulo.
- antes: Mallory tells of four of the Sherpas who had worked with him at the burial, shaken.
  - depois: Mallory tells of four Sherpas who had climbed with him before, listening to the service from a great stone. They made a wreath of flowers for the grave.
- antes: Mallory cuenta que cuatro de los sherpas que habían trabajado con él acompañaron el entierro, conmovidos.
  - depois: Mallory cuenta que cuatro sherpas que ya habían escalado con él oyeron la ceremonia sentados en una gran piedra. Hicieron una corona de flores para la tumba.
- antes: Mallory raconte que quatre des sherpas qui avaient travaillé avec lui assistèrent à l’enterrement, bouleversés.
  - depois: Mallory raconte que quatre sherpas qui avaient déjà grimpé avec lui écoutèrent la cérémonie assis sur une grande pierre. Ils firent une couronne de fleurs pour la tombe.

### kellas.py: do túmulo também se vê o Everest, muito longe a oeste
Fonte: Howard-Bury, Mount Everest: The Reconnaissance, 1922 (gutenberg.org), reaberta
- antes: se veem o Pauhunri, o Kangchengyao e o Chomo Yummo.
  - depois: se veem o Pauhunri, o Kangchengyao, o Chomo Yummo e, bem longe a oeste, o Everest.
- antes: from which Pauhunri, Kangchengyao and Chomo Yummo can be seen.
  - depois: from which one can see Pauhunri, Kangchengyao, Chomo Yummo and, far to the west, Everest.
- antes: se ven el Pauhunri, el Kangchengyao y el Chomo Yummo.
  - depois: se ven el Pauhunri, el Kangchengyao, el Chomo Yummo y, muy lejos al oeste, el Everest.
- antes: l’on voit le Pauhunri, le Kangchengyao et le Chomo Yummo.
  - depois: l’on voit le Pauhunri, le Kangchengyao, le Chomo Yummo et, très loin à l’ouest, l’Everest.

### kellas.py: a montanha com o nome dele fica cerca de 12 km ao norte do Everest
Fonte: UCL, reaberta
- antes: numa montanha escura ao lado do Everest
  - depois: numa montanha ao norte do Everest
- antes: on a dark mountain beside Everest
  - depois: on a mountain north of Everest
- antes: en una montaña oscura junto al Everest
  - depois: en una montaña al norte del Everest
- antes: à une montagne sombre voisine de l’Everest
  - depois: à une montagne au nord de l’Everest

### roosevelt.py: aspas de efeito retiradas; e entra quem abriu o caminho: em 1977, José Jerônimo Alves, orientado por Seixas Lourenço, já tinha usado magnetômetro no mesmo teso
Fonte: VI Congresso Internacional da Sociedade Brasileira de Geofísica, resumo sobre o Marajó (sbgf.org.br, sbgf109.pdf), aberta
- antes: “viu” por dentro do Teso dos Bichos com magnetômetro e outros aparelhos antes de escavar.
  - depois: examinou por dentro o Teso dos Bichos com magnetômetro e outros aparelhos antes de escavar. Quem abriu esse caminho, em 1977, foi José Jerônimo Alves, aluno de Seixas Lourenço.
- antes: it “looked” inside Teso dos Bichos with a magnetometer and other instruments before digging.
  - depois: it probed the inside of Teso dos Bichos with a magnetometer and other instruments before digging. The way had been opened in 1977 by José Jerônimo Alves, a student of Seixas Lourenço.
- antes: “vio” por dentro el Teso dos Bichos con un magnetómetro y otros aparatos antes de excavar.
  - depois: examinó por dentro el Teso dos Bichos con un magnetómetro y otros aparatos antes de excavar. Quien abrió ese camino, en 1977, fue José Jerônimo Alves, alumno de Seixas Lourenço.
- antes: elle « vit » l’intérieur du Teso dos Bichos avec un magnétomètre et d’autres appareils avant de fouiller.
  - depois: elle sonda l’intérieur du Teso dos Bichos avec un magnétomètre et d’autres appareils avant de fouiller. La voie avait été ouverte en 1977 par José Jerônimo Alves, étudiant de Seixas Lourenço.

### roosevelt.py: “um teso inteiro”: nenhuma fonte aberta diz que o mapa cobriu tudo
Fonte: VI Congresso Internacional da Sociedade Brasileira de Geofísica, resumo sobre o Marajó (sbgf.org.br, sbgf109.pdf), aberta; tDAR, 1985, reaberta
- antes: mapeou por dentro um teso inteiro do Marajó.
  - depois: mapeou por dentro o Teso dos Bichos, no Marajó.
- antes: mapping the inside of a whole Marajó mound.
  - depois: mapping the inside of Teso dos Bichos, on Marajó.
- antes: cartografió por dentro un teso entero de Marajó.
  - depois: cartografió por dentro el Teso dos Bichos, en Marajó.
- antes: elle cartographia l’intérieur d’un teso entier de Marajó.
  - depois: elle cartographia l’intérieur du Teso dos Bichos, à Marajó.

### roosevelt.py: Orinoco: “adotado depois da mandioca” e “sociedades com chefes” não foram achados nas fontes abertas; ficou o que o resumo da Nature sustenta
Fonte: Nature, 1981, vol. 292, p. 536, resumo (link.springer.com/article/10.1038/292536a0)
- antes: Ali, estudou restos de plantas e concluiu que o milho, adotado depois da mandioca, acabou virando a base da comida das sociedades com chefes.
  - depois: Ali, concluiu que o milho tinha virado a base da comida, quando se pensava que ele pesava pouco na Amazônia antiga.
- antes: There she studied plant remains and concluded that maize, adopted after manioc, ended up as the staple food of societies with chiefs.
  - depois: There she concluded that maize had become the staple food, when it was thought to have mattered little in ancient Amazonia.
- antes: Allí estudió restos de plantas y concluyó que el maíz, adoptado después de la yuca, acabó siendo la base de la comida de las sociedades con jefes.
  - depois: Allí concluyó que el maíz se había vuelto la base de la comida, cuando se pensaba que pesaba poco en la Amazonia antigua.
- antes: Elle y étudia des restes de plantes et conclut que le maïs, adopté après le manioc, avait fini par devenir la base de la nourriture des sociétés à chefs.
  - depois: Elle y conclut que le maïs était devenu la base de la nourriture, alors qu’on lui prêtait peu de poids dans l’Amazonie ancienne.

### roosevelt.py: Taperinha: as conchas de Harvard deram quase 6 mil anos (não “passaram de”), e a cerâmica funda, cerca de 7 mil. “A mais antiga” é o que disse o estudo de 1991; em 2020 ela já falava de cerâmica mais velha em Monte Alegre
Fonte: Pesquisa Fapesp, 2020, em português e em inglês, reabertas; resumo da Science de 1991 no repositório da Royal Holloway
- antes: As datas passaram de 6 mil anos, e a parte funda tinha cerâmica mais velha. Para ela, é a mais antiga das Américas.
  - depois: As conchas deram quase 6 mil anos, e a parte funda tinha cerâmica mais velha, de uns 7 mil. O estudo de 1991 a apresentou como a mais antiga achada até então nas Américas.
- antes: The dates went beyond 6,000 years, and the deep part held older pottery. For her it is the oldest in the Americas.
  - depois: The shells gave almost 6,000 years, and the deep part held older pottery, of some 7,000. The 1991 study presented it as the oldest yet found in the Americas.
- antes: Las fechas pasaron de 6.000 años, y la parte profunda tenía cerámica más vieja. Para ella, es la más antigua de América.
  - depois: Las conchas dieron casi 6.000 años, y la parte profunda tenía cerámica más vieja, de unos 7.000. El estudio de 1991 la presentó como la más antigua hallada hasta entonces en América.
- antes: Les dates dépassèrent 6 000 ans, et la partie profonde contenait de la céramique plus vieille. Pour elle, c’est la plus ancienne des Amériques.
  - depois: Les coquillages donnèrent près de 6 000 ans, et la partie profonde contenait de la céramique plus vieille, d’environ 7 000. L’étude de 1991 la présenta comme la plus ancienne trouvée jusqu’alors aux Amériques.

### roosevelt.py: contemporâneos de Clovis: é a leitura da equipe, e Reanier discorda duas seções adiante
Fonte: EurekAlert, 1996, e Stanford Magazine, 1998, reabertas
- antes: Eram contemporâneos dos caçadores de Clovis
  - depois: Para a equipe, eram contemporâneos dos caçadores de Clovis
- antes: These people lived at the same time as the Clovis hunters
  - depois: In the team’s view, these people lived at the same time as the Clovis hunters
- antes: Eran contemporáneos de los cazadores de Clovis
  - depois: Para el equipo, eran contemporáneos de los cazadores de Clovis
- antes: Ces gens vivaient au temps des chasseurs de Clovis
  - depois: Pour l’équipe, ces gens vivaient au temps des chasseurs de Clovis

### roosevelt.py: justiça com ela: a resposta completa diz que as pontas de pedra ficaram no Goeldi
Fonte: Pesquisa Fapesp, 2020, em português e em inglês, reabertas
- antes: Ela respondeu que os museus do Brasil não quiseram a maior parte dos fragmentos.
  - depois: Ela respondeu que os museus do Brasil não quiseram os restos miúdos, que são a maior parte, e que as pontas de pedra estão no Goeldi.
- antes: She replied that Brazilian museums did not want most of the fragments.
  - depois: She replied that Brazilian museums did not want the tiny remains, which are the greater part, and that the stone points are at the Goeldi.
- antes: Ella respondió que los museos brasileños no quisieron la mayor parte de los fragmentos.
  - depois: Ella respondió que los museos brasileños no quisieron los restos menudos, que son la mayor parte, y que las puntas de piedra están en el Goeldi.
- antes: Elle a répondu que les musées brésiliens n’avaient pas voulu de la plupart des fragments.
  - depois: Elle a répondu que les musées brésiliens n’avaient pas voulu des menus restes, qui en forment la plus grande part, et que les pointes de pierre sont au Goeldi.

### roosevelt.py: “a mesma antiguidade”: o estudo de 2023 fala em 12 mil anos, perto mas não igual
Fonte: Rodet, Duarte-Talim, Pereira e Moraes, Latin American Antiquity, 2023, resumo reaberto
- antes: chegou à mesma antiguidade.
  - depois: chegou a uma antiguidade parecida.
- antes: reached the same age.
  - depois: reached a similar age.
- antes: llegó a la misma antigüedad.
  - depois: llegó a una antigüedad parecida.
- antes: est arrivée à la même ancienneté.
  - depois: est arrivée à une ancienneté proche.

### roosevelt.py: 13 mil anos como título era certeza demais: a idade exata está em disputa
Fonte: as mesmas
- antes: Gente na floresta há 13 mil anos
  - depois: Gente na floresta no fim da era do gelo
- antes: People in the rainforest 13,000 years ago
  - depois: People in the rainforest at the end of the ice age
- antes: Gente en la selva hace 13.000 años
  - depois: Gente en la selva al final de la era del hielo
- antes: Des humains en forêt il y a 13 000 ans
  - depois: Des humains en forêt à la fin de l’âge glaciaire

### roosevelt.py: fontes novas na lista
Fonte: abertas nesta leitura
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; Sociedade Brasileira de Geofísica, sobre o Teso dos Bichos; Nature (1981), sobre o milho do Orinoco, resumo.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; Brazilian Geophysical Society, on Teso dos Bichos; Nature (1981), on Orinoco maize, abstract.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; Sociedad Brasileña de Geofísica, sobre el Teso dos Bichos; Nature (1981), sobre el maíz del Orinoco, resumen.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard ; Société brésilienne de géophysique, sur le Teso dos Bichos ; Nature (1981), sur le maïs de l’Orénoque, résumé.

### meggers.py: a palavra entre aspas não existe no original: o diário diz, em inglês, “too rough for women I guess”, e é suposição dela. Virou paráfrase
Fonte: M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: No primeiro dia, os homens não esperavam que ela cavasse, porque o serviço era “pesado” para mulher. Ela cavou em todos.
  - depois: No primeiro dia, ninguém esperava que ela fosse. No diário, ela supôs que achavam aquilo bruto demais para mulher. Foi, e participou de todas as escavações.
- antes: On the first day the men did not expect her to dig, because the job was too “heavy” for a woman. She dug at every site.
  - depois: On the first day nobody expected her to go. In her diary she guessed that they found it too hard for a woman. She went, and took part in every dig.
- antes: El primer día, los hombres no esperaban que ella cavara, porque el trabajo era “pesado” para una mujer. Cavó en todos.
  - depois: El primer día, nadie esperaba que ella fuera. En el diario supuso que aquello les parecía demasiado rudo para una mujer. Fue, y participó en todas las excavaciones.
- antes: Le premier jour, les hommes ne s’attendaient pas à la voir creuser, car le travail était trop « lourd » pour une femme. Elle creusa partout.
  - depois: Le premier jour, personne ne s’attendait à la voir venir. Dans son journal, elle supposa qu’on jugeait cela trop rude pour une femme. Elle y alla, et prit part à toutes les fouilles.

### meggers.py: Jajá: o artigo não diz que era vaqueiro nem que escavou; diz que ajudou nas coletas em Caviana e participou da divisão das coleções
Fonte: M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: o Jajá, vaqueiro da fazenda Carmo, escavou em Caviana, numerou peças e ajudou a separar as coleções em Belém.
  - depois: o Jajá, que ela conheceu na fazenda Carmo, ajudou nas coletas em Caviana, numerou peças e participou da divisão das coleções em Belém.
- antes: known as Jajá, a cowhand from the Carmo ranch, dug on Caviana, numbered pieces and helped to divide the collections in Belém.
  - depois: known as Jajá, whom she met at the Carmo ranch, helped with the collecting on Caviana, numbered pieces and took part in dividing the collections in Belém.
- antes: el Jajá, vaquero de la hacienda Carmo, excavó en Caviana, numeró piezas y ayudó a repartir las colecciones en Belém.
  - depois: el Jajá, a quien ella conoció en la hacienda Carmo, ayudó en la recolección en Caviana, numeró piezas y participó en el reparto de las colecciones en Belém.
- antes: dit Jajá, vacher de la ferme Carmo, fouilla à Caviana, numérota des pièces et aida à répartir les collections à Belém.
  - depois: dit Jajá, qu’elle rencontra à la ferme Carmo, aida aux collectes à Caviana, numérota des pièces et prit part à la répartition des collections à Belém.

### meggers.py: Eurico Fernandes intermediou os contatos para o Amapá; os encontros com ele foram em Belém
Fonte: M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: Foram ainda a Mexiana e ao Amapá, onde Eurico Fernandes, do serviço de proteção aos índios, os recebeu.
  - depois: Foram ainda a Mexiana e ao Amapá, com contatos abertos por Eurico Fernandes, do serviço de proteção aos índios.
- antes: They also went to Mexiana and to Amapá, where Eurico Fernandes, of the Indian protection service, received them.
  - depois: They also went to Mexiana and to Amapá, through contacts opened by Eurico Fernandes, of the Indian protection service.
- antes: Fueron también a Mexiana y a Amapá, donde los recibió Eurico Fernandes, del servicio de protección a los indios.
  - depois: Fueron también a Mexiana y a Amapá, con contactos abiertos por Eurico Fernandes, del servicio de protección a los indios.
- antes: Ils allèrent aussi à Mexiana et en Amapá, où les reçut Eurico Fernandes, du service de protection des Indiens.
  - depois: Ils allèrent aussi à Mexiana et en Amapá, grâce aux contacts ouverts par Eurico Fernandes, du service de protection des Indiens.

### meggers.py: a urna não saiu inteira: tinha uma alça quebrada. O tamanho não está nas fontes
Fonte: K. Hilbert e P. P. Hilbert, Hawò, 2025, reaberta; M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: tiraram de Monte Carmelo uma urna enorme e inteira.
  - depois: tiraram de Monte Carmelo uma grande urna pintada, completa a não ser por uma alça quebrada.
- antes: they lifted a huge, unbroken urn from Monte Carmelo.
  - depois: they lifted a large painted urn from Monte Carmelo, complete but for a broken handle.
- antes: sacaron de Monte Carmelo una urna enorme y entera.
  - depois: sacaron de Monte Carmelo una gran urna pintada, completa salvo por un asa rota.
- antes: ils tirèrent de Monte Carmelo une urne énorme et intacte.
  - depois: ils tirèrent de Monte Carmelo une grande urne peinte, complète à une anse brisée près.

### meggers.py: a mesma correção na linha do tempo
Fonte: K. Hilbert e P. P. Hilbert, Hawò, 2025, reaberta; M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: A grande urna sai inteira da terra em Monte Carmelo
  - depois: A grande urna sai da terra em Monte Carmelo
- antes: The great urn comes out of the ground whole at Monte Carmelo
  - depois: The great urn comes out of the ground at Monte Carmelo
- antes: La gran urna sale entera de la tierra en Monte Carmelo
  - depois: La gran urna sale de la tierra en Monte Carmelo
- antes: La grande urne sort intacte de terre à Monte Carmelo
  - depois: La grande urne sort de terre à Monte Carmelo

### meggers.py: quem puxou a urna com Hilbert foi um morador; o jovem da foto só observava
Fonte: K. Hilbert e P. P. Hilbert, Hawò, 2025, reaberta; M. Sombrio, Revista do MAE/USP, 2022, reaberta quatro vezes
- antes: o do rapaz que ajudou a puxar a grande urna.
  - depois: o do morador que ajudou a puxar a grande urna.
- antes: that of the young man who helped pull up the great urn.
  - depois: that of the local man who helped pull up the great urn.
- antes: el del muchacho que ayudó a sacar la gran urna.
  - depois: el del vecino que ayudó a sacar la gran urna.
- antes: celui du jeune homme qui aida à hisser la grande urne.
  - depois: celui de l’habitant qui aida à hisser la grande urne.

### meggers.py: “menos de cem anos, como Meggers propunha”: não achado em nenhuma fonte aberta; retirado. A duração de séculos vem das datas de Roosevelt, citadas por Schaan
Fonte: D. Schaan, The Nonagricultural Chiefdoms of Marajó Island, trecho de busca (o arquivo não abriu)
- antes: Em Marajó, Denise Schaan mostrou que a cultura durou séculos, e não menos de cem anos, como Meggers propunha.
  - depois: No Marajó, as datas de Roosevelt e os estudos de Denise Schaan mostraram uma cultura que durou séculos.
- antes: On Marajó, Denise Schaan showed that the culture had lasted for centuries, and not less than a hundred years, as Meggers proposed.
  - depois: On Marajó, Roosevelt’s dates and Denise Schaan’s studies showed a culture that had lasted for centuries.
- antes: En Marajó, Denise Schaan mostró que la cultura duró siglos, y no menos de cien años, como proponía Meggers.
  - depois: En Marajó, las fechas de Roosevelt y los estudios de Denise Schaan mostraron una cultura que duró siglos.
- antes: À Marajó, Denise Schaan montra que la culture avait duré des siècles, et non moins de cent ans, comme le proposait Meggers.
  - depois: À Marajó, les dates de Roosevelt et les études de Denise Schaan montrèrent une culture qui avait duré des siècles.

### meggers.py: Valdivia e Japão: segundo Barnes, a hipótese era de Estrada, e Meggers a acompanhou
Fonte: M. Barnes, Andean Past, 2013, reaberta
- antes: Nos anos 1960, com o equatoriano Emilio Estrada, defendeu que a cerâmica
  - depois: Nos anos 1960, acompanhou o equatoriano Emilio Estrada, autor da hipótese segundo Barnes, e defendeu que a cerâmica
- antes: In the 1960s, with the Ecuadorian Emilio Estrada, she argued that the early pottery
  - depois: In the 1960s she followed the Ecuadorian Emilio Estrada, author of the hypothesis according to Barnes, and argued that the early pottery
- antes: En los años 1960, con el ecuatoriano Emilio Estrada, defendió que la cerámica
  - depois: En los años 1960 acompañó al ecuatoriano Emilio Estrada, autor de la hipótesis según Barnes, y defendió que la cerámica
- antes: Dans les années 1960, avec l’Équatorien Emilio Estrada, elle soutint que la céramique
  - depois: Dans les années 1960, elle suivit l’Équatorien Emilio Estrada, auteur de l’hypothèse selon Barnes, et soutint que la céramique

### meggers.py: elogio de Carneiro: ele a chama de figura mais dominante; “ninguém pesou tanto” não está lá. E a frase dos argumentos copiava a dele
Fonte: R. Carneiro, Andean Past, 2013, reaberta duas vezes
- antes: Robert Carneiro escreveu que ninguém pesou tanto na história da arqueologia amazônica, e que enfrentá-la obrigou os outros a afiar os argumentos.
  - depois: Robert Carneiro a pôs como a figura dominante da história da arqueologia amazônica e admitiu que os rivais trabalharam melhor por causa dela.
- antes: Robert Carneiro wrote that nobody had weighed so much in the history of Amazonian archaeology, and that facing her had forced the others to sharpen their arguments.
  - depois: Robert Carneiro placed her as the dominant figure in the history of Amazonian archaeology and admitted that her rivals did better work because of her.
- antes: Robert Carneiro escribió que nadie pesó tanto en la historia de la arqueología amazónica, y que enfrentarla obligó a los demás a afilar los argumentos.
  - depois: Robert Carneiro la puso como la figura dominante de la historia de la arqueología amazónica y admitió que los rivales trabajaron mejor gracias a ella.
- antes: Robert Carneiro écrivit que personne n’avait autant pesé dans l’histoire de l’archéologie amazonienne, et que l’affronter avait obligé les autres à affûter leurs arguments.
  - depois: Robert Carneiro vit en elle la figure dominante de l’histoire de l’archéologie amazonienne et admit que ses rivaux avaient mieux travaillé grâce à elle.

### meggers.py: Omágua: ela descreveu uma chefia (“a flourishing chiefdom”), não “um grande chefe”
Fonte: R. Carneiro, Andean Past, 2013, reaberta duas vezes
- antes: quando descreveu um grande chefe entre os Omágua
  - depois: quando descreveu uma chefia próspera entre os Omágua
- antes: when she described a great chief among the Omagua
  - depois: when she described a thriving chiefdom among the Omagua
- antes: cuando describió un gran jefe entre los omaguas
  - depois: cuando describió una jefatura próspera entre los omaguas
- antes: quand elle décrivit un grand chef chez les Omagua
  - depois: quand elle décrivit une chefferie prospère chez les Omagua

### meggers.py: justiça com a tese dela: há trabalho recente que achou pouca gente em partes da floresta, e há quem o conteste
Fonte: McMichael e outros, Science, 2012, resumo e nota do Smithsonian; Mongabay, julho de 2012, sobre a contestação (trechos de busca)
- antes: As estimativas vão de poucas a muitas, e o debate segue.
  - depois: As contas vão de 2 a 10 milhões. Um estudo de 2012 viu poucos sinais de gente em grandes áreas do oeste, e outros pesquisadores o contestaram.
- antes: Estimates run from few to many, and the debate goes on.
  - depois: Figures run from 2 to 10 million. A 2012 study saw few signs of people in large areas of the west, and other researchers disputed it.
- antes: Las estimaciones van de poca a mucha, y el debate sigue.
  - depois: Las cuentas van de 2 a 10 millones. Un estudio de 2012 vio pocas señales de gente en grandes áreas del oeste, y otros investigadores lo discutieron.
- antes: Les estimations vont de peu à beaucoup, et le débat continue.
  - depois: Les chiffres vont de 2 à 10 millions. Une étude de 2012 vit peu de traces humaines dans de vastes zones de l’ouest, et d’autres chercheurs la contestèrent.

### meggers.py: “Nisso, ela errou” vira o fato, sem sentença
Fonte: ReVista, Harvard, e Pesquisa Fapesp, reabertas
- antes: solos feitos por gente. Nisso, ela errou.
  - depois: solos feitos por gente, ao contrário do que ela defendia.
- antes: soils made by people. On this she was wrong.
  - depois: soils made by people, contrary to what she argued.
- antes: suelos hechos por la gente. En eso, ella se equivocó.
  - depois: suelos hechos por la gente, al contrario de lo que ella defendía.
- antes: des sols faits par des humains. Là-dessus, elle eut tort.
  - depois: des sols faits par des humains, contrairement à ce qu’elle soutenait.

### meggers.py: o aviso dela: a fonte fala em apressar a degradação ao fazer crer que a floresta aguenta exploração; “desculpa” e “máquinas” não estão lá. A resposta ganha dona
Fonte: Pesquisa Fapesp, 2009, e Mongabay, 2024, reabertas
- antes: Meggers temia que a imagem de uma Amazônia cheia de impérios servisse de desculpa para derrubar a mata com máquinas. Os arqueólogos de hoje respondem que manejar a floresta, como faziam os povos antigos, é o contrário de derrubá-la.
  - depois: Para Meggers, o mito dos impérios da Amazônia fazia crer que a floresta aguenta exploração, e assim apressava a sua ruína. Anna Roosevelt lembra que os povos antigos cuidaram da mata sem derrubá-la em massa.
- antes: Meggers feared that the image of an Amazonia full of empires would serve as an excuse to clear the forest with machines. Today’s archaeologists reply that managing the forest, as the ancient peoples did, is the opposite of clearing it.
  - depois: For Meggers, the myth of Amazonian empires led people to believe that the forest can bear exploitation, and so hastened its ruin. Anna Roosevelt points out that the ancient peoples managed the forest without clearing it on a large scale.
- antes: Meggers temía que la imagen de una Amazonia llena de imperios sirviera de excusa para talar la selva con máquinas. Los arqueólogos de hoy responden que manejar la selva, como hacían los pueblos antiguos, es lo contrario de talarla.
  - depois: Para Meggers, el mito de los imperios de la Amazonia hacía creer que la selva aguanta la explotación, y así apresuraba su ruina. Anna Roosevelt recuerda que los pueblos antiguos cuidaron la selva sin talarla en masa.
- antes: Meggers craignait que l’image d’une Amazonie pleine d’empires serve d’excuse pour abattre la forêt à la machine. Les archéologues d’aujourd’hui répondent que gérer la forêt, comme le faisaient les peuples anciens, est le contraire de l’abattre.
  - depois: Pour Meggers, le mythe des empires d’Amazonie faisait croire que la forêt supporte l’exploitation, et hâtait ainsi sa ruine. Anna Roosevelt rappelle que les peuples anciens géraient la forêt sans l’abattre en masse.

### meggers.py: fonte nova na lista
Fonte: vista em resumo
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; C. McMichael e outros, Science (2012), resumo.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; C. McMichael and others, Science (2012), abstract.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard; C. McMichael y otros, Science (2012), resumen.
- antes: S. Weber, ReVista, Harvard.
  - depois: S. Weber, ReVista, Harvard ; C. McMichael et autres, Science (2012), résumé.

### uhle.py: “brigou com autoridades e colegas” não foi achado sobre 1894. No lugar entram os bolivianos com nome: os três do alfabeto aimará e o informante chipaya
Fonte: C. Loza, Indiana, sobre os quipus (journals.iai.spk-berlin.de, 1852), e R. Cerrón-Palomino, Lexis, 2008, abertas; Loza, livro, reaberto em duas partes
- antes: Quis escavar e não conseguiu; brigou com autoridades e colegas. Aproveitou para estudar aimará com estudiosos de La Paz e para anotar palavras da língua dos chipayas, um registro que os linguistas ainda valorizam.
  - depois: Quis escavar e não conseguiu. Em La Paz, fez com José Cárdenas, José María Valle e o padre José Aranzaes um projeto de alfabeto para o aimará. Com Manuel Lusa, falante de chipaya, e um intérprete aimará, anotou palavras dessa língua, um registro que os linguistas ainda valorizam.
- antes: He wanted to dig and could not; he quarrelled with officials and colleagues. He used the time to study Aymara with scholars in La Paz and to note down words of the Chipaya language, a record linguists still value.
  - depois: He wanted to dig and could not. In La Paz, with José Cárdenas, José María Valle and the priest José Aranzaes, he drew up a proposed alphabet for Aymara. With Manuel Lusa, a Chipaya speaker, and an Aymara interpreter, he noted down words of that language, a record linguists still value.
- antes: Quiso excavar y no pudo; discutió con autoridades y colegas. Aprovechó para estudiar aimara con estudiosos de La Paz y para anotar palabras de la lengua de los chipayas, un registro que los lingüistas todavía valoran.
  - depois: Quiso excavar y no pudo. En La Paz hizo con José Cárdenas, José María Valle y el sacerdote José Aranzaes un proyecto de alfabeto para el aimara. Con Manuel Lusa, hablante de chipaya, y un intérprete aimara, anotó palabras de esa lengua, un registro que los lingüistas todavía valoran.
- antes: Il voulut fouiller et ne le put ; il se disputa avec des autorités et des collègues. Il en profita pour étudier l’aymara avec des érudits de La Paz et pour noter des mots de la langue des Chipayas, un relevé que les linguistes apprécient encore.
  - depois: Il voulut fouiller et ne le put. À La Paz, avec José Cárdenas, José María Valle et le prêtre José Aranzaes, il élabora un projet d’alphabet pour l’aymara. Avec Manuel Lusa, qui parlait chipaya, et un interprète aymara, il nota des mots de cette langue, un relevé que les linguistes apprécient encore.

### uhle.py: huaqueros: a fonte diz que Morales cavou para o museu; não diz que Uhle “dependia” dele nem com que frequência cavava só
Fonte: T. Hampe Martínez, Indiana, 1998, reaberta duas vezes
- antes: Ele raramente cavava só. No museu de Lima, dependeu de homens que conheciam os cemitérios por ofício, os huaqueros.
  - depois: Ele não trabalhava só. O museu de Lima recorreu a homens que conheciam os cemitérios por ofício, os huaqueros.
- antes: He seldom dug alone. At the Lima museum he relied on men who knew the cemeteries by trade, the huaqueros.
  - depois: He did not work alone. The Lima museum turned to men who knew the cemeteries by trade, the huaqueros.
- antes: Rara vez cavaba solo. En el museo de Lima dependió de hombres que conocían los cementerios por oficio, los huaqueros.
  - depois: No trabajaba solo. El museo de Lima recurrió a hombres que conocían los cementerios por oficio, los huaqueros.
- antes: Il creusait rarement seul. Au musée de Lima, il dépendit d’hommes qui connaissaient les cimetières par métier, les huaqueros.
  - depois: Il ne travaillait pas seul. Le musée de Lima fit appel à des hommes qui connaissaient les cimetières par métier, les huaqueros.

### uhle.py: idem, para Morales
Fonte: T. Hampe Martínez, Indiana, 1998, reaberta duas vezes
- antes: trabalhou em Palpa, Nasca e Acarí.
  - depois: cavou para o museu em Palpa, Nasca e Acarí.
- antes: worked at Palpa, Nasca and Acarí.
  - depois: dug for the museum at Palpa, Nasca and Acarí.
- antes: trabajó en Palpa, Nasca y Acarí.
  - depois: cavó para el museo en Palpa, Nasca y Acarí.
- antes: travailla à Palpa, Nasca et Acarí.
  - depois: creusa pour le musée à Palpa, Nasca et Acarí.

### uhle.py: entra o resultado concreto: o decreto de 19 de agosto de 1911, que passou ao Estado os objetos achados
Fonte: T. Hampe Martínez, Indiana, 1998, reaberta duas vezes
- antes: Reuniu mais de 8 mil peças.
  - depois: Reuniu mais de 8 mil peças. Em agosto de 1911, um decreto declarou do Estado os objetos antigos que fossem achados.
- antes: He brought together more than 8,000 pieces.
  - depois: He brought together more than 8,000 pieces. In August 1911 a decree made the State the owner of any ancient objects found.
- antes: Reunió más de 8.000 piezas.
  - depois: Reunió más de 8.000 piezas. En agosto de 1911, un decreto declaró del Estado los objetos antiguos que se hallaran.
- antes: Il réunit plus de 8 000 pièces.
  - depois: Il réunit plus de 8 000 pièces. En août 1911, un décret déclara propriété de l’État les objets anciens que l’on trouverait.

### uhle.py: Chile: Erhardt diz que foi Uhle quem cancelou o contrato; Kaulicke diz que ficou sem contrato. O texto deixa de culpar o Chile
Fonte: H. Erhardt, Indiana, 1998, reaberta duas vezes; P. Kaulicke, 2010, reaberta
- antes: O Chile o contratou em 1912 e rompeu com ele quatro anos depois.
  - depois: Em 1912, foi trabalhar para o governo do Chile. O contrato acabou quatro anos depois.
- antes: Chile hired him in 1912 and broke with him four years later.
  - depois: In 1912 he went to work for the government of Chile. The contract ended four years later.
- antes: Chile lo contrató en 1912 y rompió con él cuatro años después.
  - depois: En 1912 pasó a trabajar para el gobierno de Chile. El contrato terminó cuatro años después.
- antes: Le Chili l’engagea en 1912 et rompit avec lui quatre ans plus tard.
  - depois: En 1912, il alla travailler pour le gouvernement du Chili. Le contrat prit fin quatre ans plus tard.

### uhle.py: Chinchorro: Uhle falava em procedimentos copiados do povo nasca, não em tudo aprendido com outros
Fonte: H. Erhardt, Indiana, 1998, reaberta duas vezes
- antes: Os Chinchorro, para ele, só faziam múmias porque tinham aprendido com outros.
  - depois: Os Chinchorro, para ele, tinham copiado de Nasca o essencial da técnica das múmias.
- antes: The Chinchorro, to him, made mummies only because they had learned it from others.
  - depois: The Chinchorro, to him, had copied from Nasca the essentials of making mummies.
- antes: Los chinchorro, para él, solo hacían momias porque lo habían aprendido de otros.
  - depois: Los chinchorro, para él, habían copiado de Nasca lo esencial de la técnica de las momias.
- antes: Les Chinchorros, selon lui, ne faisaient des momies que parce que d’autres le leur avaient appris.
  - depois: Les Chinchorros, selon lui, avaient copié de Nasca l’essentiel de la technique des momies.

### uhle.py: cinco levas de povos da América Central de cultura “mayoide”, não “os maias em cinco viagens”
Fonte: H. Bischof, Indiana, 1998, reaberta
- antes: Que os maias tenham fundado as primeiras civilizações do Peru, em cinco viagens pelo mar.
  - depois: Que povos da América Central, de cultura aparentada à dos maias, tenham fundado as primeiras civilizações do Peru, em cinco levas.
- antes: That the Maya founded the first civilisations of Peru in five sea voyages.
  - depois: That peoples from Central America, with a culture akin to that of the Maya, founded the first civilisations of Peru in five waves.
- antes: Que los mayas fundaran las primeras civilizaciones del Perú, en cinco viajes por mar.
  - depois: Que pueblos de América Central, de cultura emparentada con la de los mayas, fundaran las primeras civilizaciones del Perú, en cinco oleadas.
- antes: Que les Mayas aient fondé les premières civilisations du Pérou, en cinq voyages par mer.
  - depois: Que des peuples d’Amérique centrale, de culture apparentée à celle des Mayas, aient fondé les premières civilisations du Pérou, en cinq vagues.

### uhle.py: o que Uhle chamou de arbitrário foi a conclusão de Tello; a data dele para Chavín era 300 a 400 d.C.
Fonte: H. Bischof, Indiana, 1998, reaberta
- antes: Uhle respondeu que o método era arbitrário e punha Chavín séculos depois de Cristo.
  - depois: Uhle chamou a conclusão de arbitrária e sem método. Ele punha Chavín uns 300 ou 400 anos depois de Cristo.
- antes: Uhle replied that the method was arbitrary and placed Chavín centuries after Christ.
  - depois: Uhle called the conclusion arbitrary and unmethodical. He placed Chavín some 300 or 400 years after Christ.
- antes: Uhle respondió que el método era arbitrario y ponía Chavín siglos después de Cristo.
  - depois: Uhle llamó a la conclusión arbitraria y sin método. Él ponía Chavín unos 300 o 400 años después de Cristo.
- antes: Uhle répondit que la méthode était arbitraire et plaçait Chavín des siècles après Jésus-Christ.
  - depois: Uhle jugea la conclusion arbitraire et sans méthode. Il plaçait Chavín quelque 300 ou 400 ans après Jésus-Christ.

### uhle.py: Tello: a fonte fala em família humilde, falante de quéchua, não em camponeses
Fonte: El Peruano, 2026, reaberta
- antes: filho de camponeses de Huarochirí,
  - depois: de família humilde e falante de quéchua, de Huarochirí,
- antes: a son of country people from Huarochirí,
  - depois: from a humble, Quechua-speaking family of Huarochirí,
- antes: hijo de campesinos de Huarochirí,
  - depois: de familia humilde y quechuahablante de Huarochirí,
- antes: fils de paysans de Huarochirí,
  - depois: issu d’une famille modeste de langue quechua, de Huarochirí,

### uhle.py: “exageram” era juízo nosso; a pesquisadora fala em lógica de espelho
Fonte: A. Ramos, Runa, 2013, resumo (doaj.org), aberto
- antes: Os dois retratos exageram.
  - depois: Cada retrato foi feito como o avesso do outro.
- antes: Both portraits exaggerate.
  - depois: Each portrait was drawn as the reverse of the other.
- antes: Los dos retratos exageran.
  - depois: Cada retrato se hizo como el reverso del otro.
- antes: Les deux portraits exagèrent.
  - depois: Chaque portrait fut fait comme l’envers de l’autre.

### uhle.py: entram os colegas do Equador: o estudo foi apresentado ao centro de estudos do Azuay em 1923
Fonte: ficha CUE-1538-01, Universidad del Azuay (ierse.uazuay.edu.ec), trecho de busca; Kaulicke confirma a monografia de 1923
- antes: eram a cidade inca de Tomebamba.
  - depois: eram a cidade inca de Tomebamba. Em 1923, levou o resultado ao Centro de Estudos Históricos e Geográficos do Azuay.
- antes: were the Inca city of Tomebamba.
  - depois: were the Inca city of Tomebamba. In 1923 he took the result to the Centre for Historical and Geographical Studies of Azuay.
- antes: eran la ciudad inca de Tomebamba.
  - depois: eran la ciudad inca de Tomebamba. En 1923 llevó el resultado al Centro de Estudios Históricos y Geográficos del Azuay.
- antes: étaient la ville inca de Tomebamba.
  - depois: étaient la ville inca de Tomebamba. En 1923, il présenta le résultat au Centre d’études historiques et géographiques de l’Azuay.

### uhle.py: fontes novas na lista
Fonte: abertas nesta leitura
- antes: C. Loza, sobre os cadernos da Bolívia, em parte;
  - depois: C. Loza, sobre os cadernos da Bolívia, em parte, e sobre os quipus; R. Cerrón-Palomino, Lexis (2008); Universidad del Azuay;
- antes: C. Loza, on the Bolivian notebooks, in part;
  - depois: C. Loza, on the Bolivian notebooks, in part, and on the quipus; R. Cerrón-Palomino, Lexis (2008); Universidad del Azuay;
- antes: C. Loza, sobre los cuadernos de Bolivia, en parte;
  - depois: C. Loza, sobre los cuadernos de Bolivia, en parte, y sobre los quipus; R. Cerrón-Palomino, Lexis (2008); Universidad del Azuay;
- antes: C. Loza, sur les carnets de Bolivie, en partie ;
  - depois: C. Loza, sur les carnets de Bolivie, en partie, et sur les quipus ; R. Cerrón-Palomino, Lexis (2008) ; Universidad del Azuay ;

## Conferido sem mudança
- **Frases entre aspas:** sobrou só o apelido “El condenado”, de Felipe Morales, que está em Hampe. As outras viraram paráfrase.
- **Habeler:** Volgger aos dez ou onze anos, Mayerl em 1963, guia em 1965, Yerupajá e Salathé, Eiger das 5h às 15h com recorde anterior de 18 horas, 12 carregadores e cume às 12h30 no Hidden Peak, 70 escadas e oito dias, 3 de maio, recuo no segundo campo, placa de neve, ajuda de Eric Jones, seis sherpas, Kangchenjunga (300 metros, Ang Nima, Dawa Nuru, Lhakpa Dorje; “o mais difícil” é dele), Eiger em 2017, mariposas, 8 de 96 e 32 de 1.077.
- **Ang Dorje e Mingma, 16/10/1978:** a página do American Alpine Journal, que era só trecho, foi aberta. Karl Herrligkoffer escreve que os dois foram sem oxigênio. O perfil atribui ao chefe da expedição, como pede a PESQUISA.md, e não a contradiz.
- **Kellas:** Sentinel em 21/5, Chomo Yummo em 12/7, 35 minutos, queda de 10/8/1912 com Nema e Anderkyow, Rawling, Noel, Freshfield, câmara de 1919, 74 cilindros de quase 9 kg, ganho de até 25%, Laltan Khan, homens de Niti, morte no passo alto, Noel em 1927, 100 metros por hora, a palavra coolie.
- **Roosevelt:** Seixas Lourenço, temporadas de 1983 a 1988, escavação em 1991 e 1992, 56 mais 13 datas, Lázaro Ribeiro, cerca de 30 alunos, Reanier, Edithe Pereira em 2014, mudança de 1999 citada por Schaan, 34 tesos do Camutins com barragens e lagos, cargo desde 1994, bolsa de 1988. Nada de família.
- **Meggers:** voluntária aos 16, português sozinha, casamento em 1946, Heloísa Alberto Torres no Marajó em 1930, Machado Coelho, Pedro, acordo com Armando Teixeira, 58 anos, mais de 300 publicações, curso para dez brasileiros, a crítica de Schaan sobre o Goeldi, Woods e o congresso de 2001, a vala dos Kuikuru.
- **Uhle:** janeiro de 1896 e dez meses, camadas, elogio e crítica de Rowe, Tiwanaku em abril de 1894, 9.300 números, centenas de restos humanos, 8.682 peças, 1.276 objetos com Cabrera, 53 corpos, 65 caixotes, setembro de 1933, 1939 a 1942, Loben, túmulo não achado, 175 cadernos, 2.157 cartas, contos em quéchua em 1968, Emeryville em 1902.
- **Quatro línguas:** os trechos mudados foram escritos em paralelo; anos e ligações batem no conferir.py. O resto foi lido lado a lado.

## Dúvidas que sobram
- **Habeler:** encontro com Messner em 1965 (Piolets d’Or), fevereiro de 1966 (livro dele) ou verão de 1966 (Austria-Forum); o texto diz 1965 ou 1966. O título de 1999: a editora fala em segurança na montanha; o Austria-Forum, em livros e trabalho na montanha.
- **Kellas:** a ordem da segunda tentativa no Pauhunri está clara, mas não o número de dias entre as duas. A causa da morte segue em aberto, e o texto diz isso. O pico pisado mais alto da época: há quem defenda uma subida contestada ao Kabru em 1883; o texto diz “pelo que se sabe”.
- **Roosevelt:** ela mesma situa a primeira ida a Monte Alegre em meados dos anos 1980 (artigo de 2009); a Discover diz 1988. Ficou 1988. Ela diz que a cerâmica de Pedra Pintada é ainda mais velha que a de Taperinha.
- **Meggers:** o nome de Jajá aparece como Benjamim e Benjamin no mesmo artigo; ficou Benjamim. Sombrio e Hilbert descrevem a urna em pontos diferentes (Guajará e Monte Carmelo); o resumo de Hilbert os une: Monte Carmelo, no Guajará. O capítulo de Schaan com a duração da fase marajoara (400 a 1350) só foi visto em trecho.
- **Uhle:** o padre do alfabeto aimará aparece como Aranzaes e Aransaez no mesmo artigo. Fim do contrato no Chile: cancelado por ele (Erhardt) ou ficou sem contrato (Kaulicke). A cena dos soldados e dos monolitos foi procurada de novo no livro de Loza e não apareceu: segue fora. O artigo de Ramos só foi lido em resumo.
- **FONTES.md não foi mexido** e está desatualizado: faltam as fontes novas citadas aqui, e ele ainda diz que a cerâmica de Taperinha “passou de 6 mil” anos.
- **Não reabertas nesta leitura:** Penn Museum e a apresentação do livro de Habeler na Hugendubel (só o trecho de busca). National Geographic (Chinchorro) e Emeryville foram conferidos em trechos de busca.
