# Leitura: La Condamine, Maupertuis, Hooker e Caton-Thompson (28/12/2026)
Segunda leitura, por quem não escreveu. As fontes foram reabertas com o WebFetch, que devolve resumo e trechos, não o texto inteiro. O que só apareceu no resultado de busca está marcado "visto em busca".

## Veredito
- **Charles-Marie de La Condamine: PODE.**
- **Pierre Louis Maupertuis: PODE.**
- **Joseph Dalton Hooker: PODE.** Antes seria NÃO PODE: a prisão de 1849 só tinha o lado britânico.
- **Gertrude Caton-Thompson: PODE.** Antes seria NÃO PODE: dizia o contrário da fonte sobre os trabalhadores de Hall.
- La Condamine e Maupertuis têm de subir juntos (um aponta para o outro).
- O veredito é do texto. **Nenhuma foto foi vista**: imagem, autor e licença seguem a conferir em FOTOS.md antes de subir.

## Tamanho (corpo das seções, contado pelo conferir.py)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| maclay.py, molde revisado | 848 | 888 | 915 | 885 |
| La Condamine, antes | 782 | 836 | 819 | 823 |
| La Condamine, depois | 798 | 846 | 836 | 835 |
| Maupertuis, antes | 669 | 733 | 691 | 703 |
| Maupertuis, depois | 732 | 790 | 751 | 769 |
| Hooker, antes | 753 | 762 | 790 | 773 |
| Hooker, depois | 819 | 830 | 863 | 845 |
| Caton-Thompson, antes | 740 | 785 | 776 | 790 |
| Caton-Thompson, depois | 744 | 792 | 781 | 796 |

Nenhum passa do molde, então nada foi enxugado. conferir.py: "sem erros" nos quatro.

## Perguntas do coordenador
- **Peter Garlake: 1970.** Pikirayi (obituário, Azania, 2012) e The Standard, de Harare, dão 1970; de 1971 a 1973 ele já estava na Universidade de Ife. 1973 é o ano do livro Great Zimbabwe e a data que o Portside dá para o exílio. O perfil já dizia 1970 e ficou. O guia do Grande Zimbábue (e302.py) cita "exílio em 1973" só no nome da fonte; não mexi.
- **"Mogabe" é Mugabe: confirmado.** Hall escreve "The Mogabe, Handisibishe": é o título do chefe. No livro de Chirikure (2020), a legenda da figura 1.2 diz que Hall põe o povoado de Mugabe no morro. O clã Mugabe segue entre os três que reivindicam o lugar (Fontein).
- **"Makalanga" no texto de Hall são os Karanga da região: confirmado para esse lugar.** Randall-MacIver, citado por Ndoro, escreve "Makalanga (Shona)"; Mazarire fala em chefes Karanga ao redor do Grande Zimbábue em 1871 e 1872; Pikirayi, em antepassados dos Karanga. Não confundir com os Kalanga de hoje, do oeste do Zimbábue e de Botsuana. Chirikure avisa que o nome Karanga, hoje do sul, antes da colônia era usado para gente do norte.
- **Segunda foto de La Condamine: trocada** pelo mapa dele, `Mapa la Condamine.jpg` (2.138 x 1.076). O nome aparece na lista da categoria "Old maps of the Amazon River" do Commons, no resultado de busca. A página do Commons não abriu.

## Povos locais
- **Sikkim e Lepcha (Hooker):** entram o dewan, a disputa dentro do reino (McKay), as terras de Tchebu Lama e o uso militar das notas de Hooker (Arora). Cheytoong, Meepo, Nimbo, Tchebu Lama e A. Foning continuam com nome.
- **Shona e arqueólogos africanos (Caton-Thompson):** Ndoro, Chirikure e Pikirayi têm a palavra; entram os três clãs que disputam a guarda do lugar.
- **Amazonas (La Condamine):** os guias da quina e os 22 remadores passam a ser ditos indígenas. Louis: de que fugia e quem o devolvia.
- **Sámi (Maupertuis):** deixam de ser só curiosos ou medidos. O juízo de Maupertuis segue chamado de preconceito.

## Correções feitas

### lacondamine.py: mudas de quina: o livro diz que dois indígenas do lugar foram com ele colhê-las; e nenhum dos três tem nome
Fonte: La Condamine, Relation abrégée (Internet Archive), reaberta em partes
- antes: juntou oito ou nove mudas de quina perto de Loja.
  - depois: juntou oito ou nove mudas de quina perto de Loja, com dois guias indígenas.
- antes: he gathered eight or nine quina seedlings near Loja.
  - depois: he gathered eight or nine quina seedlings near Loja, with two Indigenous guides.
- antes: juntó ocho o nueve plantones de quina cerca de Loja.
  - depois: juntó ocho o nueve plantones de quina cerca de Loja, con dos guías indígenas.
- antes: il recueillit huit ou neuf jeunes plants de quinquina près de Loja.
  - depois: il recueillit huit ou neuf jeunes plants de quinquina près de Loja, avec deux guides autochtones.
- antes: O livro não diz quem era.
  - depois: O livro não dá o nome de nenhum deles.
- antes: The book does not say who he was.
  - depois: The book names none of them.
- antes: El libro no dice quién era.
  - depois: El libro no da el nombre de ninguno.
- antes: Le livre ne dit pas qui il était.
  - depois: Le livre ne nomme aucun d’eux.

### lacondamine.py: os 22 remadores eram indígenas, e o texto não dizia
Fonte: La Condamine, Relation abrégée (Internet Archive), reaberta em partes (29/12/1743; “mes rameurs Indiens”)
- antes: seguiu para Caiena numa canoa com 22 remadores.
  - depois: seguiu para Caiena numa canoa com 22 remadores indígenas.
- antes: left for Cayenne in a canoe with 22 rowers.
  - depois: left for Cayenne in a canoe with 22 Indigenous rowers.
- antes: siguió hacia Cayena en una canoa con 22 remeros.
  - depois: siguió hacia Cayena en una canoa con 22 remeros indígenas.
- antes: repartit vers Cayenne dans une pirogue à 22 rameurs.
  - depois: repartit vers Cayenne dans une pirogue à 22 rameurs autochtones.

### lacondamine.py: Louis: faltava dizer de que ele fugia e quem o devolvia
Fonte: Safier, Revista Brasileira de História (redalyc.org/pdf/263/26311686004.pdf), reaberta
- antes: um homem escravizado que tinha fugido para o lado português. Era devolvido ao dono.
  - depois: um homem escravizado que tinha fugido da crueldade em Caiena para o lado português. As autoridades de Belém o devolviam ao dono.
- antes: an enslaved man who had escaped to the Portuguese side. He was being returned to his owner.
  - depois: an enslaved man who had fled cruelty in Cayenne for the Portuguese side. The authorities in Belém were sending him back to his owner.
- antes: un hombre esclavizado que había huido al lado portugués. Lo devolvían a su dueño.
  - depois: un hombre esclavizado que había huido de la crueldad en Cayena hacia el lado portugués. Las autoridades de Belém lo devolvían a su dueño.
- antes: un homme réduit en esclavage qui s’était enfui du côté portugais. On le rendait à son maître.
  - depois: un homme réduit en esclavage qui avait fui la cruauté à Cayenne et gagné le côté portugais. Les autorités de Belém le rendaient à son maître.

### lacondamine.py: Maldonado: foi proposto à Royal Society, não eleito (“tomar posse” dava a entender que sim); combina com o perfil dele feito em 28/12
Fonte: Ruderman, mapa de Maldonado (raremaps.com, 37413), reaberta; cabeçalho de ferramentas/destinos/conta2/exploradores/maldonado.py (Royal Society EC/1748/18)
- antes: em 7 de novembro de 1748, antes de tomar posse na Royal Society.
  - depois: em 7 de novembro de 1748, com o nome já proposto para a Royal Society.
- antes: on 7 November 1748, before he could take his place at the Royal Society.
  - depois: on 7 November 1748, with his name already put forward for the Royal Society.
- antes: el 7 de noviembre de 1748, antes de ocupar su puesto en la Royal Society.
  - depois: el 7 de noviembre de 1748, con su nombre ya propuesto para la Royal Society.
- antes: le 7 novembre 1748, avant de prendre place à la Royal Society.
  - depois: le 7 novembre 1748, alors que son nom était déjà proposé à la Royal Society.

### lacondamine.py: segunda foto trocada: sai o mapa de Samuel Fritz (já é a foto do perfil dele), entra o mapa do próprio La Condamine
Fonte: categoria “Old maps of the Amazon River” do Commons, vista no resultado de busca (Mapa la Condamine.jpg, 2.138 x 1.076); cópia no PICRYL (domínio público, Delahaye); Harvard e BnF para título, gravador e 1745
- antes: sec='mapa-amazonas-fritz-1707'
  - depois: sec='mapa-amazonas-la-condamine-1745'
- antes: L('Mapa antigo gravado do rio Amazonas, com aldeias e missões nas margens', 'Old engraved map of the Amazon River, with villages and missions along its banks', 'Mapa antiguo grabado del río Amazonas, con aldeas y misiones en las orillas', 'Carte ancienne gravée de l’Amazone, avec villages et missions sur les rives')
  - depois: L('Mapa antigo gravado do rio Amazonas, dos Andes ao Atlântico', 'Old engraved map of the Amazon River, from the Andes to the Atlantic', 'Mapa antiguo grabado del río Amazonas, de los Andes al Atlántico', 'Carte ancienne gravée de l’Amazone, des Andes à l’Atlantique')
- antes: O mapa do Amazonas do jesuíta Samuel Fritz, impresso em Quito em 1707. La Condamine o usou, criticou e tentou corrigir. Domínio público
  - depois: O Amazonas levantado por La Condamine em 1743 e 1744. O mapa saiu em Paris em 1745, gravado por G. N. Delahaye. Domínio público
- antes: The Jesuit Samuel Fritz’s map of the Amazon, printed in Quito in 1707. La Condamine used it, criticised it and tried to correct it. Public domain
  - depois: The Amazon as surveyed by La Condamine in 1743 and 1744. The map came out in Paris in 1745, engraved by G. N. Delahaye. Public domain
- antes: El mapa del Amazonas del jesuita Samuel Fritz, impreso en Quito en 1707. La Condamine lo usó, lo criticó e intentó corregirlo. Dominio público
  - depois: El Amazonas levantado por La Condamine en 1743 y 1744. El mapa salió en París en 1745, grabado por G. N. Delahaye. Dominio público
- antes: La carte de l’Amazone du jésuite Samuel Fritz, imprimée à Quito en 1707. La Condamine s’en servit, la critiqua et tenta de la corriger. Domaine public
  - depois: L’Amazone levée par La Condamine en 1743 et 1744. La carte parut à Paris en 1745, gravée par G. N. Delahaye. Domaine public
- antes: Samuel Fritz, mapa do rio Marañón ou Amazonas, Quito, 1707. Domínio público, a conferir.
  - depois: G. N. Delahaye, a partir de La Condamine, mapa do rio Amazonas, Paris, 1745. Domínio público.
- antes: Samuel Fritz, map of the Marañón or Amazon River, Quito, 1707. Public domain, to be checked.
  - depois: G. N. Delahaye, after La Condamine, map of the Amazon River, Paris, 1745. Public domain.
- antes: Samuel Fritz, mapa del río Marañón o Amazonas, Quito, 1707. Dominio público, por comprobar.
  - depois: G. N. Delahaye, a partir de La Condamine, mapa del río Amazonas, París, 1745. Dominio público.
- antes: Samuel Fritz, carte du Marañón ou Amazone, Quito, 1707. Domaine public, à vérifier.
  - depois: G. N. Delahaye, d’après La Condamine, carte de l’Amazone, Paris, 1745. Domaine public.
- antes: arquivo='The Marañon or Amazon River with the Mission of the Society of Jesus WDL1137.png'
  - depois: arquivo='Mapa la Condamine.jpg'

### maupertuis.py: piche: eram os soldados que cobriam o rosto, não o grupo todo
Fonte: Outhier e Maupertuis em Pinkerton (1808), Projeto Runeberg, reabertos (página 0270)
- antes: Contra os insetos, cobriam o rosto com piche.
  - depois: Contra os insetos, os soldados cobriam o rosto com piche.
- antes: Against the insects they smeared their faces with pitch.
  - depois: Against the insects the soldiers smeared their faces with pitch.
- antes: Contra los insectos se cubrían la cara con pez.
  - depois: Contra los insectos, los soldados se cubrían la cara con pez.
- antes: Contre les insectes, ils s’enduisaient le visage de poix.
  - depois: Contre les insectes, les soldats s’enduisaient le visage de poix.

### maupertuis.py: varas: quem as aprontou foram Camus e Outhier; o pastor Brunnius hospedou o grupo. E o relato diz que não confiavam as varas a gente do vale
Fonte: Outhier e Maupertuis em Pinkerton (1808), Projeto Runeberg, reabertos (páginas 0344 e 0345)
- antes: O pastor Brunnius preparou as oito varas de abeto para medir a base. São
  - depois: O pastor Brunnius os hospedou durante a medida da base. São
- antes: The vicar Brunnius made the eight spruce rods used to measure the baseline. Those
  - depois: The vicar Brunnius put them up while they measured the baseline. Those
- antes: El pastor Brunnius preparó las ocho varas de abeto para medir la base. Son
  - depois: El pastor Brunnius los alojó mientras medían la base. Son
- antes: Le pasteur Brunnius prépara les huit perches d’épicéa qui servirent à mesurer la base. Voilà
  - depois: Le pasteur Brunnius les logea pendant la mesure de la base. Voilà
- antes: dois grupos começaram a pôr as varas em fila sobre o gelo e a neve.
  - depois: dois grupos começaram a pôr oito varas de abeto em fila sobre o gelo e a neve. Gente do vale ajudava a carregá-las, mas os franceses não as deixavam em outras mãos.
- antes: two teams began laying the rods end to end on the ice and snow.
  - depois: two teams began laying eight spruce rods end to end on the ice and snow. People of the valley helped to carry them, but the French never left them in other hands.
- antes: dos grupos empezaron a poner las varas en fila sobre el hielo y la nieve.
  - depois: dos grupos empezaron a poner ocho varas de abeto en fila sobre el hielo y la nieve. Gente del valle ayudaba a llevarlas, pero los franceses no las dejaban en otras manos.
- antes: deux groupes commencèrent à poser les perches bout à bout sur la glace et la neige.
  - depois: deux groupes commencèrent à poser huit perches d’épicéa bout à bout sur la glace et la neige. Des gens de la vallée aidaient à les porter, mais les Français ne les laissaient pas en d’autres mains.

### maupertuis.py: Sámi: apareciam só como curiosos; o relato conta que dois homens e uma mulher subiram o Aavasaksa com o grupo, em trenós de renas, e fizeram o fogo
Fonte: Outhier e Maupertuis em Pinkerton (1808), Projeto Runeberg, reabertos (páginas 0279, 0346 e 0347)
- antes: Alguns Sámi desceram dos montes para ver o trabalho.
  - depois: Alguns Sámi desceram dos montes para ver o trabalho. Dois homens e uma mulher sámi subiram o Aavasaksa com Maupertuis, em trenós de renas, e lá fizeram o fogo.
- antes: Some Sámi came down from the hills to see the work.
  - depois: Some Sámi came down from the hills to see the work. Two Sámi men and a woman went up Aavasaksa with Maupertuis, on reindeer sledges, and made the fire there.
- antes: Algunos sami bajaron de los montes a ver el trabajo.
  - depois: Algunos sami bajaron de los montes a ver el trabajo. Dos hombres y una mujer sami subieron al Aavasaksa con Maupertuis, en trineos de renos, y allí hicieron el fuego.
- antes: Des Samis descendirent des collines pour voir le travail.
  - depois: Des Samis descendirent des collines pour voir le travail. Deux hommes et une femme samis montèrent à l’Aavasaksa avec Maupertuis, en traîneaux à rennes, et y firent le feu.

### maupertuis.py: pedra de Käymäjärvi: um estudo de 2018 concluiu que os riscos são naturais; o sieidi é só hipótese; a crença antiga era de gente do lugar, não só sámi
Fonte: Herva e outros, Cambridge Archaeological Journal, 2018 (cambridge.org, S0959774318000197), aberta agora; Yle, Universidade de Oulu; Heart of Lapland, reaberta
- antes: Maupertuis desprezou o que os Sámi contavam da pedra. Hoje há quem pense num lugar sagrado deles, um sieidi.
  - depois: Gente do lugar dizia que a pedra guardava um saber antigo. Maupertuis achava que os Sámi não mereciam crédito. Um estudo de 2018 concluiu que os riscos são obra da rocha, não de gente. O lugar ainda pode ter sido sagrado para os Sámi, um sieidi.
- antes: Maupertuis scorned what the Sámi said about the stone. Some now think it was one of their sacred places, a sieidi.
  - depois: Local people said the stone held ancient knowledge. Maupertuis thought the Sámi not worth believing. A 2018 study concluded that the marks were made by the rock, not by people. The place may still have been sacred to the Sámi, a sieidi.
- antes: Maupertuis despreció lo que los sami contaban de la piedra. Hoy hay quien piensa en un lugar sagrado suyo, un sieidi.
  - depois: Gente del lugar decía que la piedra guardaba un saber antiguo. Maupertuis creía que los sami no merecían crédito. Un estudio de 2018 concluyó que las marcas son obra de la roca, no de personas. El lugar aún pudo ser sagrado para los sami, un sieidi.
- antes: Maupertuis dédaigna ce que les Samis disaient de la pierre. Certains y voient aujourd’hui un de leurs lieux sacrés, un sieidi.
  - depois: Des gens du lieu disaient que la pierre gardait un savoir ancien. Maupertuis jugeait les Samis indignes de foi. Une étude de 2018 a conclu que les marques sont l’œuvre de la roche, pas de l’homme. Le lieu a pu malgré tout être sacré pour les Samis, un sieidi.
- antes: O que são os sinais da pedra de Käymäjärvi, se é que foi gente que os fez.
  - depois: Se a pedra de Käymäjärvi era um lugar sagrado dos Sámi. O estudo de 2018 diz que só uma escavação poderia responder.
- antes: What the marks on the Käymäjärvi stone are, if people made them at all.
  - depois: Whether the Käymäjärvi stone was a sacred place of the Sámi. The 2018 study says only an excavation could answer that.
- antes: Qué son los signos de la piedra de Käymäjärvi, si es que los hizo alguien.
  - depois: Si la piedra de Käymäjärvi era un lugar sagrado de los sami. El estudio de 2018 dice que solo una excavación podría responder.
- antes: Ce que sont les signes de la pierre de Käymäjärvi, si tant est que des gens les aient tracés.
  - depois: Si la pierre de Käymäjärvi était un lieu sacré des Samis. L’étude de 2018 dit que seule une fouille pourrait répondre.
- antes: Heart of Lapland, sobre a pedra e as irmãs Planström; Visit Pello, sobre o monumento.
  - depois: Heart of Lapland, sobre a pedra e as irmãs Planström; V.-P. Herva e outros, Cambridge Archaeological Journal (2018), sobre a pedra; Visit Pello, sobre o monumento.
- antes: Heart of Lapland, on the stone and the Planström sisters; Visit Pello, on the monument.
  - depois: Heart of Lapland, on the stone and the Planström sisters; V.-P. Herva and others, Cambridge Archaeological Journal (2018), on the stone; Visit Pello, on the monument.
- antes: Heart of Lapland, sobre la piedra y las hermanas Planström; Visit Pello, sobre el monumento.
  - depois: Heart of Lapland, sobre la piedra y las hermanas Planström; V.-P. Herva y otros, Cambridge Archaeological Journal (2018), sobre la piedra; Visit Pello, sobre el monumento.
- antes: Heart of Lapland, sur la pierre et les sœurs Planström ; Visit Pello, sur le monument.
  - depois: Heart of Lapland, sur la pierre et les sœurs Planström ; V.-P. Herva et autres, Cambridge Archaeological Journal (2018), sur la pierre ; Visit Pello, sur le monument.

### maupertuis.py: descrição para o Google: chamava os soldados de finlandeses (eram do reino da Suécia e falavam finlandês) e punha os Sámi entre os que “tornaram possível” a medida, o que a fonte não diz
Fonte: FONTES.md; Outhier e Maupertuis em Pinkerton (1808), Projeto Runeberg, reabertos
- antes: a base medida no gelo, os finlandeses e os Sámi que a tornaram possível e o erro na conta.
  - depois: a base medida no gelo, a gente do vale do Tornio, os Sámi e o erro na conta.
- antes: the baseline measured on ice, the Finns and Sámi who made it possible, and the error in the sum.
  - depois: the baseline measured on ice, the people of the Tornio valley, the Sámi and the error in the sum.
- antes: la base medida en el hielo, los finlandeses y los sami que la hicieron posible y el error.
  - depois: la base medida en el hielo, la gente del valle del Tornio, los sami y el error en la cuenta.
- antes: la base mesurée sur la glace, les Finlandais et les Samis qui l’ont aidé, et l’erreur de calcul.
  - depois: la base mesurée sur la glace, les gens de la vallée du Tornio, les Samis et l’erreur.

### maupertuis.py: crédito público dizia “a conferir”. Os dois autores morreram no século XVIII; a página do arquivo segue a conferir em FOTOS.md
Fonte: datas de morte dos autores (Tournières 1752, Daullé 1763)
- antes: retrato de Maupertuis, c. 1740. Domínio público, a conferir.
  - depois: retrato de Maupertuis, c. 1740. Domínio público.
- antes: portrait of Maupertuis, c. 1740. Public domain, to be checked.
  - depois: portrait of Maupertuis, c. 1740. Public domain.
- antes: retrato de Maupertuis, c. 1740. Dominio público, por comprobar.
  - depois: retrato de Maupertuis, c. 1740. Dominio público.
- antes: portrait de Maupertuis, v. 1740. Domaine public, à vérifier.
  - depois: portrait de Maupertuis, v. 1740. Domaine public.
- antes: gravura, 1741. Domínio público, a conferir.
  - depois: gravura, 1741. Domínio público.
- antes: engraving, 1741. Public domain, to be checked.
  - depois: engraving, 1741. Public domain.
- antes: grabado, 1741. Dominio público, por comprobar.
  - depois: grabado, 1741. Dominio público.
- antes: gravure, 1741. Domaine public, à vérifier.
  - depois: gravure, 1741. Domaine public.

### hooker.py: Auckland e Campbell foram em 1840, não em 1841 (“no mesmo ano” vinha depois de 1841)
Fonte: Te Ara, Dictionary of New Zealand Biography (1h33), reaberta
- antes: Só nas Auckland e Campbell, juntou umas 400 espécies. Na Nova Zelândia, no mesmo ano, colheu umas 300
  - depois: Em 1840, nas Auckland e Campbell, tinha juntado umas 400 espécies. Em 1841, na Nova Zelândia, colheu umas 300
- antes: On the Auckland and Campbell Islands alone he gathered some 400 species. In New Zealand, the same year, he collected about 300
  - depois: In 1840, on the Auckland and Campbell Islands, he had gathered some 400 species. In 1841, in New Zealand, he collected about 300
- antes: Solo en las Auckland y Campbell reunió unas 400 especies. En Nueva Zelanda, el mismo año, recogió unas 300
  - depois: En 1840, en las Auckland y Campbell, había reunido unas 400 especies. En 1841, en Nueva Zelanda, recogió unas 300
- antes: Rien qu’aux Auckland et à Campbell, il réunit environ 400 espèces. En Nouvelle-Zélande, la même année, il en récolta quelque 300
  - depois: En 1840, aux Auckland et à Campbell, il avait réuni environ 400 espèces. En 1841, en Nouvelle-Zélande, il en récolta quelque 300

### hooker.py: prisão: Hooker também foi segurado e vigiado; só depois lhe ofereceram voltar. E faltava dizer quem mandou prender: o dewan
Fonte: Himalayan Journals, volume 2 (Gutenberg 6477), reaberto em partes; McKay, “The Anglo-Sikkim War of 1861”, Bulletin of Tibetology 45(2)/46(1), p. 31 a 35 (himalaya.socanth.cam.ac.uk), aberta agora
- antes: O raja tinha posto 80 homens num passo para barrar a sua gente.
  - depois: O raja tinha posto 80 homens num passo para barrar a sua gente. O dewan, ministro do reino, queria os estrangeiros longe.
- antes: The raja had posted 80 men at one pass to stop his people.
  - depois: The raja had posted 80 men at one pass to stop his people. The dewan, the kingdom’s minister, wanted foreigners kept out.
- antes: El rajá había puesto 80 hombres en un paso para detener a su gente.
  - depois: El rajá había puesto 80 hombres en un paso para detener a su gente. El dewan, ministro del reino, quería lejos a los extranjeros.
- antes: Le raja avait posté 80 hommes à un col pour arrêter ses gens.
  - depois: Le raja avait posté 80 hommes à un col pour arrêter ses gens. Le dewan, ministre du royaume, voulait tenir les étrangers à l’écart.
- antes: em Chumanako, Campbell foi atacado e amarrado. Hooker podia ir embora. Ficou com o amigo.
  - depois: em Chumanako, homens do dewan atacaram e amarraram Campbell e puseram Hooker sob guarda. Depois lhe ofereceram voltar a Darjeeling. Ele ficou com o amigo.
- antes: at Chumanako, Campbell was attacked and tied up. Hooker was free to leave. He stayed with his friend.
  - depois: at Chumanako, the dewan’s men attacked Campbell, tied him up and put Hooker under guard. Later they offered to let Hooker go back to Darjeeling. He stayed with his friend.
- antes: en Chumanako, Campbell fue atacado y atado. Hooker podía irse. Se quedó con su amigo.
  - depois: en Chumanako, hombres del dewan atacaron y ataron a Campbell y pusieron a Hooker bajo guardia. Después le ofrecieron volver a Darjeeling. Él se quedó con su amigo.
- antes: à Chumanako, Campbell fut attaqué et ligoté. Hooker pouvait partir. Il resta avec son ami.
  - depois: à Chumanako, des hommes du dewan attaquèrent et ligotèrent Campbell et mirent Hooker sous bonne garde. On lui proposa ensuite de rentrer à Darjeeling. Il resta avec son ami.

### hooker.py: lado de Sikkim: faltava. Entra a leitura de um historiador que explica a disputa dentro do reino
Fonte: McKay, “The Anglo-Sikkim War of 1861”, Bulletin of Tibetology 45(2)/46(1), p. 31 a 35 (himalaya.socanth.cam.ac.uk), aberta agora
- antes: tomou de Sikkim a planície do Terai e parte das montanhas.
  - depois: tomou de Sikkim a planície do Terai e parte das montanhas. O historiador Alex McKay vê ali uma disputa interna do reino: os alvos eram Campbell e Tchebu Lama, favorável a um acordo com os britânicos, e não Hooker.
- antes: took from Sikkim the lowland Terai and part of the hills.
  - depois: took from Sikkim the lowland Terai and part of the hills. The historian Alex McKay sees in it a dispute within the kingdom: the targets were Campbell and Tchebu Lama, who favoured terms with the British, and not Hooker.
- antes: le quitó a Sikkim la llanura del Terai y parte de las montañas.
  - depois: le quitó a Sikkim la llanura del Terai y parte de las montañas. El historiador Alex McKay ve ahí una disputa interna del reino: los blancos eran Campbell y Tchebu Lama, favorable a un acuerdo con los británicos, y no Hooker.
- antes: prit au Sikkim la plaine du Teraï et une partie des montagnes.
  - depois: prit au Sikkim la plaine du Teraï et une partie des montagnes. L’historien Alex McKay y voit une dispute interne au royaume : on visait Campbell et Tchebu Lama, favorable à un accord avec les Britanniques, et non Hooker.
- antes: Como o governo de Sikkim contava a prisão. Só lemos a versão britânica.
  - depois: Como Sikkim contava a prisão. Lemos Hooker e historiadores de hoje, mas não a história que o rei e a rainha de Sikkim escreveram em 1908.
- antes: How the government of Sikkim told the story of the captivity. We read only the British version.
  - depois: How Sikkim told the story of the captivity. We read Hooker and present-day historians, but not the history written in 1908 by the king and queen of Sikkim.
- antes: Cómo contaba la prisión el gobierno de Sikkim. Solo leímos la versión británica.
  - depois: Cómo contaba Sikkim la prisión. Leímos a Hooker y a historiadores de hoy, pero no la historia que el rey y la reina de Sikkim escribieron en 1908.
- antes: Comment le gouvernement du Sikkim racontait cette captivité. Nous n’avons lu que la version britannique.
  - depois: Comment le Sikkim racontait cette captivité. Nous avons lu Hooker et des historiens d’aujourd’hui, mais pas l’histoire écrite en 1908 par le roi et la reine du Sikkim.

### hooker.py: Kew diz “em grande parte sem salário”, não “quase todos”; e entra o uso militar do que Hooker anotou
Fonte: Kew, botânica e império, reaberta; Arora, Routing the Commodities of the Empire (2008), aberta agora
- antes: de uma rede colonial de coletores, quase todos sem salário.
  - depois: de uma rede colonial de coletores, muitos deles sem salário. A pesquisadora Vibha Arora lembra que as notas de Hooker sobre terras e caminhos serviram depois aos mapas militares britânicos.
- antes: on a colonial network of collectors, nearly all of them unpaid.
  - depois: on a colonial network of collectors, many of them unpaid. The scholar Vibha Arora points out that Hooker’s notes on land and routes later fed British military maps.
- antes: de una red colonial de recolectores, casi todos sin sueldo.
  - depois: de una red colonial de recolectores, muchos de ellos sin sueldo. La investigadora Vibha Arora recuerda que las notas de Hooker sobre tierras y caminos sirvieron después a los mapas militares británicos.
- antes: d’un réseau colonial de collecteurs, presque tous sans salaire.
  - depois: d’un réseau colonial de collecteurs, souvent sans salaire. La chercheuse Vibha Arora rappelle que les notes de Hooker sur les terres et les chemins servirent ensuite aux cartes militaires britanniques.

### hooker.py: folha em lepcha: a página visível de Sprigg diz que se perguntou se era um salvo-conduto, não que passou anos por um
Fonte: Sprigg, Bulletin of SOAS, 1983, primeira página, reaberta
- antes: Passou anos por um salvo-conduto.
  - depois: Pensou-se num salvo-conduto.
- antes: For years it passed for a travel permit.
  - depois: It was thought it might be a travel permit.
- antes: Durante años pasó por un salvoconducto.
  - depois: Se pensó en un salvoconducto.
- antes: Elle passa des années pour un sauf-conduit.
  - depois: On pensa à un sauf-conduit.

### hooker.py: Tchebu Lama: as terras que ganhou eram terras tomadas de Sikkim
Fonte: Dahal, The British and the Chebu Lama Grant in Darjeeling, Universidade de Sikkim, 2022 (dspace.cus.ac.in), aberta agora
- antes: Tchebu Lama recebeu dos britânicos uma recompensa e terras em Darjeeling.
  - depois: Tchebu Lama ganhou dos britânicos, em 1850, o uso de terras tomadas de Sikkim.
- antes: Tchebu Lama received a reward and land in Darjeeling from the British.
  - depois: In 1850 the British gave Tchebu Lama the use of land taken from Sikkim.
- antes: Tchebu Lama recibió de los británicos una recompensa y tierras en Darjeeling.
  - depois: Tchebu Lama obtuvo de los británicos, en 1850, el uso de tierras tomadas a Sikkim.
- antes: Tchebu Lama reçut des Britanniques une récompense et des terres à Darjeeling.
  - depois: En 1850, les Britanniques donnèrent à Tchebu Lama l’usage de terres prises au Sikkim.

### hooker.py: fontes novas no rodapé
Fonte: McKay, “The Anglo-Sikkim War of 1861”, Bulletin of Tibetology 45(2)/46(1), p. 31 a 35 (himalaya.socanth.cam.ac.uk), aberta agora; Arora, Routing the Commodities of the Empire (2008), aberta agora; Dahal, The British and the Chebu Lama Grant in Darjeeling, Universidade de Sikkim, 2022 (dspace.cus.ac.in), aberta agora
- antes: só a primeira página, e Bulletin of Tibetology.
  - depois: só a primeira página, e Bulletin of Tibetology; A. McKay, Bulletin of Tibetology (2010); V. Arora (2008); K. Dahal, Universidade de Sikkim (2022).
- antes: first page only, and Bulletin of Tibetology.
  - depois: first page only, and Bulletin of Tibetology; A. McKay, Bulletin of Tibetology (2010); V. Arora (2008); K. Dahal, Sikkim University (2022).
- antes: solo la primera página, y Bulletin of Tibetology.
  - depois: solo la primera página, y Bulletin of Tibetology; A. McKay, Bulletin of Tibetology (2010); V. Arora (2008); K. Dahal, Universidad de Sikkim (2022).
- antes: première page seulement, et Bulletin of Tibetology.
  - depois: première page seulement, et Bulletin of Tibetology ; A. McKay, Bulletin of Tibetology (2010) ; V. Arora (2008) ; K. Dahal, université du Sikkim (2022).

### hooker.py: crédito público dizia “a conferir”. Autores mortos há mais de um século; a gravura está em domínio público na Wellcome
Fonte: Wellcome Collection (works/yvwcj5yf), vista em busca
- antes: Joseph Dalton Hooker, c. 1852. Domínio público, a conferir.
  - depois: Joseph Dalton Hooker, c. 1852. Domínio público.
- antes: Joseph Dalton Hooker, c. 1852. Public domain, to be checked.
  - depois: Joseph Dalton Hooker, c. 1852. Public domain.
- antes: Joseph Dalton Hooker, c. 1852. Dominio público, por comprobar.
  - depois: Joseph Dalton Hooker, c. 1852. Dominio público.
- antes: Joseph Dalton Hooker, v. 1852. Domaine public, à vérifier.
  - depois: Joseph Dalton Hooker, v. 1852. Domaine public.
- antes: Frank Stone, 1854. Domínio público, a conferir.
  - depois: Frank Stone, 1854. Domínio público.
- antes: Frank Stone, 1854. Public domain, to be checked.
  - depois: Frank Stone, 1854. Public domain.
- antes: Frank Stone, 1854. Dominio público, por comprobar.
  - depois: Frank Stone, 1854. Dominio público.
- antes: Frank Stone, 1854. Domaine public, à vérifier.
  - depois: Frank Stone, 1854. Domaine public.

### catonthompson.py: “os Shona sabiam pela própria história” generalizava: o que Hall registrou é que os Karanga diziam isso de muitos muros menores
Fonte: R. N. Hall, Great Zimbabwe (Gutenberg 62501), reaberto em partes
- antes: É o que as pessoas do lugar, os Shona, sabiam pela própria história. Ela tinha
  - depois: Os Karanga, povo shona da região, já diziam que muitos muros do lugar eram obra dos seus. Ela tinha
- antes: The people of the place, the Shona, knew this from their own history. She had
  - depois: The Karanga, a Shona people of the region, already said that many walls there were the work of their own. She had
- antes: Es lo que la gente del lugar, los shona, sabía por su propia historia. Ella tenía
  - depois: Los karanga, pueblo shona de la región, ya decían que muchos muros del lugar eran obra de los suyos. Ella tenía
- antes: Les gens du lieu, les Shona, le savaient par leur propre histoire. Elle avait
  - depois: Les Karanga, peuple shona de la région, disaient déjà que bien des murs du lieu étaient l’œuvre des leurs. Elle avait

### catonthompson.py: trabalhadores: Hall diz o contrário, que os melhores vinham do povoado de Chenga e que os do chefe Mogabe não aceitavam ordens de brancos; “Mogabe” é o título do chefe, da linhagem Mugabe
Fonte: R. N. Hall, Great Zimbabwe (Gutenberg 62501), reaberto em partes; Chirikure, Great Zimbabwe (2020), legenda da figura 1.2: Hall põe o povoado de Mugabe no morro
- antes: Os trabalhadores vinham do povoado do chefe Handisibishe, um Mugabe (Hall escreve Mogabe), vizinho das ruínas.
  - depois: Junto às ruínas morava o chefe Handisibishe, da linhagem Mugabe (Hall escreve Mogabe).
- antes: The labourers came from the village of Chief Handisibishe, a Mugabe (Hall writes Mogabe), who lived near the ruins.
  - depois: Beside the ruins lived Chief Handisibishe, of the Mugabe line (Hall writes Mogabe).
- antes: Los trabajadores venían del poblado del jefe Handisibishe, un Mugabe (Hall escribe Mogabe), vecino de las ruinas.
  - depois: Junto a las ruinas vivía el jefe Handisibishe, del linaje Mugabe (Hall escribe Mogabe).
- antes: Les ouvriers venaient du village du chef Handisibishe, un Mugabe (Hall écrit Mogabe), voisin des ruines.
  - depois: Près des ruines vivait le chef Handisibishe, de la lignée Mugabe (Hall écrit Mogabe).
- antes: o que os Karanga, um povo shona, diziam de muitos muros dos vales
  - depois: o que os Karanga (ele escreve Makalanga) diziam de muitos muros dos vales
- antes: what the Karanga, a Shona people, said of many walls in the valleys
  - depois: what the Karanga (he writes Makalanga) said of many walls in the valleys
- antes: lo que los karanga, un pueblo shona, decían de muchos muros de los valles
  - depois: lo que los karanga (él escribe Makalanga) decían de muchos muros de los valles
- antes: ce que les Karanga, un peuple shona, disaient de nombreux murs des vallées
  - depois: ce que les Karanga (il écrit Makalanga) disaient de nombreux murs des vallées

### catonthompson.py: Stark: a fonte fala de arqueólogos que punham a ciência acima das pessoas do vale, e de um homem ferido com gravidade
Fonte: The London Magazine, reaberta
- antes: Stark achava que a colega tratava mal os trabalhadores. Conta-se que ela empurrou um deles para ver um achado e que isso acabou em tumulto, com um ferido.
  - depois: Stark achava que os arqueólogos punham a ciência acima da gente do vale. Conta-se que Caton-Thompson empurrou um trabalhador para ver um achado e que isso acabou em tumulto, com um ferido grave.
- antes: Stark thought her colleague treated the workers badly. The story goes that she pushed one of them aside to look at a find and that it ended in a riot, with one man hurt.
  - depois: Stark felt that the archaeologists put science above the people of the valley. The story goes that Caton-Thompson pushed a worker aside to look at a find and that it ended in a riot, with one man badly hurt.
- antes: Stark creía que su colega trataba mal a los trabajadores. Se cuenta que empujó a uno de ellos para ver un hallazgo y que eso acabó en tumulto, con un herido.
  - depois: Stark creía que los arqueólogos ponían la ciencia por encima de la gente del valle. Se cuenta que Caton-Thompson empujó a un trabajador para ver un hallazgo y que eso acabó en tumulto, con un herido grave.
- antes: Stark trouvait que sa collègue traitait mal les ouvriers. On raconte qu’elle en écarta un pour voir une trouvaille et que cela finit en émeute, avec un blessé.
  - depois: Stark trouvait que les archéologues mettaient la science au-dessus des gens de la vallée. On raconte que Caton-Thompson bouscula un ouvrier pour voir une trouvaille et que cela finit en émeute, avec un blessé grave.

### catonthompson.py: Ndoro cita o livro de 1931; “leu com atenção” era enfeite nosso
Fonte: Ndoro, ICCROM, 2005, reaberta em partes (p. 28 e 34)
- antes: O arqueólogo zimbabuano Webber Ndoro leu o livro de 1931 com atenção. Nele, ela diz
  - depois: O arqueólogo zimbabuano Webber Ndoro cita o livro de 1931. Nele, ela diz
- antes: The Zimbabwean archaeologist Webber Ndoro read the 1931 book closely. In it
  - depois: The Zimbabwean archaeologist Webber Ndoro quotes the 1931 book. In it
- antes: El arqueólogo zimbabuense Webber Ndoro leyó con atención el libro de 1931. En él
  - depois: El arqueólogo zimbabuense Webber Ndoro cita el libro de 1931. En él
- antes: L’archéologue zimbabwéen Webber Ndoro a lu de près le livre de 1931. Elle y dit
  - depois: L’archéologue zimbabwéen Webber Ndoro cite le livre de 1931. Elle y dit

### catonthompson.py: guarda do lugar: Ndoro relata a posição do chefe Nemanwa, não diz que a ouviu dele; e outros clãs reivindicam o mesmo
Fonte: Ndoro, ICCROM, 2005, reaberta em partes (p. 28 e 34); Fontein, The Silence of Great Zimbabwe (2006), resumo da Universidade de Edimburgo; The Herald, Harare (vistos em busca)
- antes: disse a Ndoro que a guarda do lugar devia voltar ao seu povo.
  - depois: defendia que a guarda do lugar voltasse ao seu povo. Os clãs Mugabe e Charumbira também a reivindicam.
- antes: told Ndoro that the care of the place should go back to his people.
  - depois: held that the care of the place should go back to his people. The Mugabe and Charumbira clans claim it too.
- antes: dijo a Ndoro que el cuidado del lugar debía volver a su pueblo.
  - depois: defendía que el cuidado del lugar volviera a su pueblo. Los clanes Mugabe y Charumbira también lo reclaman.
- antes: a dit à Ndoro que la garde du lieu devait revenir à son peuple.
  - depois: estimait que la garde du lieu devait revenir à son peuple. Les clans Mugabe et Charumbira la revendiquent aussi.

### catonthompson.py: pássaros de pedra: confirmado e datado (o último voltou da África do Sul em 14/4/2026)
Fonte: APA News, BBC via Graphic Online e The Herald, abril de 2026 (vistos em busca)
- antes: levados na época da colônia voltaram para casa.
  - depois: levados na época da colônia voltaram para casa, o último em abril de 2026.
- antes: taken in colonial times have come home.
  - depois: taken in colonial times have come home, the last of them in April 2026.
- antes: que se llevaron en tiempos de la colonia volvieron a casa.
  - depois: que se llevaron en tiempos de la colonia volvieron a casa, el último en abril de 2026.
- antes: emportés au temps de la colonie sont rentrés chez eux.
  - depois: emportés au temps de la colonie sont rentrés chez eux, le dernier en avril 2026.

### catonthompson.py: fontes novas no rodapé; e em português faltava dizer que a frase citada é tradução nossa
Fonte: as mesmas dos itens acima
- antes: The London Magazine, sobre Freya Stark.'
  - depois: The London Magazine, sobre Freya Stark; J. Fontein, The Silence of Great Zimbabwe (2006), resumo; APA News, sobre os pássaros de pedra (2026). A frase citada é tradução nossa.'
- antes: The London Magazine, on Freya Stark.'
  - depois: The London Magazine, on Freya Stark; J. Fontein, The Silence of Great Zimbabwe (2006), abstract; APA News, on the stone birds (2026).'
- antes: The London Magazine, sobre Freya Stark. La frase
  - depois: The London Magazine, sobre Freya Stark; J. Fontein, The Silence of Great Zimbabwe (2006), resumen; APA News, sobre los pájaros de piedra (2026). La frase
- antes: The London Magazine, sur Freya Stark. La phrase
  - depois: The London Magazine, sur Freya Stark ; J. Fontein, The Silence of Great Zimbabwe (2006), résumé ; APA News, sur les oiseaux de pierre (2026). La phrase

### catonthompson.py: a frase sobre os escrúpulos de Stark repetia quase igual a das memórias, sem aspas
Fonte: Antiquity, editorial, reaberto (cita Mixed Memoirs)
- antes: Caton-Thompson escreveu depois que tinha aprendido a desconfiar dos escrúpulos de Stark.
  - depois: Nas memórias, Caton-Thompson deixou claro que já não confiava em Stark.
- antes: Caton-Thompson later wrote that she had learned to mistrust Stark’s scruples.
  - depois: In her memoirs Caton-Thompson made it plain that she no longer trusted Stark.
- antes: Caton-Thompson escribió después que había aprendido a desconfiar de los escrúpulos de Stark.
  - depois: En sus memorias, Caton-Thompson dejó claro que ya no confiaba en Stark.
- antes: Caton-Thompson écrivit plus tard qu’elle avait appris à se méfier des scrupules de Stark.
  - depois: Dans ses mémoires, Caton-Thompson fit comprendre qu’elle ne se fiait plus à Stark.

## Conferido sem mudança
- **La Condamine:** nascimento (27 ou 28/1/1701), Quito em 4/6/1736, base de uns 12 km com varas de madeira, três graus, fim em 1743, Seniergues em 1739; De la Vega, 65 anos em 1737; amostras de borracha em 1736; 12/7/1743 e 57 minutos; 23/7; seis semanas de espera; seringas sem êmbolo aprendidas com os Omágua; 19 ou 27/9; 3/12 e 29/12/1743; mais de 30 ervas no veneno; as galinhas de Caiena e Leiden; Caiena em 26/2/1744 pelo livro (o DSB diz 25); Coari e as quatro mulheres; insensibilidade e infância; Magnin; 28/4/1745; Academia Francesa em 1760; mapa de Maldonado em 1750.
- **Maupertuis:** 19/6/1736, membros, Hellant (nascido em 30/11/1717), 7 barcos e 21 remadores, soldados e língua finlandesa, cumprimentos aprendidos em finlandês, 21/12, aguardente, 7.406 toesas, diferença de 4 polegadas, 13/11/1737, 1/123, Svanberg (209 toesas, 407 m), Leinberg, Planström, 18 meses, 1746, 1751, 1759.
- **Hooker:** 56 pessoas, 14 carregadores butaneses, três rapazes Lepcha, 42 homens em maio de 1849, Donkia a 18.466 pés, Cheytoong, 80 homens no passo (carta de 20/10/1848), carregadores soltos em 18/11, fuga de Nimbo, soltura em 23/12 (McKay diz véspera de Natal), 25 rododendros, 1858, carta de 2/7/1860, borracha, 1865 a 1885, sete volumes, 42 linhas em lepcha.
- **Caton-Thompson:** datas da vida, 1911, 1921 aos 33 anos, Hemamieh, Faium, Kharga até 1933 (Man 33), British Association, Norie e Kenyon, Frobenius, Dart, “product of an infantile mind” (1931, p. 103, em Ndoro, p. 28), Hall curador em 1902, Hureidha (seis homens e quatro meninos), Medalha Rivers, 1944, 1961, a dúvida sobre a cátedra.

## Dúvidas que sobram
- **History of Sikkim (1908),** do rei Thutob Namgyal e da rainha Yeshay Dolma, não foi lida. O perfil de Hooker diz isso em "o que não se sabe". McKay também trabalha sobretudo com papéis britânicos.
- McKay e Dahal lembram que a família de Tchebu Lama tinha origem tibetana e casamentos com Lepcha; Hooker o chama de Lepcha. O perfil não entra nisso.
- Sprigg (1983) só na primeira página; o artigo inteiro é pago.
- Fontein, Mazarire, The Herald e as notícias dos pássaros de pedra foram vistos em busca, não abertos.
- O tumulto de Hureidha vem de uma resenha que não dá o nome do lugar. O texto mantém "conta-se".
- Irmãs Planström: as duas fontes não combinam em quando foram e com quem casaram. O texto conta só o que está na página de Rovaniemi.
- As páginas de Kittisvaara e do brasão de Pello só foram vistas no site da biblioteca de Rovaniemi e no Visit Pello.
- Alguns pontos de passagem não foram reabertos: arco de Struve no vale do Tornio, brigas de Bouguer e Godin em detalhe, viagem de Isabel Godin (já está na página dela).
- Existe um perfil de Pedro Vicente Maldonado pronto na conta 2, ainda fora do índice de busca do site. Quando entrar, La Condamine deve apontar para ele.
