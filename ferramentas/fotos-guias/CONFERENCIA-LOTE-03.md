# Conferência das fotos do lote 3 e do reforço do lote 2 (25/12/2026)
Feita por quem não escolheu as fotos. As 40 folhas foram olhadas uma a uma. Os 156 cortes foram desenhados nos dois formatos (galeria 3:2 e mapa 3:4), e 24 fotos com dúvida foram ampliadas em tamanho real.
Lugar: folha e alt comparados. Título, descrição, categorias e posição (`resultados/lote-03.json`) foram relidos em 30 fotos com dúvida; as outras, só pelo título.

**Resultado do lote 3: 152 fotos, 146 aprovadas, 6 reprovadas.** 38 guias: 32 com 4 fotos e 6 com 3. Nenhum guia caiu para 1, então nenhum saiu.
**Reforço do lote 2: 4 fotos, 4 aprovadas.** madeira 7 e 19, ephesus 17 e 2.
`aprovar.py 03` e `aprovar.py 02` rodaram sem erro e gravaram os dois `escolhidas/mapa-lote-*.json`. Nada foi publicado.

## DECIDIR ANTES DE SUBIR: old-havana e dead-sea
**Recomendação: não pôr fotos novas nesses dois guias agora.** Uma galeria bonita convida a ir, e os avisos de hoje pedem o contrário. As 7 fotos estão boas e ficam guardadas.
Atenção: elas AINDA ESTÃO em `mapa-lote-03.json`, porque a decisão não é desta conferência. Ao subir esse arquivo, o mapa passa a mostrá-las sozinho na rotina das 5h50.

| Guia | Aviso oficial | Fonte |
|---|---|---|
| old-havana | Reino Unido: só viagem essencial a Cuba inteira. Falta combustível (também para aviões), a rede elétrica caiu várias vezes, voos suspensos. Atualizado em 25/09/2026, vigente em 25/12/2026 | https://www.gov.uk/foreign-travel-advice/cuba |
| old-havana | EUA: nível 2 de 4 (crime e energia), de 07/05/2025. É bem mais antigo que a crise de 2026 | https://travel.state.gov/traveladvisories/advisory/ |
| dead-sea (lado da Jordânia) | EUA: nível 3, reconsiderar a viagem, de 23/10/2026 | https://travel.state.gov/en/international-travel/travel-advisories/destination.jor.html |
| dead-sea (lado da Jordânia) | Reino Unido: contra viagem a até 3 km da fronteira com a Síria; não cita o Mar Morto. Atualizado em 18/11/2026, vigente em 24/12/2026 | https://www.gov.uk/foreign-travel-advice/jordan |
| dead-sea (lado de Israel, foto de Massada) | EUA: nível 3, de 23/10/2026 | https://travel.state.gov/traveladvisories/advisory/ |
| dead-sea (lado de Israel e Cisjordânia) | Reino Unido: contra viagem a algumas áreas, e só viagem essencial à maior parte da Cisjordânia; não cita o Mar Morto nem Massada. Atualizado em 01/12/2026, vigente em 25/12/2026 | https://www.gov.uk/foreign-travel-advice/israel |

**Itamaraty: páginas não abertas** (pedem verificação de pessoa, e não contornei). Vi só trechos na busca:
- Oriente Médio, atualizado em 17/08/2026: não viajar para Israel; evitar viagem não essencial à Jordânia e à Cisjordânia. Não sei se mudou depois.
- Cuba: a embaixada em Havana alerta que pode faltar ambulância por falta de combustível. Há também uma nota recente do Itamaraty, "Ameaças a Cuba", sobre exercícios militares dos EUA perto da ilha. **Alguém precisa abrir as duas no navegador.**

A diferença entre os dois: Cuba tem aviso para o país inteiro e é o caso mais claro. No Mar Morto a dúvida é maior: o Reino Unido não veta a margem, mas os EUA e o Itamaraty pedem para reconsiderar ou evitar.
Os alertas que já estão nas duas páginas devem ser comparados com estes. Não reli as páginas; a nota do repo sobre dead-sea ainda cita os EUA de agosto.

Para segurar os dois, colar em `fora.txt` e rodar `aprovar.py 03` de novo (ficam 139 fotos em 36 guias). Para liberar depois, apagar as linhas:
```
old-havana 4   # aviso de viagem, segurar
old-havana 7   # aviso de viagem, segurar
old-havana 17   # aviso de viagem, segurar
dead-sea 29   # aviso de viagem, segurar
dead-sea 14   # aviso de viagem, segurar
dead-sea 23   # aviso de viagem, segurar
dead-sea 4   # aviso de viagem, segurar
```

## Reprovadas (em `fora.txt`)
| Guia | n | Motivo |
|---|---|---|
| lhasa-potala-palace | 6 | Monge sentado à esquerda, sorrindo, com rosto identificável em tamanho real |
| old-havana | 18 | Passageiro do carro rosa de frente, com rosto identificável em tamanho real |
| route-66 | 7 | Luz estourada, mole em tamanho real e pequena (1836 px) |
| mesa-verde-national-park | 8 | Escura, com o céu quase branco; o cânion não se destaca |
| great-smoky-mountains-appalachian-trail | 19 | Azul artificial na água e nas pedras, sombras sem detalhe |
| rovaniemi-finnish-lapland | 28 | Já estava fora: o Commons não trouxe o nome do autor. Se o nome for confirmado, a foto é boa e pode voltar |

Sem reserva escolhida: os seis guias ficam com 3 fotos, que fecham a grade sem espaço vazio.

## De onde o aprovar.py lê
Alt e foco vêm de `escolhidas/lote-NN*.json`. De `prontas/` ele só usa o campo `problema`. Corrigir em `escolhidas/` e rodar `aprovar.py` basta; não é preciso gerar de novo. As folhas de `conferencia/` continuam mostrando o corte antigo.

## Cortes corrigidos (campo `foco`)
Desenhados de novo e olhados.

| Foto | Antes | Depois | Por quê |
|---|---|---|---|
| great-smoky-mountains-appalachian-trail 4 | [0.75, 0.55] | [0.9, 0.55] | a casa de madeira saía cortada |
| hadrians-wall 29 | [0.45, 0.45] | [0.45, 0.2] | na galeria faltavam o horizonte e a muralha ao longe |
| killarney-national-park 1 | [0.65, 0.45] | [0.8, 0.45] | a estrada quase não aparecia |
| knossos-minoan-crete 23 | [0.5, 0.45] | [0.9, 0.45] | as colunas vermelhas ficavam fora |
| mesa-verde-national-park 5 | [0.75, 0.45] | [0.9, 0.45] | a torre, que é o assunto, ficava na borda |
| na-pali-coast 12 | [0.45, 0.4] | [0.2, 0.4] | o alt fala do mar, que ficava fora |
| old-havana 7 | [0.55, 0.4] | [0.75, 0.4] | o castelo saía pela metade |
| svalbard 10 | [0.6, 0.55] | [0.72, 0.55] | o hotel saía cortado |

## Alts corrigidos

**aoraki-mount-cook 10**: faltava o lugar
- pt, antes: Mueller Hut, abrigo vermelho de montanha entre pedras e neve
- pt, depois: Mueller Hut, abrigo vermelho de montanha entre pedras e neve, no Parque Nacional Aoraki / Monte Cook
- en, antes: Mueller Hut, a red mountain hut among rocks and snow
- en, depois: Mueller Hut, a red mountain hut among rocks and snow, in Aoraki / Mount Cook National Park
- es, antes: Mueller Hut, refugio rojo de montaña entre piedras y nieve
- es, depois: Mueller Hut, refugio rojo de montaña entre piedras y nieve, en el Parque Nacional Aoraki / Monte Cook
- fr, antes: Mueller Hut, refuge de montagne rouge entre rochers et neige
- fr, depois: Mueller Hut, refuge de montagne rouge entre rochers et neige, dans le parc national Aoraki / Mont Cook

**everglades-national-park 26**: o céu não está claro: há nuvens douradas
- pt, antes: Duas pessoas de caiaque, de costas, em água calma sob céu claro, nos Everglades
- pt, depois: Duas pessoas de caiaque, de costas, em água calma, sob nuvens douradas pelo sol baixo, nos Everglades
- en, antes: Two kayakers seen from behind on calm water under a pale sky in the Everglades
- en, depois: Two kayakers seen from behind on calm water, under clouds turned golden by the low sun, in the Everglades
- es, antes: Dos personas en kayak, de espaldas, en aguas tranquilas bajo un cielo claro, en los Everglades
- es, depois: Dos personas en kayak, de espaldas, en aguas tranquilas, bajo nubes doradas por el sol bajo, en los Everglades
- fr, antes: Deux kayakistes vus de dos sur une eau calme, sous un ciel clair, dans les Everglades
- fr, depois: Deux kayakistes vus de dos sur une eau calme, sous des nuages dorés par le soleil bas, dans les Everglades

**glacier-national-park-montana 16**: o nome em espanhol lembrava o parque Los Glaciares, da Argentina
- es, antes: Isla Wild Goose en el lago Saint Mary, rodeada de montañas, en el Parque Nacional de los Glaciares de Montana
- es, depois: Isla Wild Goose en el lago Saint Mary, rodeada de montañas, en el Parque Nacional Glacier, en Montana

**glencoe-scottish-highlands 10**: faltava o arbusto de frutos vermelhos, que ocupa a frente
- pt, antes: Loch Bà e o capim dourado da charneca de Rannoch Moor, no outono
- pt, depois: Loch Bà atrás de um arbusto com frutos vermelhos e capim dourado, em Rannoch Moor, no outono
- en, antes: Loch Bà and the golden grass of Rannoch Moor in autumn
- en, depois: Loch Bà behind a shrub with red berries and golden grass, on Rannoch Moor in autumn
- es, antes: Loch Bà y la hierba dorada del páramo de Rannoch Moor, en otoño
- es, depois: Loch Bà detrás de un arbusto con frutos rojos y hierba dorada, en Rannoch Moor, en otoño
- fr, antes: Le Loch Bà et les herbes dorées de la lande de Rannoch Moor, en automne
- fr, depois: Le Loch Bà derrière un arbuste à baies rouges et des herbes dorées, à Rannoch Moor, en automne

**huascaran-cordillera-blanca 28**: faltava a pessoa remando, que é o centro da foto
- pt, antes: Barcos a remo verdes na margem da lagoa de Llanganuco, com uma montanha ao fundo
- pt, depois: Pessoa remando um barco verde na lagoa de Llanganuco, com outros barcos na margem e uma montanha ao fundo
- en, antes: Green rowing boats on the shore of Lake Llanganuco, with a mountain behind
- en, depois: Person rowing a green boat on Lake Llanganuco, with other boats on the shore and a mountain behind
- es, antes: Botes de remos verdes en la orilla de la laguna de Llanganuco, con una montaña al fondo
- es, depois: Persona remando en un bote verde en la laguna de Llanganuco, con otros botes en la orilla y una montaña al fondo
- fr, antes: Barques vertes sur la rive du lac de Llanganuco, devant une montagne
- fr, depois: Personne ramant dans une barque verte sur le lac de Llanganuco, avec d'autres barques sur la rive et une montagne au fond

**mesa-verde-national-park 16**: faltava o lugar
- pt, antes: Cômodos e paredes de pedra da Balcony House, abrigados sob o penhasco
- pt, depois: Cômodos e paredes de pedra da Balcony House, abrigados sob o penhasco, em Mesa Verde
- en, antes: Stone rooms and walls of Balcony House, sheltered beneath the cliff
- en, depois: Stone rooms and walls of Balcony House, sheltered beneath the cliff, in Mesa Verde
- es, antes: Estancias y muros de piedra de Balcony House, al abrigo del acantilado
- es, depois: Estancias y muros de piedra de Balcony House, al abrigo del acantilado, en Mesa Verde
- fr, antes: Pièces et murs de pierre de Balcony House, à l'abri sous la falaise
- fr, depois: Pièces et murs de pierre de Balcony House, à l'abri sous la falaise, à Mesa Verde

**na-pali-coast 9**: "Randonneur" dava gênero masculino a quem só se vê de costas
- fr, antes: Randonneur avec un sac à dos montant un passage rocheux en forêt, sur le sentier Kalalau
- fr, depois: Personne avec un sac à dos montant un passage rocheux en forêt, sur le sentier Kalalau

**olympic-national-park 14**: dizia "até a areia", mas a praia é de pedras
- pt, antes: Praia de pedras Ruby Beach, com rochedos no mar e mata até a areia
- pt, depois: Praia de pedras Ruby Beach, com rochedos no mar e mata até a beira da praia

**rocky-mountain-national-park 18**: faltava o lugar
- pt, antes: Tundra de altitude com pedras e capim baixo, e montanhas com neve ao fundo
- pt, depois: Tundra de altitude com pedras e capim baixo, e montanhas com neve ao fundo, no Parque Nacional das Montanhas Rochosas
- en, antes: High alpine tundra with rocks and low grass, and snowy mountains behind
- en, depois: High alpine tundra with rocks and low grass, and snowy mountains behind, in Rocky Mountain National Park
- es, antes: Tundra de altura con piedras y hierba baja, y montañas con nieve al fondo
- es, depois: Tundra de altura con piedras y hierba baja, y montañas con nieve al fondo, en el Parque Nacional de las Montañas Rocosas
- fr, antes: Toundra d'altitude avec des pierres et une herbe rase, devant des montagnes enneigées
- fr, depois: Toundra d'altitude avec des pierres et une herbe rase, devant des montagnes enneigées, dans le parc national de Rocky Mountain

**svalbard 10**: uma das casas é ocre, e o prédio principal é o antigo hotel
- pt, antes: Casas vermelhas de madeira de Ny-Ålesund, com montanhas nevadas ao fundo
- pt, depois: Casas de madeira vermelhas e ocre de Ny-Ålesund, com o antigo hotel Nordpol e montanhas nevadas ao fundo
- en, antes: Red wooden houses in Ny-Ålesund, with snowy mountains behind
- en, depois: Red and ochre wooden houses in Ny-Ålesund, with the old Nordpol Hotel and snowy mountains behind
- es, antes: Casas rojas de madera de Ny-Ålesund, con montañas nevadas al fondo
- es, depois: Casas de madera rojas y ocres de Ny-Ålesund, con el antiguo hotel Nordpol y montañas nevadas al fondo
- fr, antes: Maisons rouges en bois de Ny-Ålesund, avec des montagnes enneigées au fond
- fr, depois: Maisons en bois rouges et ocre de Ny-Ålesund, avec l'ancien hôtel Nordpol et des montagnes enneigées au fond

**transylvania 17**: os degraus parecem de madeira; de pedra são as muretas
- pt, antes: Escadaria coberta de madeira, com degraus de pedra, em Sighișoara
- pt, depois: Escadaria coberta de madeira, com muretas de pedra dos lados, em Sighișoara
- en, antes: Covered wooden stairway with stone steps in Sighișoara
- en, depois: Covered wooden stairway with low stone walls on both sides, in Sighișoara
- es, antes: Escalera cubierta de madera, con peldaños de piedra, en Sighișoara
- es, depois: Escalera cubierta de madera, con muretes de piedra a los lados, en Sighișoara
- fr, antes: Escalier couvert en bois, aux marches de pierre, à Sighișoara
- fr, depois: Escalier couvert en bois, bordé de murets de pierre, à Sighișoara

No reforço não foi preciso corrigir nada.

## Aprovadas com ressalva
- **Pessoas ao longe:** lhasa 9 (multidão na praça; uma senhora em primeiro plano, de lado, com rosto pequeno), lhasa 11, sognefjord 26, samaria 36, everglades 26, colca 33, old-havana 17, ephesus 17 e 2. De costas ou pequenas demais para reconhecer.
- **As mais fracas entre as aprovadas:** picos 6 (céu sem detalhe e azul forte nas bordas), picos 3 (sem profundidade), picos 18 (um pouco mole), mulafossur 5 (cinza), colca 32 (beija-flor contra a luz), transylvania 27 (céu branco).
- **Cor carregada:** colca 33 e route-66 10.
- **route-66 28:** o nome do motel está em destaque, mas é o letreiro histórico, que é o assunto.
- **Corte que não cabe inteiro:** no mapa, condor (colca 3), veado (killarney 4), barcos (lake-district 11 e 4), jarros (knossos 13), viscacha (huascaran 18). Na galeria, igreja de Borgund (sognefjord 20), portão da torre (transylvania 27), flores (aoraki 30) e bomba (route-66 23). Tocando na foto da galeria, ela abre inteira.
- **Longe do ponto do guia, mas o alt diz o lugar:** trolltunga 6 e 1, glencoe 6, rovaniemi 13, svalbard 2.

## Contagem
- Lote 3, com 3 fotos: lhasa-potala-palace, old-havana, great-smoky-mountains-appalachian-trail, route-66, mesa-verde-national-park, rovaniemi-finnish-lapland. Os outros 32 têm 4. Total: 146.
- Lote 2: madeira-levadas-and-peaks e ephesus têm 6; os outros 18 têm 4. Total: 84.
- **As 80 fotos antigas do lote 2 continuam todas**, na mesma ordem e sem nenhum campo mudado (comparado com o arquivo de antes). Entraram só as 4 novas.
- Nenhuma foto repetida entre os lotes 2 e 3.

## Não conferido
- As páginas dos arquivos no Commons: licença de hoje e pedidos de crédito escritos no texto.
- Se cada lugar das fotos é citado no texto do guia.
- Se estão abertos hoje: Caminito del Rey, travessia do Tongariro, trilha Kalalau, garganta de Samaria, Ciudad Perdida, Levada das 25 Fontes, Sala do Trono de Cnossos. As fotos e os alts não afirmam isso.
- mesa-verde 16: a página oficial, vista só em trecho da busca, diz que as visitas às moradias do penhasco fecham no inverno e que as de 2026 iam de maio a outubro, com reserva. O guia deve dizer isso: https://www.nps.gov/meve/planyourvisit/conditions.htm
- As traduções foram lidas por mim, não por falante nativo de cada língua.
- Como a galeria fica na página, no claro e no escuro.
