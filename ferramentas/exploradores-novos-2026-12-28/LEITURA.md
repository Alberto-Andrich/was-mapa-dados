# Leitura: Miklouho-Maclay e Haeckel (28/12/2026)
Segunda leitura, por quem não escreveu. As fontes principais foram reabertas com o WebFetch, que devolve resumo e trechos, não o texto inteiro. As que não abriram ficaram só em trechos de busca (ver o fim).

## Veredito
- **Nikolai Miklouho-Maclay: PODE.** Texto corrigido nas 4 línguas.
- **Ernst Haeckel: PODE.** Texto corrigido nas 4 línguas. Antes das correções seria NÃO PODE, por atenuar a parte de raça e eugenia.
- Os dois têm de subir juntos (um aponta para o outro). O veredito é do texto: **as fotos não foram vistas** e seguem a conferir em FOTOS.md.

## Tamanho (corpo das seções, contado como no conferir.py; sem lead e sem legado)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| Maclay, antes | 947 | 997 | 1018 | 994 |
| Maclay, depois | 848 | 888 | 915 | 885 |
| Haeckel, antes | 828 | 877 | 880 | 886 |
| Haeckel, depois | 877 | 915 | 925 | 927 |

conferir.py do grupo 3, com as mesmas regras apontadas para esta pasta: "sem erros" nos dois perfis (travessão, espaços do francês, links, anos iguais nas 4 línguas, título e descrição).

## Correções feitas

### maclay.py: “provou” e “viu que não eram”: Maclay mediu, observou e argumentou. A conclusão é dele e passa a ser dita como dele
Fonte: Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta. Os autores usam “demonstrated”, mas também “argued”; e Tumarkin lembra que ele via os papuas num estágio mais baixo
- antes: Com Tui e outros moradores, viu que eles não eram uma espécie inferior, e lutou
  - depois: Conviveu com Tui e outros moradores, defendeu com medidas que eles não eram uma espécie inferior e lutou
- antes: With Tui and others there, he saw that they were no lower species, and he fought
  - depois: He got to know Tui and others there, argued from measurements that they were no lower species, and fought
- antes: Con Tui y otros vecinos, vio que no eran una especie inferior, y luchó
  - depois: Convivió con Tui y otros vecinos, defendió con medidas que no eran una especie inferior y luchó
- antes: Avec Tui et d’autres habitants, il vit qu’ils n’étaient pas une espèce inférieure, et il combattit
  - depois: Il côtoya Tui et d’autres habitants, soutint par des mesures qu’ils n’étaient pas une espèce inférieure et combattit
- antes: O que viu desmentia o professor
  - depois: O que anotou contradizia o professor
- antes: What he saw contradicted his teacher
  - depois: What he recorded contradicted his teacher
- antes: Lo que vio desmentía a su profesor
  - depois: Lo que anotó contradecía a su profesor
- antes: Ce qu’il vit démentait son professeur
  - depois: Ses notes contredisaient son professeur
- antes: Nada disso servia para marcar a fronteira de uma espécie.
  - depois: Para ele, nada disso marcava a fronteira de uma espécie.
- antes: None of it could mark the boundary of a species.
  - depois: To him, none of it marked the boundary of a species.
- antes: Nada de eso servía para marcar la frontera de una especie.
  - depois: Para él, nada de eso marcaba la frontera de una especie.
- antes: Rien de tout cela ne permettait de tracer la frontière d’une espèce.
  - depois: Pour lui, rien de tout cela ne traçait la frontière d’une espèce.
- antes: Mostrou que cabelo, pele
  - depois: Concluiu que cabelo, pele
- antes: He showed that hair, skin
  - depois: He concluded that hair, skin
- antes: Mostró que el pelo, la piel
  - depois: Concluyó que el pelo, la piel
- antes: Il montra que les cheveux
  - depois: Il conclut que les cheveux
- antes: e disse com provas que ela estava errada.
  - depois: e contestou com medidas o que ela dizia.
- antes: and showed with evidence that it was wrong.
  - depois: and used measurements to challenge what it said.
- antes: y dijo con pruebas que estaba equivocada.
  - depois: y rebatió con medidas lo que decía.
- antes: et montra, preuves à l’appui, qu’elle se trompait.
  - depois: et contesta, mesures à l’appui, ce qu’elle affirmait.

### maclay.py: foto de 1866: a fonte não diz “antes da viagem”; diz que foi feita em Jena, na época da viagem
Fonte: Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta
- antes: Levit e Hossfeld a datam de antes da viagem.
  - depois: Levit e Hossfeld dizem que foi tirada em Jena, na época da viagem.
- antes: Levit and Hossfeld date it before the journey.
  - depois: Levit and Hossfeld say it was taken in Jena, at the time of the journey.
- antes: Levit y Hossfeld la fechan antes del viaje.
  - depois: Levit y Hossfeld dicen que se tomó en Jena, en la época del viaje.
- antes: Levit et Hossfeld la datent d’avant le voyage.
  - depois: Levit et Hossfeld la disent prise à Iéna, à l’époque du voyage.

### maclay.py: rompimento com Haeckel: a fonte dá a questão das raças como uma das razões possíveis, não como provável
Fonte: Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta (“one of the possible reasons”)
- antes: Levit e Hossfeld acham provável.
  - depois: Levit e Hossfeld a citam como uma das razões possíveis.
- antes: Levit and Hossfeld think it likely.
  - depois: Levit and Hossfeld name it as one of the possible reasons.
- antes: Levit y Hossfeld lo creen probable.
  - depois: Levit y Hossfeld la citan como una de las razones posibles.
- antes: Levit et Hossfeld le jugent probable.
  - depois: Levit et Hossfeld la citent parmi les raisons possibles.

### maclay.py: Guancha blanca: a esponja não era nova (Haeckel mostrou depois que era a sua Ascetta blanca); e corte
Fonte: Sarmiento Pérez, Lanzarote 1866-67 (mdc.ulpgc.es), reaberta; encurtar (pedido do coordenador)
- antes: Em Lanzarote, estudou esponjas e peixes. A uma esponja nova deu o nome de Guancha blanca
  - depois: Em Lanzarote, deu a uma esponja o nome de Guancha blanca
- antes: On Lanzarote he studied sponges and fish. He named a new sponge Guancha blanca
  - depois: On Lanzarote he named a sponge Guancha blanca
- antes: En Lanzarote estudió esponjas y peces. A una esponja nueva la llamó Guancha blanca
  - depois: En Lanzarote llamó a una esponja Guancha blanca
- antes: À Lanzarote, il étudia les éponges et les poissons. Il nomma une nouvelle éponge Guancha blanca
  - depois: À Lanzarote, il nomma une éponge Guancha blanca

### maclay.py: corte: o pai e a pobreza da família
Fonte: encurtar (pedido do coordenador)
- antes: O pai, engenheiro de ferrovias, morreu em 1857, e a família empobreceu. Ele dizia
  - depois: Dizia
- antes: His father, a railway engineer, died in 1857, and the family fell into poverty. He claimed
  - depois: He claimed
- antes: Su padre, ingeniero de ferrocarriles, murió en 1857, y la familia se empobreció. Él decía
  - depois: Decía
- antes: Son père, ingénieur des chemins de fer, mourut en 1857, et la famille s’appauvrit. Lui-même se disait
  - depois: Il se disait

### maclay.py: relato de Asel Tui: na fonte, Tui viu o pano (não se diz que o recebeu) e disse à família que Maclay “belongs to us”, não “é amigo”; e corte
Fonte: Troolin, Our Way, 2015 (eres.library.adelaide.edu.au, hdl_101716), reaberta; encurtar (pedido do coordenador)
- antes: A família de Tui também guardou a história. O bisneto, Asel Tui, contou-a em 2015 à revista de bordo da Airlines PNG. Tui achou que o visitante era um espírito. Recebeu um pano vermelho, provou o sal e disse aos parentes que aquele homem era amigo.
  - depois: A família de Tui guardou a história, que o bisneto, Asel Tui, contou em 2015. Nela, Tui achou que o visitante era um espírito. Viu um pano vermelho, provou o sal e disse aos parentes que aquele homem era dos seus.
- antes: Tui’s family kept the story too. His great-grandson, Asel Tui, told it in 2015 to the in-flight magazine of Airlines PNG. Tui took the visitor for a spirit. He was given a red cloth, tasted the salt and told his family that this man was a friend.
  - depois: Tui’s family kept the story, and his great-grandson, Asel Tui, told it in 2015. In it, Tui took the visitor for a spirit. He saw a red cloth, tasted the salt and told his family that this man belonged with them.
- antes: La familia de Tui también guardó la historia. Su bisnieto, Asel Tui, la contó en 2015 a la revista de a bordo de Airlines PNG. Tui creyó que el visitante era un espíritu. Recibió una tela roja, probó la sal y dijo a los suyos que aquel hombre era amigo.
  - depois: La familia de Tui guardó la historia, que su bisnieto, Asel Tui, contó en 2015. En ella, Tui creyó que el visitante era un espíritu. Vio una tela roja, probó la sal y dijo a su familia que aquel hombre era de los suyos.
- antes: La famille de Tui a elle aussi gardé l’histoire. Son arrière-petit-fils, Asel Tui, l’a racontée en 2015 au magazine de bord d’Airlines PNG. Tui prit le visiteur pour un esprit. Il reçut une étoffe rouge, goûta le sel et dit aux siens que cet homme était un ami.
  - depois: La famille de Tui a gardé l’histoire, que son arrière-petit-fils, Asel Tui, a racontée en 2015. Tui y prit le visiteur pour un esprit. Il vit une étoffe rouge, goûta le sel et dit aux siens que cet homme était des leurs.

### maclay.py: “corrigia os nomes das aldeias” não apareceu nas partes relidas do diário; sai
Fonte: diário de Maclay, trad. Sentinella, 1975 (classicistranieri.com/au/wp-content/uploads/books/9497/file.pdf), reaberto em partes; encurtar (pedido do coordenador)
- antes: Tui virou professor. Ensinava palavras e corrigia os nomes das aldeias. No fim
  - depois: Tui virou professor de língua. No fim
- antes: Tui became a teacher. He taught him words and corrected the names of the villages. By the end
  - depois: Tui became his language teacher. By the end
- antes: Tui se convirtió en profesor. Le enseñaba palabras y le corregía los nombres de las aldeas. A finales
  - depois: Tui se convirtió en su profesor de lengua. A finales
- antes: Tui devint professeur. Il lui apprenait des mots et corrigeait les noms des villages. Fin novembre
  - depois: Tui devint son professeur de langue. Fin novembre

### maclay.py: cortes: festas e frase de passagem
Fonte: encurtar (pedido do coordenador)
- antes: e acabados pelas mulheres, e festas com tubos compridos de bambu.
  - depois: e acabados pelas mulheres.
- antes: and finished by the women, and feasts with long bamboo tubes.
  - depois: and finished by the women.
- antes: y terminados por las mujeres, y fiestas con largos tubos de bambú.
  - depois: y terminados por las mujeres.
- antes: et finies par les femmes, et des fêtes aux longs tubes de bambou.
  - depois: et finies par les femmes.
- antes: Depois vieram os números. Na segunda
  - depois: Na segunda
- antes: Then came the figures. During his
  - depois: During his
- antes: Después llegaron las cifras. En su
  - depois: En su
- antes: Puis vinrent les chiffres. Lors de
  - depois: Lors de

### maclay.py: corte: a estação de Watsons Bay já está em “feitos”, na linha do tempo e no mapa
Fonte: encurtar (pedido do coordenador)
- antes: Vivia então em Sydney. Em 1881, ergueu-se em Watsons Bay a estação de biologia marinha que ele tinha pedido aos cientistas e ao governo da colônia. Em 1884, casou-se com Margaret Clark, filha do político John Robertson.
  - depois: Vivia então em Sydney, onde se casou em 1884 com Margaret Clark, filha do político John Robertson.
- antes: By then he was living in Sydney. In 1881 the marine biological station he had asked the scientists and the colonial government for went up at Watsons Bay. In 1884 he married Margaret Clark, daughter of the politician John Robertson.
  - depois: By then he was living in Sydney, where in 1884 he married Margaret Clark, daughter of the politician John Robertson.
- antes: Vivía entonces en Sídney. En 1881 se levantó en Watsons Bay la estación de biología marina que había pedido a los científicos y al gobierno de la colonia. En 1884 se casó con Margaret Clark, hija del político John Robertson.
  - depois: Vivía entonces en Sídney, donde se casó en 1884 con Margaret Clark, hija del político John Robertson.
- antes: Il vivait alors à Sydney. En 1881, on bâtit à Watsons Bay la station de biologie marine qu’il avait demandée aux savants et au gouvernement de la colonie. En 1884, il épousa Margaret Clark, fille de l’homme politique John Robertson.
  - depois: Il vivait alors à Sydney, où il épousa en 1884 Margaret Clark, fille de l’homme politique John Robertson.

### maclay.py: corpo de Boy: o espanhol omitia o cabelo e o francês não o dizia; é o que o diário conta
Fonte: diário de Maclay, trad. Sentinella, 1975 (classicistranieri.com/au/wp-content/uploads/books/9497/file.pdf), reaberto em partes, 13/12/1871: laringe com a língua e pele da testa e da cabeça com cabelo; o cérebro não foi tirado
- antes: guardó un trozo del cuero cabelludo.
  - depois: guardó un trozo de la piel de la cabeza, con el pelo.
- antes: garda un morceau du cuir chevelu.
  - depois: garda un morceau de la peau du crâne, avec les cheveux.

### maclay.py: crânios: quem ajudou foi o descendente que dirige a fundação; nem a universidade nem a notícia russa dão à fundação esse papel; e corte
Fonte: Universidade de Sydney, 4/3/2025, e Rossiyskaya Gazeta no Rambler, 20/5/2024, reabertas; encurtar (pedido do coordenador)
- antes: Um estudo de 2019 fala em culto. O nome dele segue em uso: uma fundação russa, dirigida por um parente, promove a cultura do país em Papua-Nova Guiné. Também participou do retorno dos crânios.
  - depois: Hoje, uma fundação russa com o nome dele promove a cultura do país em Papua-Nova Guiné. O diretor, um parente, ajudou no retorno dos crânios.
- antes: A 2019 study speaks of a cult. His name is still put to use: a Russian foundation, run by a relative, promotes the country’s culture in Papua New Guinea. It also took part in the return of the skulls.
  - depois: Today a Russian foundation bearing his name promotes the country’s culture in Papua New Guinea. Its director, a relative, helped with the return of the skulls.
- antes: Un estudio de 2019 habla de culto. Su nombre sigue en uso: una fundación rusa, dirigida por un pariente, promueve la cultura del país en Papúa Nueva Guinea. También participó en el regreso de los cráneos.
  - depois: Hoy, una fundación rusa que lleva su nombre promueve la cultura del país en Papúa Nueva Guinea. Su director, un pariente, ayudó en el regreso de los cráneos.
- antes: Une étude de 2019 parle de culte. Son nom sert encore : une fondation russe, dirigée par un parent, fait la promotion de la culture du pays en Papouasie-Nouvelle-Guinée. Elle a aussi participé au retour des crânes.
  - depois: Aujourd’hui, une fondation russe qui porte son nom fait la promotion de la culture du pays en Papouasie-Nouvelle-Guinée. Son directeur, un parent, a aidé au retour des crânes.

### maclay.py: versão de Gasom Kamu: quem prova o sal primeiro é Maclay; Tui prova antes dos outros moradores
Fonte: Lendas de Bongu, Kunstkamera, 2014 (lib.kunstkamera.ru, 978-5-88431-247-0_07.pdf), reaberta
- antes: prova o sal antes de todos e impede
  - depois: prova o sal antes dos vizinhos e impede
- antes: he tastes the salt before anyone else and stops
  - depois: he tastes the salt before the other villagers and stops
- antes: prueba la sal antes que nadie e impide
  - depois: prueba la sal antes que sus vecinos e impide
- antes: il goûte le sel avant tout le monde et empêche
  - depois: il goûte le sel avant les autres habitants et empêche

### maclay.py: cortes: carta no Parlamento (conferida, certa, mas conta menos), a frase repetida do lead sobre Tui e uma passagem
Fonte: encurtar (pedido do coordenador); Hansard, 23/6/1881, reaberto
- antes: No diário, Maclay chama Tui de seu primeiro conhecido ali.
  - depois: (cortado)
- antes: In his diary Maclay calls Tui his first acquaintance there.
  - depois: (cortado)
- antes: En su diario, Maclay llama a Tui su primer conocido allí.
  - depois: (cortado)
- antes: Dans son journal, Maclay appelle Tui sa première connaissance sur place.
  - depois: (cortado)
- antes: Em junho de 1881, uma carta dele sobre sequestro e escravidão foi assunto no Parlamento britânico.
  - depois: (cortado)
- antes: In June 1881 a letter of his on kidnapping and slavery was raised in the British Parliament.
  - depois: (cortado)
- antes: En junio de 1881, una carta suya sobre secuestros y esclavitud se trató en el Parlamento británico.
  - depois: (cortado)
- antes: En juin 1881, une de ses lettres sur les enlèvements et l’esclavage fut évoquée au Parlement britannique.
  - depois: (cortado)
- antes: Tentou ainda a Rússia. Em 1886
  - depois: Em 1886
- antes: He also tried Russia. In 1886
  - depois: In 1886
- antes: Lo intentó también con Rusia. En 1886
  - depois: En 1886
- antes: Il se tourna aussi vers la Russie. En 1886
  - depois: En 1886

### haeckel.py: faltava o mais grave do livro de 1904 sobre raças: o valor que ele dava à vida desses povos. Sem isso o texto atenuava
Fonte: Haeckel, The Wonders of Life, 1904, capítulo XVII, p. 390 a 393 (gutenberg.org/files/46652/46652-h/46652-h.htm), aberta agora: “like that of the anthropoid apes, or very little higher”, dito dos veddas, dos san e de outros
- antes: Repetiu a ideia em 1915.
  - depois: Em Die Lebenswunder, de 1904, escreveu que a vida dos que chamava de selvagens inferiores, como os veddas do Ceilão e os san do sul da África, valia o mesmo que a dos grandes macacos, ou muito pouco mais. Em 1915, voltou a falar em raças humanas inferiores.
- antes: He repeated the idea in 1915.
  - depois: In Die Lebenswunder, of 1904, he wrote that the lives of those he called lower savages, such as the Veddas of Ceylon and the San of southern Africa, were worth the same as those of the great apes, or very little more. In 1915 he was still writing of lower human races.
- antes: Repitió la idea en 1915.
  - depois: En Die Lebenswunder, de 1904, escribió que la vida de quienes llamaba salvajes inferiores, como los vedda de Ceilán y los san del sur de África, valía lo mismo que la de los grandes simios, o muy poco más. En 1915 volvió a hablar de razas humanas inferiores.
- antes: Il répéta l’idée en 1915.
  - depois: Dans Die Lebenswunder, en 1904, il écrivit que la vie de ceux qu’il appelait sauvages inférieurs, comme les Vedda de Ceylan et les San du sud de l’Afrique, valait celle des grands singes, ou à peine plus. En 1915, il parlait encore de races humaines inférieures.

### haeckel.py: eugenia: Haeckel falava de recém-nascidos com deficiência (“cripples, deaf-mutes, idiots”), não só “doentes”; e, para os outros incuráveis, a comissão também decidia, além do pedido
Fonte: Haeckel, The Wonders of Life, 1904 (gutenberg.org/files/46652/46652-h/46652-h.htm), capítulo V reaberto, p. 118 a 120; Brunner, The Public Domain Review, 2017 (“disabled infants”)
- antes: Elogiou Esparta por matar recém-nascidos fracos. Em Die Lebenswunder, de 1904, propôs
  - depois: Elogiou Esparta por matar recém-nascidos fracos ou deformados. No livro de 1904, propôs
- antes: He praised Sparta for killing weak newborns. In Die Lebenswunder, of 1904, he proposed
  - depois: He praised Sparta for killing weak or deformed newborns. In the 1904 book he proposed
- antes: Elogió a Esparta por matar a los recién nacidos débiles. En Die Lebenswunder, de 1904, propuso
  - depois: Elogió a Esparta por matar a los recién nacidos débiles o deformes. En el libro de 1904 propuso
- antes: Il loua Sparte, qui tuait ses nouveau-nés faibles. Dans Die Lebenswunder, en 1904, il proposa
  - depois: Il loua Sparte, qui tuait ses nouveau-nés faibles ou difformes. Dans le livre de 1904, il proposa
- antes: Para outros doentes incuráveis, exigia o pedido da própria pessoa. Para recém-nascidos doentes, achava
  - depois: Para outros doentes incuráveis, exigia também o pedido da própria pessoa. Para recém-nascidos com deficiência grave, achava
- antes: For other incurable patients he required that the person ask for it. For sick newborns he thought
  - depois: For other incurable patients he also required that the person ask for it. For newborns with severe disabilities he thought
- antes: Para otros enfermos incurables exigía que la persona lo pidiera. Para los recién nacidos enfermos, veía
  - depois: Para otros enfermos incurables exigía además que la persona lo pidiera. Para los recién nacidos con discapacidad grave, veía
- antes: Pour les autres incurables, il exigeait que la personne le demande. Pour les nouveau-nés malades, il jugeait
  - depois: Pour les autres incurables, il exigeait en plus que la personne le demande. Pour les nouveau-nés gravement handicapés, il jugeait
- antes: a morte de doentes mentais e de recém-nascidos doentes. Esta
  - depois: a morte de doentes mentais e de recém-nascidos com deficiência. Esta
- antes: killing the mentally ill and sick newborns. This page tells both parts.
  - depois: killing the mentally ill and disabled newborns. This page covers both sides of him.
- antes: la muerte de enfermos mentales y de recién nacidos enfermos. Esta
  - depois: la muerte de enfermos mentales y de recién nacidos con discapacidad. Esta
- antes: la mise à mort des malades mentaux et des nouveau-nés malades. Cette page raconte les deux parts.
  - depois: la mise à mort des malades mentaux et des nouveau-nés handicapés. Cette page raconte les deux faces du personnage.
- antes: a morte de doentes mentais incuráveis e de recém-nascidos doentes.'
  - depois: a morte de doentes mentais incuráveis e de recém-nascidos com deficiência.'
- antes: killing the incurably mentally ill and sick newborns.'
  - depois: killing the incurably mentally ill and disabled newborns.'
- antes: la muerte de enfermos mentales incurables y de recién nacidos enfermos.'
  - depois: la muerte de enfermos mentales incurables y de recién nacidos con discapacidad.'
- antes: la mise à mort de malades mentaux incurables et de nouveau-nés malades.'
  - depois: la mise à mort de malades mentaux incurables et de nouveau-nés handicapés.'

### haeckel.py: nazismo: Gasman disse “proto-Nazi”; sai o argumento do degrau de judeus e alemães, que só trazia a defesa (o antissemitismo dele é discutido, inclusive por Hossfeld em 2023); “definitivamente” em português é decalque; os nazistas acharam a doutrina imprópria, não “de pouco uso”
Fonte: Sommerey (mediamatic.net/ar/id/71361) e Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta (“unsuitable for their purposes”); Wogawa, Hossfeld e Breidbach, 2023 (pedocs.de, 26841), só em trechos
- antes: Em 1971, Daniel Gasman o apontou como precursor direto. Robert Richards contesta, e lembra que Haeckel pôs judeus e alemães no mesmo degrau. Georgy Levit e Uwe Hossfeld escreveram em 2020 que a teoria dele era “definitivamente racista”.
  - depois: Em 1971, Daniel Gasman chamou os escritos dele de protonazistas. Robert Richards e outros historiadores contestam. Georgy Levit e Uwe Hossfeld escreveram em 2020 que as ideias dele, vistas com os olhos de hoje, são “sem dúvida racistas”.
- antes: How much this weighed in Nazism is a matter of debate. In 1971 Daniel Gasman named him as a direct forerunner. Robert Richards disputes this, and points out that Haeckel put Jews and Germans on the same rung. Georgy Levit and Uwe Hossfeld wrote in 2020 that his theory was “definitely racist”.
  - depois: How far all this fed into Nazism is still debated. In 1971 Daniel Gasman called his writings proto-Nazi. Robert Richards and other historians dispute this. Georgy Levit and Uwe Hossfeld wrote in 2020 that his views, seen from today, are “definitely racist”.
- antes: En 1971, Daniel Gasman lo señaló como precursor directo. Robert Richards lo discute, y recuerda que Haeckel puso a judíos y alemanes en el mismo peldaño. Georgy Levit y Uwe Hossfeld escribieron en 2020 que su teoría era “definitivamente racista”.
  - depois: En 1971, Daniel Gasman calificó sus escritos de protonazis. Robert Richards y otros historiadores lo discuten. Georgy Levit y Uwe Hossfeld escribieron en 2020 que sus ideas, vistas con los ojos de hoy, son “sin duda racistas”.
- antes: En 1971, Daniel Gasman le désigna comme un précurseur direct. Robert Richards le conteste et rappelle que Haeckel plaçait Juifs et Allemands sur le même barreau. Georgy Levit et Uwe Hossfeld ont écrit en 2020 que sa théorie était « clairement raciste ».
  - depois: En 1971, Daniel Gasman qualifia ses écrits de protonazis. Robert Richards et d’autres historiens le contestent. Georgy Levit et Uwe Hossfeld ont écrit en 2020 que ses idées, vues d’aujourd’hui, sont « sans aucun doute racistes ».
- antes: e que os nazistas viram pouco uso na sua doutrina.
  - depois: e que os nazistas julgaram a doutrina dele imprópria para os seus fins.
- antes: and that the Nazis saw little use in his doctrine.
  - depois: and that the Nazis judged his doctrine unsuitable for their purposes.
- antes: y que los nazis vieron poca utilidad en su doctrina.
  - depois: y que los nazis juzgaron su doctrina inadecuada para sus fines.
- antes: et que les nazis virent peu d’intérêt à sa doctrine.
  - depois: et que les nazis jugèrent sa doctrine impropre à leurs fins.

### haeckel.py: “até o fim da vida”: a fonte prova 1915; ele morreu em 1919
Fonte: Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta
- antes: e manteve a ideia até o fim da vida.
  - depois: e repetiu a ideia em 1915.
- antes: and held to the idea until the end of his life.
  - depois: and repeated the idea in 1915.
- antes: y mantuvo la idea hasta el final de su vida.
  - depois: y repitió la idea en 1915.
- antes: et garda cette idée jusqu’à la fin de sa vie.
  - depois: et répéta cette idée en 1915.

### haeckel.py: o legado dizia que Maclay contestou a escada (o perfil dele diz que não a escada inteira) e que “quase ninguém na Europa ouviu”, sem fonte; “desmentiu” vira “contestou”
Fonte: Levit e Hossfeld, Frontiers in Zoology, 2020 (frontiersinzoology.biomedcentral.com/articles/10.1186/s12983-020-00358-w), reaberta; Tumarkin, 1993, reaberta
- antes: Maclay já a contestava com medidas nos anos 1870, e quase ninguém na Europa ouviu.
  - depois: Nos anos 1870, Maclay já contestava com medidas que os papuas fossem outra espécie, mas Haeckel não mudou de opinião.
- antes: Maclay was already disputing it with measurements in the 1870s, and hardly anyone in Europe listened.
  - depois: In the 1870s Maclay was already using measurements to dispute that the Papuans were another species, but Haeckel did not change his mind.
- antes: Maclay ya la rebatía con medidas en los años 1870, y casi nadie en Europa escuchó.
  - depois: En los años 1870, Maclay ya rebatía con medidas que los papúes fueran otra especie, pero Haeckel no cambió de opinión.
- antes: Maclay la contestait déjà, mesures à l’appui, dans les années 1870, et presque personne en Europe n’écouta.
  - depois: Dans les années 1870, Maclay contestait déjà, mesures à l’appui, que les Papous soient une autre espèce, mais Haeckel ne changea pas d’avis.
- antes: foi viver na Nova Guiné e desmentiu o que
  - depois: foi viver na Nova Guiné e contestou o que
- antes: he went to live in New Guinea and contradicted what
  - depois: he went to live in New Guinea and disputed what
- antes: se fue a vivir a Nueva Guinea y desmintió lo que
  - depois: se fue a vivir a Nueva Guinea y rebatió lo que
- antes: il alla vivre en Nouvelle-Guinée et démentit ce que
  - depois: il alla vivre en Nouvelle-Guinée et contesta ce que

### haeckel.py: embriões: Hopwood é mais duro do que o texto dizia (“drew recklessly compared with his peers”)
Fonte: Hopwood, Universidade de Cambridge (cam.ac.uk/research/features/haeckels-embryos-the-images-that-would-not-go-away), reaberta
- antes: Concluiu que Haeckel era menos cuidadoso que os colegas, mas
  - depois: Concluiu que Haeckel desenhava com descuido, se comparado aos colegas, mas
- antes: He concluded that Haeckel was less careful than his peers, but
  - depois: He concluded that Haeckel drew recklessly compared with his peers, but
- antes: Concluyó que Haeckel era menos cuidadoso que sus colegas, pero
  - depois: Concluyó que Haeckel dibujaba con descuido, comparado con sus colegas, pero
- antes: Il conclut que Haeckel était moins soigneux que ses confrères, mais
  - depois: Il conclut que Haeckel dessinait avec légèreté, comparé à ses confrères, mais

### haeckel.py: Ceilão: no ensaio de Brunner, o trecho é sobre os tâmeis, não sobre moradores em geral; “volumes” e “packages” eram caixas
Fonte: Brunner, The Public Domain Review, 2017, e Haeckel, A Visit to Ceylon, 1883, reabertas
- antes: ele elogia o corpo de moradores da ilha e, logo em seguida, rebaixa a inteligência deles
  - depois: ele elogia a beleza dos tâmeis e, logo em seguida, rebaixa a inteligência deles
- antes: he praises the bodies of people on the island and, in the same breath, belittles their minds
  - depois: he praises the beauty of the Tamils and, in the same breath, belittles their minds
- antes: elogia el cuerpo de habitantes de la isla y, a renglón seguido
  - depois: elogia la belleza de los tamiles y, a renglón seguido
- antes: il loue le corps d’habitants de l’île et, dans le même élan
  - depois: il loue la beauté des Tamouls et, dans le même élan
- antes: com 30 volumes de coleções
  - depois: com 30 caixas de coleções
- antes: with 30 packages of collections
  - depois: with 30 cases of collections
- antes: con 30 bultos de colecciones
  - depois: con 30 cajas de colecciones
- antes: avec 30 colis de collections
  - depois: avec 30 caisses de collections

### haeckel.py: medicina: um dos verbetes consultados diz que ele nunca clinicou; o texto deixa de falar em consultório
Fonte: Encyclopedia.com e Deutsches Historisches Museum, reabertas
- antes: e logo largou o consultório.
  - depois: e logo largou a medicina.
- antes: and soon gave up his practice.
  - depois: and soon gave up medicine.
- antes: en 1857 y pronto dejó la consulta.
  - depois: en 1857 y pronto dejó la profesión.
- antes: et abandonna bientôt son cabinet.
  - depois: et abandonna bientôt le métier.

## Conferido sem mudança
- **Maclay:** nascimento e expulsão em 1864; Jena, Canárias aos 20 anos, fim do contato em 1871; 20/9/1871, 1/10 (duas flechas, a lança, o sono), 25/11 (sim, não, ruim), 13/12 (morte de Boy), 3/1/1872 (Siroya, a frase do cabelo), 16/2 (a árvore), 27/2 (Lako), 2/3 (troca de nomes); canteiros; 148 pessoas e 23 crânios em 1876 e 1877; conselho de 1877, carta a Gordon em 23/1/1879, Cooktown em 1/6/1883, protesto a Bismarck em 9/1/1885, pedido de 1/7/1886 e recusa em dezembro; Tolstói; Belikov; península Malaia.
- **Corpo de Boy:** o diário fala em laringe com a língua e em pele da testa e da cabeça com cabelo. Diz que o cérebro não foi tirado, por falta de vasilha. O Devpolicy, que fala em cérebro, está errado neste ponto.
- **Crânios de 2025:** 16 crânios, 19/2/2025, cerimônia em Gorendu, seis aldeias (Inglam, Sandingby, Bilibili, Bongu, Ibor e Gorendu). Que foram dados e não desenterrados é palavra de Maclay, e o texto diz isso. Doação da viúva em 1888.
- **Haeckel:** dez espécies em 1868, depois 12 e 36 raças; quem ficava no alto e embaixo; morfina e comissão de médicos para doentes mentais, sem menção ao pedido deles; membro honorário em 1905; Declaração de Jena, 10/9/2019, quatro autores; Universidade de Jena; Colombo, Weligama, Gamameda e a despedida; 4.318 espécies e 140 pranchas; a gravura usada três vezes; “tolice extremamente precipitada”.
- **Ano de Java:** partiu de Gênova em 4/9/1900 (Bölsche e McCabe); o museu alemão e o dicionário dão 1900 a 1901. Certo como está. 1890 é erro.
- **Papuas como gente com nome:** Tui, Bonem, Lako, Kain, Siroya, Asel Tui, Gasom Kamu e Jack Simbou continuam no texto. Boy só aparece com o apelido, e o texto diz por quê.

## Dúvidas que sobram
- O Australian Dictionary of Biography não abriu nesta leitura (só o cabeçalho). O que ele sustenta foi visto em trechos de busca ou em outra fonte. O motivo da expulsão de 1864 aparece como “movimento estudantil”, “razões políticas” ou “violar as regras”; o texto fala em protestos.
- A legenda da foto de 1866 diz que o Commons a situa nas Canárias; essa página não foi reaberta.
- O uso soviético de Maclay como prova contra o Ocidente vem de uma fonte só, o Devpolicy (2014).
- Haeckel e os judeus: Richards o defende da acusação de antissemitismo; Wogawa, Hossfeld e Breidbach (2023) tratam do tema com mais dureza, e só vimos trechos. Por isso o perfil não entra no assunto. Se a série entrar, ler esse capítulo inteiro.
- FONTES.md não foi mexido. Está desatualizado em três pontos: a foto de 1866 (a fonte diz Jena, na época da viagem), o degrau de judeus e alemães (saiu do texto) e as páginas de The Wonders of Life (agora também p. 390 a 393).
- Para a matéria da série: “Maclay provou” não deve ir ao título. “Contestou com medidas” é o que as fontes sustentam sem discussão.
