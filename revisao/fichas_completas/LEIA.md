# Fichas de uma linha → fichas completas, em lotes

Pedido do Alberto (10/12/2026, 23h18): fazer as 1.366 fichas de uma linha ("ta":1), em lotes de ~50 por prioridade, ele confere o 1º lote antes de seguir.

## Prioridade
Ordem: categoria IUCN II, com artigo na Wikipédia, com foto, maiores primeiro (lista em /home/claude/fichas_ordem.json no momento do lote 1).

## Lote 1 — 10/12/2026 (47 fichas)
- Fonte: artigos da Wikipédia (en/pt/ru) lidos pelo navegador em 10/12, mais conhecimento geral conferível (ex.: Tidal River, Cathedral Gorge, Tow Hill).
- Formato igual às fichas completas: t.{pt,en,es,fr}.{r,h,ff?,at}; sai "ta":1, e o rodapé passa a "Texto da WAS a partir da Wikipédia e de fontes oficiais".
- Os números da ficha (km², criação, IUCN) não foram mexidos. Quando a data da Wikipédia diverge da ficha, o texto não cita o ano.
- Francês: sem ; : ! ? « », números ≥ 1 000 com espaço fino (NBSP), feito pelo aplicar.py.
- Arquivos: lote1/a.py … i.py (textos), lote1/aplicar.py (confere e aplica), antes/<ARQ>_<QID>.json (ficha como era).
- Ficaram de fora deste lote:
  - AU-SA 19873936 Great Australian Bight Whale Sanctuary: a área foi extinta em 2016 (e a ficha tem os mesmos 1.246 km² do Saguenay, provável erro).
  - AU-NSW 6679396 Lord Howe Island Marine Park (Commonwealth waters): substituído em 2012 pela Lord Howe Commonwealth Marine Reserve.
  - AU-WA 36851999 Wandoo e AU-QLD 198185 Moorrinya: artigo da Wikipédia de uma linha, precisam de outra fonte.

## Como desfazer
- Tudo: git revert do commit "Fichas completas: lote 1".
- Uma ficha só: trocar a chave em v1/fichas/<ARQ>.json pelo conteúdo de antes/<ARQ>_<QID>.json.

## Lote 2 — 11/12/2026 (48 fichas)
- Mesmo método do lote 1 (lote2/a.py … h.py, lote2/aplicar.py; versões anteriores em antes/).
- Destaques: Sleeping Giant, Hautes-Gorges-de-la-Rivière-Malbaie, Bon Echo, Monts-Valin, Mont-Mégantic, Mont-Orford, Massasauga, Neys, Christmas Island, Spruce Woods, Mount Carleton, Hossa (Finlândia), Qikiqtaruk (ilha Herschel), Serra Dourada (GO).
- Ficaram de fora por falta de fonte (artigo de uma ou duas linhas): Little Abitibi, Precipice, Top of the World, Sandbar Lake, Watagans, Whicher. Voltam numa rodada com outras fontes.
- Restam 1.246 fichas de uma linha.

### Como desfazer
git revert do commit "Fichas completas: lote 2"; ou, para uma ficha só, o arquivo antes/<ARQ>_<QID>.json.

## Lote 3 — 11/12/2026 (49 fichas)
- Mesmo método (lote3/a.py … e.py). Destaques: Bic, Rondeau, Pinery, Sandbanks, Killbear, Port Campbell (Doze Apóstolos), Oka, Awenda, Wasaga Beach, Grand Beach, Töfsingdalen e Åsnen (Suécia), Østmarka (Noruega), Frontenac, Butter Pot, Mount Terry Fox.
- Fora por falta de fonte: Narrien Range, Plaisance, Maria, Roche Lake, Pioneer Peaks.
- Restam 1.197 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 3"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 4 — 11/12/2026 (51 fichas)
- Mesmo método (lote4/a.py, b.py, c.py). Destaques: Presqu'ile, Kakabeka Falls, Cavernas de Naracoorte, Bungonia, Murphys Point, Kettle Lakes, Mont-Saint-Bruno, Îles-de-Boucherville, La Manche, Ruckle, Short Hills, Mono Cliffs, Forks of the Credit, Millstream Falls, Sandbanks (Terra Nova).
- Fora por falta de fonte: Northumberland Islands, Tarong, Smith Islands, South Texada Island, Mount Hypipamee, Big Bar Lake.
- Como desfazer: git revert do commit "Fichas completas: lote 4"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 5 — 11/12/2026
- Destaques: Long Point, Sibbald Point, Presqu'ile vizinhos, Darlington, Rock Point (fósseis do Devoniano), Mapleton Falls, Washington-on-the-Brazos (Texas), Pench e Sultanpur (Índia), Serra da Cutia (RO), Atikaki, Chitek Lake, Bellhouse, Lake on the Mountain
- Fora por falta de fonte: Harry Lake Aspen, Niskonlith, J.T. Cheeseman, Ottawa River, Silver Lake (BC), Drumbeg, Squitty Bay, Buccaneer Bay, Triunia, Yungaburra, Pidna, Vadvetjåkka, Gwillim, West Arm, Mount Blanchet, Carp Lake, Giralia. Sir Charles Hardy Group deixou de ser parque em 2016 (a conferir)
- Restam 1103 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 5"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 6 — 11/12/2026
- Destaques: Lake of the Woods (pinturas rupestres e pelicanos), La Verendrye (rota dos voyageurs), Obabika (floresta antiga), Holey Plains (1 em cada 5 plantas do Victoria), Barachois Pond, Herberton Range, Yamarrinh Wachangan (tartaruga-de-pente), Wakami Lake
- Fora por falta de fonte: 36 com artigo curto demais (lista em sem_fonte.txt na área de trabalho; vão para o grupo sem artigo)
- Restam 1060 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 6"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 7 — 11/12/2026
- Destaques: God's Pocket (mergulho), Bocock Peak (cavernas), Tidewater (ilhas do rio Moose), Leaghur, Reef Hills (corrida do ouro), Chance Cove (povoado abandonado e naufrágios), Makwa Lake, Cowichan River
- Fora por falta de fonte: 29 com artigo curto demais (em sem_fonte.txt)
- Restam 1029 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 7"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 8 — 11/12/2026
- Destaques: Quetico, Killarney, Wabakimi, Woodland Caribou (Patrimônio Mundial), Lady Evelyn-Smoothwater, Athabasca Sand Dunes, Tobeatic; áreas selvagens de Wrangell-St. Elias, Gates of the Arctic, Katmai, Glacier Bay, Olympic, Zion, Hawaii Volcanoes, Badlands, Craters of the Moon
- Fora por falta de fonte: 34 com artigo curto; Wallaga Lake NP (AU-NSW) foi extinto em 2001 e incorporado ao Gulaga NP (a conferir)
- Restam 994 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 8"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 9 — 11/12/2026
- Destaques: Nitmiluk, Litchfield, Watarrka (Kings Canyon), West MacDonnell, Finke Gorge (Palm Valley), Judbarra, Keep River, Elsey; Fathom Five, Lago Superior (maior área protegida de água doce do mundo), Petroglyphs; áreas selvagens de Mesa Verde, Point Reyes, Apostle Islands, Pictured Rocks, Theodore Roosevelt, Kobuk Valley, Okefenokee
- Fora por falta de fonte: 7 com artigo curto
- Restam 951 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 9"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 10 — 11/12/2026
- Destaques: Polar Bear (o maior parque de Ontário), Miguasha e Rochedo Percé (Quebec), Hopewell Rocks, Blomidon, Marakele (África do Sul), New Forest (Inglaterra), Mar de Bambu de Sichuan, Nämdöskärgården (Suécia, 2025), Fort Carlton, Kugluk/Bloody Falls, Clearwater River e 17 áreas selvagens da Nova Escócia
- Fora por falta de fonte: 15 com artigo curto ou link errado (Chena River aponta para Fairbanks)
- Restam 896 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 10"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 11 — 11/12/2026
- Destaques: Tuvaijuittuq (maior área protegida do Canadá), The Gully, Tarium Niryutait (belugas), Anguniaqvia niqiqyuam, Grass River, Coal River Springs, Cody Caves, Dulcie Range, Barranyi; áreas marinhas da Noruega e da Inglaterra
- Fora por falta de fonte: 12; QwaQwa, Karimpuzha e San Juan ficaram para conferir os dados
- Restam 866 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 11"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 12 — 11/12/2026
- Destaques: primeiro lote com fonte na Wikipédia em alemão: Lizard Island, Dinden (Trópicos Úmidos), Batemans Marine Park, Barrow Island, Jack River, Hunter Wetlands, Gaagal Wanggaan, Bridal Veil Falls (Oregon) e parques pequenos de Queensland e Nova Gales do Sul
- Fora por falta de fonte: Cataract, Columbey, Scone Mountain, Wietalaba (artigo curto também em alemão)
- Restam 830 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 12"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 13 — 11/12/2026
- Destaques: Ningaloo (recife Patrimônio Mundial), Yosemite (área selvagem), Nibiischii (Quebec, 11.000 km², lago Mistassini), Rowley Shoals e Mermaid Reef, Pulu Keeling (ilhas Cocos), Teerk Roo Ra (antigo leprosário), Mount Windsor e outros parques dos Trópicos Úmidos, Fort Stevens (Oregon)
- Fora por falta de fonte: Keverstone (artigo curto)
- Restam 781 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 13"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 14 — 11/12/2026
- Destaques: Dirk Hartog Island (baía Shark), Raine Island, Point Nepean, Kinrara (vulcão), Malabar Headland, Cultus Lake, Dune Za Keyih; áreas selvagens de Joshua Tree, Saguaro, Lassen, Great Sand Dunes, Petrified Forest, Lava Beds; áreas marinhas canadenses (Sarvarjuaq 2026, Endeavour, Bowie Seamount, Laurentian Channel)
- Fora por falta de fonte: Remer, Sand Dunes, Smoky Hills, Sturgeon River, White Earth (artigos curtos). Lake Pedder, Murray Upper e Tweedsmuir parecem extintos ou duplicados (a conferir)
- Restam 739 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 14"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 15 — 11/12/2026
- Destaques: primeiro lote com fonte nos sites oficiais (Ontario Parks, BC Parks, BLM): Missinaibi (pinturas rupestres), Slate Islands (caribus e cratera de impacto), Cathedral (BC), Spanish River, Ruby Lake, Manitou Islands, Pinto Mountains
- Fora por falta de fonte: sites sem texto útil (Alberta Parks com páginas quebradas, Ilhas Cook); Kalyarr a conferir
- Restam 689 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 15"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 16 — 11/12/2026
- Destaques: Fontes: sites oficiais (NSW, QLD, NT, BC Parks, Ontario Parks, NL, NWT, DFO, Alaska)
- Fora por falta de fonte: Nenhuma
- Restam 644 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 16"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 17 — 11/12/2026
- Destaques: Fontes: sites oficiais (BLM, TravelOK, WA Parks, NY Parks)
- Fora por falta de fonte: Nenhuma
- Restam 640 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 17"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 18 — 11/12/2026
- Destaques: Fonte: Wilderness Connect (Universidade de Montana), áreas selvagens dos EUA
- Fora por falta de fonte: Nenhuma
- Restam 614 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 18"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 19 — 11/12/2026
- Destaques: Fonte: Wilderness Connect (Universidade de Montana)
- Fora por falta de fonte: San Juan Wilderness (dados a conferir), Mount Wrightson (sem página)
- Restam 574 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 19"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 20 — 11/12/2026
- Destaques: Fonte: Australian Marine Parks (governo australiano)
- Fora por falta de fonte: Coral Sea (página sem visão geral)
- Restam 550 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 20"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 21 — 11/12/2026
- Destaques: Fonte: Ontario Parks (páginas oficiais)
- Fora por falta de fonte: Point Farms e Queen Elizabeth The Queen Mother (páginas sem texto)
- Restam 503 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 21"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 22 — 11/12/2026
- Destaques: Fonte: BC Parks (dados oficiais)
- Fora por falta de fonte: Nenhuma
- Restam 481 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 22"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 23 — 11/12/2026
- Destaques: Fonte: BC Parks (dados oficiais)
- Fora por falta de fonte: Klin-se-za e Nadina Mountain (sem texto), Nanika-Kidprice e Von Donop (sem página), Tweedsmuir (dividido), Bowen Island
- Restam 421 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 23"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 24 — 11/12/2026
- Destaques: Fontes: Queensland Parks e NSW National Parks (páginas oficiais)
- Fora por falta de fonte: Parques sem texto oficial; duplicatas anotadas
- Restam 399 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 24"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 25 — 11/12/2026
- Destaques: Fonte: JNCC (áreas marinhas offshore do Reino Unido)
- Fora por falta de fonte: Zonas costeiras sem página JNCC e 5 com texto mínimo
- Restam 376 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 25"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 26 — 11/12/2026
- Destaques: Fonte: Explore Parks WA (DBCA)
- Fora por falta de fonte: Lalang-garram duplicatas
- Restam 365 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 26"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 27 — 11/12/2026
- Destaques: Fonte: Marine Parks SA (governo da Austrália Meridional)
- Fora por falta de fonte: Southern Spencer Gulf, Neptune Islands e Sir Joseph Banks sem texto
- Restam 357 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 27"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 28 — 11/12/2026
- Destaques: Fonte: Nova Scotia Protected Areas (governo da Nova Escócia)
- Fora por falta de fonte: 5 áreas sem página
- Restam 341 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 28"; uma ficha só: antes/<ARQ>_<QID>.json.

## Lote 29 — 11/12/2026
- Destaques: Fonte: National Parks and Wildlife Service SA
- Fora por falta de fonte: Demais parques de SA sem página
- Restam 336 fichas de uma linha.
- Como desfazer: git revert do commit "Fichas completas: lote 29"; uma ficha só: antes/<ARQ>_<QID>.json.
