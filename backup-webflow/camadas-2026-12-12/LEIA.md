# Camadas do Mapa cronológico — 12/12/2026

Correção das camadas (temas) da Linha do tempo e do Globo do Tempo, nova camada **ciencia** ("Ciência e descobertas") e 12 fatos novos. Feito a partir da auditoria (`auditoria/correcoes.csv`, 165 propostas) com as decisões do Alberto.

## Como desfazer

1. Copie os arquivos desta pasta de volta para os lugares originais:
   - `linha-do-tempo-dados.json`, `linha-do-tempo-detalhes.json`, `linha-do-tempo-fr.json` → `v1/linha-do-tempo/`
   - `globo-tempo-dados.json`, `lugares-fatos.json` → `v1/globo-tempo/`
   - `globo_tempo.py` → `ferramentas/`
2. Rode de novo `python3 ferramentas/globo_tempo.py` (ou use direto o `globo-tempo-dados.json` copiado).
3. Faça commit e push. Nenhum arquivo .js foi alterado.

## O que mudou

- **Campo novo `th2`** (opcional): lista de camadas secundárias, por exemplo `["ceu"]`. O item continua tendo uma camada principal em `th`. O gerador do globo copia `th2` para os itens do globo. Quem não conhece o campo simplesmente o ignora.
- **Camada nova `ciencia`**: PT "Ciência e descobertas", EN "Science and discovery", ES "Ciencia y descubrimientos", FR "Sciences et découvertes", cor `#5fd3c6`. Entrou no fim da lista `temas` de `linha-do-tempo-dados.json` e na nova chave `temas` do `globo-tempo-dados.json`. Os nomes e a cor ficam nos scripts (Linha do tempo 1.8.7 e Globo 1.7.0, feitos por outro agente).
- **Regra dos rios**: subir ou descer um rio não torna a viagem "oceanos". Só fica em oceanos quando a subida do rio faz parte de uma expedição que cruzou o oceano (Cartier no São Lourenço, Hudson no rio Hudson, Broughton no Columbia, com a expedição naval de Vancouver). Viagens só de rio vão para terras ("Terras, rios e caminhos").
- `ferramentas/globo_tempo.py`: copia `th2` e grava `temas` no JSON do globo. Continua compatível: itens sem `th2` saem iguais.

## Itens por camada

Todos os itens da Linha do tempo (antes → depois):

| camada | antes | depois |
|---|---|---|
| origens | 6 | 6 |
| polos | 168 | 208 |
| oceanos | 248 | 253 |
| montanhas | 136 | 138 |
| ceu | 189 | 177 |
| terras | 309 | 250 |
| natureza | 88 | 101 |
| ciencia | 0 | 23 |

Sem nascimentos e mortes (o que aparece no globo, mais os itens sem lugar):

| camada | antes | depois |
|---|---|---|
| origens | 6 | 6 |
| polos | 108 | 148 |
| oceanos | 209 | 214 |
| montanhas | 74 | 76 |
| ceu | 146 | 134 |
| terras | 198 | 139 |
| natureza | 74 | 87 |
| ciencia | 0 | 23 |

## Mudanças de camada (173)

Origem: `auditoria` = proposta aplicada como veio; `dono` = proposta trocada pela decisão do Alberto; `extra` = mudança nova (camada ciencia, Iditarod).
A proposta x-cartier (oceanos → terras) **não** foi aplicada: Cartier cruzou o Atlântico e subiu o São Lourenço com navios.

| id | título | de | para | origem |
|---|---|---|---|---|
| x-especiarias | A Rota das Especiarias, das Molucas à Europa | terras | oceanos | auditoria |
| r68 | Eratóstenes mede a Terra com uma sombra | natureza | ciencia | dono |
| x-pa-leif-erikson-0-0 | Leif Erikson chega à América, cinco séculos antes de Colombo | polos | oceanos | auditoria |
| x-pa-marco-polo-0-1 | Marco Polo em missão no sudoeste da China | oceanos | terras | auditoria |
| n386 | Zheng He parte na primeira viagem dos navios do tesouro | montanhas | oceanos | auditoria |
| n469 | O Infante Dom Henrique na conquista de Ceuta | polos | oceanos | auditoria |
| x-pa-pero-da-covilha-0-1 | Pero da Covilhã desce a costa suaíli até Sofala | terras | oceanos | auditoria |
| x-pa-pero-da-covilha-0-2 | Pero da Covilhã chega à corte da Etiópia | oceanos | terras | auditoria |
| n214 | As Capitulações de Santa Fé autorizam a viagem de Colombo | terras | oceanos | auditoria |
| n240 | As Capitulações de Santa Fé | terras | oceanos | auditoria |
| n606 | Colombo chega a Cuba e pensa estar na Ásia | terras | oceanos | auditoria |
| n127 | Colombo chega a Lisboa na volta da primeira viagem | terras | oceanos | auditoria |
| n148 | Colombo volta a Palos e anuncia a descoberta | terras | oceanos | auditoria |
| n128 | Henrique VII autoriza a viagem de Giovanni Caboto | terras | oceanos | auditoria |
| n352 | Caboto desembarca na Terra Nova | terras | oceanos | auditoria |
| n380 | Vasco da Gama parte do Restelo rumo à Índia | terras | oceanos | auditoria |
| n704 | Vasco da Gama passa o rio do Infante | terras | oceanos | auditoria |
| n281 | Vasco da Gama chega à Índia pelo mar | terras | oceanos | auditoria |
| n485 | Vasco da Gama deixa Calicute | terras | oceanos | auditoria |
| n384 | Nicolau Coelho chega a Lisboa com a notícia da Índia | terras | oceanos | auditoria |
| n508 | Lisboa recebe Vasco da Gama de volta da Índia | terras | oceanos | auditoria |
| n0 | Os portugueses chegam à baía de Guanabara | terras | oceanos | auditoria |
| n118 | Colombo e o eclipse lunar na Jamaica | terras | oceanos | auditoria |
| x-pa-vasco-nunez-de-balboa-0-0 | Balboa parte de Santa María rumo ao istmo | terras | oceanos | auditoria |
| n184 | Ponce de León desembarca na Flórida | terras | oceanos | auditoria |
| n540 | Balboa avista o oceano Pacífico | oceanos | terras | auditoria |
| n530 | Magalhães sai para o oceano em Sanlúcar | terras | oceanos | auditoria |
| n180 | A primeira missa nas Filipinas | terras | oceanos | auditoria |
| x-pa-gil-gonzalez-davila-0-2 | Gil González tenta chegar à Nicarágua por Honduras | oceanos | terras | auditoria |
| n321 | Cartier explora o golfo de São Lourenço | terras | oceanos | auditoria |
| n378 | Cartier encontra os povos de Gaspé e ergue uma cruz | terras | oceanos | auditoria |
| x-pa-francisco-de-orellana-0-0 | A expedição de Gonzalo Pizarro cruza os Andes | oceanos | terras | auditoria |
| n473 | Cartier volta ao Canadá na terceira viagem | terras | oceanos | auditoria |
| n546 | Cabrilho entra na baía de San Diego | terras | oceanos | auditoria |
| x-frobisher-1576 | A primeira viagem de Frobisher ao Ártico | oceanos | polos | auditoria |
| n698 | Drake parte de Plymouth para a volta ao mundo | terras | oceanos | auditoria |
| x-frobisher-1578 | Frobisher entra por engano no estreito de Hudson | oceanos | polos | auditoria |
| n542 | O Golden Hind volta a Plymouth | terras | oceanos | auditoria |
| n509 | Cavendish completa a terceira volta ao mundo | terras | oceanos | auditoria |
| n112 | Willem Janszoon pisa na Austrália | montanhas | oceanos | auditoria |
| n483 | Hudson entra na baía de Delaware | terras | oceanos | auditoria |
| n514 | Hudson começa a subir o rio | terras | oceanos | auditoria |
| x-hudson-1610 | A última viagem de Hudson e o motim na baía | oceanos | polos | auditoria |
| n431 | Hudson entra na baía que leva seu nome | terras | polos | auditoria |
| n56 | Schouten e Le Maire dobram o cabo Horn | montanhas | oceanos | auditoria |
| n699 | Tasman avista a Nova Zelândia | terras | oceanos | auditoria |
| n119 | Tasman parte na segunda viagem | ceu | oceanos | auditoria |
| n190 | Roggeveen chega à Ilha de Páscoa | montanhas | oceanos | auditoria |
| n394 | Chirikov chega à costa do Alasca | terras | oceanos | auditoria |
| r83 | O terremoto que destruiu Lisboa | oceanos | natureza | auditoria |
| n480 | Cook parte de Plymouth no Endeavour | terras | oceanos | auditoria |
| n238 | Cook desembarca em Botany Bay | terras | oceanos | auditoria |
| n498 | Cook encontra a Nova Caledônia | terras | oceanos | auditoria |
| n388 | Cook parte na terceira e última viagem | terras | oceanos | auditoria |
| n664 | Cook chega a Maui na volta do Ártico | terras | oceanos | auditoria |
| n144 | William Herschel descobre Urano | terras | ceu | auditoria |
| n608 | Broughton sobe o Columbia e batiza o monte Hood | montanhas | oceanos | auditoria |
| n672 | A Expedição Balmis leva a vacina da varíola ao mundo | terras | oceanos | auditoria |
| n775 | Lewis e Clark chegam ao Pacífico | oceanos | terras | auditoria |
| n164 | Lewis e Clark iniciam a volta | oceanos | terras | auditoria |
| x-pa-carl-von-martius-0-2 | Spix sobe o Solimões e Martius o Japurá | oceanos | terras | auditoria |
| x-bellingshausen | Bellingshausen e Lazarev avistam a Antártida | oceanos | polos | auditoria |
| n98 | William Smith descobre as Shetland do Sul | oceanos | polos | auditoria |
| n285 | O Beagle parte em sua primeira viagem de levantamento | terras | oceanos | auditoria |
| n727 | O Beagle parte de Plymouth com Darwin a bordo | terras | oceanos | auditoria |
| n13 | O Beagle no arquipélago de Chonos | terras | oceanos | auditoria |
| n554 | O Beagle volta a Falmouth | terras | oceanos | auditoria |
| x-durville | Dumont d’Urville descobre a Terra Adélia | oceanos | polos | auditoria |
| x-pa-mount-kosciuszko-0-0 | Strzelecki sobe o Kosciuszko e atravessa a Gippsland | terras | montanhas | auditoria |
| n279 | Franklin parte de Greenhithe | terras | polos | auditoria |
| n536 | Galle encontra Netuno onde Le Verrier previu | terras | ceu | auditoria |
| x-pa-david-livingstone-0-0 | Livingstone atravessa o Kalahari até o lago Ngami | oceanos | terras | auditoria |
| x-pa-david-livingstone-0-2 | A expedição do Zambeze, de Livingstone | oceanos | terras | auditoria |
| n340 | Darwin recebe a carta de Wallace | terras | natureza | auditoria |
| n366 | A leitura conjunta na Sociedade Lineana | terras | natureza | auditoria |
| n467 | A teoria da evolução é publicada pela primeira vez | terras | natureza | auditoria |
| x-hall-1860 | Charles Francis Hall vive com os inuítes na ilha de Baffin | oceanos | polos | auditoria |
| x-hall-1864 | Hall vai atrás dos sobreviventes de Franklin | oceanos | polos | auditoria |
| x-pa-david-livingstone-0-3 | A última viagem de Livingstone pelos grandes lagos | oceanos | terras | auditoria |
| x-muir-1868 | Muir chega à Califórnia e a Yosemite | oceanos | terras | auditoria |
| x-pa-william-more-gabb-0-0 | William Gabb e o levantamento geológico de Santo Domingo | oceanos | terras | auditoria |
| n526 | A expedição Washburn batiza o Old Faithful | montanhas | natureza | dono |
| n331 | O naufrágio do USS Jeannette | oceanos | polos | auditoria |
| x-pa-henri-coudreau-0-5 | Coudreau explora as Guianas até o Tumucumaque | oceanos | terras | auditoria |
| x-meyer-kibo | Meyer, Purtscheller e Lauwo no topo do Kilimanjaro | terras | montanhas | auditoria |
| x-meyer-mawenzi | A tentativa de Meyer no Mawenzi | terras | montanhas | auditoria |
| n298 | John Muir funda o Sierra Club | terras | natureza | auditoria |
| x-gerlache-belgica | O Belgica e o primeiro inverno na Antártida | oceanos | polos | auditoria |
| n359 | Joshua Slocum, sozinho ao redor do mundo | terras | oceanos | auditoria |
| n354 | A caverna dos manuscritos de Dunhuang | oceanos | ciencia | dono |
| n336 | Amundsen parte no Gjøa à meia-noite | terras | polos | auditoria |
| x-pa-percy-fawcett-0-0 | Fawcett demarca fronteiras na Amazônia boliviana | oceanos | terras | auditoria |
| x-pa-gertrude-bell-0-1 | Gertrude Bell pela Mesopotâmia | oceanos | terras | auditoria |
| x-hurley-aurora | O Aurora e a Expedição Antártica Australásia | oceanos | polos | auditoria |
| x-harper-1913 | A primeira subida do Denali | polos | montanhas | auditoria |
| x-pa-ernest-shackleton-0-4 | O Yelcho resgata os homens da ilha Elefante | oceanos | polos | auditoria |
| n228 | O James Caird parte da ilha Elefante | oceanos | polos | auditoria |
| n260 | O James Caird chega à Geórgia do Sul | oceanos | polos | auditoria |
| n488 | Shackleton resgata os 22 homens da ilha Elefante | oceanos | polos | auditoria |
| x-pa-knud-rasmussen-0-2 | O navio da 5ª Expedição Thule chega à base | oceanos | polos | auditoria |
| x-amundsen-n25 | Os hidroaviões N24 e N25 rumo ao Polo Norte | ceu | polos | auditoria |
| x-norge | O dirigível Norge sobre o Polo Norte | ceu | polos | auditoria |
| x-pa-umberto-nobile-0-0 | O Norge de Svalbard ao Alasca | ceu | polos | auditoria |
| x-pa-umberto-nobile-0-1 | O Norge viaja de Roma a Svalbard | ceu | polos | auditoria |
| n258 | O voo de Byrd e Bennett ao Polo Norte | ceu | polos | auditoria |
| n265 | A primeira viagem comprovada ao Polo Norte | ceu | polos | auditoria |
| n439 | Gertrude Ederle atravessa o Canal da Mancha | terras | oceanos | auditoria |
| x-pa-umberto-nobile-0-2 | O Italia chega ao polo e cai na volta | ceu | polos | auditoria |
| x-pa-umberto-nobile-0-3 | O Italia viaja de Milão a Svalbard | ceu | polos | auditoria |
| n713 | Wilkins faz o primeiro voo sobre a Antártida | ceu | polos | auditoria |
| x-byrd | O primeiro voo ao Polo Sul | ceu | polos | auditoria |
| n670 | Byrd sobrevoa o Polo Sul | ceu | polos | auditoria |
| n97 | Clyde Tombaugh descobre Plutão | terras | ceu | auditoria |
| r51 | A caça industrial quase extingue a baleia-azul | polos | natureza | auditoria |
| x-pa-richard-byrd-0-2 | Byrd sozinho na Base Avançada | ceu | polos | auditoria |
| n458 | A batisfera chega a 923 metros | terras | oceanos | auditoria |
| x-shipton-1935 | O reconhecimento do Everest de 1935 | terras | montanhas | auditoria |
| n101 | Caroline Mikkelsen, a primeira mulher na Antártida | terras | polos | auditoria |
| x-pa-ella-maillart-0-2 | Maillart segue sozinha para a Índia | oceanos | terras | auditoria |
| n27 | A Noruega reivindica a Terra da Rainha Maud | terras | polos | auditoria |
| n351 | O St. Roch cruza a Passagem Noroeste para leste | oceanos | polos | auditoria |
| n237 | A Kon-Tiki parte de Callao | terras | oceanos | auditoria |
| x-pa-villas-boas-brothers-0-1 | Os Villas-Bôas abrem caminho até o Cachimbo e o Tapajós | oceanos | terras | auditoria |
| x-shipton-1951 | O reconhecimento do Everest pelo sul | terras | montanhas | auditoria |
| n246 | O primeiro pouso de avião no Polo Norte | ceu | polos | auditoria |
| x-pa-hillary-and-tenzing-0-0 | A caminhada de aproximação ao Everest em 1953 | oceanos | montanhas | auditoria |
| n675 | É assinado o Tratado da Antártida | natureza | polos | auditoria |
| x-pa-jane-goodall-0-0 | Jane Goodall viaja de Nairóbi a Gombe | oceanos | natureza | auditoria |
| n621 | Goodall vê chimpanzés fabricando ferramentas | terras | natureza | auditoria |
| n225 | Knox-Johnston, sozinho e sem escalas ao redor do mundo | terras | oceanos | auditoria |
| n658 | Jacques Mayol desce a 100 metros em apneia | terras | oceanos | auditoria |
| x-pa-jacques-cousteau-0-0 | A expedição de Cousteau ao Amazonas | oceanos | terras | auditoria |
| r47 | A moratória da caça comercial às baleias | montanhas | natureza | auditoria |
| n725 | O Brasil parte para a Antártida | oceanos | polos | auditoria |
| n408 | Vostok registra −89,2 °C | natureza | polos | auditoria |
| x-pa-amyr-klink-0-1 | O Paratii preso no gelo da Antártida | oceanos | polos | auditoria |
| x-kotik | O Kotik de Ushuaia à Península Antártica | oceanos | polos | auditoria |
| n529 | A descoberta de Ötzi, o homem do gelo | polos | ciencia | dono |
| x-pa-amyr-klink-0-3 | Amyr Klink dá a volta ao mundo pelo oceano Austral | oceanos | polos | auditoria |
| n613 | Jesse Martin, sozinho ao redor do mundo aos 18 anos | terras | oceanos | auditoria |
| x-pandiani-drake | Travessia do Drake, de Ushuaia à Península Antártica | oceanos | polos | auditoria |
| n75 | Ellen MacArthur e a volta ao mundo mais rápida | terras | oceanos | auditoria |
| n385 | Erden Eruç parte na volta ao mundo com força humana | terras | oceanos | auditoria |
| n563 | Jason Lewis e a volta ao mundo com força humana | terras | oceanos | auditoria |
| n272 | Jessica Watson, sozinha ao redor do mundo aos 16 anos | terras | oceanos | auditoria |
| n171 | James Cameron no fundo da Fossa das Marianas | terras | oceanos | auditoria |
| n763 | Erden Eruç volta a Bodega Bay | terras | oceanos | auditoria |
| x-belov-2014 | Fraternidade à Antártica | oceanos | polos | auditoria |
| r31 | Branqueamentos em série na Grande Barreira | oceanos | natureza | auditoria |
| r21 | Mar de Ross vira santuário marinho | polos | natureza | auditoria |
| r26 | Os 14 oito-mil em pouco mais de seis meses | natureza | montanhas | auditoria |
| x-belov-2022 | Belov atravessa a Passagem Noroeste | oceanos | polos | auditoria |
| n129 | O Endurance é encontrado no mar de Weddell | oceanos | polos | auditoria |
| r24 | O Endurance de Shackleton é encontrado | oceanos | polos | auditoria |
| r22 | A meta 30x30 é aprovada | oceanos | natureza | auditoria |
| r23 | ONU aprova o tratado do alto-mar | oceanos | natureza | auditoria |
| r36 | Gripe aviária chega à Antártica | polos | natureza | auditoria |
| r27 | Tigres selvagens voltam a crescer | terras | natureza | auditoria |
| r11 | Geleira desaba e soterra a vila de Blatten | ceu | montanhas | auditoria |
| r2 | Polinésia Francesa anuncia a maior área marinha protegida do mundo | oceanos | natureza | auditoria |
| r6 | Indonésia cancela licenças de níquel em Raja Ampat | oceanos | natureza | auditoria |
| r0 | Tratado do alto-mar chega a 60 ratificações | oceanos | natureza | auditoria |
| r8 | Trilha Amazônia Atlântica é anunciada para a COP30 | oceanos | terras | auditoria |
| r9 | Do Chuí ao Oiapoque a pé | oceanos | terras | auditoria |
| n11 | Wegener apresenta a deriva dos continentes | terras | ciencia | extra |
| r52 | Testes atômicos no atol de Bikini | natureza | ciencia | extra |
| n470 | A tragédia do lago Nyos | natureza | ciencia | extra |
| n752 | A observação da passagem de Vênus no Taiti | oceanos | ciencia | extra |
| n620 | O primeiro degrau da tumba de Tutancâmon | terras | ciencia | extra |
| n515 | A descoberta da caverna de Lascaux | terras | ciencia | extra |
| n778 | A descoberta da caverna Chauvet | terras | ciencia | extra |
| n744 | A descoberta do Exército de Terracota | terras | ciencia | extra |
| n158 | Libby Riddles vence a Iditarod | terras | polos | extra |

## Camadas secundárias (th2)

| id | título | th | th2 |
|---|---|---|---|
| x-amundsen-n25 | Os hidroaviões N24 e N25 rumo ao Polo Norte | polos | ceu |
| x-norge | O dirigível Norge sobre o Polo Norte | polos | ceu |
| x-pa-umberto-nobile-0-0 | O Norge de Svalbard ao Alasca | polos | ceu |
| x-pa-umberto-nobile-0-1 | O Norge viaja de Roma a Svalbard | polos | ceu |
| x-pa-umberto-nobile-0-2 | O Italia chega ao polo e cai na volta | polos | ceu |
| x-pa-umberto-nobile-0-3 | O Italia viaja de Milão a Svalbard | polos | ceu |
| n258 | O voo de Byrd e Bennett ao Polo Norte | polos | ceu |
| n265 | A primeira viagem comprovada ao Polo Norte | polos | ceu |
| n713 | Wilkins faz o primeiro voo sobre a Antártida | polos | ceu |
| x-byrd | O primeiro voo ao Polo Sul | polos | ceu |
| n670 | Byrd sobrevoa o Polo Sul | polos | ceu |
| n246 | O primeiro pouso de avião no Polo Norte | polos | ceu |
| x-darwin | Darwin a bordo do Beagle | oceanos | natureza |
| n714 | O Challenger e o nascimento da oceanografia | oceanos | ciencia |
| n752 | A observação da passagem de Vênus no Taiti | ciencia | oceanos |
| x-pa-auguste-piccard-0-0 | Piccard e Kipfer sobem à estratosfera | ceu | ciencia |
| n186 | O primeiro voo sobre o Everest | ceu | montanhas |
| n529 | A descoberta de Ötzi, o homem do gelo | ciencia | montanhas |
| n470 | A tragédia do lago Nyos | ciencia | natureza |

Motivos: voos e dirigíveis polares são expedições polares feitas pelo ar (polos + ceu); a viagem do Beagle é navegação que deu origem à teoria da evolução (oceanos + natureza); o Challenger fundou a oceanografia (oceanos + ciencia); a passagem de Vênus no Taiti foi medida na viagem do Endeavour (ciencia + oceanos); Piccard subiu à estratosfera para medir raios cósmicos (ceu + ciencia); o primeiro voo sobre o Everest (ceu + montanhas); Ötzi foi achado numa geleira dos Alpes a 3.200 m (ciencia + montanhas); o lago Nyos é uma catástrofe natural (ciencia + natureza). Nos fatos novos, th2 só onde o lugar é parte do feito (Lapônia, mar, Chimborazo, fundo do mar, Antártida).

## Fatos novos da camada ciencia (12)

Todos verificados na web em 12/12/2026. A fonte fica no campo `src` do item em `linha-do-tempo-detalhes.json`. O lugar fica em `v1/globo-tempo/lugares-fatos.json`. **Ainda sem foto** (campo `img`): precisam passar pelo fluxo de fotos leves.

| id | data | título | th2 | fonte |
|---|---|---|---|---|
| c1 | 1735–1744 | A missão francesa mede a Terra no equador | — | https://en.wikipedia.org/wiki/French_Geodesic_Mission_to_the_Equator |
| c2 | 1736-06-19 | Maupertuis chega à Lapônia para medir a Terra | polos | https://en.wikipedia.org/wiki/French_Geodesic_Mission_to_Lapland |
| c3 | 1761-11-18 | O relógio H4 de Harrison parte para o teste no mar | oceanos | https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem |
| c4 | julho de 1799 | Soldados franceses encontram a Pedra de Roseta | — | https://en.wikipedia.org/wiki/Rosetta_Stone |
| c5 | 1802-06-23 | Humboldt sobe o Chimborazo e mede a vida nas alturas | montanhas | https://www.dhm.de/journal/en/post/alexander-von-humboldt-and-the-ascent-of-chimborazo |
| c6 | 1909-08-30 | Walcott descobre os fósseis do folhelho de Burgess | — | https://en.wikipedia.org/wiki/Burgess_Shale |
| c7 | 1938-12-22 | Um celacanto, peixe que se julgava extinto, aparece na África do Sul | — | https://www.nhm.ac.uk/discover/coelacanths-the-fish-that-outdid-the-loch-ness-monster.html |
| c8 | 1946–1947 | Pastores beduínos encontram os Manuscritos do Mar Morto | — | https://en.wikipedia.org/wiki/Dead_Sea_Scrolls |
| c9 | 1974-11-24 | Lucy é encontrada na Etiópia | — | https://en.wikipedia.org/wiki/Lucy_(Australopithecus) |
| c10 | 1977-02-17 | O Alvin encontra fontes termais e vida no fundo do mar | oceanos | https://www.whoi.edu/oceanus/feature/the-discovery-of-hydrothermal-vents |
| c11 | 1985-05-16 | Cientistas revelam o buraco na camada de ozônio | polos | https://ozonewatch.gsfc.nasa.gov/facts/history_SH.html |
| c12 | janeiro de 1998 | O gelo de Vostok revela 420 mil anos de clima | polos | https://paleo.ltrr.arizona.edu/icecore/antarctica/vostok/vostok-info.txt |

## Possíveis duplicados (nada foi apagado)

- **Mesmo evento repetido** (um item radar mais um ponto n): r42/n300 Everest 1953, r56/n261 Everest 1996, r84/n200 Tambora, r86/n481 Krakatoa, r38/n29 Hunga Tonga, r71/n661 A origem das espécies, r72/n120 Yellowstone, r43/n675 Tratado da Antártida (agora os dois em polos), r40/n283 Lindbergh, r46/n407 Apollo 11, r70/n503 Victoria, r44/n45 Trieste, r24/n129 Endurance, r73/n700 Amundsen no Polo Sul e r85/x-franklin.
- **Pontos ou rotas sobrepostos:** n214/n240 Capitulações de Santa Fé, n20 e x-pa-amelia-earhart-0-1, x-norge / x-pa-umberto-nobile-0-0 / n265, x-kontiki e x-pa-thor-heyerdahl-0-0, x-magalhaes e x-pa-ferdinand-magellan-0-0, x-pa-ferdinand-magellan-0-1 e x-pa-juan-sebastian-elcano-0-1, x-tasman e x-pa-abel-tasman-0-0, x-cook e x-pa-joseph-banks-0-0, n194 e n743 (Nansen), n764 e n770 (volta do Fram), n159 e n208 (Eyjafjallajökull), n662 e n350 (Banff), n597 e n774 (14-bis).
- Lascaux aparece duas vezes, de propósito: r66 (as pinturas, em origens) e n515 (a descoberta em 1940, agora em ciencia).
