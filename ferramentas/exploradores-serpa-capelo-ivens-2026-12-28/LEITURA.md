# Leitura: Serpa Pinto, Capelo, Ivens e as três fichas de livros (28/12/2026)
Segunda leitura, por quem não escreveu. Os livros foram reabertos com o WebFetch, que devolve resumo e trechos, em janelas de 100 mil caracteres. As páginas decisivas dos dois volumes de 1886 foram vistas em imagem, no Internet Archive, pelo navegador da nuvem.

## Veredito
- **Alexandre de Serpa Pinto: PODE.** Corrigido nas 4 línguas.
- **Hermenegildo Capelo: PODE.** Corrigido nas 4 línguas. Antes seria NÃO PODE: atenuava a violência de julho de 1884 e dava como sem fonte uma lista de perdas que está no próprio livro.
- **Roberto Ivens: PODE.** Corrigido nas 4 línguas, com a segunda imagem trocada. Os dados dos cadernos vêm da dissertação de 2008, que não reabriu (ver dúvidas).
- **De Angola à contra-costa: PODE.** **De Benguela às terras de Iaca: PODE.** **Como eu atravessei a África: PODE.** As três fichas dependem dos passos de `livros/LEIA.md` (trocar `ID:` e `ORDEM`) e dos perfis no ar.
- Os três perfis sobem juntos: um aponta para o outro.

## Tamanho (corpo das seções, contado pelo conferir.py)
| Perfil | pt | en | es | fr |
|---|---|---|---|---|
| serpa, antes | 807 | 840 | 837 | 856 |
| serpa, depois | 855 | 886 | 890 | 905 |
| capelo, antes | 721 | 756 | 758 | 745 |
| capelo, depois | 791 | 828 | 829 | 828 |
| ivens, antes | 690 | 705 | 732 | 736 |
| ivens, depois | 739 | 758 | 782 | 793 |

conferir.py: "sem erros". Script dos livros: "erros: nenhum", com os dois .json gerados de novo.

## A lista das perdas (De Angola á contra-costa, vol. 1, p. XI e XII)
Lida linha por linha na imagem: 53 linhas; a linha 5 vale por 17 homens. Total de 69 pessoas: 37 fugiram ou desertaram, 22 morreram, 8 se perderam ou foram deixadas, 1 foi presa em Luanda e 1 ficou no hospital de Moçâmedes. A soma e as classes são nossas; vários casos têm ponto de interrogação. A dissertação dá 68 (37, 11 e 20); a página da Marinha, 62; a Wikipédia fala, errado, em 68 mortos.

## Correções feitas

### serpa.py: ultimato: dez da noite era o prazo da resposta, não o da retirada
Fonte: London Gazette, 17/1/1890, p. 287, e Teresa Pinto Coelho, p. 426, reabertas
- antes: o Reino Unido exigiu a retirada até as dez da noite. Portugal cedeu.
  - depois: o Reino Unido exigiu a retirada da tropa e quis a resposta até as dez da noite. Portugal cedeu.
- antes: Britain demanded a withdrawal by ten o’clock that night. Portugal gave way.
  - depois: Britain demanded that the troops withdraw and wanted an answer by ten o’clock that night. Portugal gave way.
- antes: el Reino Unido exigió la retirada antes de las diez de la noche. Portugal cedió.
  - depois: el Reino Unido exigió la retirada de la tropa y quiso la respuesta antes de las diez de la noche. Portugal cedió.
- antes: le Royaume-Uni exigea le retrait avant dix heures du soir. Le Portugal céda.
  - depois: le Royaume-Uni exigea le retrait des troupes et voulut une réponse avant dix heures du soir. Le Portugal céda.

### serpa.py: 731: Johnston fala numa força de 731 homens; não diz que todos estavam armados
Fonte: The Press, 15/4/1890, reaberta
- antes: Tinha 731 homens armados.
  - depois: Sua força tinha 731 homens.
- antes: He had 731 armed men.
  - depois: His force numbered 731 men.
- antes: Tenía 731 hombres armados.
  - depois: Su fuerza sumaba 731 hombres.
- antes: Il avait 731 hommes armés.
  - depois: Sa troupe comptait 731 hommes.
- antes: homens armados com ele no Chire
  - depois: homens na força dele no Chire
- antes: armed men with him on the Shire in
  - depois: men in his force on the Shire in
- antes: hombres armados con él en el Shire
  - depois: hombres en su fuerza en el Shire
- antes: hommes armés avec lui sur le Shire
  - depois: hommes dans sa troupe sur le Shire

### serpa.py: Colégio Militar: só na Wikipédia e em página que a repete; sai
Fonte: procurado em outras fontes e não achado
- antes: , em 1846, e estudou no Colégio Militar. Em 1869
  - depois: , em 1846. Em 1869
- antes: , in 1846, and studied at the military college in Lisbon. In 1869
  - depois: , in 1846. In 1869
- antes: , en 1846, y estudió en el Colegio Militar. En 1869
  - depois: , en 1846. En 1869
- antes: , en 1846, et fit ses études au Collège militaire. En 1869
  - depois: , en 1846. En 1869

### serpa.py: título: a outra fonte fala em “1º Visconde de Serpa”; fica só o que as duas confirmam, o título de visconde
Fonte: Maria João Castro, ArTravel, reaberta
- antes: Rocha de Serpa Pinto, visconde de Serpa Pinto
  - depois: Rocha de Serpa Pinto; no fim da vida, recebeu o título de visconde
- antes: Rocha de Serpa Pinto, Viscount of Serpa Pinto
  - depois: Rocha de Serpa Pinto; late in life he was made a viscount
- antes: Rocha de Serpa Pinto, vizconde de Serpa Pinto
  - depois: Rocha de Serpa Pinto; al final de su vida recibió el título de vizconde
- antes: Rocha de Serpa Pinto, vicomte de Serpa Pinto
  - depois: Rocha de Serpa Pinto ; à la fin de sa vie, il reçut le titre de vicomte

### serpa.py: “nas palavras de”: o livro diz “um grande emporio de escravatura”
Fonte: Serpa Pinto, vol. 1 (Gutenberg 20508), reaberto
- antes: um grande mercado de escravizados.
  - depois: um grande empório de escravatura.
- antes: a great market of enslaved people.
  - depois: a great emporium of slavery.
- antes: un gran mercado de esclavizados.
  - depois: un gran emporio de esclavitud.
- antes: un grand marché d’esclaves.
  - depois: un grand entrepôt d’esclavage.

### serpa.py: as seis mulheres: o texto atenuava. Ele primeiro se recusou a pagar; só no Cubango deu pano e contas
Fonte: Serpa Pinto, vol. 1 (Gutenberg 20508), reaberto
- antes: Ele as aceitou e diz que pagou a elas.
  - depois: Ele as aceitou. Primeiro não quis pagar a elas; no rio Cubango, deu pano e contas a cada uma.
- antes: He accepted them and says he paid them.
  - depois: He accepted them. At first he would not pay them; at the Cubango River he gave each of them cloth and beads.
- antes: Las aceptó y dice que les pagó.
  - depois: Las aceptó. Primero no quiso pagarles; en el río Cubango dio tela y cuentas a cada una.
- antes: Il les accepta et dit les avoir payées.
  - depois: Il les accepta. D’abord, il ne voulut pas les payer ; au fleuve Cubango, il donna à chacune de l’étoffe et des perles.

### serpa.py: 12 de junho: a menina não “quis” ficar; não sabia para onde ir. E Augusto soltou os presos por ordem de Serpa Pinto
Fonte: Serpa Pinto, vol. 1 (Gutenberg 20508), reaberto
- antes: Augusto soltou os presos, e as correntes
  - depois: Por ordem dele, Augusto soltou os presos, e as correntes
- antes: Augusto freed the prisoners, and the chains
  - depois: On his orders Augusto freed the prisoners, and the chains
- antes: Augusto soltó a los presos, y las cadenas
  - depois: Por orden suya, Augusto soltó a los presos, y las cadenas
- antes: Augusto libéra les prisonniers, et les chaînes
  - depois: Sur son ordre, Augusto libéra les prisonniers, et les chaînes
- antes: menos uma menina, que quis ficar.
  - depois: menos uma menina, que não sabia para onde ir e ficou com ele.
- antes: except one girl, who wanted to stay.
  - depois: except one girl, who did not know where to go and stayed with him.
- antes: menos una niña, que quiso quedarse.
  - depois: menos una niña, que no sabía adónde ir y se quedó con él.
- antes: sauf une fillette, qui voulut rester.
  - depois: sauf une fillette, qui ne savait où aller et resta avec lui.

### serpa.py: Palanca: não foi só ameaça. Ele deu a ordem de enforcar e a retirou quando os carregadores voltaram. Palanca era conselheiro do chefe Dumbo
Fonte: Serpa Pinto, vol. 1 (Gutenberg 20508), reaberto
- antes: Ele amarrou Palanca, conselheiro do Sambo, e ameaçou enforcá-lo para que os carregadores cruzassem o Cubango.
  - depois: Quando os carregadores largaram as cargas no Cubango, Serpa Pinto mandou amarrar e enforcar Palanca, conselheiro de Dumbo. Só o poupou quando Palanca chamou os homens de volta.
- antes: He tied up Palanca, a councillor of Sambo, and threatened to hang him so that the porters would cross the Cubango.
  - depois: When the porters dropped their loads at the Cubango, he ordered Palanca, Dumbo’s councillor, to be tied up and hanged. He spared him only when Palanca called the men back.
- antes: Ató a Palanca, consejero de Sambo, y amenazó con ahorcarlo para que los porteadores cruzaran el Cubango.
  - depois: Cuando los porteadores soltaron las cargas en el Cubango, Serpa Pinto mandó atar y ahorcar a Palanca, consejero de Dumbo. Solo le perdonó la vida cuando Palanca llamó a los hombres de vuelta.
- antes: Il ligota Palanca, conseiller du Sambo, et menaça de le pendre pour que les porteurs franchissent le Cubango.
  - depois: Quand les porteurs lâchèrent leurs charges au Cubango, il ordonna de ligoter et de pendre Palanca, conseiller de Dumbo. Il ne l’épargna que lorsque Palanca rappela les hommes.

### serpa.py: a fuga de 10 para 11/9 não foi em Lialui: o acampamento já estava nas montanhas de Catongo
Fonte: Serpa Pinto, vol. 2 (Gutenberg 20783), reaberto
- antes: 'Oito pessoas em Lialui', 'Eight people at Lialui', 'Ocho personas en Lialui', 'Huit personnes à Lialui'
  - depois: 'Oito pessoas no alto Zambeze', 'Eight people on the upper Zambezi', 'Ocho personas en el alto Zambeze', 'Huit personnes sur le haut Zambèze'
- antes: Na noite de 10 para 11, quase todos
  - depois: Na noite de 10 para 11, já nas montanhas de Catongo, quase todos
- antes: On the night of 10 to 11 September nearly all
  - depois: On the night of 10 to 11 September, by then in the mountains of Catongo, nearly all
- antes: En la noche del 10 al 11, casi todos
  - depois: En la noche del 10 al 11, ya en las montañas de Catongo, casi todos
- antes: Dans la nuit du 10 au 11, presque tous
  - depois: Dans la nuit du 10 au 11, déjà dans les montagnes de Catongo, presque tous
- antes: pessoas que ficaram com ele em Lialui
  - depois: pessoas que ficaram com ele no alto Zambeze
- antes: people who stayed with him at Lialui
  - depois: people who stayed with him on the upper Zambezi
- antes: personas que se quedaron con él en Lialui
  - depois: personas que se quedaron con él en el alto Zambeze
- antes: personnes restées avec lui à Lialui
  - depois: personnes restées avec lui sur le haut Zambèze

### serpa.py: cataratas: eram panos amarrados, não cordas, e quem segurou foram Augusto e um macalaca do lugar
Fonte: Serpa Pinto, vol. 2 (Gutenberg 20783), reaberto
- antes: Em novembro, ele quis medir o abismo, e Augusto segurou as cordas.
  - depois: Em novembro, ele se amarrou com panos para medir o abismo, e Augusto e um morador do lugar seguraram as pontas.
- antes: In November he wanted to measure the chasm, and Augusto held the ropes.
  - depois: In November he tied himself to lengths of cloth to measure the chasm, while Augusto and a local man held the ends.
- antes: En noviembre quiso medir el abismo, y Augusto sujetó las cuerdas.
  - depois: En noviembre se ató con telas para medir el abismo, y Augusto y un hombre del lugar sujetaron las puntas.
- antes: En novembre, il voulut mesurer le gouffre, et Augusto tint les cordes.
  - depois: En novembre, il s’attacha avec des étoffes pour mesurer le gouffre, tandis qu’Augusto et un homme du pays en tenaient les bouts.

### serpa.py: cronômetros: quem dava corda todos os dias era o próprio Serpa Pinto. Catraio cuidava deles e mais de uma vez impediu que parassem
Fonte: Serpa Pinto, vol. 1 (Gutenberg 20508) e Serpa Pinto, vol. 2 (Gutenberg 20783), reabertos
- antes: com cronômetros a que Catraio dava corda todos os dias, até quando o patrão estava doente.
  - depois: com cronômetros de que Catraio cuidava: mais de uma vez, foi ele quem os manteve andando.
- antes: using chronometers that Catraio wound every day, even when his employer was ill.
  - depois: using chronometers in Catraio’s care: more than once it was he who kept them running.
- antes: con cronómetros a los que Catraio daba cuerda todos los días, incluso cuando su patrón estaba enfermo.
  - depois: con cronómetros al cuidado de Catraio: más de una vez fue él quien los mantuvo en marcha.
- antes: avec des chronomètres que Catraio remontait chaque jour, même quand son patron était malade.
  - depois: avec des chronomètres confiés à Catraio : plus d’une fois, c’est lui qui les garda en marche.

### serpa.py: museu: a fonte diz que o município comprou a casa e que o museu guarda o espólio; não diz que o museu é na casa
Fonte: Maria João Castro, ArTravel, reaberta
- antes: Em Cinfães, a casa onde ele viveu é hoje um museu.
  - depois: Em Cinfães, um museu guarda objetos dele.
- antes: In Cinfães the house where he lived is now a museum.
  - depois: In Cinfães a museum keeps his belongings.
- antes: En Cinfães, la casa donde vivió es hoy un museo.
  - depois: En Cinfães, un museo guarda objetos suyos.
- antes: À Cinfães, la maison où il vécut est aujourd’hui un musée.
  - depois: À Cinfães, un musée conserve des objets lui ayant appartenu.

### serpa.py: fontes: entra a lista oficial das medalhas, que confirma a de 1881 (antes só na Wikipédia)
Fonte: Royal Geographical Society, Gold medalists 1832-2026 (rgs.org), aberta
- antes: Museu Nacional de Arte Contemporânea, Lisboa; Royal Collection Trust.
  - depois: Museu Nacional de Arte Contemporânea, Lisboa; Royal Collection Trust; Royal Geographical Society, lista das medalhas de ouro.
- antes: National Museum of Contemporary Art, Lisbon; Royal Collection Trust.
  - depois: National Museum of Contemporary Art, Lisbon; Royal Collection Trust; Royal Geographical Society, list of gold medallists.
- antes: Museo Nacional de Arte Contemporáneo, Lisboa; Royal Collection Trust.
  - depois: Museo Nacional de Arte Contemporáneo, Lisboa; Royal Collection Trust; Royal Geographical Society, lista de las medallas de oro.
- antes: Musée national d’art contemporain, Lisbonne ; Royal Collection Trust.
  - depois: Musée national d’art contemporain, Lisbonne ; Royal Collection Trust ; Royal Geographical Society, liste des médailles d’or.

### capelo.py: tamanho da caravana: o livro prevê 124 pessoas (umas cem desembarcaram em Porto Pinda)
Fonte: De Angola á contra-costa, vol. 1, reaberto; Oliveira e Diniz, 2015, p. 104; Câmara Municipal de Palmela
- antes: A caravana saiu com umas cem pessoas; dezenas não voltaram.
  - depois: A caravana foi planejada para 124 pessoas; dezenas não voltaram.
- antes: The caravan set out with about a hundred people; dozens never returned.
  - depois: The caravan was planned for 124 people; dozens never returned.
- antes: La caravana salió con unas cien personas; decenas no volvieron.
  - depois: La caravana se planeó para 124 personas; decenas no volvieron.
- antes: La caravane partit avec une centaine de personnes ; des dizaines ne revinrent pas.
  - depois: La caravane était prévue pour 124 personnes ; des dizaines ne revinrent pas.
- antes: [[L('Uns 100', 'About 100', 'Unos 100', 'Environ 100'), L('carregadores na saída de 1884', 'porters at the start in 1884', 'porteadores en la salida de 1884', 'porteurs au départ de 1884')]
  - depois: [[I('124'), L('pessoas previstas para a caravana de 1884, segundo o livro', 'people planned for the 1884 caravan, according to the book', 'personas previstas para la caravana de 1884, según el libro', 'personnes prévues pour la caravane de 1884, selon le livre')]

### capelo.py: 68 carregadores: a conta tem fonte, e é o próprio livro. As páginas XI e XII trazem a lista nominal dos perdidos. Soma 69 (53 linhas, uma delas com 17 homens)
Fonte: De Angola á contra-costa, vol. 1, p. XI e XII, imagem da página vista
- antes: Quem a carregou nas costas foram uns cem africanos. Uma dissertação de Lisboa calcula que 68 não voltaram.
  - depois: Quem a carregou nas costas foram mais de cem africanos. O livro da viagem abre com a lista dos que se perderam: 69 pessoas, entre fugidos, desaparecidos e mortos.
- antes: About a hundred Africans carried it on their backs. A Lisbon dissertation reckons that 68 did not return.
  - depois: More than a hundred Africans carried it on their backs. The book of the journey opens with a list of those it lost: 69 people who fled, disappeared or died.
- antes: Quienes lo llevaron a cuestas fueron un centenar de africanos. Una tesis de Lisboa calcula que 68 no volvieron.
  - depois: Quienes lo llevaron a cuestas fueron más de cien africanos. El libro del viaje se abre con la lista de los que se perdieron: 69 personas, entre fugados, desaparecidos y muertos.
- antes: Une centaine d’Africains le portèrent sur leur dos. Un mémoire de Lisbonne estime que 68 ne revinrent pas.
  - depois: Plus de cent Africains le portèrent sur leur dos. Le livre du voyage s’ouvre sur la liste de ceux qui furent perdus : 69 personnes, en fuite, disparues ou mortes.
- antes: A dissertação de Lisboa conta 37 fugidos, 11 perdidos e 20 mortos.
  - depois: Pela nossa conta da lista, 37 fugiram, mais de 20 morreram e os outros se perderam ou ficaram para trás.
- antes: The Lisbon dissertation counts 37 who fled, 11 lost and 20 dead.
  - depois: By our count of the list, 37 fled, more than 20 died and the rest were lost or left behind.
- antes: La tesis de Lisboa cuenta 37 fugados, 11 perdidos y 20 muertos.
  - depois: Según nuestra cuenta de la lista, 37 huyeron, más de 20 murieron y los demás se perdieron o quedaron atrás.
- antes: Le mémoire de Lisbonne compte 37 fugitifs, 11 disparus et 20 morts.
  - depois: Selon notre décompte de la liste, 37 s’enfuirent, plus de 20 moururent et les autres se perdirent ou furent laissés en arrière.
- antes: A dissertação não diz de onde tirou a conta de 68.
  - depois: A lista do livro traz vários casos com ponto de interrogação.
- antes: The dissertation does not say where its figure of 68 comes from.
  - depois: The book’s list marks several cases with a question mark.
- antes: La tesis no dice de dónde sacó la cuenta de 68.
  - depois: La lista del libro marca varios casos con un signo de interrogación.
- antes: Le mémoire ne dit pas d’où vient son total de 68.
  - depois: La liste du livre marque plusieurs cas d’un point d’interrogation.
- antes: Os nomes da maioria dos carregadores e o que foi feito dos que chegaram.
  - depois: Os nomes de muitos carregadores, como os dezessete que fugiram juntos no começo, e o que foi feito dos que chegaram.
- antes: The names of most of the porters, and what became of those who arrived.
  - depois: The names of many of the porters, such as the seventeen who fled together at the start, and what became of those who arrived.
- antes: Los nombres de la mayoría de los porteadores y qué fue de los que llegaron.
  - depois: Los nombres de muchos porteadores, como los diecisiete que huyeron juntos al principio, y qué fue de los que llegaron.
- antes: Les noms de la plupart des porteurs, et ce que devinrent ceux qui arrivèrent.
  - depois: Les noms de beaucoup de porteurs, comme les dix-sept qui s’enfuirent ensemble au début, et ce que devinrent ceux qui arrivèrent.

### capelo.py: doença em Caconda: não apareceu em nenhuma parte relida do livro; sai
Fonte: De Benguella ás terras de Iácca, vol. 1, reaberto de 0 a 345 mil caracteres
- antes: No começo de 1878, Capelo ficou de cama com febre em Caconda.
  - depois: No começo de 1878, Capelo e Ivens estavam em Caconda.
- antes: Early in 1878 Capelo was in bed with a fever at Caconda.
  - depois: Early in 1878 Capelo and Ivens were at Caconda.
- antes: A comienzos de 1878, Capelo estuvo en cama con fiebre en Caconda.
  - depois: A comienzos de 1878, Capelo e Ivens estaban en Caconda.
- antes: Au début de 1878, Capelo était alité, fiévreux, à Caconda.
  - depois: Au début de 1878, Capelo et Ivens étaient à Caconda.

### capelo.py: José era guia, não intérprete; Catraio cuidava dos instrumentos e é outra pessoa (o de Serpa Pinto foi com ele para o sul)
Fonte: De Benguella ás terras de Iácca, vol. 2, reaberto
- antes: o intérprete José, chamado de mestre Zé; o cozinheiro Capulca; Catraio, que ajudava nas observações; e Otubo.
  - depois: o guia José, chamado de mestre Zé; o cozinheiro Capulca; Otubo; e um Catraio que cuidava dos instrumentos e não é o de Serpa Pinto.
- antes: the interpreter José, known as Master Zé; the cook Capulca; Catraio, who helped with the observations; and Otubo.
  - depois: the guide José, known as Master Zé; the cook Capulca; Otubo; and a Catraio who looked after the instruments and was not Serpa Pinto’s Catraio.
- antes: el intérprete José, llamado maestro Zé; el cocinero Capulca; Catraio, que ayudaba en las observaciones; y Otubo.
  - depois: el guía José, llamado maestro Zé; el cocinero Capulca; Otubo; y un Catraio que cuidaba los instrumentos y no es el de Serpa Pinto.
- antes: l’interprète José, dit maître Zé ; le cuisinier Capulca ; Catraio, qui aidait aux observations ; et Otubo.
  - depois: le guide José, dit maître Zé ; le cuisinier Capulca ; Otubo ; et un Catraio qui veillait sur les instruments et n’est pas celui de Serpa Pinto.

### capelo.py: as 42 fugas: faltava dizer que metade foi alcançada e que dois homens morreram na fuga
Fonte: De Angola á contra-costa, vol. 1, reaberto, e lista da p. XI (Caioqueza e Cha-note)
- antes: 42 fugiram e deixaram a carga na areia. A caravana
  - depois: 42 fugiram. Metade foi alcançada; dois morreram de cansaço. A caravana
- antes: 42 fled, leaving their loads in the sand. The caravan
  - depois: 42 fled. Half were caught up with; two died of exhaustion. The caravan
- antes: 42 huyeron y dejaron la carga en la arena. La caravana
  - depois: 42 huyeron. A la mitad la alcanzaron; dos murieron de cansancio. La caravana
- antes: 42 s’enfuirent, laissant les charges dans le sable. La caravane
  - depois: 42 s’enfuirent. La moitié fut rattrapée ; deux moururent d’épuisement. La caravane

### capelo.py: julho de 1884: o texto atenuava. Faltavam a floresta incendiada, a perseguição de carabina, o libambo usado na própria caravana, o nome do povo dos homens amarrados e o fato de não saberem o destino. Entram também duas mulheres com nome
Fonte: De Angola á contra-costa, vol. 1, p. 274 e p. XI e XII, imagens vistas; Oliveira e Diniz, Revista de Ciências Sociais, 2015, p. 104 a 106
- antes: sair quando quisessem. Em julho, os chefes mandaram amarrar à noite, com sentinelas, os homens que suspeitavam de preparar outra fuga. Eles se soltaram e foram embora com muitos outros. Mulheres viajavam no grupo, e no vale
  - depois: sair quando quisessem, e um estudo de 2015 nota que eles não sabiam para onde iam. Em julho, Capelo e Ivens mandaram amarrar à noite, com sentinelas, os ganguelas suspeitos de chefiar outra fuga. Eles se soltaram e foram embora com muitos outros. Os dois puseram fogo a uma floresta e os perseguiram de carabina na mão. A lista de perdas do livro anota três homens “fugidos do libambo”, a corrente usada para prender cativos. Mulheres viajavam no grupo (duas delas, Quilumbo e Quipeio, também foram embora), e no vale
- antes: free to go when they wished. In July the leaders had the men they suspected of planning another escape tied up at night, under guard. They got loose and left with many others. Women travelled with the group, and in the Ninda
  - depois: free to go when they wished, and a 2015 study notes that they did not know where they were going. In July Capelo and Ivens had the Ganguela men they suspected of leading another escape tied up at night, under guard. They got loose and left with many others. The two set fire to a forest and pursued them, carbines in hand. The book’s list of losses records three men who “fled from the libambo”, the chain used to hold captives. Women travelled with the group (two of them, Quilumbo and Quipeio, also left), and in the Ninda
- antes: irse cuando quisieran. En julio, los jefes mandaron atar de noche, con centinelas, a los hombres que sospechaban que preparaban otra fuga. Se soltaron y se marcharon con muchos más. En el grupo viajaban mujeres, y en el valle
  - depois: irse cuando quisieran, y un estudio de 2015 señala que no sabían adónde iban. En julio, Capelo e Ivens mandaron atar de noche, con centinelas, a los ganguelas sospechosos de encabezar otra fuga. Se soltaron y se marcharon con muchos más. Los dos prendieron fuego a un bosque y los persiguieron carabina en mano. La lista de pérdidas del libro anota a tres hombres “huidos del libambo”, la cadena usada para sujetar a los cautivos. En el grupo viajaban mujeres (dos de ellas, Quilumbo y Quipeio, también se marcharon), y en el valle
- antes: partir quand ils voulaient. En juillet, les chefs firent attacher la nuit, sous la garde de sentinelles, les hommes soupçonnés de préparer une autre fuite. Ils se libérèrent et partirent avec beaucoup d’autres. Des femmes voyageaient avec le groupe, et dans la vallée
  - depois: partir quand ils voulaient, et une étude de 2015 relève qu’ils ne savaient pas où ils allaient. En juillet, Capelo et Ivens firent attacher la nuit, sous la garde de sentinelles, les Ganguela soupçonnés de mener une autre fuite. Ils se libérèrent et partirent avec beaucoup d’autres. Les deux hommes mirent le feu à une forêt et les poursuivirent, carabine en main. La liste des pertes du livre note trois hommes « enfuis du libambo », la chaîne qui servait à tenir les captifs. Des femmes voyageaient avec le groupe (deux d’entre elles, Quilumbo et Quipeio, partirent aussi), et dans la vallée

### capelo.py: outubro: “ficou no caminho” e “caiu com tremores” escondiam que os dois morreram
Fonte: De Angola á contra-costa, vol. 2, p. 9 e 10, reaberto, e lista da p. XII do vol. 1
- antes: Cha-Cassenda, já velho, ficou no caminho.
  - depois: Cha-Cassenda, já velho, morreu de cansaço na trilha.
- antes: Cha-Cassenda, already old, was left on the trail.
  - depois: Cha-Cassenda, already old, died of exhaustion on the trail.
- antes: Cha-Cassenda, ya viejo, quedó en el camino.
  - depois: Cha-Cassenda, ya viejo, murió de cansancio en la senda.
- antes: Cha-Cassenda, déjà vieux, resta en chemin.
  - depois: Cha-Cassenda, déjà vieux, mourut d’épuisement sur la piste.
- antes: Chico caiu com tremores à beira
  - depois: Chico morreu com tremores à beira
- antes: Chico fell shaking on the bank
  - depois: Chico died shaking on the bank
- antes: Chico cayó con temblores a la orilla
  - depois: Chico murió con temblores a la orilla
- antes: Chico tomba, pris de tremblements, au bord
  - depois: Chico mourut, pris de tremblements, au bord

### capelo.py: Quelimane: o livro diz 26/6 (24/6 no rio Cuácuá, 26 às quatro da tarde). A data 21/6 não é só da dissertação: a Marinha também a usa
Fonte: De Angola á contra-costa, vol. 2, p. 325, imagem vista; Marinha Portuguesa (marinha.pt), 700 anos ao serviço de Portugal
- antes: O livro diz 26 de junho; a dissertação de Lisboa, 21.
  - depois: O livro diz 26 de junho; a Marinha portuguesa e outros textos, 21.
- antes: The book says 26 June; the Lisbon dissertation says the 21st.
  - depois: The book says 26 June; the Portuguese navy and other accounts say the 21st.
- antes: El libro dice 26 de junio; la tesis de Lisboa, 21.
  - depois: El libro dice 26 de junio; la Marina portuguesa y otros textos, 21.
- antes: Le livre dit le 26 juin ; le mémoire de Lisbonne, le 21.
  - depois: Le livre dit le 26 juin ; la marine portugaise et d’autres textes, le 21.

### capelo.py: fontes: a dissertação sai (já não sustenta nada neste perfil); entram o estudo de 2015 e o caderno de Palmela, que confirma 4/2/1841 e a saída da Marinha em 24/10/1910
Fonte: Câmara Municipal de Palmela (cm-palmela.pt, professores_web.PDF), aberto
- antes: Mara Taquelim, dissertação sobre os cadernos de Roberto Ivens, Universidade de Lisboa (2008);
  - depois: A. J. Alves de Oliveira e J. N. Bezerra Diniz, Revista de Ciências Sociais, Fortaleza (2015); Câmara Municipal de Palmela, caderno sobre Capelo;
- antes: Mara Taquelim, dissertation on Roberto Ivens’s notebooks, University of Lisbon (2008);
  - depois: A. J. Alves de Oliveira and J. N. Bezerra Diniz, Revista de Ciências Sociais, Fortaleza (2015); Palmela Town Council, booklet on Capelo;
- antes: Mara Taquelim, tesis sobre los cuadernos de Roberto Ivens, Universidad de Lisboa (2008);
  - depois: A. J. Alves de Oliveira y J. N. Bezerra Diniz, Revista de Ciências Sociais, Fortaleza (2015); Ayuntamiento de Palmela, cuaderno sobre Capelo;
- antes: Mara Taquelim, mémoire sur les carnets de Roberto Ivens, université de Lisbonne (2008) ;
  - depois: A. J. Alves de Oliveira et J. N. Bezerra Diniz, Revista de Ciências Sociais, Fortaleza (2015) ; mairie de Palmela, livret sur Capelo ;

### ivens.py: apelido: a escola de Ponta Delgada que leva o nome dele o põe na escola primária, pelas travessuras, e não na Marinha. O pai nasceu nos Açores, filho do comerciante inglês William Ivens. “Ousado e falador” não se confirmou
Fonte: Escola Básica Integrada Roberto Ivens (edu.azores.gov.pt e ebiri.edu.azores.gov.pt), aberta; genealogia dos Hickling (lista Azores)
- antes: O pai era um comerciante inglês; a mãe
  - depois: O pai era de uma família inglesa de comerciantes; a mãe
- antes: His father was an English merchant; his
  - depois: His father came from an English merchant family; his
- antes: Su padre era un comerciante inglés; su
  - depois: Su padre era de una familia inglesa de comerciantes; su
- antes: Son père était un négociant anglais ; sa
  - depois: Son père venait d’une famille anglaise de négociants ; sa
- antes: Aos oito, foi viver com o pai em Faro. Na escola da Marinha, os colegas o chamavam de Roberto do Diabo. Era aplicado, ousado e falador.
  - depois: As travessuras na escola primária lhe deram o apelido de Roberto do Diabo. Aos oito, foi viver com o pai em Faro. Na escola da Marinha, foi aplicado e brincalhão.
- antes: At eight he went to live with his father in Faro. At the naval school his classmates called him Roberto the Devil. He was hard-working, daring and talkative.
  - depois: His pranks at primary school earned him the nickname Roberto the Devil. At eight he went to live with his father in Faro. At the naval school he was hard-working and playful.
- antes: A los ocho fue a vivir con su padre en Faro. En la escuela de la Marina, los compañeros lo llamaban Roberto el Diablo. Era aplicado, audaz y hablador.
  - depois: Sus travesuras en la escuela primaria le valieron el apodo de Roberto el Diablo. A los ocho fue a vivir con su padre en Faro. En la escuela de la Marina fue aplicado y bromista.
- antes: À huit ans, il alla vivre chez son père à Faro. À l’école navale, ses camarades l’appelaient Robert le Diable. Il était appliqué, audacieux et bavard.
  - depois: Ses espiègleries à l’école primaire lui valurent le surnom de Robert le Diable. À huit ans, il alla vivre chez son père à Faro. À l’école navale, il fut appliqué et farceur.
- antes: Mara Taquelim levanta a hipótese.
  - depois: Mara Taquelim levanta a hipótese. A escola de Ponta Delgada que hoje leva o nome dele conta que veio das travessuras de menino.
- antes: Mara Taquelim raises the possibility.
  - depois: Mara Taquelim raises the possibility. The school in Ponta Delgada that now bears his name says it came from his boyhood pranks.
- antes: Mara Taquelim plantea la hipótesis.
  - depois: Mara Taquelim plantea la hipótesis. La escuela de Ponta Delgada que hoy lleva su nombre cuenta que vino de sus travesuras de niño.
- antes: Mara Taquelim avance l’hypothèse.
  - depois: Mara Taquelim avance l’hypothèse. L’école de Ponta Delgada qui porte aujourd’hui son nom raconte qu’il lui vint de ses espiègleries d’enfant.

### ivens.py: Mupei: o livro diz que ele foi duas vezes à África com os autores e que “hoje” (1886) anda contente pela Europa. O texto dizia que não se sabia o destino dele e punha a Europa antes da viagem. Entra a saída da mãe com os panos
Fonte: De Angola á contra-costa, vol. 1, p. 233 a 235, imagens vistas
- antes: Já adulto, acompanhou os dois exploradores em viagens anteriores e andou pelas ruas da Europa.
  - depois: Anos depois, viajou duas vezes à África com os dois exploradores.
- antes: As a grown man he went with the two explorers on earlier journeys and walked the streets of Europe.
  - depois: Years later he travelled to Africa twice with the two explorers.
- antes: Ya adulto, acompañó a los dos exploradores en viajes anteriores y anduvo por las calles de Europa.
  - depois: Años después viajó dos veces a África con los dos exploradores.
- antes: Adulte, il accompagna les deux explorateurs dans des voyages antérieurs et marcha dans les rues d’Europe.
  - depois: Des années plus tard, il se rendit deux fois en Afrique avec les deux explorateurs.
- antes: Depois lhe deu tudo o que tinha trazido.
  - depois: Depois lhe deu tudo o que tinha trazido. Quando ela saiu, duas horas mais tarde, levava muitos panos coloridos.
- antes: Then she gave him everything she had brought.
  - depois: Then she gave him everything she had brought. When she went away, two hours later, she was carrying many coloured cloths.
- antes: Después le dio todo lo que había traído.
  - depois: Después le dio todo lo que había traído. Cuando ella se fue, dos horas más tarde, llevaba muchas telas de colores.
- antes: Puis elle lui donna tout ce qu’elle avait apporté.
  - depois: Puis elle lui donna tout ce qu’elle avait apporté. Quand elle s’en alla, deux heures plus tard, elle emportait beaucoup d’étoffes colorées.
- antes: O livro não diz o que a mãe achou da segunda partida.
  - depois: O livro, de 1886, conta que ele andava contente pela Europa. Não diz o que a mãe achou da segunda partida.
- antes: The book does not say what his mother thought of the second parting.
  - depois: The book, from 1886, says he was happy and going about in Europe. It does not say what his mother thought of the second parting.
- antes: El libro no dice qué pensó la madre de la segunda partida.
  - depois: El libro, de 1886, cuenta que andaba contento por Europa. No dice qué pensó la madre de la segunda partida.
- antes: Le livre ne dit pas ce que la mère pensa de ce second départ.
  - depois: Le livre, de 1886, raconte qu’il allait et venait, content, en Europe. Il ne dit pas ce que la mère pensa de ce second départ.
- antes: O que foi feito de Mupei depois da viagem.
  - depois: O que foi feito de Mupei depois de 1886.
- antes: What became of Mupei after the journey.
  - depois: What became of Mupei after 1886.
- antes: Qué fue de Mupei después del viaje.
  - depois: Qué fue de Mupei después de 1886.
- antes: Ce que devint Mupei après le voyage.
  - depois: Ce que devint Mupei après 1886.

### ivens.py: Msiri: a pele era de leão, não de leopardo
Fonte: De Angola á contra-costa, vol. 2, p. 100, reaberto duas vezes
- antes: sobre uma pele de leopardo
  - depois: sobre uma pele de leão
- antes: on a leopard skin
  - depois: on a lion skin
- antes: sobre una piel de leopardo
  - depois: sobre una piel de león
- antes: sur une peau de léopard
  - depois: sur une peau de lion

### ivens.py: Maria da Fonseca: era uma das mulheres do rei e filha de um comerciante português
Fonte: Museu de Tervuren, os iequês, reaberto
- antes: Maria da Fonseca, mulher de Msiri, que mandava
  - depois: Maria da Fonseca, filha de um comerciante português e uma das mulheres de Msiri, que mandava
- antes: Maria da Fonseca, Msiri’s wife, who held
  - depois: Maria da Fonseca, daughter of a Portuguese trader and one of Msiri’s wives, who held
- antes: Maria da Fonseca, mujer de Msiri, que mandaba
  - depois: Maria da Fonseca, hija de un comerciante portugués y una de las mujeres de Msiri, que mandaba
- antes: Maria da Fonseca, épouse de Msiri, qui avait
  - depois: Maria da Fonseca, fille d’un commerçant portugais et l’une des épouses de Msiri, qui avait

### ivens.py: libambo: o livro o descreve nos outros, mas a lista de perdas mostra que a própria expedição o usou. “Esconde” julgava
Fonte: De Angola á contra-costa, vol. 1, p. XI, linhas 16 a 18, imagem vista; Macola e Hogan (Universidade de Kent), reaberto, para as armas
- antes: A frase esconde metade da conta: a pólvora
  - depois: A frase deixa de fora parte da conta: a pólvora
- antes: The phrase hides half the account: Msiri’s
  - depois: The phrase leaves out part of the account: Msiri’s
- antes: La frase esconde la mitad de la cuenta: la pólvora
  - depois: La frase deja fuera parte de la cuenta: la pólvora
- antes: La formule cache la moitié du compte : la poudre
  - depois: La formule laisse de côté une partie du compte : la poudre
- antes: porto português, nas caravanas de Angola.
  - depois: porto português, nas caravanas de Angola. E a lista de perdas do mesmo livro fala em homens da expedição “fugidos do libambo”.
- antes: a Portuguese port, in caravans from Angola.
  - depois: a Portuguese port, in caravans from Angola. And the list of losses in the same book speaks of men of the expedition who “fled from the libambo”.
- antes: puerto portugués, en las caravanas de Angola.
  - depois: puerto portugués, en las caravanas de Angola. Y la lista de pérdidas del mismo libro habla de hombres de la expedición “huidos del libambo”.
- antes: port portugais, par les caravanes d’Angola.
  - depois: port portugais, par les caravanes d’Angola. Et la liste des pertes du même livre parle d’hommes de l’expédition « enfuis du libambo ».

### ivens.py: morte: “pneumonia” não se confirmou; duas fontes falam em longa doença, agravada por males trazidos da África
Fonte: Portugal, Dicionário Histórico (arqnet.pt), e Câmara Municipal de Palmela, abertos
- antes: Morre de pneumonia, em 28 de janeiro, aos 47 anos.
  - depois: Morre no Dafundo, em 28 de janeiro, aos 47 anos, depois de longa doença.
- antes: Dies of pneumonia on 28 January, aged 47.
  - depois: Dies at Dafundo on 28 January, aged 47, after a long illness.
- antes: Muere de neumonía, el 28 de enero, a los 47 años.
  - depois: Muere en Dafundo, el 28 de enero, a los 47 años, tras una larga enfermedad.
- antes: Meurt d’une pneumonie, le 28 janvier, à 47 ans.
  - depois: Meurt à Dafundo, le 28 janvier, à 47 ans, après une longue maladie.

### ivens.py: segunda foto trocada: sai o cais do Funchal (cópia tirada de uma página do Facebook), entra a carta do rio Zaire coordenada por Capelo e Ivens em 1883. A imagem passa para a primeira seção, que fala do Zaire
Fonte: página do arquivo no Commons, vista: Biblioteca Nacional da França, Cartas e plantas, GEC-362, domínio público, 15.004 x 9.236
- antes: sec='funchal-recepcao-1885'
  - depois: sec='carta-zaire-1883'
- antes: dict(id='acores', h2
  - depois: dict(id='acores', foto=1, h2
- antes: dict(id='hoje', foto=1, h2
  - depois: dict(id='hoje', h2
- antes: Foto antiga de um cais de madeira com bandeiras e guirlandas na praia do Funchal, com gente à espera na ponta
  - depois: Mapa antigo do curso do rio Zaire entre Stanley Pool e o oceano, com serras, afluentes e nomes de povos das duas margens
- antes: Old photograph of a wooden pier with flags and garlands on the beach at Funchal, with people waiting at the end
  - depois: Old map of the course of the Zaire River between Stanley Pool and the ocean, with hills, tributaries and the names of peoples on both banks
- antes: Foto antigua de un muelle de madera con banderas y guirnaldas en la playa de Funchal, con gente esperando en la punta
  - depois: Mapa antiguo del curso del río Zaire entre Stanley Pool y el océano, con sierras, afluentes y nombres de pueblos de las dos orillas
- antes: Photo ancienne d’un appontement de bois orné de drapeaux et de guirlandes sur la plage de Funchal, avec des gens qui attendent au bout
  - depois: Carte ancienne du cours du fleuve Zaïre entre le Stanley Pool et l’océan, avec des reliefs, des affluents et les noms des peuples des deux rives
- antes: Cais enfeitado para receber Capelo e Ivens no Funchal, Madeira, em setembro de 1885. Fotógrafo desconhecido.
  - depois: Carta do curso do rio Zaire, hoje Congo, coordenada por Capelo e Ivens em 1883. Biblioteca Nacional da França.
- antes: Pier decorated to welcome Capelo and Ivens at Funchal, Madeira, in September 1885. Unknown photographer.
  - depois: Map of the course of the Zaire River, now the Congo, coordinated by Capelo and Ivens in 1883. National Library of France.
- antes: Muelle adornado para recibir a Capelo e Ivens en Funchal, Madeira, en septiembre de 1885. Fotógrafo desconocido.
  - depois: Carta del curso del río Zaire, hoy Congo, coordinada por Capelo e Ivens en 1883. Biblioteca Nacional de Francia.
- antes: Appontement décoré pour accueillir Capelo et Ivens à Funchal, à Madère, en septembre 1885. Photographe inconnu.
  - depois: Carte du cours du fleuve Zaïre, aujourd’hui le Congo, coordonnée par Capelo et Ivens en 1883. Bibliothèque nationale de France.
- antes: Cais do Funchal enfeitado para Capelo e Ivens, setembro de 1885, fotógrafo desconhecido.
  - depois: Carta do curso do rio Zaire, de Stanley Pool ao oceano, por Capelo e Ivens, 1883. Biblioteca Nacional da França.
- antes: Pier at Funchal decorated for Capelo and Ivens, September 1885, unknown photographer.
  - depois: Map of the course of the Zaire River, from Stanley Pool to the ocean, by Capelo and Ivens, 1883. National Library of France.
- antes: Muelle de Funchal adornado para Capelo e Ivens, septiembre de 1885, fotógrafo desconocido.
  - depois: Carta del curso del río Zaire, de Stanley Pool al océano, por Capelo e Ivens, 1883. Biblioteca Nacional de Francia.
- antes: Appontement de Funchal décoré pour Capelo et Ivens, septembre 1885, photographe inconnu.
  - depois: Carte du cours du fleuve Zaïre, du Stanley Pool à l’océan, par Capelo et Ivens, 1883. Bibliothèque nationale de France.
- antes: arquivo='Cais de madeira engalanado para a recepção a Capelo e Ivens, Funchal, Setembro de 1885.jpg'
  - depois: arquivo='Commissao de cartographia junto do ministerio de marinha e ultramar. Carta do curso do Rio Zaire, de Stanley pool ao Oceano - coordenada por Capello ; e Ivens - btv1b53021198v.jpg'

### ivens.py: fontes: entram as que confirmaram nascimento, apelido, doença e a carta de 1883
Fonte: páginas abertas nesta leitura
- antes: Infopédia; Sociedade de Geografia de Lisboa. A frase
  - depois: Infopédia; Portugal, Dicionário Histórico; Escola Básica Integrada Roberto Ivens, Ponta Delgada; Biblioteca Nacional da França; Sociedade de Geografia de Lisboa. A frase
- antes: Infopédia; Lisbon Geographical Society. The phrase
  - depois: Infopédia; Portugal, Dicionário Histórico; Escola Básica Integrada Roberto Ivens, Ponta Delgada; National Library of France; Lisbon Geographical Society. The phrase
- antes: Infopédia; Sociedad de Geografía de Lisboa. La frase
  - depois: Infopédia; Portugal, Dicionário Histórico; Escola Básica Integrada Roberto Ivens, Ponta Delgada; Biblioteca Nacional de Francia; Sociedad de Geografía de Lisboa. La frase
- antes: Infopédia ; Société de géographie de Lisbonne. La phrase
  - depois: Infopédia ; Portugal, Dicionário Histórico ; Escola Básica Integrada Roberto Ivens, Ponta Delgada ; Bibliothèque nationale de France ; Société de géographie de Lisbonne. La phrase

### livros/livros_africa_2026_12_28.py: De Angola à contra-costa: entra a lista das perdas; sai “sem ver problema”, que julgava
Fonte: De Angola á contra-costa, vol. 1, p. XI, XII e 274, imagens vistas
- antes: Os autores condenam a escravidão dos mercadores do leste e contam, sem ver problema, que mandaram amarrar homens da própria caravana.
  - depois: Abre com a lista das 69 pessoas que a caravana perdeu, a maioria com nome, causa e lugar. Os autores condenam a escravidão dos mercadores do leste e contam que mandaram amarrar homens da própria caravana.
- antes: The authors condemn slavery among the traders of the east and report, seeing nothing wrong, that they had men of their own caravan tied up.
  - depois: It opens with a list of the 69 people the caravan lost, most of them with name, cause and place. The authors condemn slavery among the traders of the east and report that they had men of their own caravan tied up.
- antes: Los autores condenan la esclavitud de los mercaderes del este y cuentan, sin ver problema, que mandaron atar a hombres de su propia caravana.
  - depois: Se abre con la lista de las 69 personas que perdió la caravana, la mayoría con nombre, causa y lugar. Los autores condenan la esclavitud de los mercaderes del este y cuentan que mandaron atar a hombres de su propia caravana.
- antes: Les auteurs condamnent l’esclavage pratiqué par les marchands de l’est et racontent, sans y voir de mal, qu’ils firent attacher des hommes de leur propre caravane.
  - depois: Il s’ouvre sur la liste des 69 personnes que la caravane perdit, la plupart avec nom, cause et lieu. Les auteurs condamnent l’esclavage pratiqué par les marchands de l’est et racontent qu’ils firent attacher des hommes de leur propre caravane.

### livros/livros_africa_2026_12_28.py: De Benguela às terras de Iaca: só o espanhol dizia em que línguas o livro existe
Fonte: igualar as línguas
- antes: who accused them of deserting him.
  - depois: who accused them of deserting him. In Portuguese and English.
- antes: qui les accusait d’abandon.
  - depois: qui les accusait d’abandon. En portugais et en anglais.

### livros/livros_africa_2026_12_28.py: Como eu atravessei a África: em Londres saíram a portuguesa e a inglesa; a francesa é de Paris (Hachette) e a alemã, de Leipzig (Hirt), as duas de 1881. As 133 gravuras são da edição portuguesa (a inglesa tem 132)
Fonte: folhas de rosto das edições no Gutenberg, no Commons e no Internet Archive; Universidade da Pensilvânia, Online Books
- antes: O livro saiu em Londres em 1881, em português, inglês e outras línguas, com 133 gravuras tiradas dos desenhos do autor.
  - depois: O livro saiu em Londres em 1881, em português e em inglês, e no mesmo ano em francês e alemão. A edição portuguesa traz 133 gravuras tiradas dos desenhos do autor.
- antes: The book came out in London in 1881, in Portuguese, English and other languages, with 133 engravings from the author’s drawings.
  - depois: The book came out in London in 1881, in Portuguese and in English, and the same year in French and German. The Portuguese edition has 133 engravings from the author’s drawings.
- antes: El libro salió en Londres en 1881, en portugués, inglés y otras lenguas, con 133 grabados sacados de los dibujos del autor.
  - depois: El libro salió en Londres en 1881, en portugués y en inglés, y el mismo año en francés y alemán. La edición portuguesa trae 133 grabados sacados de los dibujos del autor.
- antes: Le livre parut à Londres en 1881, en portugais, en anglais et en d’autres langues, avec 133 gravures tirées des dessins de l’auteur.
  - depois: Le livre parut à Londres en 1881, en portugais et en anglais, et la même année en français et en allemand. L’édition portugaise compte 133 gravures tirées des dessins de l’auteur.

### ivens.py: fontes: o artigo de Kent ganha autores (é sobre a guerra em Katanga)
Fonte: Macola e Hogan, Universidade de Kent, reaberto
- antes: artigo sobre as armas no reino de Msiri, Universidade de Kent;
  - depois: Giacomo Macola e Jack Hogan, sobre a guerra e as armas em Katanga, Universidade de Kent;
- antes: article on guns in Msiri’s kingdom, University of Kent;
  - depois: Giacomo Macola and Jack Hogan, on warfare and guns in Katanga, University of Kent;
- antes: artículo sobre las armas en el reino de Msiri, Universidad de Kent;
  - depois: Giacomo Macola y Jack Hogan, sobre la guerra y las armas en Katanga, Universidad de Kent;
- antes: article sur les armes dans le royaume de Msiri, université du Kent ;
  - depois: Giacomo Macola et Jack Hogan, sur la guerre et les armes au Katanga, université du Kent ;

## Conferido sem mudança
- **Separação:** cartas de 10 e 14/2/1878, dez homens com Serpa Pinto, carga dividida em Belmonte, carta dele de 4/4/1878. É 1878, não 1877. Capelo e Ivens partiram do Bié em maio (decisão de 19/5).
- **Serpa Pinto:** 12/11/1877; 12/6 e 14/6 (61 cargas); 20/8; 24/8; 6/9 (balas explosivas, Machauana, recado de Lobossi); três homens, três crianças e duas mulheres; aviso de Mariana; Marcolina (9/2/1879); Pretória (12/2); Durban (19/3); Lisboa (9/6, os companheiros na véspera). Que Mariana é uma das duas mulheres é dedução: o livro não as nomeia ali, mas ela reaparece com ele em fevereiro, e o quadro de Lupi a mostra em Lisboa.
- **Chire:** 8/11/1889, 180 mortos num telegrama britânico, declaração de guerra de 26/10, lugar incerto, tratado de 24/9/1889 com Mlauri, 731, tratado de 11/6/1891 (confirmado em documentos do governo britânico).
- **Capelo e Ivens:** nascimentos e mortes; 13/10/1879 em Luanda; “Não avançaremos mais” (8/6); sete fugas com armas; quarenta carregadores pagos em 21/7/1878 e fuga de Francisco no dia 22, antes do amanhecer; incêndio de 24/7/1879; 24/4/1884; menina enterrada no Ninda; vinte minutos de silêncio, oito chefes, crânios, partida em 2/12; “peste do interior”; Luapula; Zumbo em maio; 4.500 milhas (cerca de 8.300 km); 152 amostras; recepção de 20/9/1885; “somos outros”.
- **Livros:** títulos, editoras e anos conferidos nas folhas de rosto (Imprensa Nacional, Lisboa, 1881; Sampson Low, Londres, 1881) e no registro do Internet Archive (Imprensa Nacional, 1886). Os seis volumes da leitura gratuita abriram e são os certos (dois deles pelo texto integral do Internet Archive, não pela página de entrada que está no link). As três imagens foram vistas.
- **Línguas e cópia:** os trechos mudados dizem o mesmo nas 4 línguas. Não achamos frase copiada nas partes relidas; onde uma correção se parecia com o livro, foi reescrita. As citações entre aspas são curtas.

## Dúvidas que sobram
- **A dissertação de 2008 não reabriu:** o site da universidade respondeu com barreira contra robôs, e o CORE deu erro. Não insistimos. Dela dependem, só pela primeira leitura: 133 folhas, capa cor de vinho, dez páginas estudadas, datas dos desenhos, N’Tenque, a hipótese da ópera e a edição de 1989 (esta vista também em trecho de busca).
- **Quelimane:** o livro diz 26/6; a Marinha e outros, 21/6. O caderno de Palmela fala num telegrama de 25/6, o que não combina com o livro. O perfil dá a data do livro e registra a outra.
- **Morte de Capelo:** 4/5/1917 em três fontes; 5/5 no livro da Academia de Marinha. **Morte de Ivens:** 28/1/1898 em quase todas; um documento da escola diz 29/1, dia do enterro. Mantidas as datas do texto.
- **Índia:** 1871 na maioria das fontes; 1870 no Dicionário Histórico.
- **Página da Marinha** (21/6 e 62 perdas): vista só em trecho de busca.
- **Fotos principais e segundas de Serpa Pinto e Capelo:** não foram revistas; vale o que está em FOTOS.md.
- **Mlauri atacou primeiro:** é o que o governo britânico admitiu ouvir dizer. O texto diz “parecia”.
