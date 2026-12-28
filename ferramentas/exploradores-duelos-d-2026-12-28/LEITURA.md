# Leitura: Kane, Hayes, De Long, Finney e Bretz (28/12/2026)
Segunda leitura, por quem não escreveu. As fontes foram reabertas com o WebFetch, que devolve resumo e trechos, não o texto inteiro. As que só apareceram no resultado da busca estão marcadas “em trechos”.

## Veredito
- **Elisha Kent Kane: PODE.** Corrigido nas 4 línguas.
- **Isaac Israel Hayes: PODE.** Corrigido nas 4 línguas.
- **George W. De Long: PODE.** Corrigido nas 4 línguas. Já não depende da Wikipédia.
- **Ben Finney: PODE.** Corrigido nas 4 línguas.
- **J Harlen Bretz: PODE.** Corrigido nas 4 línguas.
- Kane, Hayes e De Long têm de subir juntos (um aponta para o outro).
- O veredito é do texto. **As fotos não foram vistas nesta leitura.** A segunda de Bretz (lavas do Grand Coulee) ainda não foi vista por ninguém: olhar a imagem e o texto alternativo antes de publicar.

## Tamanho (corpo das seções, contado pelo conferir.py)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| Kane, antes | 748 | 771 | 784 | 777 |
| Kane, depois | 784 | 811 | 821 | 813 |
| Hayes, antes | 715 | 763 | 740 | 755 |
| Hayes, depois | 769 | 818 | 799 | 817 |
| De Long, antes | 711 | 717 | 740 | 718 |
| De Long, depois | 779 | 792 | 814 | 785 |
| Finney, antes | 714 | 725 | 746 | 737 |
| Finney, depois | 718 | 729 | 750 | 741 |
| Bretz, antes | 700 | 742 | 736 | 740 |
| Bretz, depois | 723 | 761 | 760 | 760 |

conferir.py: “sem erros” nos cinco, depois das correções.

## Dados que só estavam na Wikipédia ou no Commons
| Dado | Resultado | Fonte |
|---|---|---|
| Medalha de Kane, 1856 | confirmada, fica | lista oficial da Royal Geographical Society e catálogo do Scott Polar Research Institute (entrega em 26/5/1856), em trechos |
| Little Juniata, 1873 | confirmado, fica | US Naval Academy Virtual Memorial Hall, com texto da Marinha, e foto NH 92101 do Naval Historical Center, em trechos |
| Queixa da família Collins | confirmada em parte: o irmão contestou e houve audiência em 1884, sem conclusão. A palavra “encobrimento” saiu | Karen Daly, New York Irish History, aberta; catálogos da Library of Congress e da Texas A&M, em trechos |
| Posse das ilhas | confirmada para Bennett e Henrietta. “Como as outras duas” e “o governo não confirmou” saíram | livro da UANL, cap. 24, reaberto; nota russa de 1916, papéis de Stefansson (Dartmouth), em trechos |
| “Ninguém tinha testado” e “foi o primeiro” pelo estreito de Bering | sem outra fonte: saíram | |

## Coerência com os perfis que já estão no site
- **Suersaq (Hans Hendrik):** lido em `ferramentas/destinos/conta2/exploradores/suersaq.py`. Combinam: contratação em 1853, cabo Constitution em junho de 1854, saída em abril de 1855 (medo e inveja, as duas razões), Mequ e o bebê em 1860, morte de Sonntag, conclusão de Clive Holland.
- **Um ponto a rever no perfil de Suersaq, fora desta pasta:** ele diz que Hayes “o culpou” pela morte de Sonntag. É o que está no Dictionary of Canadian Biography. No próprio livro, porém, Hayes escreve que seria injusto suspeitar de abandono. O perfil de Hayes agora diz as duas coisas; o de Suersaq não está errado, mas podia ganhar a mesma ressalva.
- **Mau Piailug:** lido em `ferramentas/destinos/conta2/exploradores/piailug.py`. Combinam: 1º de maio a 4 de junho de 1976, 34 dias, 15 pessoas, 17 mil em Papeete, volta em 22 dias, Finney ferido, Nainoa Thompson em 1980.

## Correções feitas

### kane.py: a cautela de Kane era outra: ele admitiu que a descoberta podia um dia ser vista como ilusória, não que a água podia ser passageira
Fonte: Bryce, 1910, Gutenberg 50976, reaberto
- antes: mas com cautela: escreveu que aquela abertura também podia ser passageira. Era. Os dois
  - depois: mas com cautela: escreveu que a sua descoberta, como outras antes dela, podia ser ilusória. Era. Os dois
- antes: but with caution: he wrote that this opening too might prove temporary. It did. The two
  - depois: but with caution: he wrote that his find, like others before it, might turn out to be an illusion. It did. The two
- antes: pero con cautela: escribió que aquella abertura también podía ser pasajera. Lo era. Los dos
  - depois: pero con cautela: escribió que su descubrimiento, como otros anteriores, podía ser ilusorio. Lo era. Los dos
- antes: mais avec prudence : il écrivit que cette ouverture pouvait, elle aussi, être passagère. Elle l’était. Les deux
  - depois: mais avec prudence : il écrivit que sa découverte, comme d’autres avant elle, pouvait être illusoire. Elle l’était. Les deux

### kane.py: as mulheres foram amarradas e levadas a pé por 30 milhas (uns 50 km): o texto dizia só “mandou prender” (e “held”, “retener”), o que suavizava
Fonte: Kane, The Far North, Gutenberg 52631, reaberto por partes
- antes: Em 1854, três visitantes levaram uma lamparina, uma panela, um cão e peles do navio. Kane mandou prender duas mulheres, Sievu e Aningnah, por cinco dias, enquanto o jovem Myouk ia chamar Metek, marido de Sievu.
  - depois: Em 1854, três visitantes levaram uma lamparina, uma panela, um cão e peles do navio. Homens de Kane acharam o jovem Myouk em Anoatok com duas mulheres, Sievu e Aningnah. Elas foram amarradas e obrigadas a andar uns 50 quilômetros até o navio. Ficaram cinco dias presas no porão, enquanto Myouk ia chamar Metek, marido de Sievu.
- antes: In 1854 three visitors took a lamp, a cooking pot, a dog and furs from the ship. Kane had two women, Sievu and Aningnah, held for five days while young Myouk went to fetch Metek, Sievu’s husband.
  - depois: In 1854 three visitors took a lamp, a cooking pot, a dog and furs from the ship. Kane’s men found young Myouk at Anoatok with two women, Sievu and Aningnah. The women were tied up and made to walk some 50 kilometres to the ship. They spent five days locked in the hold while Myouk went to fetch Metek, Sievu’s husband.
- antes: En 1854, tres visitantes se llevaron una lámpara, una olla, un perro y pieles del barco. Kane mandó retener a dos mujeres, Sievu y Aningnah, durante cinco días, mientras el joven Myouk iba a llamar a Metek, marido de Sievu.
  - depois: En 1854, tres visitantes se llevaron una lámpara, una olla, un perro y pieles del barco. Hombres de Kane hallaron al joven Myouk en Anoatok con dos mujeres, Sievu y Aningnah. A ellas las ataron y las obligaron a caminar unos 50 kilómetros hasta el barco. Pasaron cinco días encerradas en la bodega, mientras Myouk iba a llamar a Metek, marido de Sievu.
- antes: En 1854, trois visiteurs emportèrent du navire une lampe, une marmite, un chien et des fourrures. Kane fit retenir deux femmes, Sievu et Aningnah, pendant cinq jours, tandis que le jeune Myouk allait chercher Metek, le mari de Sievu.
  - depois: En 1854, trois visiteurs emportèrent du navire une lampe, une marmite, un chien et des fourrures. Des hommes de Kane trouvèrent le jeune Myouk à Anoatok avec deux femmes, Sievu et Aningnah. Elles furent ligotées et contraintes de marcher une cinquantaine de kilomètres jusqu’au navire. Elles restèrent cinq jours enfermées dans la cale, tandis que Myouk allait chercher Metek, le mari de Sievu.

### kane.py: o mesmo fato, na lista do que não se sabe: prisão, não “retenção”
Fonte: Kane, The Far North, Gutenberg 52631, reaberto por partes
- antes: about the holding of the two women
  - depois: about the imprisonment of the two women
- antes: sobre la retención de las dos mujeres
  - depois: sobre el encierro de las dos mujeres

### kane.py: o biógrafo é Clive Holland, no dicionário canadense; “biógrafo canadense” é erro. E a frase copiava a construção da fonte
Fonte: DCB, Hans Hendrik, reaberto; perfil de Suersaq no site
- antes: Seu biógrafo canadense acha que ele temia a arrogância de Kane.
  - depois: Já o historiador Clive Holland supõe que Kane lhe dava cada vez mais medo.
- antes: His Canadian biographer thinks he feared Kane’s arrogance.
  - depois: The historian Clive Holland, for his part, supposes that Kane frightened him more and more.
- antes: Su biógrafo canadiense cree que temía la arrogancia de Kane.
  - depois: El historiador Clive Holland, en cambio, supone que Kane le daba cada vez más miedo.
- antes: Son biographe canadien pense qu’il craignait l’arrogance de Kane.
  - depois: L’historien Clive Holland suppose plutôt que Kane lui faisait de plus en plus peur.

### kane.py: Suersaq estava entre os cinco do barco de julho de 1854: não aparecia
Fonte: Kane, The Far North, Gutenberg 52631, reaberto por partes
- antes: Com cinco homens num barco, quis
  - depois: Com cinco homens num barco, entre eles Suersaq, quis
- antes: With five men in a boat he set out
  - depois: With five men in a boat, Suersaq among them, he set out
- antes: Con cinco hombres en un bote quiso
  - depois: Con cinco hombres en un bote, entre ellos Suersaq, quiso
- antes: Avec cinq hommes dans un canot, il voulut
  - depois: Avec cinq hommes dans un canot, dont Suersaq, il voulut

### kane.py: Nessark levou Wilson a Anoatok; quem levou os outros doentes foi o próprio Kane. “Sem pedir pagamento” não está nas partes relidas: a fonte diz que se ofereceram
Fonte: Kane, The Far North, Gutenberg 52631, reaberto por partes; Mudge, Gutenberg 39013, reaberto (cinco homens e duas mulheres)
- antes: e Metek e Nessark ajudaram com trenós. Nessark trouxe os últimos doentes. Cinco homens e duas mulheres inughuit puxaram as cordas sem pedir pagamento.
  - depois: e Metek e Nessark ajudaram com trenós. Nessark levou um dos doentes, Wilson. Cinco homens e duas mulheres inughuit se ofereceram para puxar as cordas.
- antes: and Metek and Nessark helped with sledges. Nessark brought in the last of the sick. Five Inughuit men and two women pulled on the ropes and asked for no payment.
  - depois: and Metek and Nessark helped with sledges. Nessark carried one of the sick, Wilson. Five Inughuit men and two women offered to pull on the ropes.
- antes: y Metek y Nessark ayudaron con trineos. Nessark trajo a los últimos enfermos. Cinco hombres y dos mujeres inughuit tiraron de las cuerdas sin pedir pago.
  - depois: y Metek y Nessark ayudaron con trineos. Nessark llevó a uno de los enfermos, Wilson. Cinco hombres y dos mujeres inughuit se ofrecieron a tirar de las cuerdas.
- antes: et Metek et Nessark aidèrent avec leurs traîneaux. Nessark ramena les derniers malades. Cinq hommes et deux femmes inughuit tirèrent sur les cordes sans demander de paiement.
  - depois: et Metek et Nessark aidèrent avec leurs traîneaux. Nessark transporta l’un des malades, Wilson. Cinq hommes et deux femmes inughuit s’offrirent pour tirer sur les cordes.

### kane.py: número de gravuras: a folha de rosto anuncia mais de 300; C. Martin contou 277 (21 + 256). O número fica atribuído
Fonte: HathiTrust, registro 102969422 (em trechos); C. Martin, Arctic, reaberta
- antes: saiu em 1856, com mais de 300 gravuras feitas a partir dos desenhos dele.
  - depois: saiu em 1856. A folha de rosto anunciava mais de 300 gravuras feitas a partir dos desenhos dele.
- antes: came out in 1856 with more than 300 engravings made from his sketches.
  - depois: came out in 1856. Its title page promised more than 300 engravings made from his sketches.
- antes: salió en 1856, con más de 300 grabados hechos a partir de sus dibujos.
  - depois: salió en 1856. La portada anunciaba más de 300 grabados hechos a partir de sus dibujos.
- antes: parut en 1856, avec plus de 300 gravures tirées de ses croquis.
  - depois: parut en 1856. La page de titre annonçait plus de 300 gravures tirées de ses croquis.

### kane.py: medalha de 1856 confirmada fora do Commons; entra nas fontes
Fonte: Royal Geographical Society, lista oficial (rgs.org, gold-medalists-1832-2026.pdf) e catálogo do Scott Polar Research Institute (entrega em 26/5/1856), em trechos
- antes: sobre Kane e Petermann; Encyclopedia Arctica, Dartmouth College; Linda Hall Library; revista Stanford; Naval History and Heritage Command.
  - depois: sobre Kane e Petermann; Encyclopedia Arctica, Dartmouth College; Linda Hall Library; revista Stanford; Naval History and Heritage Command; Royal Geographical Society, lista das medalhas de ouro.
- antes: Stanford magazine; Naval History and Heritage Command.
  - depois: Stanford magazine; Naval History and Heritage Command; Royal Geographical Society, list of gold medallists.
- antes: sobre Kane y Petermann; Encyclopedia Arctica, Dartmouth College; Linda Hall Library; revista Stanford; Naval History and Heritage Command.
  - depois: sobre Kane y Petermann; Encyclopedia Arctica, Dartmouth College; Linda Hall Library; revista Stanford; Naval History and Heritage Command; Royal Geographical Society, lista de las medallas de oro.
- antes: magazine Stanford ; Naval History and Heritage Command.
  - depois: magazine Stanford ; Naval History and Heritage Command ; Royal Geographical Society, liste des médailles d’or.

### hayes.py: “mal formado” quer dizer “com má formação”; e não houve convite: Hayes se ofereceu e Kane o chamou
Fonte: Pennsylvania Gazette, reaberta
- antes: Em maio de 1853, mal formado em medicina, recebeu um bilhete de Kane com o convite. O navio partiu uma semana depois.
  - depois: Em maio de 1853, recém-formado em medicina, ofereceu-se por carta para a viagem de Kane. Foi chamado, e o navio partiu uma semana depois.
- antes: In May 1853, newly qualified as a doctor, he received a note from Kane inviting him to come. The ship sailed a week later.
  - depois: In May 1853, newly qualified as a doctor, he wrote to offer himself for Kane’s voyage. He was sent for, and the ship sailed a week later.
- antes: En mayo de 1853, recién graduado en medicina, recibió una nota de Kane con la invitación. El barco partió una semana después.
  - depois: En mayo de 1853, recién graduado en medicina, se ofreció por carta para el viaje de Kane. Lo llamaron, y el barco partió una semana después.
- antes: En mai 1853, à peine médecin, il reçut un mot de Kane qui l’invitait à venir. Le navire partit une semaine plus tard.
  - depois: En mai 1853, à peine médecin, il se proposa par lettre pour le voyage de Kane. On l’appela, et le navire partit une semaine plus tard.

### hayes.py: a fonte não diz que faltava comida a todos: diz que os caçadores tinham carne e que o motivo da recusa é interpretação dos americanos. Também se tira a ambiguidade de “their”, “sus” e “leurs” (os trenós eram dos caçadores)
Fonte: Mudge, Gutenberg 39013, reaberto por partes
- antes: No fim de novembro, a comida rareou para todos, e Kalutunah não quis levá-los de volta ao navio. Hayes pôs láudano no ensopado dele e de dois companheiros. Os americanos fugiram com os trenós, os cães e a roupa deles. Os caçadores acordaram
  - depois: No fim de novembro, os americanos passavam fome, e Kalutunah não quis levá-los de volta ao navio. O motivo dele não se sabe. Hayes pôs láudano no ensopado dele e de dois companheiros. O grupo fugiu com os trenós, os cães e a roupa dos três. Os caçadores acordaram
- antes: At the end of November food was short for everyone, and Kalutunah would not take them back to the ship. Hayes put laudanum in the stew served to him and two companions. The Americans fled with their sledges, dogs and clothes. The hunters woke
  - depois: At the end of November the Americans were starving, and Kalutunah would not take them back to the ship. His reason is not known. Hayes put laudanum in the stew served to him and two companions. The party fled with the three men’s sledges, dogs and clothes. The hunters woke
- antes: A finales de noviembre, la comida escaseaba para todos, y Kalutunah no quiso llevarlos de vuelta al barco. Hayes puso láudano en el guiso de él y de dos compañeros. Los estadounidenses huyeron con sus trineos, sus perros y su ropa. Los cazadores
  - depois: A finales de noviembre, los estadounidenses pasaban hambre, y Kalutunah no quiso llevarlos de vuelta al barco. No se sabe su motivo. Hayes puso láudano en el guiso de él y de dos compañeros. El grupo huyó con los trineos, los perros y la ropa de los tres. Los cazadores
- antes: Fin novembre, la nourriture manquait pour tous, et Kalutunah refusa de les ramener au navire. Hayes versa du laudanum dans son ragoût et dans celui de deux compagnons. Les Américains s’enfuirent avec leurs traîneaux, leurs chiens et leurs vêtements. Les chasseurs
  - depois: Fin novembre, les Américains souffraient de la faim, et Kalutunah refusa de les ramener au navire. On ignore sa raison. Hayes versa du laudanum dans son ragoût et dans celui de deux compagnons. Le groupe s’enfuit avec les traîneaux, les chiens et les vêtements des trois hommes. Les chasseurs

### hayes.py: o bebê tem nome no livro
Fonte: Hayes, The Open Polar Sea, Gutenberg 66063, reaberto por partes (“Pingasuk”)
- antes: embarcou com a mulher, Mequ, e o bebê. A escuna
  - depois: embarcou com a mulher, Mequ, e o bebê, que Hayes chama de Pingasuk. A escuna
- antes: came aboard with his wife, Mequ, and their baby. The schooner
  - depois: came aboard with his wife, Mequ, and their baby, whom Hayes calls Pingasuk. The schooner
- antes: embarcó con su mujer, Mequ, y el bebé. La goleta
  - depois: embarcó con su mujer, Mequ, y el bebé, a quien Hayes llama Pingasuk. La goleta
- antes: embarqua avec sa femme, Mequ, et leur bébé. La goélette
  - depois: embarqua avec sa femme, Mequ, et leur bébé, que Hayes appelle Pingasuk. La goélette

### hayes.py: Peter foi achado morto e enterrado por Nesark: o texto deixava o destino dele em aberto. “Vaidoso e invejoso” não se confirma: no trecho relido o invejoso é ambíguo entre Hans e Peter
Fonte: Hayes, The Open Polar Sea, Gutenberg 66063, reaberto por partes
- antes: Em novembro, Peter fugiu do navio e não voltou. Hayes desconfiou de Suersaq e disse que o enforcaria se descobrisse traição. Não descobriu nada, e no livro o chamou de vaidoso e invejoso. Suersaq também escreveu a sua versão: negou ter mandado o outro embora.
  - depois: Em novembro, Peter sumiu do navio. Meses depois, o caçador Nesark achou o corpo dele e o enterrou. Hayes tinha desconfiado de Suersaq e dito que o enforcaria se descobrisse traição. Não descobriu nada, mas no livro o tratou com desprezo. Suersaq também escreveu a sua versão: negou ter mandado o outro embora.
- antes: In November Peter ran away from the ship and did not return. Hayes suspected Suersaq and said he would hang him if he found treachery. He found nothing, and in his book he called him vain and envious. Suersaq wrote
  - depois: In November Peter vanished from the ship. Months later the hunter Nesark found his body and buried it. Hayes had suspected Suersaq and said he would hang him if he found treachery. He found nothing, yet in his book he treated him with contempt. Suersaq wrote
- antes: En noviembre, Peter huyó del barco y no volvió. Hayes desconfió de Suersaq y dijo que lo ahorcaría si descubría una traición. No descubrió nada, y en el libro lo llamó vanidoso y envidioso. Suersaq
  - depois: En noviembre, Peter desapareció del barco. Meses después, el cazador Nesark halló su cuerpo y lo enterró. Hayes había desconfiado de Suersaq y dicho que lo ahorcaría si descubría una traición. No descubrió nada, pero en el libro lo trató con desprecio. Suersaq
- antes: En novembre, Peter s’enfuit du navire et ne revint pas. Hayes soupçonna Suersaq et dit qu’il le pendrait s’il découvrait une trahison. Il ne découvrit rien, et dans son livre il le traita de vaniteux et d’envieux. Suersaq
  - depois: En novembre, Peter disparut du navire. Des mois plus tard, le chasseur Nesark trouva son corps et l’enterra. Hayes avait soupçonné Suersaq et dit qu’il le pendrait s’il découvrait une trahison. Il ne découvrit rien, mais dans son livre il le traita avec mépris. Suersaq

### hayes.py: morte de Sonntag: no próprio livro, Hayes estranha partes do relato, mas escreve que seria injusto suspeitar de abandono. Quem diz que ele culpou Suersaq é Clive Holland (DCB). Os dois lados ficam no texto; continua de acordo com o perfil de Suersaq
Fonte: Hayes, The Open Polar Sea, Gutenberg 66063, reaberto por partes; DCB, Hans Hendrik, reaberto
- antes: Hayes o culpou. O historiador Clive Holland leu as memórias de Suersaq e concluiu que ele fez tudo o que pôde.
  - depois: No livro, Hayes estranha partes do relato, mas diz que seria injusto suspeitar de abandono. Para o historiador Clive Holland, Hayes o culpou, e as memórias de Suersaq mostram que ele fez tudo o que pôde.
- antes: Hayes blamed Suersaq. The historian Clive Holland read Suersaq’s memoirs and concluded that he did all he could.
  - depois: In his book Hayes puzzles over parts of the account but grants that suspecting desertion would be unfair. In the view of the historian Clive Holland, Hayes did blame him, and Suersaq’s memoirs show that he did all he could.
- antes: Hayes culpó a Suersaq. El historiador Clive Holland leyó las memorias de Suersaq y concluyó que hizo todo lo que pudo.
  - depois: En su libro, Hayes se extraña de partes del relato, pero dice que sería injusto sospechar un abandono. Para el historiador Clive Holland, Hayes lo culpó, y las memorias de Suersaq muestran que hizo todo lo que pudo.
- antes: Hayes accusa Suersaq. L’historien Clive Holland a lu les mémoires de Suersaq et conclut qu’il fit tout son possible.
  - depois: Dans son livre, Hayes s’étonne de certains points du récit, mais admet qu’il serait injuste de soupçonner un abandon. Pour l’historien Clive Holland, Hayes l’a bel et bien accusé, et les mémoires de Suersaq montrent qu’il fit tout son possible.

### hayes.py: Myouk não foi ao navio com Kalutunah: foi um cão dele, comprado por uma faca. Suersaq também foi buscar o corpo de Sonntag
Fonte: Hayes, The Open Polar Sea, Gutenberg 66063, reaberto por partes
- antes: No começo de 1861, ele foi ao navio com Tattarat e Myouk, vendeu ou emprestou animais e mudou-se com a família para Etah, para caçar ali. Ajudou também a trazer o corpo de Sonntag.
  - depois: No começo de 1861, ele foi ao navio com Tattarat. Os dois venderam cães, e também foi comprado o único de Myouk. Depois Kalutunah mudou-se com a família para Etah e emprestou os animais que lhe restavam. Com Suersaq, ajudou a trazer o corpo de Sonntag.
- antes: Early in 1861 he came to the ship with Tattarat and Myouk, sold or lent animals, and moved with his family to Etah to hunt there. He also helped to bring in Sonntag’s body.
  - depois: Early in 1861 he came to the ship with Tattarat. Both sold dogs, and Myouk’s only one was bought too. Kalutunah then moved with his family to Etah and lent the animals he had left. With Suersaq, he helped to bring in Sonntag’s body.
- antes: A comienzos de 1861 fue al barco con Tattarat y Myouk, vendió o prestó animales y se mudó con su familia a Etah, para cazar allí. También ayudó a traer el cuerpo de Sonntag.
  - depois: A comienzos de 1861 fue al barco con Tattarat. Los dos vendieron perros, y también se compró el único de Myouk. Después Kalutunah se mudó con su familia a Etah y prestó los animales que le quedaban. Con Suersaq, ayudó a traer el cuerpo de Sonntag.
- antes: Au début de 1861, il vint au navire avec Tattarat et Myouk, vendit ou prêta des bêtes et s’installa avec sa famille à Etah pour y chasser. Il aida aussi à ramener le corps de Sonntag.
  - depois: Au début de 1861, il vint au navire avec Tattarat. Tous deux vendirent des chiens, et l’unique chien de Myouk fut acheté aussi. Puis Kalutunah s’installa avec sa famille à Etah et prêta les bêtes qui lui restaient. Avec Suersaq, il aida à ramener le corps de Sonntag.

### hayes.py: a conta de 80°07′ é de Rawlins e tem de ser dita como dele; 1973 é o ano em que ele a anunciou
Fonte: Rawlins, DIO, reaberto
- antes: Em 1973, Dennis Rawlins comparou as anotações de campo com os mapas. Só batiam se Hayes estivesse no cabo Collinson, a cerca de 80°07′. São uns 160 quilômetros de diferença.
  - depois: Em 1973, o autor Dennis Rawlins anunciou outra conta, feita com as anotações de campo. Segundo ele, Hayes estava no cabo Collinson, a cerca de 80°07′. São uns 160 quilômetros de diferença.
- antes: In 1973 Dennis Rawlins compared the field notes with the maps. They fitted only if Hayes had been standing at Cape Collinson, at about 80°07′. That is a gap of some 160 kilometres.
  - depois: In 1973 the writer Dennis Rawlins announced another reckoning, based on the field notes. According to him, Hayes was at Cape Collinson, at about 80°07′. That is a gap of some 160 kilometres.
- antes: En 1973, Dennis Rawlins comparó las notas de campo con los mapas. Solo encajaban si Hayes estaba en el cabo Collinson, a unos 80°07′. Son unos 160 kilómetros de diferencia.
  - depois: En 1973, el autor Dennis Rawlins anunció otra cuenta, hecha con las notas de campo. Según él, Hayes estaba en el cabo Collinson, a unos 80°07′. Son unos 160 kilómetros de diferencia.
- antes: En 1973, Dennis Rawlins compara les notes de terrain aux cartes. Elles ne concordaient que si Hayes se tenait au cap Collinson, vers 80°07′. L’écart est de quelque 160 kilomètres.
  - depois: En 1973, l’auteur Dennis Rawlins annonça un autre calcul, fondé sur les notes de terrain. Selon lui, Hayes se trouvait au cap Collinson, vers 80°07′. L’écart est de quelque 160 kilomètres.

### hayes.py: o consenso é das fontes lidas, e não de todas: o American Battlefield Trust ainda repete 81°35′ sem ressalva
Fonte: DCB, Pennsylvania Gazette, Bryce e American Battlefield Trust, reabertos; Kenn Harper, Nunatsiaq News, aberta
- antes: Quase todos concordam num ponto: ele não chegou aonde disse.
  - depois: Quase todas as fontes que lemos concordam num ponto: ele não chegou aonde disse.
- antes: Nearly all agree on one point: he did not get where he said he did.
  - depois: Nearly all the sources we read agree on one point: he did not get where he said he did.
- antes: Casi todos coinciden en un punto: no llegó adonde dijo.
  - depois: Casi todas las fuentes que leímos coinciden en un punto: no llegó adonde dijo.
- antes: Presque tous s’accordent sur un point : il n’alla pas
  - depois: Presque toutes les sources que nous avons lues s’accordent sur un point : il n’alla pas

### delong.py: “13 sobreviveram à chegada” confunde: 25 pessoas chegaram ao delta e 13 foram resgatadas
Fonte: NSIDC e UANL cap. 24, reabertos
- antes: Eram 33 a bordo; 13 sobreviveram à chegada à Sibéria.
  - depois: Eram 33 a bordo; só 13 foram resgatados na Sibéria.
- antes: There were 33 on board; 13 survived the landing in Siberia.
  - depois: There were 33 on board; only 13 were rescued in Siberia.
- antes: Eran 33 a bordo; 13 sobrevivieron a la llegada a Siberia.
  - depois: Eran 33 a bordo; solo 13 fueron rescatados en Siberia.
- antes: Ils étaient 33 à bord ; 13 survécurent à l’arrivée en Sibérie.
  - depois: Ils étaient 33 à bord ; 13 seulement furent secourus en Sibérie.
- antes: L('sobreviveram à chegada ao delta do Lena', 'survived the landing in the Lena Delta', 'sobrevivieron a la llegada al delta del Lena', 'survécurent à l’arrivée dans le delta de la Léna')
  - depois: L('pessoas resgatadas no delta do Lena', 'people rescued in the Lena Delta', 'personas rescatadas en el delta del Lena', 'personnes secourues dans le delta de la Léna')

### delong.py: Little Juniata confirmado fora da Wikipédia; entra o que a fonte da Marinha diz: a lancha voltou perto do cabo York
Fonte: US Naval Academy, Virtual Memorial Hall, com texto do NHHC; Naval Historical Center, foto NH 92101 (os dois em trechos)
- antes: num barco pequeno, o Little Juniata, à procura
  - depois: numa lancha a vapor, o Little Juniata, à procura
- antes: in a small boat, the Little Juniata, looking
  - depois: in a steam launch, the Little Juniata, looking
- antes: en una embarcación pequeña, el Little Juniata, en busca
  - depois: en una lancha de vapor, el Little Juniata, en busca
- antes: sur un petit bateau, le Little Juniata, à la recherche
  - depois: sur une chaloupe à vapeur, le Little Juniata, à la recherche
- antes: O mau tempo o fez voltar. A vontade
  - depois: Chegou perto do cabo York, e o mau tempo o fez voltar. A vontade
- antes: Bad weather turned him back. The wish
  - depois: He got close to Cape York before bad weather turned him back. The wish
- antes: El mal tiempo lo hizo volver. Las ganas
  - depois: Llegó cerca del cabo York, y el mal tiempo lo hizo volver. Las ganas
- antes: Le mauvais temps le fit rebrousser chemin. L’envie
  - depois: Il arriva près du cap York, puis le mauvais temps le fit rebrousser chemin. L’envie

### delong.py: “ninguém tinha testado” e “foi o primeiro” só apareceram na Wikipédia: saem
Fonte: sem outra fonte
- antes: e abria caminho no gelo. Ninguém tinha testado.
  - depois: e abria caminho no gelo. Era só teoria.
- antes: and opened a way through the ice. No one had tested it.
  - depois: and opened a way through the ice. It was only a theory.
- antes: y abría paso en el hielo. Nadie lo había probado.
  - depois: y abría paso en el hielo. Era solo teoría.
- antes: et ouvrait un passage dans la glace. Personne ne l’avait vérifié.
  - depois: et ouvrait un passage dans la glace. Ce n’était qu’une théorie.
- antes: Foi o primeiro a tentar o polo pelo estreito de Bering e mostrou
  - depois: Tentou o polo pelo estreito de Bering e mostrou
- antes: He was the first to try for the pole through Bering Strait and showed
  - depois: He tried for the pole through Bering Strait and showed
- antes: Fue el primero en intentar el polo por el estrecho de Bering y mostró
  - depois: Intentó el polo por el estrecho de Bering y mostró
- antes: Il fut le premier à tenter le pôle par le détroit de Béring et montra
  - depois: Il tenta le pôle par le détroit de Béring et montra

### delong.py: função dos dois chineses: cozinheiro e camareiro
Fonte: UANL cap. 24, reaberto
- antes: Na cozinha iam os chineses Ah Sam e Charles Tong Sing.
  - depois: O cozinheiro, Ah Sam, e o camareiro, Charles Tong Sing, eram chineses.
- antes: In the galley were two Chinese men, Ah Sam and Charles Tong Sing.
  - depois: The cook, Ah Sam, and the steward, Charles Tong Sing, were Chinese.
- antes: En la cocina iban los chinos Ah Sam y Charles Tong Sing.
  - depois: El cocinero, Ah Sam, y el camarero, Charles Tong Sing, eran chinos.
- antes: À la cuisine se trouvaient les Chinois Ah Sam et Charles Tong Sing.
  - depois: Le cuisinier, Ah Sam, et le steward, Charles Tong Sing, étaient chinois.

### delong.py: posse das ilhas: confirmada em fonte da época para Bennett e Henrietta, não para Jeannette. “O governo não confirmou” só estava na Wikipédia: sai; entra a nota russa de 1916
Fonte: UANL cap. 24, reaberto; nota russa de 1916 nos papéis de Stefansson, Dartmouth (fromthepage.com), em trechos
- antes: De Long a declarou território americano, como as outras duas. O governo não confirmou. Depois
  - depois: De Long tomou posse dela em nome dos Estados Unidos, como tinham feito em Henrietta. Em 1916, a Rússia declarou as ilhas suas. Depois
- antes: De Long claimed it for the United States, like the other two. The government did not confirm the claim. Then
  - depois: De Long took possession of it for the United States, as had been done on Henrietta. In 1916 Russia declared the islands its own. Then
- antes: De Long la declaró territorio estadounidense, como las otras dos. El gobierno no lo confirmó. Después
  - depois: De Long tomó posesión de ella en nombre de los Estados Unidos, como habían hecho en Henrietta. En 1916, Rusia declaró suyas las islas. Después
- antes: De Long la déclara territoire américain, comme les deux autres. Le gouvernement ne confirma pas. Puis
  - depois: De Long en prit possession au nom des États-Unis, comme on l’avait fait à Henrietta. En 1916, la Russie déclara ces îles siennes. Puis

### delong.py: os moradores do delta têm nome no livro de Melville: Vasilli Kool Gar (piloto), Nicolai Chagra e a mulher (casa e comida), Tomat Constantine (achou Nindemann e Noros)
Fonte: Melville, In the Lena Delta, 1885 (archive.org, inlenadeltanarra00melv), aberto por partes; NSIDC, reaberto (Yakut e Evenki)
- antes: Um piloto evenki os guiou, e famílias yakut e evenki trataram as mãos e os pés congelados e dividiram a pouca comida que tinham. As fontes que lemos quase não dão os nomes delas. Todos os 11 foram salvos.
  - depois: Um velho morador, Vasilli Kool Gar, os guiou pelos canais e dividiu com eles o seu último peixe. Na aldeia de Jamaveloch, Nicolai Chagra, o chefe, os recebeu em casa, e a mulher dele cozinhou para o grupo. O nome dela não aparece nas partes do livro de Melville que lemos. Famílias yakut e evenki cuidaram dos pés congelados. Todos os 11 foram salvos.
- antes: An Evenki pilot guided them, and Yakut and Evenki families treated their frozen hands and feet and shared what little food they had. The sources we read hardly give their names. All 11 were saved.
  - depois: An old man of the delta, Vasilli Kool Gar, piloted them through the channels and gave them a share of his last fish. In the village of Jamaveloch the headman, Nicolai Chagra, took them into his home, and his wife cooked for them. Her name does not appear in the parts of Melville’s book that we read. Yakut and Evenki families cared for their frozen feet. All 11 were saved.
- antes: Un piloto evenki los guio, y familias yakutas y evenkis curaron las manos y los pies congelados y compartieron la poca comida que tenían. Las fuentes que leímos casi no dan sus nombres. Los 11 se salvaron.
  - depois: Un viejo habitante, Vasilli Kool Gar, los guio por los canales y compartió con ellos su último pescado. En la aldea de Jamaveloch, Nicolai Chagra, el jefe, los recibió en su casa, y su mujer cocinó para el grupo. El nombre de ella no aparece en las partes del libro de Melville que leímos. Familias yakutas y evenkis cuidaron los pies congelados. Los 11 se salvaron.
- antes: Un pilote évenk les guida, et des familles yakoutes et évenkes soignèrent leurs mains et leurs pieds gelés et partagèrent le peu de nourriture qu’elles avaient. Les sources que nous avons lues ne donnent presque pas leurs noms. Les 11 furent sauvés.
  - depois: Un vieil habitant, Vasilli Kool Gar, les guida dans les chenaux et partagea avec eux son dernier poisson. Au village de Jamaveloch, Nicolai Chagra, le chef, les reçut chez lui, et sa femme cuisina pour le groupe. Le nom de celle-ci n’apparaît pas dans les parties du livre de Melville que nous avons lues. Des familles yakoutes et évenkes soignèrent les pieds gelés. Les 11 furent sauvés.
- antes: Caçadores do lugar os encontraram no dia 22, e eles viveram.
  - depois: No dia 22, três moradores os encontraram, entre eles Tomat Constantine, e os dois viveram.
- antes: Local hunters found them on the 22nd, and they lived.
  - depois: On the 22nd three local people found them, Tomat Constantine among them, and both sailors lived.
- antes: Cazadores del lugar los encontraron el día 22, y vivieron.
  - depois: El día 22 los encontraron tres habitantes del lugar, entre ellos Tomat Constantine, y los dos vivieron.
- antes: Des chasseurs du lieu les trouvèrent le 22, et ils vécurent.
  - depois: Le 22, trois habitants du lieu les trouvèrent, dont Tomat Constantine, et tous deux vécurent.

### delong.py: caso Collins: “encobrimento” só na Wikipédia. Entra o que a fonte irlandesa e o catálogo do Congresso sustentam: afastamento em dezembro de 1880, irmão Daniel, audiência em 1884 sem conclusão. O inquérito da Marinha “não viu má conduta”
Fonte: Karen Daly, New York Irish History, v. 14, aberta; Texas A&M, catálogo do Jeannette Inquiry (em trechos); Library of Congress 07036809 (em trechos)
- antes: Uma comissão da Marinha não culpou De Long. A família de Jerome Collins, o meteorologista morto na expedição, chamou o inquérito de encobrimento.
  - depois: O inquérito da Marinha, em 1882, não viu má conduta de De Long. O irmão de Jerome Collins, o meteorologista que De Long tinha afastado do serviço e que morreu no delta, não aceitou. Conseguiu uma audiência no Congresso em 1884, que terminou sem conclusão.
- antes: A Navy board did not blame De Long. The family of Jerome Collins, the meteorologist who died on the expedition, called the inquiry a whitewash.
  - depois: The Navy’s inquiry, in 1882, saw no misconduct by De Long. The brother of Jerome Collins, the meteorologist whom De Long had removed from duty and who died in the delta, would not accept it. He won a hearing in Congress in 1884, which ended without a finding.
- antes: Una comisión de la Marina no culpó a De Long. La familia de Jerome Collins, el meteorólogo muerto en la expedición, llamó a la investigación un encubrimiento.
  - depois: La investigación de la Marina, en 1882, no vio mala conducta de De Long. El hermano de Jerome Collins, el meteorólogo al que De Long había apartado del servicio y que murió en el delta, no lo aceptó. Consiguió una audiencia en el Congreso en 1884, que terminó sin conclusión.
- antes: Une commission de la marine ne mit pas De Long en cause. La famille de Jerome Collins, le météorologue mort pendant l’expédition, parla d’enquête de complaisance.
  - depois: L’enquête de la marine, en 1882, ne releva aucune faute de De Long. Le frère de Jerome Collins, le météorologue que De Long avait démis de ses fonctions et qui mourut dans le delta, ne l’accepta pas. Il obtint une audition au Congrès en 1884, qui s’acheva sans conclusion.

### delong.py: a Wikipédia sai das fontes; entram as que a substituíram
Fonte: ver itens acima
- antes: Woods Hole Oceanographic Institution; Wikipédia em inglês, sobre a expedição, para o caso Collins e a viagem do Little Juniata.
  - depois: Woods Hole Oceanographic Institution; G. W. Melville, In the Lena Delta (1885), em partes; K. Daly, New York Irish History, sobre Jerome Collins; US Naval Academy Virtual Memorial Hall, sobre a viagem do Little Juniata.
- antes: Woods Hole Oceanographic Institution; English Wikipedia, on the expedition, for the Collins case and the voyage of the Little Juniata.
  - depois: Woods Hole Oceanographic Institution; G. W. Melville, In the Lena Delta (1885), in part; K. Daly, New York Irish History, on Jerome Collins; US Naval Academy Virtual Memorial Hall, on the voyage of the Little Juniata.
- antes: Woods Hole Oceanographic Institution; Wikipedia en inglés, sobre la expedición, para el caso Collins y el viaje del Little Juniata.
  - depois: Woods Hole Oceanographic Institution; G. W. Melville, In the Lena Delta (1885), en parte; K. Daly, New York Irish History, sobre Jerome Collins; US Naval Academy Virtual Memorial Hall, sobre el viaje del Little Juniata.
- antes: Woods Hole Oceanographic Institution ; Wikipédia en anglais, sur l’expédition, pour l’affaire Collins et le voyage du Little Juniata.
  - depois: Woods Hole Oceanographic Institution ; G. W. Melville, In the Lena Delta (1885), en partie ; K. Daly, New York Irish History, sur Jerome Collins ; US Naval Academy Virtual Memorial Hall, sur le voyage du Little Juniata.

### finney.py: início em Honolulu: o programa da homenagem e o Star-Advertiser dizem 1973; só um jornal diz 1970. O número sai e entra um que não está em disputa
Fonte: programa de 2018, Star-Advertiser e West Hawaii Today, reabertos; PVS, Finney 1976, reaberta (22 dias)
- antes: [L('30 anos', '30 years', '30 años', '30 ans'), L('como professor na Universidade do Havaí, de 1970 a 2000', 'as a professor at the University of Hawaiʻi, from 1970 to 2000', 'como profesor en la Universidad de Hawái, de 1970 a 2000', 'comme professeur à l’université d’Hawaï, de 1970 à 2000')]
  - depois: [L('22 dias', '22 days', '22 días', '22 jours'), L('a volta ao Havaí, sem Mau nem Finney', 'the return to Hawaiʻi, without Mau or Finney', 'la vuelta a Hawái, sin Mau ni Finney', 'le retour à Hawaï, sans Mau ni Finney')]

### finney.py: o telefonema da alfândega é lembrança do filho, Sean: fica atribuído
Fonte: Star-Advertiser, reaberto
- antes: Um dia, a alfândega de Honolulu telefonou: havia
  - depois: Um dia, contou o filho, Sean, a alfândega de Honolulu telefonou: havia
- antes: One day the Honolulu customs office telephoned: there
  - depois: One day, his son Sean recalled, the Honolulu customs office telephoned: there
- antes: Un día llamó por teléfono la aduana de Honolulu: había
  - depois: Un día, contó su hijo Sean, llamó por teléfono la aduana de Honolulu: había
- antes: Un jour, la douane d’Honolulu téléphona : un
  - depois: Un jour, raconta son fils Sean, la douane d’Honolulu téléphona : un

### finney.py: a briga de Papeete: os dois relatos que existem são ditos, em vez de só “não combinam”; de acordo com o perfil de Mau (Finney ferido)
Fonte: West Hawaii Today, reaberto; perfil de Mau Piailug no site (resenha de Olaf Ruhen)
- antes: Como foi a briga de Papeete. Os relatos não combinam sobre quem agrediu quem.
  - depois: Como foi a briga de Papeete. Um jornal diz que deram socos no capitão, Kapahulehua; outro relato fala de Finney ferido.
- antes: What happened in the fight at Papeete. The accounts do not agree on who struck whom.
  - depois: What happened in the fight at Papeete. One newspaper says punches were thrown at the captain, Kapahulehua; another account has Finney hurt.
- antes: Cómo fue la pelea de Papeete. Los relatos no coinciden sobre quién agredió a quién.
  - depois: Cómo fue la pelea de Papeete. Un periódico dice que golpearon al capitán, Kapahulehua; otro relato habla de Finney herido.
- antes: Comment se passa la bagarre de Papeete. Les récits ne s’accordent pas sur qui frappa qui.
  - depois: Comment se passa la bagarre de Papeete. Un journal dit que le capitaine, Kapahulehua, reçut des coups ; un autre récit parle de Finney blessé.

### finney.py: a fonte diz “sailors”: tripulantes, não navegadores (o inglês já estava certo). Em francês, pirogas se remam com pagaia
Fonte: Star-Advertiser, reaberto
- antes: cerca de 25 canoas de viagem e mais de 2 mil navegadores.
  - depois: cerca de 25 canoas de viagem e mais de 2 mil tripulantes.
- antes: unas 25 canoas de viaje y más de 2.000 navegantes.
  - depois: unas 25 canoas de viaje y más de 2.000 tripulantes.
- antes: quelque 25 pirogues de voyage et plus de 2 000 navigateurs.
  - depois: quelque 25 pirogues de voyage et plus de 2 000 équipiers.
- antes: Avec des rameurs hawaïens, il mesura
  - depois: Avec des pagayeurs hawaïens, il mesura

### bretz.py: “seis colegas”: Baker, que leu a ata, nomeia cinco críticos e diz que Pardee, o sexto a falar, só fez um comentário menor. O HistoryLink conta seis. O número sai e a cena de Pardee na sala entra
Fonte: Baker, 2008, reaberto duas vezes; HistoryLink, reaberto
- antes: e em 1927 seis colegas o contestaram numa mesma noite.
  - depois: e em 1927 vários colegas o contestaram numa mesma noite.
- antes: and in 1927 six colleagues challenged him in a single evening.
  - depois: and in 1927 several colleagues challenged him in a single evening.
- antes: y en 1927 seis colegas lo rebatieron en una misma noche.
  - depois: y en 1927 varios colegas lo rebatieron en una misma noche.
- antes: et en 1927 six collègues le contestèrent en une même soirée.
  - depois: et en 1927 plusieurs collègues le contestèrent en une même soirée.
- antes: Alden nunca tinha ido ao planalto. Mas
  - depois: Alden nunca tinha ido ao planalto. Joseph Pardee, que conhecia uma pista, estava na sala e só fez um comentário menor. Mas
- antes: Alden had never been to the plateau. But
  - depois: Alden had never been to the plateau. Joseph Pardee, who knew of a clue, was in the room and made only a minor comment. But
- antes: Alden nunca había ido a la meseta. Pero
  - depois: Alden nunca había ido a la meseta. Joseph Pardee, que conocía una pista, estaba en la sala y solo hizo un comentario menor. Pero
- antes: Alden n’était jamais allé sur le plateau. Mais
  - depois: Alden n’était jamais allé sur le plateau. Joseph Pardee, qui connaissait une piste, était dans la salle et ne fit qu’une remarque mineure. Mais

### bretz.py: com a cena de Pardee, “a pergunta deles” precisa de sujeito claro
Fonte: redação
- antes: Mas a pergunta deles era boa
  - depois: Mas a pergunta dos críticos era boa
- antes: But their question was a good one
  - depois: But the critics’ question was a good one
- antes: Pero su pregunta era buena
  - depois: Pero la pregunta de los críticos era buena
- antes: Mais leur question était bonne
  - depois: Mais la question des critiques était bonne

### bretz.py: a frase de 1928 estava quase igual à de Bretz, que está numa placa em Dry Falls
Fonte: HistoryLink, reaberto
- antes: Num texto de 1928, reconheceu que ideias sem precedente costumam ser mal recebidas.
  - depois: Num texto de 1928, admitiu que é raro alguém gostar de uma hipótese que não se parece com nenhuma outra.
- antes: In a text of 1928 he admitted that ideas without precedent tend to be badly received.
  - depois: In a text of 1928 he granted that people rarely welcome a hypothesis unlike any they know.
- antes: En un texto de 1928 reconoció que las ideas sin precedente suelen recibirse mal.
  - depois: En un texto de 1928 admitió que rara vez gusta una hipótesis que no se parece a ninguna otra.
- antes: Dans un texte de 1928, il reconnut que les idées sans précédent sont d’ordinaire mal reçues.
  - depois: Dans un texte de 1928, il admit qu’on aime rarement une hypothèse qui ne ressemble à aucune autre.

### bretz.py: nome de nascimento: o registro diz Harlan J., os filhos e Baker dizem Harley
Fonte: HistoryLink e Baker, GSA Today, 2022, reabertos
- antes: registrado como Harlan J. Bretz'
  - depois: registrado como Harlan J. Bretz; para os filhos, o nome era Harley'
- antes: registered as Harlan J. Bretz'
  - depois: registered as Harlan J. Bretz; his children said it was Harley'
- antes: inscrito como Harlan J. Bretz'
  - depois: inscrito como Harlan J. Bretz; según sus hijos, era Harley'
- antes: déclaré sous le nom de Harlan J. Bretz'
  - depois: déclaré sous le nom de Harlan J. Bretz ; selon ses enfants, c’était Harley'

## Conferido e mantido
- **Kane:** 57 de 60 cães, dois mortos em 1854 e Ohlsen em 1855, volta do grupo em 12/12/1854, 83 dias e 1.300 milhas, 65 mil exemplares no primeiro ano, “caixão”, palestra de 14/12/1852, cabo Constitution a 80°34′ (Encyclopedia Arctica) contra 81°22′.
- **Hayes:** 30 mil dólares, três dedos, cinco homens no gelo do interior, 70 milhas e 5 mil pés, 36 cães reduzidos a nove, 28 de abril e 15 de maio, 81°35′, 46 dias, “Come back and save us” (13/7/1861), eleição em 1875, hospital Satterlee, quadro de Church. A fraude é sempre dita como acusação de Rawlins.
- **De Long:** 33 a bordo, 21 meses, naufrágio às 4h de 13/6/1881, 27 milhas de deriva, 22 homens puxando, sete toneladas (15.500 libras), 17 de setembro, duas renas e três lagópodes, 17, 22 e 30 de outubro, 23/3/1882, varíola de Aneguin.
- **Finney:** datas de vida, dissertação de 1959, Harvard em 1964, Nālehia (40 pés, 1966), 8/3/1975, materiais, calmaria, andorinhas-do-mar, 1985, Taumako em 2008.
- **Bretz:** 1905, 1907, 1913, 1922, 1923, 12/1/1927, carta de Pardee em 1925, 1928, 1933, 1940 (até 15 m), 1952, 1959, 1965, 1979 aos 97 anos, dezenas a mais de cem enchentes entre 20 e 14 mil anos.
- As quatro línguas dizem a mesma coisa nas partes corrigidas e nas lidas.

## Dúvidas que ficam
- **Hayes, dia do ponto mais ao norte:** o texto usa 18/5/1861. O bilhete que ele deixou tem data de 19/5, e Rawlins defende 17/5.
- **Hayes, dia da morte e ano da eleição:** 17 ou 18 de dezembro; 1875 (Pennsylvania Gazette e DCB) ou 1876 (Battlefield Trust). O texto diz a dúvida da morte.
- **Hayes, aquarela:** o ano de 1860 só está no Commons, e a legenda diz isso.
- **Kane e Hayes, o caçador que achou Peter:** Hayes escreve “Nesark”. Pode ser o mesmo Nessark que ajudou Kane; não afirmamos.
- **De Long:** Melville não diz a que povo pertencia cada pessoa que nomeia, e o texto também não. A mulher de Nicolai Chagra segue sem nome: só parte do livro foi lida. As grafias são as de Melville.
- **De Long, objetos de 1884:** a dúvida da época (Scientific American, 1896) não foi reaberta.
- **Finney:** o ferimento dele em Papeete vem do nosso perfil de Mau; a resenha de Ruhen não foi reaberta.
- **Não relidas agora:** Greely, Nansen, NASA, Encyclopedia.com, NOVA, Missouri Department of Conservation, biblioteca de Chicago (Carlsbad), Linda Hall, PBS. O texto que depende delas ficou como estava.
- O download direto do Gutenberg foi recusado pela rede do ambiente; os livros foram lidos pelo WebFetch, em partes.
