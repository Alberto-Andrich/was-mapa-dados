# Leitura: Agassiz, Hartt, Fritz Müller e Carlos Chagas (28/12/2026)
Segunda leitura, por quem não escreveu. O livro da viagem de Agassiz, o de Hartt de 1870 e o de Müller foram lidos no próprio texto, por busca de trechos. As demais fontes foram reabertas com o WebFetch, que devolve resumo e trechos. As lidas só em resultado de busca estão marcadas “em trechos”.

## Veredito
- **Louis Agassiz: PODE.**
- **Charles Frederick Hartt: PODE.** Antes seria NÃO PODE: contradizia o duelo sobre o livro de 1870 e dizia que o homem do crânio não tinha nome no livro. Tinha: Kuparack.
- **Fritz Müller: PODE**, com as duas fotos novas.
- **Carlos Chagas: PODE o texto.** Antes seria NÃO PODE: punha na boca dele a palavra escravidão. A segunda foto (Einstein) tem só 364 x 300: trocar ou mostrar pequena.
- Agassiz, Hartt e Müller têm de subir juntos: um aponta para o outro.

## O que falta para subir
- Pôr `Fritz Müller 1891.jpg` na lista de fotos leves. `Fritz Müller.jpg`, o Agassiz, o Hartt e o Chagas principais já estão em commons-capas-2.txt (não mexi, fica fora desta pasta).
- As chaves de imagem de Müller mudaram: `fritz-muller-1877` e `fritz-muller-na-mata-1891`.

## Tamanho (corpo das seções, contado pelo conferir.py)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| Agassiz, antes | 774 | 811 | 797 | 800 |
| Agassiz, depois | 818 | 855 | 841 | 848 |
| Hartt, antes | 737 | 785 | 764 | 772 |
| Hartt, depois | 773 | 824 | 797 | 808 |
| Müller, antes | 723 | 766 | 744 | 770 |
| Müller, depois | 749 | 785 | 771 | 794 |
| Chagas, antes | 730 | 776 | 766 | 773 |
| Chagas, depois | 778 | 826 | 820 | 828 |

conferir.py: “sem erros” nos quatro.

## Correções feitas

### agassiz.py: sameAs: sai a Wikipédia, porque a página mostra as imagens de 1850; fica o Dicionário Histórico da Suíça, que não as mostra
Fonte: pedido do coordenador; hls-dhs-dss.ch/fr/articles/015920, reaberto: quatro imagens (retrato, litografia de geleira, foto de 1860 e uma gravura racista de Types of Mankind, 1854), nenhuma das sete pessoas
- antes: sameAs=['https://en.wikipedia.org/wiki/Louis_Agassiz', 'https://hls-dhs-dss.ch/fr/articles/015920/']
  - depois: sameAs=['https://hls-dhs-dss.ch/fr/articles/015920/']

### agassiz.py: sete pessoas: nomes certos; faltava dizer que Drana era filha de Jack (só Renty e Delia apareciam como família); e “sem roupa” vira “nuas ou seminuas”, que é o que os catálogos dizem
Fonte: AP na WBUR, 12/3/2026 (nomes); Museu Peabody, To Make Their Own Way in the World, 2020, em trechos (os dois pares de pai e filha)
- antes: as retratou sem roupa. Elas não tinham como recusar. Eram Renty e sua filha Delia, Jack, Drana, Alfred
  - depois: as retratou nuas ou seminuas. Elas não tinham como recusar. Eram Renty e sua filha Delia, Jack e sua filha Drana, Alfred
- antes: portrayed them without clothes. They had no way to refuse. They were Renty and his daughter Delia, Jack, Drana, Alfred
  - depois: portrayed them naked or half-naked. They had no way to refuse. They were Renty and his daughter Delia, Jack and his daughter Drana, Alfred
- antes: las retrató sin ropa. No tenían cómo negarse. Eran Renty y su hija Delia, Jack, Drana, Alfred
  - depois: las retrató desnudas o semidesnudas. No tenían cómo negarse. Eran Renty y su hija Delia, Jack y su hija Drana, Alfred
- antes: les représenta sans vêtements. Elles n’avaient aucun moyen de refuser. C’étaient Renty et sa fille Delia, Jack, Drana, Alfred
  - depois: les représenta nues ou à demi nues. Elles n’avaient aucun moyen de refuser. C’étaient Renty et sa fille Delia, Jack et sa fille Drana, Alfred

### agassiz.py: 1863: ele aceitava a igualdade diante da lei, com direitos políticos dados aos poucos, e recusava a igualdade social e a mistura. O texto dizia só “a igualdade”
Fonte: carta a S. G. Howe, em Life, letters, and works of Louis Agassiz, p. 607, reaberta; Dicionário Histórico da Suíça
- antes: Em 1863, Agassiz aceitava o fim da escravidão, mas escrevia contra a igualdade entre negros e brancos.
  - depois: Em 1863, Agassiz aceitava o fim da escravidão e a igualdade perante a lei, mas não que negros e brancos convivessem como iguais nem que se misturassem.
- antes: In 1863 Agassiz accepted the end of slavery, but was writing against equality between Black and white people.
  - depois: In 1863 Agassiz accepted the end of slavery and equality before the law, but not that Black and white people should live as equals or mix.
- antes: En 1863, Agassiz aceptaba el fin de la esclavitud, pero escribía contra la igualdad entre negros y blancos.
  - depois: En 1863, Agassiz aceptaba el fin de la esclavitud y la igualdad ante la ley, pero no que negros y blancos convivieran como iguales ni que se mezclaran.
- antes: En 1863, Agassiz acceptait la fin de l’esclavage, mais il écrivait contre l’égalité entre Noirs et Blancs.
  - depois: En 1863, Agassiz acceptait la fin de l’esclavage et l’égalité devant la loi, mais non que Noirs et Blancs vivent en égaux ni qu’ils se mêlent.

### agassiz.py: indígenas sem nome: o diário dá nome a vários. A frase vale para os estudos, não para o livro da viagem
Fonte: L. e E. Agassiz, A Journey in Brazil, 2ª edição, 1868 (gutenberg.org/files/56171), texto lido no navegador da nuvem, p. 182 (José Antonio Maia e Maria Joanna Maia), 224 (Bruno)
- antes: Quase nenhum aparece pelo nome nos estudos que lemos.
  - depois: O diário dá o nome de alguns, como o pescador José Antonio Maia e sua mulher, Maria Joanna. Nos estudos que lemos, quase nenhum aparece.
- antes: Almost none of them is named in the studies we read.
  - depois: The journal names a few, such as the fisherman José Antonio Maia and his wife, Maria Joanna. In the studies we read, almost none appears.
- antes: Casi ninguno aparece por su nombre en los estudios que leímos.
  - depois: El diario da el nombre de algunos, como el pescador José Antonio Maia y su mujer, Maria Joanna. En los estudios que leímos, casi ninguno aparece.
- antes: Presque aucun n’est nommé dans les études que nous avons lues.
  - depois: Le journal en nomme quelques-uns, comme le pêcheur José Antonio Maia et sa femme, Maria Joanna. Dans les études que nous avons lues, presque aucun n’apparaît.

### agassiz.py: Manaus: James conta que as moças eram três e que duas foram induzidas a se despir, não as três; e Agassiz as persuadia ele mesmo
Fonte: John Monteiro, Mr. Hunnewell’s Black Hands, 2012, que transcreve o diário de William James de 10/11/1865 (mirrorofrace.bc.edu; sem link no site, mostra retratos); confirmado contra o resumo de L. Kury, 2001
- antes: William James viu uma das sessões e contou que três moças foram induzidas a se despir.
  - depois: William James entrou no meio de uma sessão. Contou no diário que Agassiz tentava persuadir três moças, e que duas delas foram induzidas a posar nuas.
- antes: William James watched one of the sessions and wrote that three young women were induced to undress.
  - depois: William James walked in on one of the sessions. He wrote in his diary that Agassiz was coaxing three young women, and that two of them were led to pose naked.
- antes: William James vio una de las sesiones y contó que tres jóvenes fueron inducidas a desvestirse.
  - depois: William James entró en plena sesión. Contó en su diario que Agassiz intentaba persuadir a tres jóvenes, y que dos de ellas fueron inducidas a posar desnudas.
- antes: William James assista à une séance et raconta que trois jeunes femmes furent poussées à se déshabiller.
  - depois: William James entra en pleine séance. Il raconta dans son journal qu’Agassiz cherchait à persuader trois jeunes femmes, et que deux d’entre elles furent amenées à poser nues.

### agassiz.py: Hartt não tinha ido ao Ererê com a expedição (ficou na costa); por isso não “voltou” ao lugar
Fonte: Hartt, Geology and Physical Geography of Brazil, 1870, nota prévia; Hartt, 1874
- antes: voltou a Ererê e viu outra coisa
  - depois: foi a Ererê anos depois e viu outra coisa
- antes: went back to Ererê and saw something else
  - depois: went to Ererê years later and saw something else
- antes: volvió a Ererê y vio otra cosa
  - depois: fue a Ererê años después y vio otra cosa
- antes: retourna à Ererê et y vit autre chose
  - depois: alla à Ererê des années plus tard et y vit autre chose

### agassiz.py: o raciocínio sobre o gelo que mata tudo é dele; o texto dizia como fato
Fonte: Museu de Paleontologia da Universidade da Califórnia e L. Kury, 2001, reabertos
- antes: Agassiz procurava no Brasil restos de gelo. Se uma geleira tivesse chegado aos trópicos, teria matado tudo, e a vida precisaria ser criada de novo. Seria o golpe final em Darwin.
  - depois: Agassiz procurava no Brasil restos de gelo. Pensava que uma geleira nos trópicos teria matado tudo, e que a vida precisaria ser criada de novo. Seria, para ele, o golpe final em Darwin.
- antes: Agassiz was looking for the remains of ice in Brazil. If a glacier had reached the tropics it would have killed everything, and life would have had to be created again. That would be the final blow to Darwin.
  - depois: Agassiz was looking for the remains of ice in Brazil. He thought that a glacier in the tropics would have killed everything, and that life would have had to be created again. To him that would be the final blow to Darwin.
- antes: Agassiz buscaba en Brasil restos de hielo. Si un glaciar hubiera llegado a los trópicos, lo habría matado todo, y la vida habría tenido que crearse de nuevo. Sería el golpe final a Darwin.
  - depois: Agassiz buscaba en Brasil restos de hielo. Pensaba que un glaciar en los trópicos lo habría matado todo, y que la vida habría tenido que crearse de nuevo. Sería, para él, el golpe final a Darwin.
- antes: Agassiz cherchait au Brésil des restes de glace. Si un glacier avait atteint les tropiques, il aurait tout tué, et la vie aurait dû être créée de nouveau. Ce serait le coup de grâce pour Darwin.
  - depois: Agassiz cherchait au Brésil des restes de glace. Il pensait qu’un glacier sous les tropiques aurait tout tué, et que la vie aurait dû être créée de nouveau. Ce serait, à ses yeux, le coup de grâce pour Darwin.

### agassiz.py: 15 meses são da partida de Nova York (1/4/1865) à saída do Rio (2/7/1866), não só no Brasil; e o inglês “of travel for Brazil” não existe
Fonte: L. e E. Agassiz, A Journey in Brazil, 2ª edição, 1868 (gutenberg.org/files/56171), texto lido no navegador da nuvem, p. viii e 494
- antes: L('de viagem pelo Brasil, em 1865 e 1866', 'of travel for Brazil, in 1865 and 1866', 'de viaje por Brasil, en 1865 y 1866', 'de voyage pour le Brésil, en 1865 et 1866')
  - depois: L('de Nova York à despedida do Rio, em 1865 e 1866', 'from New York to the farewell to Rio, in 1865 and 1866', 'de Nueva York a la despedida de Río, en 1865 y 1866', 'de New York aux adieux à Rio, en 1865 et 1866')

### agassiz.py: legado: entra a devolução, em novembro de 2026, de um crânio levado do Rio na própria expedição (fato novo, que o escritor não tinha)
Fonte: The Art Newspaper, 17/11/2026, e Smithsonian Magazine, 19/11/2026, abertas (as duas dizem Walter Hunnewell, expedição de 1865 e 1866, “ruas do Rio”; que era de mulher é hipótese pelo tamanho)
- antes: anunciou que as imagens tinham chegado.
  - depois: anunciou que as imagens tinham chegado. Em novembro, Harvard devolveu ao Brasil um crânio que Walter Hunnewell levou das ruas do Rio, na expedição. Era talvez de uma mulher africana escravizada, e ninguém sabe o nome dela.
- antes: announced that the images had arrived.
  - depois: announced that the images had arrived. In November Harvard returned to Brazil a skull that Walter Hunnewell had taken from the streets of Rio during the expedition. It may have been that of an enslaved African woman, and no one knows her name.
- antes: anunció que las imágenes habían llegado.
  - depois: anunció que las imágenes habían llegado. En noviembre, Harvard devolvió a Brasil un cráneo que Walter Hunnewell se llevó de las calles de Río, en la expedición. Era quizá de una mujer africana esclavizada, y nadie sabe su nombre.
- antes: annonça l’arrivée des images.
  - depois: annonça l’arrivée des images. En novembre, Harvard rendit au Brésil un crâne que Walter Hunnewell avait pris dans les rues de Rio, pendant l’expédition. C’était peut-être celui d’une Africaine réduite en esclavage, et personne ne connaît son nom.

### agassiz.py: Tilo Frey e Rentyhorn: a fonte diz o que ela foi (primeira mulher negra no parlamento suíço); e faltava o desfecho da campanha
Fonte: Swissinfo, 16/6/2019 e 2020 (45888254), a segunda em trechos; Jungfrau Zeitung, 2010, em trechos
- antes: filha de uma camaronesa e pioneira do parlamento do país. O Agassizhorn, montanha dos Alpes de Berna, continua com o nome. Desde 2007, uma campanha pede que passe a se chamar Rentyhorn.
  - depois: filha de uma camaronesa e primeira mulher negra no parlamento do país. O Agassizhorn, montanha dos Alpes de Berna, continua com o nome. Desde 2007, uma campanha pede que passe a se chamar Rentyhorn. Os municípios da montanha recusaram.
- antes: daughter of a Cameroonian mother and a pioneer in the country’s parliament. The Agassizhorn, a mountain in the Bernese Alps, still has its name. Since 2007 a campaign has asked for it to be called Rentyhorn.
  - depois: daughter of a Cameroonian mother and the first Black woman in the country’s parliament. The Agassizhorn, a mountain in the Bernese Alps, still has its name. Since 2007 a campaign has asked for it to be called Rentyhorn. The municipalities around the mountain refused.
- antes: hija de una camerunesa y pionera del parlamento del país. El Agassizhorn, montaña de los Alpes berneses, conserva el nombre. Desde 2007, una campaña pide que pase a llamarse Rentyhorn.
  - depois: hija de una camerunesa y primera mujer negra en el parlamento del país. El Agassizhorn, montaña de los Alpes berneses, conserva el nombre. Desde 2007, una campaña pide que pase a llamarse Rentyhorn. Los municipios de la montaña se negaron.
- antes: fille d’une Camerounaise et pionnière au parlement du pays. L’Agassizhorn, montagne des Alpes bernoises, garde le sien. Depuis 2007, une campagne demande qu’il s’appelle Rentyhorn.
  - depois: fille d’une Camerounaise et première femme noire au parlement du pays. L’Agassizhorn, montagne des Alpes bernoises, garde le sien. Depuis 2007, une campagne demande qu’il s’appelle Rentyhorn. Les communes de la montagne ont refusé.

### agassiz.py: créditos: o autor do retrato no Commons é William Shaw Warren, como já diz o duelo, não Whipple; a licença da litografia está dada; e o texto alternativo da litografia, vista agora, tinha “colorida”: é em tons de cinza e bege
Fonte: commons.wikimedia.org, página do arquivo e dados da API, 28/12/2026; as duas imagens foram vistas
- antes: L('Louis Agassiz, c. 1865, atribuída a John Adams Whipple, a conferir. Domínio público.', 'Louis Agassiz, c. 1865, attributed to John Adams Whipple, to be checked. Public domain.', 'Louis Agassiz, c. 1865, atribuida a John Adams Whipple, por comprobar. Dominio público.', 'Louis Agassiz, v. 1865, attribuée à John Adams Whipple, à vérifier. Domaine public.')
  - depois: L('Louis Agassiz, c. 1865, William Shaw Warren. Domínio público.', 'Louis Agassiz, c. 1865, William Shaw Warren. Public domain.', 'Louis Agassiz, c. 1865, William Shaw Warren. Dominio público.', 'Louis Agassiz, v. 1865, William Shaw Warren. Domaine public.')
- antes: Biblioteca Nacional da Suíça. Licença a conferir.
  - depois: Biblioteca Nacional da Suíça. Domínio público.
- antes: Swiss National Library. Licence to be checked.
  - depois: Swiss National Library. Public domain.
- antes: Biblioteca Nacional de Suiza. Licencia por comprobar.
  - depois: Biblioteca Nacional de Suiza. Dominio público.
- antes: Bibliothèque nationale suisse. Licence à vérifier.
  - depois: Bibliothèque nationale suisse. Domaine public.
- antes: Litografia antiga e colorida de uma geleira entre montanhas dos Alpes suíços
  - depois: Litografia antiga de uma geleira larga que desce entre montanhas nevadas dos Alpes suíços
- antes: Old coloured lithograph of a glacier among mountains in the Swiss Alps
  - depois: Old lithograph of a broad glacier flowing down between snowy mountains in the Swiss Alps
- antes: Litografía antigua en color de un glaciar entre montañas de los Alpes suizos
  - depois: Litografía antigua de un glaciar ancho que baja entre montañas nevadas de los Alpes suizos
- antes: Lithographie ancienne en couleurs d’un glacier entre des montagnes des Alpes suisses
  - depois: Lithographie ancienne d’un large glacier qui descend entre des montagnes enneigées des Alpes suisses

### agassiz.py: fontes: entram as três novas; o livro da viagem lido é a 2ª edição
Fonte: as mesmas acima
- antes: A Journey in Brazil (1868), em partes; L. Kury
  - depois: A Journey in Brazil (2ª edição, 1868), em partes; J. Monteiro, sobre Manaus (2012); L. Kury
- antes: A Journey in Brazil (1868), in part; L. Kury
  - depois: A Journey in Brazil (2nd edition, 1868), in part; J. Monteiro, on Manaus (2012); L. Kury
- antes: A Journey in Brazil (1868), en parte; L. Kury
  - depois: A Journey in Brazil (2.ª edición, 1868), en parte; J. Monteiro, sobre Manaos (2012); L. Kury
- antes: A Journey in Brazil (1868), en partie ; L. Kury
  - depois: A Journey in Brazil (2e édition, 1868), en partie ; J. Monteiro, sur Manaus (2012) ; L. Kury
- antes: Swissinfo; Associated Press, na WBUR (2026).
  - depois: Swissinfo; Associated Press, na WBUR (2026); The Art Newspaper e Smithsonian Magazine (2026).
- antes: Swissinfo; Associated Press, on WBUR (2026).
  - depois: Swissinfo; Associated Press, on WBUR (2026); The Art Newspaper and Smithsonian Magazine (2026).
- antes: Swissinfo; Associated Press, en la WBUR (2026).
  - depois: Swissinfo; Associated Press, en la WBUR (2026); The Art Newspaper y Smithsonian Magazine (2026).
- antes: Swissinfo ; Associated Press, sur WBUR (2026).
  - depois: Swissinfo ; Associated Press, sur WBUR (2026) ; The Art Newspaper et Smithsonian Magazine (2026).

### agassiz.py: comentário do arquivo: a dúvida do ano do livro está resolvida
Fonte: folha de rosto da edição do Gutenberg: registro de 1867, “Second edition”, 1868
- antes: ano da 1ª edição do livro da viagem (1867 ou 1868)
  - depois: livro da viagem: registro de 1867, a edição lida é a 2ª, de 1868

### hartt.py: livro de 1870: Hartt NÃO dava razão a Agassiz sobre a Amazônia. Acreditava num manto de gelo sobre o Brasil, mas escreveu que as argilas e arenitos do Amazonas eram depósitos de mar. Como estava, o perfil contradizia o duelo, que diz que o livro “negava a geleira da Amazônia, mas ainda via sinais de gelo no litoral”
Fonte: Hartt, Geology and Physical Geography of Brazil, 1870 (distantreader.org), texto lido no navegador da nuvem, p. 491 a 493 e 573; resenha de Wallace na Nature, 1870 (S172), reaberta
- antes: Hartt duvidou, depois acreditou, e escreveu um [[livro|' + LV + ']] em que lhe dava razão. Mas voltou a campo e mudou de ideia: não havia sinal de gelo nenhum.
  - depois: No [[livro|' + LV + ']] de 1870, Hartt ainda acreditava que o gelo tinha coberto o Brasil, mas já discordava do mestre sobre a Amazônia. Foi a campo e mudou de ideia de vez: não havia sinal de gelo nenhum.
- antes: Hartt doubted it, then believed it, and wrote a [[book|' + LV + ']] in which he agreed. But he went back into the field and changed his mind: there was no sign of ice at all.
  - depois: In his [[book|' + LV + ']] of 1870 Hartt still believed that ice had covered Brazil, but already disagreed with his teacher about the Amazon. He went into the field and changed his mind for good: there was no sign of ice at all.
- antes: Hartt dudó, después creyó, y escribió un [[libro|' + LV + ']] en el que le daba la razón. Pero volvió al terreno y cambió de idea: no había señal alguna de hielo.
  - depois: En el [[libro|' + LV + ']] de 1870, Hartt todavía creía que el hielo había cubierto Brasil, pero ya discrepaba del maestro sobre la Amazonia. Fue al terreno y cambió de idea del todo: no había señal alguna de hielo.
- antes: Hartt douta, puis y crut, et écrivit un [[livre|' + LV + ']] où il lui donnait raison. Mais il retourna sur le terrain et changea d’avis : il n’y avait aucune trace de glace.
  - depois: Dans son [[livre|' + LV + ']] de 1870, Hartt croyait encore que la glace avait couvert le Brésil, mais il était déjà en désaccord avec le maître sur l’Amazonie. Il alla sur le terrain et changea d’avis pour de bon : il n’y avait aucune trace de glace.
- antes: No livro de 1870, Hartt contou que começou os estudos certo de que Agassiz se enganava, e que o campo o convenceu do contrário. Era cedo. No mesmo ano
  - depois: No livro de 1870, Hartt ficou no meio do caminho. Achava, como Agassiz, que um manto de gelo tinha coberto o Brasil. Mas escreveu, com hesitação, que as argilas e os arenitos do Amazonas vinham do mar, não de uma geleira. No mesmo ano
- antes: In his book of 1870 Hartt told how he began his studies sure that Agassiz was mistaken, and how the field convinced him otherwise. It was too soon. That same year
  - depois: In his book of 1870 Hartt was halfway there. Like Agassiz, he thought that a sheet of ice had covered Brazil. But he wrote, with some hesitation, that the clays and sandstones of the Amazon came from the sea, not from a glacier. That same year
- antes: En el libro de 1870, Hartt contó que empezó sus estudios seguro de que Agassiz se equivocaba, y que el terreno lo convenció de lo contrario. Era pronto. Ese mismo año
  - depois: En el libro de 1870, Hartt se quedó a medio camino. Creía, como Agassiz, que un manto de hielo había cubierto Brasil. Pero escribió, con vacilación, que las arcillas y las areniscas del Amazonas venían del mar, no de un glaciar. Ese mismo año
- antes: Dans son livre de 1870, Hartt raconta qu’il avait commencé ses études certain qu’Agassiz se trompait, et que le terrain l’avait convaincu du contraire. C’était trop tôt. La même année
  - depois: Dans son livre de 1870, Hartt était à mi-chemin. Il pensait, comme Agassiz, qu’une nappe de glace avait couvert le Brésil. Mais il écrivit, avec hésitation, que les argiles et les grès de l’Amazone venaient de la mer, et non d’un glacier. La même année
- antes: Em 1870, ainda apoiava por escrito a ideia da geleira. Em 1874, já a rejeitava.
  - depois: Em 1870, ainda escrevia que o gelo tinha coberto o Brasil, embora discordasse de Agassiz sobre a Amazônia. Em 1874, descartou a origem glacial da serra de Ererê.
- antes: In 1870 he still backed the glacier idea in print. By 1874 he rejected it.
  - depois: In 1870 he still wrote that ice had covered Brazil, though he disagreed with Agassiz about the Amazon. In 1874 he ruled out a glacial origin for the Ererê hills.
- antes: En 1870 todavía apoyaba por escrito la idea del glaciar. En 1874 ya la rechazaba.
  - depois: En 1870 todavía escribía que el hielo había cubierto Brasil, aunque discrepaba de Agassiz sobre la Amazonia. En 1874 descartó el origen glacial de la sierra de Ererê.
- antes: En 1870, il soutenait encore par écrit l’idée du glacier. En 1874, il la rejetait.
  - depois: En 1870, il écrivait encore que la glace avait couvert le Brésil, tout en étant en désaccord avec Agassiz sur l’Amazonie. En 1874, il écarta l’origine glaciaire de la serra d’Ererê.

### hartt.py: o homem do crânio tem nome no livro: Kupara’ck, a Onça. O perfil dizia “o livro não dá o nome”. E o livro conta que os parentes estavam ali, na mesma fazenda
Fonte: Hartt, Geology and Physical Geography of Brazil, 1870 (distantreader.org), texto lido no navegador da nuvem, p. 584 e 585. O leitor do texto digital mostra “Kupara ck”; o sinal do meio some na leitura automática, por isso “Kuparack”
- antes: perto de São Mateus. Não conta ter pedido licença a ninguém.
  - depois: perto de São Mateus. O livro guarda o nome dele: Kuparack, a Onça. Os parentes estavam na mesma fazenda. Hartt não conta ter pedido licença a eles.
- antes: near São Mateus. He does not say that he asked anyone’s leave.
  - depois: near São Mateus. The book keeps the man’s name: Kuparack, the Jaguar. His relatives were on the same estate. Hartt does not say that he asked their leave.
- antes: cerca de São Mateus. No cuenta que pidiera permiso a nadie.
  - depois: cerca de São Mateus. El libro guarda su nombre: Kuparack, el Jaguar. Los parientes estaban en la misma hacienda. Hartt no cuenta que les pidiera permiso.
- antes: près de São Mateus. Il ne dit pas avoir demandé la permission à quiconque.
  - depois: près de São Mateus. Le livre garde son nom : Kuparack, le Jaguar. Ses proches se trouvaient sur le même domaine. Hartt ne dit pas leur avoir demandé la permission.
- antes: Quem era o homem cujo crânio ele levou. O livro não dá o nome.
  - depois: Onde está hoje o crânio de Kuparack. Não achamos notícia de devolução.
- antes: Who the man was whose skull he took. The book gives no name.
  - depois: Where Kuparack’s skull is today. We found no news of its return.
- antes: Quién era el hombre cuyo cráneo se llevó. El libro no da el nombre.
  - depois: Dónde está hoy el cráneo de Kuparack. No hallamos noticia de su devolución.
- antes: Qui était l’homme dont il prit le crâne. Le livre ne donne pas de nom.
  - depois: Où se trouve aujourd’hui le crâne de Kuparack. Nous n’avons trouvé aucune nouvelle d’une restitution.

### hartt.py: o homem das mais de mil mortes: Hartt diz que ele lhe contou, por mão própria ou por ordem; “se gabava” é leitura nossa. E Hartt também os chamou de preguiçosos e de bárbaros, não só de feios
Fonte: Hartt, Geology and Physical Geography of Brazil, 1870 (distantreader.org), texto lido no navegador da nuvem, p. 581, 601 e 602
- antes: um homem que se gabava de mais de mil mortes
  - depois: um homem que lhe contou ter matado, ou mandado matar, mais de mil
- antes: a man who boasted of more than a thousand deaths
  - depois: a man who told him he had killed, or had others kill, more than a thousand
- antes: un hombre que presumía de más de mil muertes
  - depois: un hombre que le contó haber matado, o mandado matar, a más de mil
- antes: un homme qui se vantait de plus de mille morts
  - depois: un homme qui lui dit en avoir tué, ou fait tuer, plus de mille
- antes: Mas também os chamou de feios. E levou
  - depois: Mas também os chamou de feios, preguiçosos e bárbaros. E levou
- antes: But he also called them ugly. And he took
  - depois: But he also called them ugly, lazy and barbarous. And he took
- antes: Pero también los llamó feos. Y llevó
  - depois: Pero también los llamó feos, perezosos y bárbaros. Y llevó
- antes: Mais il les dit laids, aussi. Et il emporta
  - depois: Mais il les dit aussi laids, paresseux et barbares. Et il emporta

### hartt.py: fósseis: quem achou o lugar em 1870 foram três da equipe, T. B. Comstock, Herbert Smith e Phineas Staunton
Fonte: Hartt, Contributions to the Geology of the Lower Amazonas, 1874, p. 209, reaberto
- antes: Achou também o que o mestre dizia não existir: fósseis do mar.
  - depois: A equipe achou também o que o mestre negava: fósseis do mar.
- antes: He also found what his teacher said was not there: fossils from the sea.
  - depois: His team also found what his teacher denied: fossils from the sea.
- antes: Halló también lo que el maestro decía que no existía: fósiles del mar.
  - depois: El equipo halló también lo que el maestro negaba: fósiles del mar.
- antes: Il trouva aussi ce dont le maître niait l’existence : des fossiles marins.
  - depois: L’équipe trouva aussi ce que le maître niait : des fossiles marins.
- antes: Em janeiro de 1874, escreveu que
  - depois: Em janeiro de 1874, Hartt escreveu que
- antes: In January 1874 he wrote that
  - depois: In January 1874 Hartt wrote that
- antes: En enero de 1874 escribió que
  - depois: En enero de 1874, Hartt escribió que
- antes: En janvier 1874, il écrivit que
  - depois: En janvier 1874, Hartt écrivit que
- antes: Achou em Ererê fósseis marinhos do Devoniano.
  - depois: A equipe dele achou em Ererê fósseis marinhos do Devoniano.
- antes: At Ererê he found marine fossils of the Devonian.
  - depois: At Ererê his team found marine fossils of the Devonian.
- antes: Halló en Ererê fósiles marinos del Devónico.
  - depois: Su equipo halló en Ererê fósiles marinos del Devónico.
- antes: Il trouva à Ererê des fossiles marins du Dévonien.
  - depois: Son équipe trouva à Ererê des fossiles marins du Dévonien.

### hartt.py: “voltou à Amazônia e provou”: em 1865 ele não foi à Amazônia, ficou na costa; e “provou” vira “mostrou”
Fonte: Hartt, Geology and Physical Geography of Brazil, 1870 (distantreader.org), texto lido no navegador da nuvem, nota prévia; Hartt, 1874, p. 218 a 221
- antes: Voltou à Amazônia e provou que a geleira de Agassiz não existiu
  - depois: Foi ao Ererê, no Pará, e mostrou que o entulho da geleira de Agassiz era rocha do lugar
- antes: Went back to the Amazon and proved that Agassiz’s glacier never existed
  - depois: Went to Ererê, in Pará, and showed that the debris of Agassiz’s glacier was local rock
- antes: Volvió a la Amazonia y probó que el glaciar de Agassiz no existió
  - depois: Fue a Ererê, en Pará, y mostró que los escombros del glaciar de Agassiz eran roca del lugar
- antes: Retourna en Amazonie et prouva que le glacier d’Agassiz n’avait pas existé
  - depois: Alla à Ererê, dans le Pará, et montra que les débris du glacier d’Agassiz étaient de la roche du lieu

### hartt.py: “nos dias sem pedra para ver”: enfeite sem fonte
Fonte: Amazonian Tortoise Myths, 1875, reaberto
- antes: Nos dias sem pedra para ver, Hartt aprendia a língua geral, de origem tupi.
  - depois: Hartt não olhava só pedras. Aprendeu também a língua geral, de origem tupi.
- antes: On days with no rock to look at, Hartt learned the língua geral, a language of Tupi origin.
  - depois: Hartt did not look only at rocks. He also learned the língua geral, a language of Tupi origin.
- antes: En los días sin piedra que mirar, Hartt aprendía la lengua general, de origen tupí.
  - depois: Hartt no miraba solo piedras. Aprendió también la lengua general, de origen tupí.
- antes: Les jours sans roche à voir, Hartt apprenait la língua geral, d’origine tupi.
  - depois: Hartt ne regardait pas que les roches. Il apprit aussi la língua geral, d’origine tupi.

### hartt.py: fim da comissão: a fonte fala em minas que dessem lucro rápido, não em ouro e carvão; e em tentar recuperar a verba, não em escrever um relatório
Fonte: GSA Today, 2003, reaberta
- antes: O governo queria ouro e carvão, e depressa.
  - depois: O governo queria minas que dessem lucro, e depressa.
- antes: The government wanted gold and coal, and quickly.
  - depois: The government wanted mines that would pay, and quickly.
- antes: El gobierno quería oro y carbón, y deprisa.
  - depois: El gobierno quería minas que dieran ganancia, y deprisa.
- antes: Le gouvernement voulait de l’or et du charbon, et vite.
  - depois: Le gouvernement voulait des mines rentables, et vite.
- antes: Ele escrevia um relatório para salvar o trabalho quando pegou febre amarela.
  - depois: Ele ainda tentava recuperar a verba quando pegou febre amarela.
- antes: He was writing a report to save the work when he caught yellow fever.
  - depois: He was still trying to win the money back when he caught yellow fever.
- antes: Escribía un informe para salvar el trabajo cuando enfermó de fiebre amarilla.
  - depois: Todavía intentaba recuperar los fondos cuando enfermó de fiebre amarilla.
- antes: Il écrivait un rapport pour sauver le travail quand il attrapa la fièvre jaune.
  - depois: Il essayait encore de récupérer les fonds quand il attrapa la fièvre jaune.

### hartt.py: foto 2, vista agora: não são rochas de perto, é um morro com barrancos claros e mato baixo, sem ninguém
Fonte: Commons, arquivo do Getty, 28/12/2026
- antes: Foto antiga de rochas do cabo de Santo Agostinho, em Pernambuco, estudadas pela comissão
  - depois: Foto antiga e amarelada de um morro com barrancos claros e mato baixo, no cabo de Santo Agostinho, em Pernambuco
- antes: Old photograph of rocks at Cape Santo Agostinho, Pernambuco, studied by the commission
  - depois: Old yellowed photograph of a hill with pale eroded banks and low scrub, at Cape Santo Agostinho, Pernambuco
- antes: Foto antigua de rocas del cabo de Santo Agostinho, en Pernambuco, estudiadas por la comisión
  - depois: Foto antigua y amarillenta de un cerro con barrancos claros y matorral bajo, en el cabo de Santo Agostinho, en Pernambuco
- antes: Photo ancienne de roches du cap Santo Agostinho, au Pernambouc, étudiées par la commission
  - depois: Photo ancienne et jaunie d’une colline aux talus clairs et aux broussailles basses, au cap Santo Agostinho, au Pernambouc
- antes: Gravura antiga com o retrato de Charles Frederick Hartt
  - depois: Gravura antiga de Charles Frederick Hartt, de barba cheia, paletó e gravata
- antes: Old engraving with a portrait of Charles Frederick Hartt
  - depois: Old engraving of Charles Frederick Hartt, with a full beard, jacket and tie
- antes: Grabado antiguo con el retrato de Charles Frederick Hartt
  - depois: Grabado antiguo de Charles Frederick Hartt, con barba poblada, chaqueta y corbata
- antes: Gravure ancienne avec le portrait de Charles Frederick Hartt
  - depois: Gravure ancienne de Charles Frederick Hartt, barbe fournie, veste et cravate

### hartt.py: comentário do arquivo
Fonte: a mesma acima
- antes: Cuidado: ele levou o crânio de um Botocudo. Está contado.
  - depois: Cuidado: ele levou o crânio de um Botocudo, Kuparack (o livro escreve Kupara’ck, a Onça, p. 585). Está contado.

### muller.py: a frase sobre a beleza é sobre os indígenas da região, dos primeiros meses na colônia; a fonte não a liga a uma carta de 1853. O texto não dizia de quem ele falava. E a nota do aluno negro não tem ano: sai “anos depois”
Fonte: Roquette-Pinto, Glória sem rumor, 1929 (digital.bbm.usp.br/handle/bbm/7431), reaberto, nota 12 (“Mais bellos do que muitos brasileiros e ainda muito mais do que os negros”) e nota 20
- antes: Em 1853, comparou a beleza de indígenas, brasileiros e negros numa frase que rebaixava os negros. Anos depois, como professor, contou
  - depois: Nos primeiros meses na colônia, achou os indígenas da região mais bonitos que muitos brasileiros, e muito mais que os negros. O elogio a uns rebaixava os outros. Como professor, porém, contou
- antes: In 1853 he compared the beauty of Indigenous people, Brazilians and Black people in a sentence that belittled Black people. Years later, as a teacher, he reported
  - depois: In his first months in the colony he found the Indigenous people of the region better-looking than many Brazilians, and far more so than Black people. The praise of some belittled the others. As a teacher, though, he reported
- antes: En 1853 comparó la belleza de indígenas, brasileños y negros en una frase que rebajaba a los negros. Años después, como profesor, contó
  - depois: En sus primeros meses en la colonia, los indígenas de la región le parecieron más bellos que muchos brasileños, y mucho más que los negros. El elogio a unos rebajaba a los otros. Como profesor, en cambio, contó
- antes: En 1853, il compara la beauté des Autochtones, des Brésiliens et des Noirs dans une phrase qui rabaissait les Noirs. Des années plus tard, devenu professeur, il raconta
  - depois: Dans ses premiers mois à la colonie, il trouva les Autochtones de la région plus beaux que bien des Brésiliens, et bien plus que les Noirs. L’éloge des uns rabaissait les autres. Comme professeur, en revanche, il raconta

### muller.py: voz da região: Cuvei tem nome inteiro e falou a um pesquisador do próprio povo, Jair Crendo. O francês dizia “tinha um povo”, não “tinha dono”
Fonte: Jair Crendo, O Espaço Tradicional Xokleng/Laklãnõ, UFSC, 2015 (licenciaturaindigena.paginas.ufsc.br), aberto agora; G. Fontoura, Siwô, reaberta; Buba e Paula, 2016, reaberto (governo, colonos e companhias pagavam)
- antes: O ancião Cuvei, da Terra Indígena Ibirama, resumiu: foram empurrados pelo branco para um buraco de pedra.
  - depois: O ancião Cuvei Weitscha contou a Jair Crendo, pesquisador do mesmo povo, que o lugar do povo não era onde ele vive hoje: o branco o empurrou para um buraco de pedra.
- antes: The elder Cuvei, of the Ibirama Indigenous Land, put it briefly: they were pushed by the white man into a hole of rock.
  - depois: The elder Cuvei Weitscha told Jair Crendo, a researcher of the same people, that where they live today was not their place: the white man pushed them into a hole of rock.
- antes: El anciano Cuvei, de la Tierra Indígena Ibirama, lo resumió: el blanco los empujó a un hoyo de piedra.
  - depois: El anciano Cuvei Weitscha contó a Jair Crendo, investigador del mismo pueblo, que el lugar del pueblo no era donde vive hoy: el blanco lo empujó a un hoyo de piedra.
- antes: L’ancien Cuvei, de la Terre indigène Ibirama, l’a résumé : le Blanc les a poussés dans un trou de pierre.
  - depois: L’ancien Cuvei Weitscha a raconté à Jair Crendo, chercheur du même peuple, que leur place n’était pas là où ils vivent aujourd’hui : le Blanc les a poussés dans un trou de pierre.
- antes: Cette terre avait un peuple : les Laklãnõ, appelés Xokleng.
  - depois: Cette terre appartenait à un peuple : les Laklãnõ, appelés Xokleng.
- antes: Rio acima, os Laklãnõ seguem na Terra Indígena Ibirama Laklãnõ e na luta pelo território.
  - depois: Rio acima, os Laklãnõ seguem na Terra Indígena Ibirama Laklãnõ e na luta pelo território. Walderes Coctá Priprá, historiadora do povo, fala de uma história “de dor e massacre”, com conflitos que continuam.
- antes: Upriver, the Laklãnõ live on in the Ibirama Laklãnõ Indigenous Land and in the fight for their territory.
  - depois: Upriver, the Laklãnõ live on in the Ibirama Laklãnõ Indigenous Land and in the fight for their territory. Walderes Coctá Priprá, a historian of that people, speaks of a history “of pain and massacre”, with conflicts that go on.
- antes: Río arriba, los Laklãnõ siguen en la Tierra Indígena Ibirama Laklãnõ y en la lucha por su territorio.
  - depois: Río arriba, los Laklãnõ siguen en la Tierra Indígena Ibirama Laklãnõ y en la lucha por su territorio. Walderes Coctá Priprá, historiadora de ese pueblo, habla de una historia “de dolor y masacre”, con conflictos que continúan.
- antes: En amont, les Laklãnõ vivent toujours sur la Terre indigène Ibirama Laklãnõ et luttent pour leur territoire.
  - depois: En amont, les Laklãnõ vivent toujours sur la Terre indigène Ibirama Laklãnõ et luttent pour leur territoire. Walderes Coctá Priprá, historienne de ce peuple, parle d’une histoire « de douleur et de massacre », avec des conflits qui continuent.

### muller.py: “príncipe dos observadores” não está em carta conhecida: quem conta é Ernst Krause
Fonte: Hartfelder, Genetics and Molecular Biology, 2018 (PMC6136371), reaberto
- antes: Os dois nunca se viram. Darwin o chamou de príncipe dos observadores.
  - depois: Os dois nunca se viram. Segundo o biógrafo Ernst Krause, Darwin o chamou de príncipe dos observadores.
- antes: The two never met. Darwin called him the prince of observers.
  - depois: The two never met. According to the biographer Ernst Krause, Darwin called him the prince of observers.
- antes: Nunca se vieron. Darwin lo llamó príncipe de los observadores.
  - depois: Nunca se vieron. Según el biógrafo Ernst Krause, Darwin lo llamó príncipe de los observadores.
- antes: Ils ne se virent jamais. Darwin l’appela le prince des observateurs.
  - depois: Ils ne se virent jamais. Selon le biographe Ernst Krause, Darwin l’appela le prince des observateurs.

### muller.py: enchente: Darwin se ofereceu para ajudar a repor o que se perdeu; a carta não fala em soma de dinheiro
Fonte: Darwin Correspondence Project, DCP-LETT-12996, 9/1/1881, reaberta
- antes: Darwin ofereceu dinheiro para repor livros e instrumentos.
  - depois: Darwin ofereceu ajuda para repor o que se perdesse.
- antes: Darwin offered money to replace books and instruments.
  - depois: Darwin offered to help replace whatever was lost.
- antes: Darwin ofreció dinero para reponer libros e instrumentos.
  - depois: Darwin ofreció ayuda para reponer lo que se perdiera.
- antes: Darwin offrit de l’argent pour remplacer livres et instruments.
  - depois: Darwin offrit son aide pour remplacer ce qui serait perdu.

### muller.py: caminhada de 1868: o alfaiate tinha pousada; e o original fala em Wechselfieber, febre intermitente, em famílias de um lugar, não em lugares cheios de gente com malária (o nome da doença é conclusão nossa)
Fonte: F. Müller, Flora, 1869 (zobodat.at), reaberto
- antes: Dormiu em vendas, numa casa de alfaiate, na pousada de um italiano.
  - depois: Dormiu em vendas, na pousada de um alfaiate alemão, na de um italiano.
- antes: He slept in country stores, at a tailor’s house, at an Italian’s inn.
  - depois: He slept in country stores, at a German tailor’s inn, at an Italian’s.
- antes: Durmió en ventas, en casa de un sastre, en la posada de un italiano.
  - depois: Durmió en ventas, en la posada de un sastre alemán, en la de un italiano.
- antes: Il dormit dans des épiceries de campagne, chez un tailleur, à l’auberge d’un Italien.
  - depois: Il dormit dans des épiceries de campagne, à l’auberge d’un tailleur allemand, à celle d’un Italien.
- antes: pássaros que levam sementes, lugares cheios de gente com malária.
  - depois: pássaros que levam sementes, famílias inteiras com febre.
- antes: birds that carry seeds, places full of people with malaria.
  - depois: birds that carry seeds, whole families with fever.
- antes: pájaros que llevan semillas, lugares llenos de gente con malaria.
  - depois: pájaros que llevan semillas, familias enteras con fiebre.
- antes: des oiseaux qui portent les graines, des lieux où beaucoup de gens avaient le paludisme.
  - depois: des oiseaux qui portent les graines, des familles entières prises de fièvre.

### muller.py: 264: são 263 artigos mais o livro, na conta de Hartfelder; o cartão somava o livro duas vezes
Fonte: Hartfelder, 2018, reaberto; Souza e Kamensky, 2016 (“mais de 264 artigos”)
- antes: L('trabalhos científicos e um só livro', 'scientific papers and a single book', 'trabajos científicos y un solo libro', 'travaux scientifiques et un seul livre')
  - depois: L('trabalhos científicos, contando o único livro', 'scientific works, counting his only book', 'trabajos científicos, contando su único libro', 'travaux scientifiques, en comptant son seul livre')

### muller.py: descalço: Roquette-Pinto desmente que ele tenha virado mendigo e chama a roupa simples de uniforme de sábio e operário; não diz “por gosto”
Fonte: Roquette-Pinto, Glória sem rumor, 1929 (digital.bbm.usp.br/handle/bbm/7431), reaberto
- antes: Que tenha acabado a vida descalço por miséria. Roquette-Pinto já desmentia isso em 1929: ele andava assim por gosto.
  - depois: Que tenha acabado a vida como mendigo. Roquette-Pinto já desmentia isso em 1929: os pés descalços e a camisa solta eram o traje de trabalho dele.
- antes: That he ended his life barefoot out of poverty. Roquette-Pinto was already denying it in 1929: he went about that way by choice.
  - depois: That he ended his life as a beggar. Roquette-Pinto was already denying it in 1929: the bare feet and the loose shirt were his working clothes.
- antes: Que terminara la vida descalzo por miseria. Roquette-Pinto ya lo desmentía en 1929: andaba así por gusto.
  - depois: Que terminara la vida como mendigo. Roquette-Pinto ya lo desmentía en 1929: los pies descalzos y la camisa suelta eran su ropa de trabajo.
- antes: Qu’il ait fini sa vie pieds nus par misère. Roquette-Pinto le démentait déjà en 1929 : il allait ainsi par goût.
  - depois: Qu’il ait fini sa vie en mendiant. Roquette-Pinto le démentait déjà en 1929 : les pieds nus et la chemise ample étaient sa tenue de travail.

### muller.py: foto 2 trocada: em vez da serra do Itajaí (paisagem escolhida pelo nome), Fritz Müller na mata, com cajado, fotografado por Alfred Möller em 1891. Autor, ano e licença conhecidos, e combina com a seção da caminhada
Fonte: commons.wikimedia.org, dados da API, 28/12/2026; as imagens foram vistas: `Fritz Müller 1891.jpg`, 1408 x 2008, Alfred Möller (1860 a 1922), domínio público
- antes: sec='serra-do-itajai'
  - depois: sec='fritz-muller-na-mata-1891'
- antes: L('Morros cobertos de mata na serra do Itajaí, em Santa Catarina', 'Forest-covered hills in the Serra do Itajaí, Santa Catarina', 'Cerros cubiertos de selva en la sierra del Itajaí, en Santa Catarina', 'Collines couvertes de forêt dans la serra do Itajaí, dans le Santa Catarina')
  - depois: L('Foto antiga de Fritz Müller idoso, de barba branca, gorro e cajado, apoiado numa cerca de troncos no meio da mata', 'Old photograph of an elderly Fritz Müller, with white beard, cap and staff, leaning on a log fence in the forest', 'Foto antigua de Fritz Müller anciano, con barba blanca, gorro y bastón, apoyado en una cerca de troncos en medio de la selva', 'Photo ancienne de Fritz Müller âgé, barbe blanche, bonnet et bâton, appuyé à une clôture de troncs en pleine forêt')
- antes: L('A mata da serra do Itajaí, perto de Blumenau, hoje parque nacional. É a história natural que Müller estudou. Via Wikimedia Commons.', 'The forest of the Serra do Itajaí, near Blumenau, now a national park. This is the natural history that Müller studied. Via Wikimedia Commons.', 'La selva de la sierra del Itajaí, cerca de Blumenau, hoy parque nacional. Es la historia natural que estudió Müller. Vía Wikimedia Commons.', 'La forêt de la serra do Itajaí, près de Blumenau, aujourd’hui parc national. C’est l’histoire naturelle qu’étudia Müller. Via Wikimedia Commons.')
  - depois: L('Fritz Müller na mata, em 1891, com o cajado das caminhadas. Foto de Alfred Möller. Domínio público, via Wikimedia Commons.', 'Fritz Müller in the forest in 1891, with his walking staff. Photograph by Alfred Möller. Public domain, via Wikimedia Commons.', 'Fritz Müller en la selva, en 1891, con el bastón de sus caminatas. Foto de Alfred Möller. Dominio público, vía Wikimedia Commons.', 'Fritz Müller en forêt, en 1891, avec son bâton de marche. Photo d’Alfred Möller. Domaine public, via Wikimedia Commons.')
- antes: L('Serra do Itajaí, autor e licença a conferir.', 'Serra do Itajaí, author and licence to be checked.', 'Sierra del Itajaí, autor y licencia por comprobar.', 'Serra do Itajaí, auteur et licence à vérifier.'), arquivo='Parque Nacional da Serra do Itajaí.jpg'
  - depois: L('Fritz Müller na mata, 1891, Alfred Möller. Domínio público.', 'Fritz Müller in the forest, 1891, Alfred Möller. Public domain.', 'Fritz Müller en la selva, 1891, Alfred Möller. Dominio público.', 'Fritz Müller en forêt, 1891, Alfred Möller. Domaine public.'), arquivo='Fritz Müller 1891.jpg'

### muller.py: foto principal trocada: “1892” no nome do arquivo é o ano do mandato dele como prefeito de Blumenau (27 dias), não a data da imagem, que ninguém informa. Entra o retrato de 1877, que é o do duelo e tem origem conhecida (livro de Alfred Möller)
Fonte: commons.wikimedia.org, dados da API, 28/12/2026; as imagens foram vistas: `Fritz Müller.jpg`, 1199 x 1718, 1877, domínio público
- antes: main='fritz-muller-1892'
  - depois: main='fritz-muller-1877'
- antes: L('Retrato antigo de Fritz Müller já idoso', 'Old portrait of Fritz Müller as an elderly man', 'Retrato antiguo de Fritz Müller ya anciano', 'Portrait ancien de Fritz Müller âgé')
  - depois: L('Retrato antigo de Fritz Müller, calvo, de barba comprida, paletó escuro e gravata-borboleta', 'Old portrait of Fritz Müller, bald, with a long beard, dark jacket and bow tie', 'Retrato antiguo de Fritz Müller, calvo, con barba larga, chaqueta oscura y pajarita', 'Portrait ancien de Fritz Müller, chauve, longue barbe, veste sombre et nœud papillon')
- antes: L('Fritz Müller em 1892, perto dos 70 anos. Via Wikimedia Commons.', 'Fritz Müller in 1892, around the age of 70. Via Wikimedia Commons.', 'Fritz Müller en 1892, cerca de los 70 años. Vía Wikimedia Commons.', 'Fritz Müller en 1892, vers l’âge de 70 ans. Via Wikimedia Commons.')
  - depois: L('Fritz Müller em 1877, quando já era naturalista viajante do Museu Nacional. Domínio público, via Wikimedia Commons.', 'Fritz Müller in 1877, by then travelling naturalist of the National Museum. Public domain, via Wikimedia Commons.', 'Fritz Müller en 1877, cuando ya era naturalista viajero del Museo Nacional. Dominio público, vía Wikimedia Commons.', 'Fritz Müller en 1877, déjà naturaliste voyageur du Musée national. Domaine public, via Wikimedia Commons.')
- antes: L('Fritz Müller, 1892, autor a conferir. Domínio público, a conferir.', 'Fritz Müller, 1892, author to be checked. Public domain, to be checked.', 'Fritz Müller, 1892, autor por comprobar. Dominio público, por comprobar.', 'Fritz Müller, 1892, auteur à vérifier. Domaine public, à vérifier.'), arquivo='Dr. Fritz Müller 1892.jpg'
  - depois: L('Fritz Müller, 1877, autor não identificado. Domínio público.', 'Fritz Müller, 1877, author not identified. Public domain.', 'Fritz Müller, 1877, autor no identificado. Dominio público.', 'Fritz Müller, 1877, auteur non identifié. Domaine public.'), arquivo='Fritz Müller.jpg'

### muller.py: fontes: entram as vozes do próprio povo
Fonte: as mesmas acima
- antes: revista Siwô, com falas de anciãos.
  - depois: revista Siwô, com falas de anciãos, J. Crendo, UFSC (2015), e Instituto Humanitas Unisinos (2024).
- antes: Siwô journal, with the words of elders.
  - depois: Siwô journal, with the words of elders, J. Crendo, UFSC (2015), and Instituto Humanitas Unisinos (2024).
- antes: revista Siwô, con palabras de ancianos.
  - depois: revista Siwô, con palabras de ancianos, J. Crendo, UFSC (2015), e Instituto Humanitas Unisinos (2024).
- antes: revue Siwô, avec des paroles d’anciens.
  - depois: revue Siwô, avec des paroles d’anciens, J. Crendo, UFSC (2015), et Instituto Humanitas Unisinos (2024).

### chagas.py: rio Negro: a palavra “escravidão” é dos historiadores que leram o relatório, não de Chagas. O que é dele: a “mais extrema indolência” e a impressão do “fim da raça”. “Repetiu o preconceito do patrão” era leitura nossa
Fonte: J. Schweickardt e N. Lima, 2007 (redalyc.org/pdf/3861/386138030002.pdf), reaberto (p. 106 a 109 e 114 do relatório, citadas ali); 23 povos: Foirn, carta de 21/8/2019, e ISA, em trechos
- antes: Escreveu que aquilo se podia chamar de escravidão. No mesmo relatório, chamou os indígenas de indolentes e previu o fim deles. Denunciou o patrão e repetiu o preconceito dele. Hoje os povos do rio Negro seguem lá.
  - depois: Historiadores que leram o relatório veem ali uma forma de escravidão. No mesmo texto, Chagas chamou os indígenas de indolentes e disse ter a impressão de assistir ao fim de uma raça. Denunciou a miséria e repetiu o preconceito. O fim não veio: hoje vivem na região 23 povos indígenas.
- antes: He wrote that it could be called slavery. In the same report he called the Indigenous people indolent and foretold their end. He denounced the boss and repeated the boss’s prejudice. Today the peoples of the Rio Negro are still there.
  - depois: Historians who have read the report see in it a form of slavery. In the same text Chagas called the Indigenous people indolent and said he had the impression of watching the end of a race. He denounced the misery and repeated the prejudice. The end did not come: today 23 Indigenous peoples live in the region.
- antes: Escribió que aquello se podía llamar esclavitud. En el mismo informe llamó indolentes a los indígenas y predijo su fin. Denunció al patrón y repitió su prejuicio. Hoy los pueblos del río Negro siguen allí.
  - depois: Historiadores que leyeron el informe ven allí una forma de esclavitud. En el mismo texto, Chagas llamó indolentes a los indígenas y dijo tener la impresión de asistir al fin de una raza. Denunció la miseria y repitió el prejuicio. El fin no llegó: hoy viven en la región 23 pueblos indígenas.
- antes: Il écrivit que cela pouvait s’appeler de l’esclavage. Dans le même rapport, il traita les Autochtones d’indolents et prédit leur fin. Il dénonça le patron et répéta son préjugé. Aujourd’hui, les peuples du rio Negro sont toujours là.
  - depois: Des historiens qui ont lu le rapport y voient une forme d’esclavage. Dans le même texte, Chagas traita les Autochtones d’indolents et dit avoir l’impression d’assister à la fin d’une race. Il dénonça la misère et répéta le préjugé. La fin n’est pas venue : aujourd’hui, 23 peuples autochtones vivent dans la région.

### chagas.py: Euclides da Cunha percorreu o Purus, não a região toda
Fonte: perfil /explorers/euclides-da-cunha (botão “no Alto Purus”)
- antes: Era a região que [[Euclides da Cunha|/explorers/euclides-da-cunha]] tinha percorrido poucos anos antes.
  - depois: O Purus era o rio que [[Euclides da Cunha|/explorers/euclides-da-cunha]] tinha percorrido poucos anos antes.
- antes: It was the region that [[Euclides da Cunha|/explorers/euclides-da-cunha]] had travelled a few years earlier.
  - depois: The Purus was the river that [[Euclides da Cunha|/explorers/euclides-da-cunha]] had travelled a few years earlier.
- antes: Era la región que [[Euclides da Cunha|/explorers/euclides-da-cunha]] había recorrido pocos años antes.
  - depois: El Purus era el río que [[Euclides da Cunha|/explorers/euclides-da-cunha]] había recorrido pocos años antes.
- antes: C’était la région qu’[[Euclides da Cunha|/explorers/euclides-da-cunha]] avait parcourue quelques années plus tôt.
  - depois: Le Purus était le fleuve qu’[[Euclides da Cunha|/explorers/euclides-da-cunha]] avait parcouru quelques années plus tôt.

### chagas.py: bócio: Chagas não dizia que o inseto causava o bócio, e sim que o bócio era sinal da doença; e Kraus não mostrou “regiões com o inseto e sem bócio”: achou insetos infectados e gente com papo, mas nenhum doente
Fonte: S. Kropf, Manguinhos, 2009 (scielo.br, spypkKQSy4JBGMv5RdRqXNj), reaberto; Portal da Doença de Chagas, Fiocruz, página “knowledge”, reaberta
- antes: e concluiu, em 1910, que um causava o outro. Era a marca da nova doença, dizia.
  - depois: e concluiu, em 1910, que o papo era sinal da nova doença.
- antes: and concluded, in 1910, that one caused the other. It was the mark of the new disease, he said.
  - depois: and concluded, in 1910, that goitre was a sign of the new disease.
- antes: y concluyó, en 1910, que una cosa causaba la otra. Era la marca de la nueva enfermedad, decía.
  - depois: y concluyó, en 1910, que el bocio era señal de la nueva enfermedad.
- antes: et conclut, en 1910, que l’une causait l’autre. C’était la marque de la nouvelle maladie, disait-il.
  - depois: et conclut, en 1910, que le goitre était un signe de la nouvelle maladie.
- antes: Rudolf Kraus, na Argentina, mostrou em 1915 e 1916 regiões com o inseto e sem bócio. Em 1919, Henrique Aragão, colega de Chagas, disse o mesmo no Rio.
  - depois: Em 1915 e 1916, Rudolf Kraus achou na Argentina o inseto infectado e gente com papo, mas nenhum caso da doença. Para ele, aquele papo era igual ao da Europa. Em 1919, no Rio, Henrique Aragão, colega de Chagas, também rejeitou a ideia.
- antes: In 1915 and 1916 Rudolf Kraus, in Argentina, showed regions with the insect and without goitre. In 1919 Henrique Aragão, a colleague of Chagas, said the same in Rio.
  - depois: In 1915 and 1916 Rudolf Kraus found in Argentina the infected insect and people with goitre, but no case of the disease. To him that goitre was the same as Europe’s. In Rio in 1919 Henrique Aragão, a colleague of Chagas, rejected the idea too.
- antes: Rudolf Kraus, en Argentina, mostró en 1915 y 1916 regiones con el insecto y sin bocio. En 1919, Henrique Aragão, colega de Chagas, dijo lo mismo en Río.
  - depois: En 1915 y 1916, Rudolf Kraus halló en Argentina el insecto infectado y gente con bocio, pero ningún caso de la enfermedad. Para él, aquel bocio era igual al de Europa. En 1919, en Río, Henrique Aragão, colega de Chagas, también rechazó la idea.
- antes: En 1915 et 1916, Rudolf Kraus, en Argentine, montra des régions avec l’insecte et sans goitre. En 1919, Henrique Aragão, collègue de Chagas, dit de même à Rio.
  - depois: En 1915 et 1916, Rudolf Kraus trouva en Argentine l’insecte infecté et des gens goitreux, mais aucun cas de la maladie. Pour lui, ce goitre était le même qu’en Europe. En 1919, à Rio, Henrique Aragão, collègue de Chagas, rejeta lui aussi l’idée.

### chagas.py: Berenice: a Fiocruz diz que não há sinal de que a doença a tenha matado, não que a causa foi outra; e a dúvida 1981 ou 1988 passa a constar na página. 1981 tem duas fontes ligadas a quem a acompanhou (Fiocruz e centro de memória da UFMG); 1988 vem de uma entrevista só, de memória
Fonte: Portal da Doença de Chagas, “a descoberta” (1907-1981), reaberto; Boletim 15 do Cememor/UFMG, 2019, em trechos; entrevista com Wilson de Oliveira Júnior, reaberta
- antes: Morreu em 1981, já idosa, de outra causa.
  - depois: Morreu em 1981, já idosa, sem sinal de que fosse por causa da doença.
- antes: She died in 1981, an old woman, of another cause.
  - depois: She died in 1981, an old woman, with no sign that the disease was the cause.
- antes: Murió en 1981, ya anciana, por otra causa.
  - depois: Murió en 1981, ya anciana, sin señal de que fuera por la enfermedad.
- antes: Elle mourut en 1981, âgée, d’une autre cause.
  - depois: Elle mourut en 1981, âgée, sans signe que la maladie en fût la cause.
- antes: 'O que Berenice e a família pensaram de tudo isso em 1909.
  - depois: 'O ano em que Berenice morreu. A Fiocruz e a Universidade Federal de Minas Gerais dizem 1981; uma entrevista fala em 1988.', 'O que Berenice e a família pensaram de tudo isso em 1909.
- antes: 'What Berenice and her family thought of all this in 1909.
  - depois: 'The year Berenice died. Fiocruz and the Federal University of Minas Gerais say 1981; one interview says 1988.', 'What Berenice and her family thought of all this in 1909.
- antes: 'Qué pensaron Berenice y su familia de todo esto en 1909.
  - depois: 'El año en que murió Berenice. La Fiocruz y la Universidad Federal de Minas Gerais dicen 1981; una entrevista habla de 1988.', 'Qué pensaron Berenice y su familia de todo esto en 1909.
- antes: 'Ce que Berenice et sa famille pensèrent de tout cela en 1909.
  - depois: 'L’année de la mort de Berenice. La Fiocruz et l’université fédérale du Minas Gerais disent 1981 ; un entretien parle de 1988.', 'Ce que Berenice et sa famille pensèrent de tout cela en 1909.

### chagas.py: nascimento: 1879 fica (é o da página de formação da Fiocruz, das bibliotecas e da maioria), mas 1878 não é de “algumas” fontes: é o que os historiadores da Fiocruz usam em vários trabalhos. Por isso sai a idade na morte, que dependeria do ano (55 ou 56)
Fonte: Portal da Fiocruz, formação (1879); Kropf, 2000 e 2009, Fiocruz/Oswaldo Cruz e Museu da Vida (1878); Pesquisa FAPESP (morreu aos 56). Não achamos certidão nem batismo
- antes: A maioria das fontes diz 1879; algumas, até da Fiocruz, dizem 1878.
  - depois: A maioria das fontes diz 1879, o ano que usamos. Vários trabalhos de historiadores da Fiocruz dizem 1878.
- antes: Most sources say 1879; some, even from Fiocruz, say 1878.
  - depois: Most sources say 1879, the year we use. Several works by Fiocruz historians say 1878.
- antes: La mayoría de las fuentes dice 1879; algunas, incluso de la Fiocruz, dicen 1878.
  - depois: La mayoría de las fuentes dice 1879, el año que usamos. Varios trabajos de historiadores de la Fiocruz dicen 1878.
- antes: La plupart des sources disent 1879 ; certaines, même de la Fiocruz, disent 1878.
  - depois: La plupart des sources disent 1879, l’année que nous retenons. Plusieurs travaux d’historiens de la Fiocruz disent 1878.
- antes: morreu de repente em 1934, aos 55 anos, com a dúvida no ar.
  - depois: morreu de repente em 1934, com a dúvida no ar.
- antes: died suddenly in 1934, aged 55, with the doubt
  - depois: died suddenly in 1934, with the doubt
- antes: murió de repente en 1934, a los 55 años, con la duda
  - depois: murió de repente en 1934, con la duda
- antes: mourut subitement en 1934, à 55 ans, le doute
  - depois: mourut subitement en 1934, le doute
- antes: L('Morre no Rio, aos 55 anos.', 'Dies in Rio, aged 55.', 'Muere en Río, a los 55 años.', 'Meurt à Rio, à 55 ans.')
  - depois: L('Morre no Rio, em 8 de novembro.', 'Dies in Rio on 8 November.', 'Muere en Río, el 8 de noviembre.', 'Meurt à Rio, le 8 novembre.')

### chagas.py: Academia: Peixoto ironizou uma “doença rara e desconhecida”; que falar dela manchava o país foi dito por outros (Figueiredo de Vasconcellos, 1919). O convite de 6/12/1923 foi um desafio a Peixoto para ir com ele, e um pedido a Miguel Couto, presidente da Academia
Fonte: S. Kropf, Manguinhos, 2009 (scielo.br, spypkKQSy4JBGMv5RdRqXNj), reaberto
- antes: o médico Afrânio Peixoto fez piada da doença. Era coisa rara, de Lassance, dizia, e falar tanto dela envergonhava o Brasil.
  - depois: o médico Afrânio Peixoto ironizou a descoberta: alguém teria inventado uma doença rara, que ninguém conhecia. Outros temiam que falar tanto dela afastasse os imigrantes do Brasil.
- antes: the doctor Afrânio Peixoto made a joke of the disease. It was a rare thing from Lassance, he said, and to talk so much about it shamed Brazil.
  - depois: the doctor Afrânio Peixoto mocked the discovery: someone, he hinted, had invented a rare disease that nobody knew. Others feared that so much talk of it would keep immigrants away from Brazil.
- antes: el médico Afrânio Peixoto se burló de la enfermedad. Era cosa rara, de Lassance, decía, y hablar tanto de ella avergonzaba a Brasil.
  - depois: el médico Afrânio Peixoto ironizó sobre el descubrimiento: alguien habría inventado una enfermedad rara, que nadie conocía. Otros temían que hablar tanto de ella alejara de Brasil a los inmigrantes.
- antes: le médecin Afrânio Peixoto tourna la maladie en plaisanterie. C’était une chose rare, de Lassance, disait-il, et tant en parler faisait honte au Brésil.
  - depois: le médecin Afrânio Peixoto ironisa sur la découverte : on aurait inventé une maladie rare, que personne ne connaissait. D’autres craignaient qu’à tant en parler on n’éloigne du Brésil les immigrants.
- antes: ele fez um convite: que Peixoto e os colegas viajassem ao interior de Minas e vissem. Em 1910, médicos da Academia tinham ido. Dessa vez, ninguém foi.
  - depois: ele desafiou Peixoto a viajar com ele ao interior de Minas e ver os doentes. Pediu a Miguel Couto, presidente da Academia, que fosse junto. Em 1910, médicos da Academia tinham ido. Dessa vez, ela não foi.
- antes: he made an invitation: let Peixoto and his colleagues travel to the interior of Minas and see. In 1910 doctors from the Academy had gone. This time no one did.
  - depois: he challenged Peixoto to travel with him to the interior of Minas and see the patients. He asked Miguel Couto, president of the Academy, to come too. In 1910 doctors from the Academy had gone. This time it did not go.
- antes: hizo una invitación: que Peixoto y sus colegas viajaran al interior de Minas y vieran. En 1910, médicos de la Academia habían ido. Esa vez no fue nadie.
  - depois: desafió a Peixoto a viajar con él al interior de Minas y ver a los enfermos. Pidió a Miguel Couto, presidente de la Academia, que los acompañara. En 1910, médicos de la Academia habían ido. Esa vez, la Academia no fue.
- antes: il lança une invitation : que Peixoto et ses confrères aillent voir dans l’intérieur du Minas. En 1910, des médecins de l’Académie y étaient allés. Cette fois, personne ne vint.
  - depois: il mit Peixoto au défi de voyager avec lui dans l’intérieur du Minas et de voir les malades. Il pria Miguel Couto, président de l’Académie, de les accompagner. En 1910, des médecins de l’Académie y étaient allés. Cette fois, elle ne vint pas.
- antes: L('O convite que ninguém aceitou', 'The invitation no one took up', 'La invitación que nadie aceptó', 'L’invitation que personne n’accepta')
  - depois: L('O convite que a Academia não aceitou', 'The invitation the Academy did not take up', 'La invitación que la Academia no aceptó', 'L’invitation que l’Académie n’accepta pas')
- antes: A Academia não aceitou o convite de 1923 para ir a Lassance.
  - depois: A Academia não aceitou o convite de 1923 para ir ao interior de Minas.
- antes: The Academy did not take up the 1923 invitation to go to Lassance.
  - depois: The Academy did not take up the 1923 invitation to go to the interior of Minas.
- antes: La Academia no aceptó la invitación de 1923 para ir a Lassance.
  - depois: La Academia no aceptó la invitación de 1923 para ir al interior de Minas.
- antes: L’Académie ne répondit pas à l’invitation de 1923 à se rendre à Lassance.
  - depois: L’Académie n’accepta pas l’invitation de 1923 à se rendre dans l’intérieur du Minas.

### chagas.py: Mazza: a fonte conta mais de mil (1.232 em 1946), não centenas
Fonte: Kropf, Ciência & Saúde Coletiva, 2000, nota 21, reaberto
- antes: Salvador Mazza somou centenas de casos.
  - depois: Salvador Mazza somou mais de mil casos até 1946.
- antes: Salvador Mazza added up hundreds of cases.
  - depois: Salvador Mazza added up more than a thousand cases by 1946.
- antes: Salvador Mazza sumó cientos de casos.
  - depois: Salvador Mazza sumó más de mil casos hasta 1946.
- antes: Salvador Mazza additionna des centaines de cas.
  - depois: Salvador Mazza additionna plus de mille cas jusqu’en 1946.

### chagas.py: saúde: sai “tem remédio, que funciona melhor no começo”, que soa como conselho; o resto passa a dizer de quem é a informação; “venceu” vira “interrompeu”
Fonte: OMS, 8/4/2026, reaberta; Memórias do IOC, sobre a doença no Brasil, reaberta
- antes: Tem remédio, que funciona melhor no começo. Em 2006, o Brasil venceu a transmissão pelo barbeiro mais comum das casas. Hoje muitos casos novos, sobretudo no Pará, vêm de comida contaminada.
  - depois: Em 2006, o Brasil interrompeu a transmissão pelo barbeiro que era o mais comum nas casas. Segundo pesquisadores, os casos novos, sobretudo no Pará, vêm cada vez mais de comida contaminada.
- antes: There is medicine, which works best at the start. In 2006 Brazil beat transmission by the commonest house-dwelling bug. Today many new cases, above all in Pará, come from contaminated food.
  - depois: In 2006 Brazil interrupted transmission by the bug that had been the commonest in houses. According to researchers, new cases, above all in Pará, come more and more from contaminated food.
- antes: Hay remedio, que funciona mejor al comienzo. En 2006, Brasil venció la transmisión por la vinchuca más común de las casas. Hoy muchos casos nuevos, sobre todo en Pará, vienen de comida contaminada.
  - depois: En 2006, Brasil interrumpió la transmisión por la vinchuca que era la más común en las casas. Según investigadores, los casos nuevos, sobre todo en Pará, vienen cada vez más de comida contaminada.
- antes: Il existe un traitement, plus efficace au début. En 2006, le Brésil vint à bout de la transmission par la punaise la plus commune des maisons. Aujourd’hui, beaucoup de cas nouveaux, surtout au Pará, viennent d’aliments contaminés.
  - depois: En 2006, le Brésil interrompit la transmission par la punaise qui était la plus commune dans les maisons. Selon des chercheurs, les cas nouveaux, surtout au Pará, viennent de plus en plus d’aliments contaminés.
- antes: No ambulatório, há um retrato de Berenice, criança e já idosa, para mostrar que o diagnóstico não é sentença.
  - depois: No ambulatório ligado à Casa de Chagas, há um retrato de Berenice, criança e já idosa. O médico Wilson de Oliveira Júnior conta que está ali para dar esperança aos pacientes.
- antes: In the clinic hangs a portrait of Berenice, as a child and as an old woman, to show that the diagnosis is not a sentence.
  - depois: In the clinic linked to the Casa de Chagas hangs a portrait of Berenice, as a child and as an old woman. The doctor Wilson de Oliveira Júnior says it is there to give patients hope.
- antes: En el ambulatorio hay un retrato de Berenice, de niña y ya anciana, para mostrar que el diagnóstico no es una sentencia.
  - depois: En el ambulatorio ligado a la Casa de Chagas hay un retrato de Berenice, de niña y ya anciana. El médico Wilson de Oliveira Júnior cuenta que está allí para dar esperanza a los pacientes.
- antes: Au dispensaire, un portrait montre Berenice enfant puis âgée, pour dire que le diagnostic n’est pas une condamnation.
  - depois: Au dispensaire lié à la Casa de Chagas, un portrait montre Berenice enfant puis âgée. Le médecin Wilson de Oliveira Júnior dit qu’il est là pour donner de l’espoir aux patients.

### chagas.py: fotos: na principal ele está sentado ao lado do microscópio, não olhando nele, e a foto é assinada por J. Pinto, do Instituto Oswaldo Cruz; a licença é CC BY-SA 2.0. Na segunda, parte do grupo está de jaleco
Fonte: commons.wikimedia.org, dados da API, 28/12/2026; as duas imagens foram vistas; visita em maio de 1925: Einstein Papers, vol. 14 (o Commons diz abril, por engano)
- antes: Foto antiga de Carlos Chagas no laboratório, diante de um microscópio
  - depois: Foto antiga de Carlos Chagas, de bigode e jaleco branco, sentado ao lado de um microscópio no laboratório
- antes: Old photograph of Carlos Chagas in his laboratory, at a microscope
  - depois: Old photograph of Carlos Chagas, with a moustache and white coat, seated beside a microscope in the laboratory
- antes: Foto antigua de Carlos Chagas en el laboratorio, ante un microscopio
  - depois: Foto antigua de Carlos Chagas, con bigote y bata blanca, sentado junto a un microscopio en el laboratorio
- antes: Photo ancienne de Carlos Chagas dans son laboratoire, devant un microscope
  - depois: Photo ancienne de Carlos Chagas, moustache et blouse blanche, assis à côté d’un microscope au laboratoire
- antes: Carlos Chagas no laboratório, ao microscópio. Data não informada. Via Wikimedia Commons.
  - depois: Carlos Chagas no laboratório, em foto de J. Pinto, do Instituto Oswaldo Cruz. Data não informada. Via Wikimedia Commons.
- antes: Carlos Chagas in the laboratory, at the microscope. Date not given. Via Wikimedia Commons.
  - depois: Carlos Chagas in the laboratory, photographed by J. Pinto, of the Oswaldo Cruz Institute. Date not given. Via Wikimedia Commons.
- antes: Carlos Chagas en el laboratorio, al microscopio. Fecha no indicada. Vía Wikimedia Commons.
  - depois: Carlos Chagas en el laboratorio, en foto de J. Pinto, del Instituto Oswaldo Cruz. Fecha no indicada. Vía Wikimedia Commons.
- antes: Carlos Chagas au laboratoire, au microscope. Date non indiquée. Via Wikimedia Commons.
  - depois: Carlos Chagas au laboratoire, photographié par J. Pinto, de l’Institut Oswaldo Cruz. Date non indiquée. Via Wikimedia Commons.
- antes: Foto antiga de um grupo de homens de terno, com
  - depois: Foto antiga de um grupo de homens de terno e de jaleco branco, com
- antes: Old photograph of a group of men in suits, with
  - depois: Old photograph of a group of men in suits and white coats, with
- antes: Foto antigua de un grupo de hombres de traje, con
  - depois: Foto antigua de un grupo de hombres de traje y de bata blanca, con
- antes: Photo ancienne d’un groupe d’hommes en costume, avec
  - depois: Photo ancienne d’un groupe d’hommes en costume et en blouse blanche, avec
- antes: L('Carlos Chagas ao microscópio, sem data, autor e licença a conferir.', 'Carlos Chagas at the microscope, undated, author and licence to be checked.', 'Carlos Chagas al microscopio, sin fecha, autor y licencia por comprobar.', 'Carlos Chagas au microscope, sans date, auteur et licence à vérifier.')
  - depois: L('Carlos Chagas, sem data, J. Pinto, Instituto Oswaldo Cruz. Arquivo de ZEISS Microscopy, CC BY-SA 2.0.', 'Carlos Chagas, undated, J. Pinto, Oswaldo Cruz Institute. File from ZEISS Microscopy, CC BY-SA 2.0.', 'Carlos Chagas, sin fecha, J. Pinto, Instituto Oswaldo Cruz. Archivo de ZEISS Microscopy, CC BY-SA 2.0.', 'Carlos Chagas, sans date, J. Pinto, Institut Oswaldo Cruz. Fichier de ZEISS Microscopy, CC BY-SA 2.0.')
- antes: L('Carlos Chagas e Albert Einstein, 1925, autor e licença a conferir.', 'Carlos Chagas and Albert Einstein, 1925, author and licence to be checked.', 'Carlos Chagas y Albert Einstein, 1925, autor y licencia por comprobar.', 'Carlos Chagas et Albert Einstein, 1925, auteur et licence à vérifier.')
  - depois: L('Carlos Chagas e Albert Einstein, 1925, Biblioteca Virtual Carlos Chagas. Domínio público.', 'Carlos Chagas and Albert Einstein, 1925, Biblioteca Virtual Carlos Chagas. Public domain.', 'Carlos Chagas y Albert Einstein, 1925, Biblioteca Virtual Carlos Chagas. Dominio público.', 'Carlos Chagas et Albert Einstein, 1925, Biblioteca Virtual Carlos Chagas. Domaine public.')

## Conferido sem mudança
- **Agassiz:** nascimento e morte; Neuchâtel de 1832 a 1846; os sete nomes; partida em 1/4/1865 e em 2/7/1866; saída do Rio em 25/7/1865; Tijuca, 26/5/1865; quatro semanas em Tefé; Alexandrina; a palavra inglesa e o tipo “deficiente”, na nota 85 do livro; “nem um traço” de rocha riscada (p. 426); 1.800 a 2.000 espécies, estimativa dele; 6.332 exemplares de Coutinho; quase 2 mil aquarelas (museu de Harvard; Antunes fala em cerca de 800 desenhos no acervo); decreto de 7/12/1866; Douglass em 12/7/1854; o acordo de 2025 e Charleston em março de 2026.
- **Hartt:** datas de vida, 37 anos; 1867 nos Abrolhos; onze estudantes em 1870; 20 espécies de braquiópodes; Liberato; Lourenço Maciel Parente em Santarém, 1870; o jabuti; Taperinha em 1870 e 1871; comissão em 1/5/1875; “mais de 500 mil amostras” em relatos da época; Buffalo, 1883; Neves e o “pai da arqueologia amazônica”; Krenak e Borum.
- **Müller:** datas; 1856, matemática em Desterro; Schultze e o livro em 1861; náuplio; os dois machos de Tanais; os “pensamentos do Criador” de Agassiz; 1.200 borboletas, mil e 200; 27/4 e 6/5/1868; 1876 e 1891; prisão em 30/7/1893; 12 poemas de 1859; museu de 1936, reaberto em 25/6/2026.
- **Chagas:** junho de 1907; vagão; Cantarino Mota; saguis; 14/4/1909; reencontro em 1961 e coração normal em 1978; Aragão em 24/7/1919; comissão em 23/11/1923; “questão em aberto” ainda em 1932; outubro de 1912 a abril de 1913; Bambuí em 1943, 60,4% de 1.290; filme mostrado em 31/10/1910; OMS, 8 milhões e mais de 10 mil mortes; acordo de Lassance em 19/8/2026.
- **As 4 línguas** dizem a mesma coisa. A diferença que havia (o francês de Müller não dizia que a terra tinha dono) foi corrigida.
- **Cópia:** não achei frase copiada nos trechos que li. As frases de fonte estão entre aspas ou atribuídas.
- **Conselho médico:** não há mais nenhum. O botão “Saúde do viajante” leva a uma página do site e ficou.

## Dúvidas que sobram
- **Kuparack:** o texto digital do livro mostra “Kupara ck”. Falta ver a página 585 em imagem para saber o sinal do meio (apóstrofo ou acento). Não achamos onde está o crânio. O que Harvard devolveu em 2026 são outros dois.
- **Nascimento de Chagas:** nenhum documento de cartório ou igreja apareceu. Se a WAS preferir seguir os historiadores da Fiocruz, trocar para 1878 no alto da página, na data e na linha do tempo.
- **Berenice:** nem 1981 nem 1988 foi visto em certidão. O nome completo veio só em trechos.
- **Relatório do rio Negro:** lido só nas citações de Schweickardt e Lima. Não abrimos o original de 1913.
- **Müller e os indígenas:** a frase sobre a beleza vem sem carta nem data em Roquette-Pinto. Sobre os ataques, continuamos sem achar nada dele.
- **Casamento, juramento e a enxada** (Müller), a equipe brasileira da comissão (Hartt) e Corinto a Pirapora (Chagas) não foram reabertos em fonte própria nesta leitura.
- **Dicionário Histórico da Suíça:** não mostra as sete pessoas, mas mostra uma gravura racista de 1854. Vai como referência, não como convite a ver.

## Para o duelo (não mexi)
- Não há mais contradição com os perfis.
- Ele liga para a página da WBUR, que FONTES.md marcou sem link porque pode mostrar as imagens. Vale abrir e decidir.
- Ele diz que falta retrato de Hartt no Commons. Existe: `PSM V13 D140 Charles Frederic Hartt.jpg`.
