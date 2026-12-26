# Camada Castelos em francês e Mapa da aventura v106 (26/12/2026)
**Nada foi publicado.** Gerador: `gerar.py`. Teste: `node teste/teste.js`. Tradução editável: `castelos-fr.txt`. Nenhum arquivo antigo foi mexido.

## O que muda
1. As 30 fichas de Castelos e fortalezas passam a ter francês, traduzido do português: 150 textos, 133 em francês e 17 nomes e datas que ficam iguais. **Falta segunda leitura**: tabela no fim.
2. Correções de língua:
   - pt, Kronborg: "mar do Norte" para "Mar do Norte", como na ficha de Dunnottar.
   - es, Kronborg: "mide solo 4 kilómetros" para "tiene solo 4 kilómetros de ancho" (faltava dizer que é a largura).
   - es, Himeji: "recuerdan una garza" para "recuerdan a una garza".
3. Dois erros de fato, confirmados em fonte oficial aberta e corrigidos nas 4 línguas:

| Ficha | Antes | Agora | Fonte |
|---|---|---|---|
| Alhambra | Colombo assinou o contrato da viagem na Alhambra, em 17 de abril | O contrato foi assinado em 17 de abril em Santa Fé, perto de Granada | [Unesco, Memória do Mundo](https://media.unesco.org/sites/default/files/webform/mow001/santa_fe_capitulations.pdf). A linha do tempo da WAS já dizia Santa Fé |
| Palácio da Pena | Pico mais alto da serra de Sintra | Segundo ponto mais alto | [Turismo oficial de Sintra](https://visitsintra.travel/en/visit/monuments/national-palace-of-pena): só a Cruz Alta, com 528 m, é mais alta |

Para desfazer uma correção: tirar a linha da lista `MUDA` em `gerar.py`, acertar `castelos-fr.txt` e gerar com número novo se a v4 já estiver no ar.

## Arquivos novos em `v1/mapa-aventura/`
| Arquivo | integrity |
|---|---|
| `mapa-castelos-v4.json` | `sha384-ywegJ7gTeHqgZZyZT97H1NCsNWPrXFproOmh5zUAQAF3rdCpI9a2CGrbMBQg/1p7` |
| `mapa-aventura-v106.js` | `sha384-eBxnl5hGpSiR1CrN6gQ/66aEItTxcCm25b1WC3M/5v51QFqgBZZqZ06CoIGMXI4j` |

Os dicionários continuam `dados-v5`: a camada leva as traduções dentro do próprio arquivo. A v106 é a v105 com o endereço dos castelos trocado e uma linha de cabeçalho.

## Onde trocar
1. Enviar os 2 arquivos, mais os da v105 que ainda não estiverem no ar (`mapa-cavernas-v5.json` e os 3 `dados-v5`), e esperar 200 em todos. **Se o script entrar antes do `.json`, a camada Castelos some.**
2. Rodapé da página do mapa: pôr `mapa-aventura-v106.js` no lugar da versão que estiver lá. Só essa linha. Com `integrity`, precisa também de `crossorigin="anonymous"`.

**Desfazer:** voltar para `mapa-aventura-v105.js`.

## Conferido
- `node --check` certo.
- Carregador verdadeiro da v105 e da v106 nas 4 línguas: mesma estrutura, 0 traduções perdidas em en, es e fr. As outras 11 camadas que passam pelo tradutor saem idênticas.
- Coordenadas, fotos, créditos, links e avisos de viagem iguais. Números e séculos batem com o português.
- Os avisos de Irã, Síria e Etiópia já tinham francês. Foram lidos contra o português: mesma força, não mexi.
- O nome em francês volta ao nome em português, então as ligações com guias e exploradores seguem.

**Não conferido:** o mapa não foi aberto num navegador, nem em claro e escuro, nem no celular. Não há estilo novo.

## Fatos duvidosos (não mexi)
| Ficha | O que diz | Dúvida |
|---|---|---|
| Masada | Ficha sem aviso | `v1/alerta/alertas.json` traz Israel com aviso: EUA nível 3 de 4 e Reino Unido contra viagens a partes do país. Irã, Síria e Etiópia têm aviso na ficha. **É a mais importante.** Já estava na lista de fichas a rever |
| Arg-e Bam | "A maior construção de adobe do mundo", sem falar do terremoto | O sismo de 26/12/2003 destruiu grande parte da cidadela, depois restaurada. A página de recordes da WAS já conta isso |
| Forte de Amber | séc. XVII | O turismo oficial da Índia dá 1592, século XVI |
| Castillo San Felipe de Barajas | Começou em 1639 | As fontes divergem. A gestora das fortificações de Cartagena fala em ordem de 1647 e primeira parte pronta em 1657; outras dão 1536, com ampliação em 1639 |
| Castelo dos Mouros | séculos VIII e IX | A gestora Parques de Sintra diz "cerca do século X"; o Visit Portugal diz século VIII |
| Alcázar de Segóvia | Incêndio no século XIII | Em 1258 houve um desabamento; umas fontes falam em incêndio por raio, outras só em desabamento |
| Alhambra | Colombo apresentou os planos na Alhambra | Não achei fonte oficial. Mantido |
| Casa da Torre | "a torre hexagonal é hoje a capela" | Não achei fonte oficial. Mantido |

Fora Alhambra e Pena, as fontes desta tabela foram vistas só no resumo da busca, não abertas. Foram 11 consultas ao todo.

A reportagem Muralhas (`/mundo-was/castles`) é a origem destas fichas e pode ter os mesmos dois erros, Alhambra e Pena. Não está no repositório e não foi aberta.

## Escolhas do francês para a segunda leitura
- Nomes consagrados: Massada, Aït-ben-Haddou, Fasil Ghebi, Elseneur (Helsingør), lac Léman, Carthagène des Indes, Château des Maures, Alcazar de Ségovie, trouée de Homs, Côte-de-l’Or, Rois catholiques.
- Os três "lagos de água salgada" de Eilean Donan: *lochs d’eau salée*. "Ilha de maré": *île accessible à marée basse*.
- "~180 m" virou *environ 180 m*.
- "Castelos de escravizados": *châteaux de la traite des esclaves*. "Africanos escravizados": *Africains réduits en esclavage*.
- "D. Fernando II": *le roi Ferdinand II*, como no inglês, para não confundir com o de Aragão.
- "Disputa de Eltz": *querelle d’Eltz*. Não achei forma consagrada.
- "Fort des Rois mages" traduz o nome, como já fazem o inglês e o espanhol.

## Tabela pt x fr

| Português | Francês |
|---|---|
| Castelos e fortalezas | Châteaux et forteresses |
| Europa | Europe |
| Oriente Médio | Moyen-Orient |
| Ásia | Asie |
| África | Afrique |
| Américas | Amériques |
| O lugar | Le site |
| Ler na reportagem Muralhas | Lire dans le reportage Murailles |
| Sigiriya | (igual) |
| séc. V · Patrimônio Mundial | Ve siècle · Patrimoine mondial |
| Sri Lanka | (igual) |
| Coluna de granito de ~180 m sobre a floresta. | Colonne de granite d’environ 180 m au-dessus de la forêt. |
| No fim do século V, o rei Kashyapa (477–495) levou o palácio para o alto de uma coluna de granito de cerca de 180 metros que sobe da floresta. Lá embaixo ficaram jardins com espelhos d’água, afrescos de mulheres pintados na pedra e a muralha polida chamada Muro do Espelho. | À la fin du Ve siècle, le roi Kashyapa (477–495) installa son palais au sommet d’une colonne de granite d’environ 180 mètres qui s’élève de la forêt. En bas se trouvaient des jardins avec des miroirs d’eau, des fresques de femmes peintes sur la roche et la muraille polie appelée le Mur du miroir. |
| Masada | Massada |
| séc. I a.C. · Patrimônio Mundial | Ier siècle av. J.-C. · Patrimoine mondial |
| Israel | Israël |
| Planalto isolado sobre o Mar Morto. | Plateau isolé au-dessus de la mer Morte. |
| Herodes, o Grande, fortificou este planalto isolado à beira do deserto da Judeia, com o Mar Morto lá embaixo. Foi o último reduto dos rebeldes judeus na Primeira Guerra Judaico-Romana: os romanos construíram uma rampa gigante para chegar às muralhas, e a fortaleza caiu em 73 ou 74. | Hérode le Grand fortifia ce plateau isolé en bordure du désert de Judée, avec la mer Morte en contrebas. Ce fut le dernier bastion des rebelles juifs lors de la première guerre judéo-romaine : les Romains construisirent une rampe géante pour atteindre les murailles, et la forteresse tomba en 73 ou 74. |
| Forte de Mehrangarh | Fort de Mehrangarh |
| 1459 | (igual) |
| Índia | Inde |
| Morro 122 m acima da planície de Jodhpur. | Colline à 122 m au-dessus de la plaine de Jodhpur. |
| Rao Jodha fundou o forte em 1459 no alto de um morro que se ergue 122 metros acima da planície onde cresceria Jodhpur, a cidade azul do Rajastão. A maior parte do que se vê hoje é do século XVII: muralhas que parecem continuar a rocha e, lá dentro, palácios de arenito com janelas rendadas. | Rao Jodha fonda le fort en 1459 au sommet d’une colline qui s’élève à 122 mètres au-dessus de la plaine où allait grandir Jodhpur, la ville bleue du Rajasthan. La plus grande partie de ce que l’on voit aujourd’hui date du XVIIe siècle : des murailles qui semblent prolonger la roche et, à l’intérieur, des palais de grès aux fenêtres ajourées comme de la dentelle. |
| Castelo de Predjama | Château de Predjama |
| citado desde 1274 | mentionné dès 1274 |
| Eslovênia | Slovénie |
| Dentro da boca de uma gruta. | Dans l’entrée d’une grotte. |
| Citado pela primeira vez em 1274, o castelo foi construído dentro da boca de uma gruta, sob um arco natural no meio de um paredão. Por trás dele, túneis da caverna levavam para fora da montanha. | Mentionné pour la première fois en 1274, le château a été construit dans l’entrée d’une grotte, sous une arche naturelle au milieu d’une paroi rocheuse. Derrière lui, des tunnels de la grotte menaient hors de la montagne. |
| Castelo de Spiš | Château de Spiš |
| séc. XII · Patrimônio Mundial (1993) | XIIe siècle · Patrimoine mondial (1993) |
| Eslováquia | Slovaquie |
| Morro de travertino sobre os campos. | Colline de travertin au-dessus des champs. |
| A primeira referência é de 1120. O castelo se espalha por 3,9 hectares no alto de um morro de travertino, a pedra que as fontes de água mineral depositam, e é um dos maiores conjuntos de castelo da Europa Central. | La première mention date de 1120. Le château s’étend sur 3,9 hectares au sommet d’une colline de travertin, la pierre que déposent les sources d’eau minérale, et c’est l’un des plus grands ensembles castraux d’Europe centrale. |
| Castelo de Dunnottar | Château de Dunnottar |
| séc. XV–XVI | XVe–XVIe siècles |
| Escócia | Écosse |
| Promontório sobre o Mar do Norte. | Promontoire au-dessus de la mer du Nord. |
| Ocupa um promontório de paredes verticais sobre o Mar do Norte, ligado à terra por uma faixa estreita. Em 1651 e 1652, quando as tropas de Oliver Cromwell cercaram o castelo, as Honras da Escócia, as joias da coroa, estavam lá dentro. | Il occupe un promontoire aux parois verticales au-dessus de la mer du Nord, relié à la terre par une étroite bande. En 1651 et 1652, quand les troupes d’Oliver Cromwell assiégèrent le château, les Honneurs d’Écosse, les joyaux de la Couronne, se trouvaient à l’intérieur. |
| Eilean Donan | (igual) |
| séc. XIII | XIIIe siècle |
| Ilha de maré onde se encontram três lagos. | Île accessible à marée basse, à la rencontre de trois lochs. |
| Uma pequena ilha de maré no ponto em que se encontram três lagos de água salgada, o Loch Duich, o Loch Long e o Loch Alsh, nas Terras Altas do oeste. O castelo foi destruído em 1719, durante um levante jacobita, e ficou em ruínas por quase dois séculos, até ser reconstruído no começo do século XX. | Une petite île accessible à marée basse, au point où se rencontrent trois lochs d’eau salée, le Loch Duich, le Loch Long et le Loch Alsh, dans l’ouest des Highlands. Le château fut détruit en 1719, lors d’un soulèvement jacobite, et resta en ruine pendant près de deux siècles, jusqu’à sa reconstruction au début du XXe siècle. |
| Castelo de Chillon | Château de Chillon |
| séc. XI | XIe siècle |
| Suíça | Suisse |
| Ilha de calcário no lago de Genebra. | Île calcaire dans le lac Léman. |
| Ergue-se numa pequena ilha de calcário, de margens íngremes, no lago de Genebra, entre Montreux e Villeneuve, com os Alpes logo atrás. A torre quadrada é do século XI e o castelo foi ampliado pelos condes de Saboia no século XIII, para controlar a estrada entre o lago e a montanha. | Il se dresse sur une petite île calcaire aux rives escarpées, dans le lac Léman, entre Montreux et Villeneuve, avec les Alpes juste derrière. La tour carrée date du XIe siècle et le château fut agrandi par les comtes de Savoie au XIIIe siècle, pour contrôler la route entre le lac et la montagne. |
| Olavinlinna | (igual) |
| 1475 | (igual) |
| Finlândia | Finlande |
| Ilha rochosa num estreito de lagos. | Île rocheuse dans un détroit entre des lacs. |
| Erik Axelsson Tott, nobre do reino sueco, fundou o castelo em 1475 numa ilha rochosa do estreito de Kyrönsalmi, na região dos lagos de Savonlinna, para defender a fronteira oriental. A defesa era a própria água: a correnteza forte do estreito dificultava o cerco e impedia o gelo de fechar por completo no inverno. | Erik Axelsson Tott, noble du royaume de Suède, fonda le château en 1475 sur une île rocheuse du détroit de Kyrönsalmi, dans la région des lacs de Savonlinna, pour défendre la frontière orientale. La défense, c’était l’eau elle-même : le fort courant du détroit rendait le siège difficile et empêchait la glace de se refermer complètement en hiver. |
| Kronborg | (igual) |
| 1574–1585 · Patrimônio Mundial (2000) | 1574–1585 · Patrimoine mondial (2000) |
| Dinamarca | Danemark |
| Estreito de 4 km entre o Báltico e o Mar do Norte. | Détroit de 4 km entre la Baltique et la mer du Nord. |
| Na ponta de Helsingør, onde o estreito de Øresund entre a Dinamarca e a Suécia tem só 4 quilômetros de largura, o rei Frederico II reconstruiu o castelo entre 1574 e 1585. Dali a coroa cobrava o pedágio do Sund de todos os navios que entravam ou saíam do Báltico. | À la pointe d’Elseneur (Helsingør), où le détroit de l’Øresund, entre le Danemark et la Suède, n’a que 4 kilomètres de large, le roi Frédéric II reconstruisit le château entre 1574 et 1585. De là, la Couronne percevait le péage du Sund sur tous les navires qui entraient dans la Baltique ou en sortaient. |
| Arg-e Bam | (igual) |
| origem aquemênida · Patrimônio Mundial | origine achéménide · Patrimoine mondial |
| Irã | Iran |
| Oásis de barro na Rota da Seda. | Oasis de terre crue sur la route de la soie. |
| A maior construção de adobe do mundo: uma cidade fortificada inteira, de barro cru, na beira do deserto, num oásis da Rota da Seda. Suas origens remontam à época aquemênida. | La plus grande construction en adobe du monde : une ville fortifiée entière, en terre crue, au bord du désert, dans une oasis de la route de la soie. Ses origines remontent à l’époque achéménide. |
| Aït Benhaddou | Aït-ben-Haddou |
| desde o séc. XI · Patrimônio Mundial (1987) | depuis le XIe siècle · Patrimoine mondial (1987) |
| Marrocos | Maroc |
| Aldeia de terra na rota das caravanas. | Village de terre sur la route des caravanes. |
| Um ksar, aldeia fortificada de casas e torres de terra, que sobe a encosta de um morro no vale do Ounila, ao pé do Alto Atlas, na antiga rota das caravanas entre o Saara e Marrakech. O lugar é fortificado desde o século XI, mas nenhuma das construções atuais é anterior ao século XVII: o barro se desfaz e é refeito a cada geração. | Un ksar, village fortifié de maisons et de tours en terre, qui gravit le versant d’une colline dans la vallée de l’Ounila, au pied du Haut Atlas, sur l’ancienne route des caravanes entre le Sahara et Marrakech. Le lieu est fortifié depuis le XIe siècle, mais aucune des constructions actuelles n’est antérieure au XVIIe siècle : la terre s’effrite et elle est refaite à chaque génération. |
| Krak des Chevaliers | (igual) |
| séc. XII–XIII · Patrimônio Mundial | XIIe–XIIIe siècles · Patrimoine mondial |
| Síria | Syrie |
| Morro de 650 m sobre a passagem de Homs. | Colline de 650 m au-dessus de la trouée de Homs. |
| Os cavaleiros hospitalários fizeram desta fortaleza, no alto de um morro de 650 metros que controla a passagem de Homs entre o interior e o Mediterrâneo, o maior castelo das Cruzadas. Tem dois anéis de muralhas, um dentro do outro. | Les chevaliers hospitaliers firent de cette forteresse, au sommet d’une colline de 650 mètres qui contrôle la trouée de Homs entre l’intérieur des terres et la Méditerranée, le plus grand château des croisades. Elle possède deux enceintes de murailles, l’une à l’intérieur de l’autre. |
| Castel del Monte | (igual) |
| década de 1240 · Patrimônio Mundial (1996) | années 1240 · Patrimoine mondial (1996) |
| Itália | Italie |
| Octógono sozinho num morro das Murge. | Octogone isolé sur une colline des Murges. |
| O imperador Frederico II mandou construí-lo nos anos 1240, sozinho no alto de um morro a 540 metros de altitude, nas Murge, na Apúlia. É um octógono perfeito, com oito torres octogonais e oito salas em cada andar. | L’empereur Frédéric II le fit construire dans les années 1240, isolé au sommet d’une colline à 540 mètres d’altitude, dans les Murges, dans les Pouilles. C’est un octogone parfait, avec huit tours octogonales et huit salles à chaque étage. |
| Alhambra | (igual) |
| desde 1238 · Patrimônio Mundial | depuis 1238 · Patrimoine mondial |
| Espanha | Espagne |
| Colina de Sabika, contraforte da Serra Nevada. | Colline de la Sabika, contrefort de la Sierra Nevada. |
| Muhammad I, fundador da dinastia nacérida, começou a fortaleza-palácio em 1238 no alto da colina de Sabika, um contraforte da Serra Nevada sobre Granada, com os picos nevados ao fundo. Em janeiro de 1492 Cristóvão Colombo estava lá quando Granada se rendeu aos Reis Católicos, e foi na Alhambra que ele apresentou seus planos. O contrato da viagem às Índias foi assinado em 17 de abril em Santa Fé, perto de Granada. | Muhammad Ier, fondateur de la dynastie nasride, commença la forteresse-palais en 1238 au sommet de la colline de la Sabika, un contrefort de la Sierra Nevada au-dessus de Grenade, avec les sommets enneigés en toile de fond. En janvier 1492, Christophe Colomb était là quand Grenade se rendit aux Rois catholiques, et c’est à l’Alhambra qu’il présenta ses plans. Le contrat du voyage vers les Indes fut signé le 17 avril à Santa Fe, près de Grenade. |
| Alcázar de Segóvia | Alcazar de Ségovie |
| séc. XII · Patrimônio Mundial | XIIe siècle · Patrimoine mondial |
| Rochedo no encontro de dois rios. | Rocher à la rencontre de deux rivières. |
| Ergue-se como a proa de um navio sobre um rochedo no encontro de dois rios, o Eresma e o Clamores, na ponta da cidade velha de Segóvia. Foi residência dos reis de Castela, sofreu incêndios no século XIII e em 1862 e foi refeito. | Il se dresse comme la proue d’un navire sur un rocher à la rencontre de deux rivières, l’Eresma et le Clamores, à la pointe de la vieille ville de Ségovie. Il fut la résidence des rois de Castille, subit des incendies au XIIIe siècle et en 1862, et fut refait. |
| Castelo dos Mouros | Château des Maures |
| séc. VIII–IX · Patrimônio Mundial (Sintra) | VIIIe–IXe siècles · Patrimoine mondial (Sintra) |
| Portugal | (igual) |
| Crista de granito da serra de Sintra. | Crête de granite de la serra de Sintra. |
| As muralhas correm pela crista de granito da serra de Sintra, entre penedos e mata, com vista para o Atlântico. Os mouros o ergueram nos séculos VIII e IX; ele se rendeu aos cristãos depois da tomada de Lisboa, em 1147, e foi reconstruído em 1375. | Les murailles courent sur la crête de granite de la serra de Sintra, entre rochers et forêt, avec vue sur l’Atlantique. Les Maures élevèrent le château aux VIIIe et IXe siècles ; il se rendit aux chrétiens après la prise de Lisbonne, en 1147, et fut reconstruit en 1375. |
| Castelo de Eltz | Château d’Eltz |
| séc. XII | XIIe siècle |
| Alemanha | Allemagne |
| Esporão de rocha numa floresta protegida. | Éperon rocheux dans une forêt protégée. |
| Escondido numa floresta das colinas sobre o rio Mosela, o castelo ocupa um esporão de rocha de 70 metros cercado em três lados pelo riacho Elzbach. Pertence à mesma família, os Eltz, desde o século XII, e nunca foi destruído: a única guerra séria foi a Disputa de Eltz, entre 1331 e 1336. | Caché dans une forêt des collines au-dessus de la Moselle, le château occupe un éperon rocheux de 70 mètres, entouré sur trois côtés par le ruisseau Elzbach. Il appartient à la même famille, les Eltz, depuis le XIIe siècle, et n’a jamais été détruit : la seule guerre sérieuse fut la querelle d’Eltz, entre 1331 et 1336. |
| Castelo de Himeji | Château de Himeji |
| 1333; atual de 1601–1609 · Patrimônio Mundial (1993) | 1333 ; château actuel de 1601–1609 · Patrimoine mondial (1993) |
| Japão | Japon |
| A garça branca sobre o morro Himeyama. | Le héron blanc sur la colline Himeyama. |
| O primeiro forte no morro Himeyama é de 1333; o castelo atual foi construído entre 1601 e 1609. São 83 construções de madeira e reboco branco que, de longe, lembram uma garça levantando voo, daí o apelido de Castelo da Garça Branca. | Le premier fort sur la colline Himeyama date de 1333 ; le château actuel fut construit entre 1601 et 1609. Ses 83 constructions de bois et d’enduit blanc rappellent, de loin, un héron qui prend son envol, d’où son surnom de château du Héron blanc. |
| Castelo de Matsumoto | Château de Matsumoto |
| 1590–1594 · Tesouro Nacional | 1590–1594 · Trésor national |
| Torre negra refletida nos fossos. | Tour noire reflétée dans les douves. |
| Ao contrário dos castelos de morro, Matsumoto foi construído na planície, cercado por fossos largos onde a torre negra se reflete, com os Alpes Japoneses no horizonte. As torres começaram a subir em 1590 e estavam quase prontas em 1593 ou 1594. | Contrairement aux châteaux de colline, Matsumoto fut construit dans la plaine, entouré de larges douves où se reflète sa tour noire, avec les Alpes japonaises à l’horizon. Les tours commencèrent à s’élever en 1590 et étaient presque achevées en 1593 ou 1594. |
| Forte de Amber | Fort d’Amber |
| séc. XVII · Patrimônio Mundial (2013) | XVIIe siècle · Patrimoine mondial (2013) |
| Promontório de mata sobre o lago Maota. | Promontoire boisé au-dessus du lac Maota. |
| Sobre um promontório de morros cobertos de mata, a 11 quilômetros de Jaipur, o forte-palácio dos rajás de Amber se debruça sobre o lago Maota, que lhe dava água e o reflete até hoje. Foi erguido por Man Singh e ampliado por Jai Singh I, e as muralhas sobem as cristas até o forte de Jaigarh, logo acima. | Sur un promontoire de collines boisées, à 11 kilomètres de Jaipur, le fort-palais des rajas d’Amber surplombe le lac Maota, qui lui fournissait son eau et le reflète encore aujourd’hui. Il fut élevé par Man Singh et agrandi par Jai Singh Ier, et ses murailles gravissent les crêtes jusqu’au fort de Jaigarh, juste au-dessus. |
| Fasil Ghebbi, Gondar | Fasil Ghebi, Gondar |
| séc. XVII · Patrimônio Mundial (1979) | XVIIe siècle · Patrimoine mondial (1979) |
| Etiópia | Éthiopie |
| Terras altas ao norte do lago Tana. | Hautes terres au nord du lac Tana. |
| Até o século XVII os imperadores da Etiópia viviam em acampamentos que mudavam de lugar. O imperador Fasilides fixou a capital em Gondar, nas terras altas ao norte do lago Tana, e ergueu ali um castelo de pedra com torres redondas, que seus sucessores cercaram de palácios, igrejas e banhos. | Jusqu’au XVIIe siècle, les empereurs d’Éthiopie vivaient dans des campements qui changeaient de lieu. L’empereur Fasilides fixa la capitale à Gondar, dans les hautes terres au nord du lac Tana, et y éleva un château de pierre aux tours rondes, que ses successeurs entourèrent de palais, d’églises et de bains. |
| Castelo de Elmina | Château d’Elmina |
| 1482 · Patrimônio Mundial | 1482 · Patrimoine mondial |
| Gana | Ghana |
| Promontório entre o mar e a laguna de Benya. | Promontoire entre la mer et la lagune de Benya. |
| A frota de Diogo de Azambuja saiu de Lisboa em 12 de dezembro de 1481 e chegou à Costa do Ouro em 19 de janeiro de 1482, levando pedras já cortadas. Nela ia Bartolomeu Dias. | La flotte de Diogo de Azambuja quitta Lisbonne le 12 décembre 1481 et atteignit la Côte-de-l’Or le 19 janvier 1482, avec des pierres déjà taillées. Bartolomeu Dias était à bord. |
| Castelo de Cape Coast | Château de Cape Coast |
| 1653 · Patrimônio Mundial | 1653 · Patrimoine mondial |
| Costa do Ouro, lugar de memória. | Côte-de-l’Or, lieu de mémoire. |
| Os portugueses tinham um posto de comércio aqui desde 1555; em 1653 os suecos ergueram o forte de madeira Carolusborg, depois reconstruído em pedra e tomado pelos ingleses. É um dos cerca de 40 castelos de escravizados construídos na Costa do Ouro. | Les Portugais avaient ici un comptoir depuis 1555 ; en 1653, les Suédois élevèrent le fort en bois de Carolusborg, plus tard reconstruit en pierre et pris par les Anglais. C’est l’un des quelque 40 châteaux de la traite des esclaves construits sur la Côte-de-l’Or. |
| Castillo San Felipe del Morro | (igual) |
| 1539–1787 · Patrimônio Mundial | 1539–1787 · Patrimoine mondial |
| Porto Rico | (igual) |
| Promontório 43 m acima do Atlântico. | Promontoire à 43 m au-dessus de l’Atlantique. |
| Construído pelos espanhóis entre 1539 e 1787 na ponta do promontório que fecha a baía de San Juan, sobe 43 metros acima do Atlântico em plataformas de pedra, com muros de 5,5 a 7,6 metros de espessura. Guardava a porta de entrada do Caribe para as frotas da prata. | Construit par les Espagnols entre 1539 et 1787 à la pointe du promontoire qui ferme la baie de San Juan, il s’élève à 43 mètres au-dessus de l’Atlantique en plateformes de pierre, avec des murs de 5,5 à 7,6 mètres d’épaisseur. Il gardait la porte d’entrée des Caraïbes pour les flottes de l’argent. |
| Castillo San Felipe de Barajas | (igual) |
| 1639 · Patrimônio Mundial | 1639 · Patrimoine mondial |
| Colômbia | Colombie |
| Morro de San Lázaro sobre Cartagena. | Colline de San Lázaro, au-dessus de Carthagène. |
| Começou em 1639 no alto do morro de San Lázaro, sobre Cartagena das Índias, construído pela mão de obra de africanos escravizados. Por baixo, um labirinto de túneis ligava as defesas. | Il fut commencé en 1639 au sommet de la colline de San Lázaro, au-dessus de Carthagène des Indes, construit par la main-d’œuvre d’Africains réduits en esclavage. En dessous, un labyrinthe de tunnels reliait les défenses. |
| Forte dos Reis Magos | Fort des Rois mages |
| 1598 · tombado em 1949 | 1598 · classé en 1949 |
| Brasil | Brésil |
| Foz do rio Potengi, Natal. | Embouchure du fleuve Potengi, Natal. |
| A construção começou em 6 de janeiro de 1598, dia de Reis, daí o nome, na foz do rio Potengi, para afastar os franceses que comerciavam com os potiguaras. Ao lado dele nasceu Natal, fundada em 25 de dezembro de 1599. | La construction commença le 6 janvier 1598, jour des Rois, d’où son nom, à l’embouchure du fleuve Potengi, pour éloigner les Français qui commerçaient avec les Potiguaras. À côté naquit Natal, fondée le 25 décembre 1599. |
| Casa da Torre de Garcia d’Ávila | (igual) |
| 1551–1624 · tombada em 1938 | 1551–1624 · classée en 1938 |
| Colina sobre a Praia do Forte. | Colline au-dessus de Praia do Forte. |
| No alto de uma colina sobre a Praia do Forte, no litoral norte da Bahia, Garcia d’Ávila começou em 1551 a Torre Singela de São Pedro, que virou a sede fortificada da família mais poderosa do Brasil colonial. As obras foram até 1624; a torre hexagonal é hoje a capela. | Au sommet d’une colline au-dessus de Praia do Forte, sur la côte nord de Bahia, Garcia d’Ávila commença en 1551 la Torre Singela de São Pedro, qui devint le siège fortifié de la famille la plus puissante du Brésil colonial. Les travaux durèrent jusqu’en 1624 ; la tour hexagonale est aujourd’hui la chapelle. |
| Neuschwanstein | (igual) |
| 1869–1892 · Patrimônio Mundial (2025) | 1869–1892 · Patrimoine mondial (2025) |
| Penhasco sobre a garganta do Pöllat. | Piton rocheux au-dessus des gorges de la Pöllat. |
| O rei Luís II da Baviera mandou erguê-lo a partir de 1869 sobre um penhasco acima da garganta do Pöllat, com o lago Alpsee e os Alpes em volta, como homenagem às óperas de Wagner. Luís morreu em 1886 sem ver a obra pronta, terminada em 1892. | Le roi Louis II de Bavière le fit élever à partir de 1869 sur un piton rocheux au-dessus des gorges de la Pöllat, entouré du lac Alpsee et des Alpes, en hommage aux opéras de Wagner. Louis mourut en 1886 sans voir l’œuvre achevée ; elle fut terminée en 1892. |
| Palácio da Pena | Palais de Pena |
| 1838–1854 · Patrimônio Mundial (Sintra) | 1838–1854 · Patrimoine mondial (Sintra) |
| Segundo ponto mais alto da serra de Sintra. | Deuxième point le plus haut de la serra de Sintra. |
| No segundo ponto mais alto da serra de Sintra havia um mosteiro que o terremoto de 1755 deixou em ruínas. Em 1838, D. Fernando II o comprou e fez ali um palácio colorido, de torres amarelas e vermelhas, uma das obras-primas do Romantismo europeu. | Au deuxième point le plus haut de la serra de Sintra se trouvait un monastère que le tremblement de terre de 1755 laissa en ruine. En 1838, le roi Ferdinand II l’acheta et y fit construire un palais coloré, aux tours jaunes et rouges, l’un des chefs-d’œuvre du romantisme européen. |

## 26/12, 16h18: no espelho, falta ver na tela
Rodapé da página do Mapa da aventura (`6b072e4ec1da4130bfc80325`): mapa-aventura v104 → v107; globo-tempo 1.8.5 → 1.8.6. O oficial espera a olhada do Alberto (o navegador da nuvem não tem WebGL). Desfazer: v104 e 1.8.5.
