# Destinos da África (19/12/2026, chat WAS Inicial 37)

Fila do dossiê 1343, seção 4, item 7 (Filas grandes de destinos): África, pelo menos 1 destino por país (lista dos 46 países em `PERGUNTAS-PENDENTES.md`, seção "17/12, 12h26"). Gerador em `gerador/`: cópia do gerador da América do Sul com região "África" (EN Africa, ES África, FR Afrique), continente `d52c4bb953694d98fa3dccaf1a298af1` (o mesmo de Bwindi, lido em `backup-webflow/capas-cortadas-2026-12-13/bwindi-*.json`), publicado-em 2026-12-19T17:30Z. `mk.py` grava nesta pasta. Não commitar `gerador/__pycache__`.

Fotos: a busca do Commons (`generator=search`) deu "too busy" e depois 429 no Actions; refeita com `generator=categorymembers` e `generator=images` (pedidos `perfil-cm-*` e `perfil-wpimg-africa1..3`), funcionou na 2ª rodada (disparo manual). O WebFetch não alcança o Commons nem lê webp do Worker; conferir o webp com `fetch` no Chrome.

Medida de contraste (função `medir` em `medir.js`, colar no Chrome): no escuro só os quadradinhos da legenda (■); no claro os quadradinhos e às vezes a legenda do "Quando ir" e a linha "Foto: Wikimedia Commons…" a 4,46 (cor #5f6873 sobre o bege, a mesma de todos os destinos; vem do tema do site, não do destino).

## Parque Nacional de Toubkal (Marrocos), 19/12 (chat WAS Inicial 37)
- Item `6b26bd31d5543979ef5d98f3`, slug `toubkal-national-park`, PT/EN/ES/FR. Ícone parque nacional. Categorias Parques nacionais, Montanhas, Trekking. Sem explorador ligado (não há perfil de Segonzac).
- Antes de criar: o índice da busca não tinha nenhum destino do Marrocos.
- Foto: `Spring blossom Toubkal National Park.jpg`, Toni Wöhrl, CC BY-SA 4.0 (licença em `hemeroteca/busca/perfil-cm-toubkalnp.txt`). Capa `v1/leves-h/Spring_blossom_Toubkal_National_Park-f9fc08d8-1600.webp` (1600 × 1067). Asset `6b26bd31d5543979ef5d98ed`. Outra candidata gerada e não usada: `Toubkal_National_Park_01-9ed0fc74` (Erokhin, placa do parque). A legenda NÃO diz o vale exato (a descrição do Commons só diz "at Jbel Toubkal").
- "Depende da fonte": área ~360 km² (BirdLife 36.000 ha), 380 km² (Wikipedia) ou 393,5 km² (turismo de Agadir, 39.351 ha): o texto mostra as três.
- Outros fatos: decreto (arrêté viziriel) de 19/1/1942 (BirdLife/KBA); 4.167 m; 1ª subida registrada 12/6/1923 (Segonzac, Berger, Dolbeau), altura medida em 1924; 15 de 19 plantas acima de 3.800 m endêmicas (BirdLife); carneiro-da-barbária (reserva nos anos 1950) e gazela-de-cuvier (cercado de 1.000 ha em 1994) (KBA); >70 borboletas, 11 exclusivas, povos amazigh, gravuras, parque-irmão do Great Basin desde 2016 (NPS); ~40 mil visitas/ano (NPS 2016); guia obrigatório desde o fim de 2018 após a morte de duas turistas perto de Imlil (tom suave), postos de passaporte (Lonely Planet); terremoto de 8/9/2023, magnitude 6,8 (Much Better Adventures). Imlil ~1.740 m, refúgio ~3.200 m.
- Fora ou com "confirme": preço do guia (fontes variam de 50 a 100 euros por dia).
- `v1/alerta/destinos-paises.json`: `"toubkal-national-park":["ma"]`.
- Gerador `gerador/e01.py` (envio `e01_upd.json`, `e01_new0..2.json`). PT criado à mão + corpo PT e EN/ES/FR por um só assistente, sem erro.
- Desfazer: `data_publish_tool > unpublish_collection_items` com o id acima. Nunca apagar.

## Reserva Nacional Masai Mara (Quênia), 19/12 (chat WAS Inicial 37)
- Item `6b26be827eff6cfd38474924`, slug `masai-mara-national-reserve`, PT/EN/ES/FR. Ícone parque nacional. Categorias Vida selvagem, Safáris, Parques nacionais. Link na História para /destinations/serengeti-national-park (4 línguas).
- Antes de criar: o índice da busca não tinha destino do Quênia.
- Foto: `Masai Mara National Reserve 20 - Mara river crossing.jpg`, Thomas Fuhrmann, CC BY-SA 4.0 (licença em `hemeroteca/busca/perfil-wpimg-africa1.txt`). Capa `v1/leves-h/Masai_Mara_National_Reserve_20_-_Mara_river_crossing-f1aeaa74-1600.webp` (1600 × 1067). Asset `6b26be827eff6cfd384748ea`. Outra candidata gerada e não usada: `Wbeest_Mara-f2e2d0e4` (T. R. Shankar Raman, manada vista do alto).
- Fatos: 1961 santuário de ~520 km², ampliado no mesmo ano (1.821 km²) e virou reserva de caça; reserva nacional em 1974; 1.510 km² desde 1984 (Wikipedia e cópias); gestão do condado de Narok, ecossistema de ~25 mil km² (CHM da CDB); taxa 2026: US$ 100/dia jan–jun e US$ 200/dia a partir de julho, portões Sekenani, Talek, Musiara, Oloolaimutia (masaimara.travel); reserva de 151 mil ha e >140 mil ha de áreas comunitárias (Africa Geographic, junho de 2026); altitude 1.486–2.149 m (Live Science); >1,5 milhão de animais na migração (Culture Trip); ~280 km e voo de 45 min do Wilson (African Spice Safaris). "Mara" = "pintado" em maa (Wikipedia).
- `v1/alerta/destinos-paises.json`: `"masai-mara-national-reserve":["ke"]`.
- Gerador `gerador/e02.py` (envio `e02_upd.json`, `e02_new0..2.json`). PT criado à mão + corpo PT e EN/ES/FR por um só assistente, sem erro.
- Desfazer: `data_publish_tool > unpublish_collection_items` com o id acima. Nunca apagar.

Os dois: espelho publicado 19/12 14h32. Conferidos no Chrome (PT): título, capa 1600 × 1067, 9 títulos de seção; escuro só os quadradinhos da legenda; claro quadradinhos e textos pequenos a 4,46 (padrão de todos os destinos). EN/ES/FR 200 com título certo. Tema voltou ao escuro.

## Prontos para gravar (gerador escrito, ainda não no CMS)
- `e03.py` Cataratas Vitória (Zâmbia e Zimbábue; Livingstone ligado; foto lumoplank CC0 `Victoria_Falls_-_VicFalls3464-eb20e080`, webp já no Worker). Países `["zm","zw"]`.
- `e04.py` Parque Nacional dos Vulcões (Ruanda; link para Virunga na História; foto Emmanuel Kwizera CC BY-SA 4.0 `Mountain_gorilla_from_Susa_Group_in_Karisimbi_thicket_of_Vol-3e63dffd`). País `["rw"]`.
- `e05.py` Arquipélago de Bazaruto (Moçambique; ícone mergulho; foto FrogsLegs71 CC BY-SA 3.0 `A_boat_on_Bazaruto_Island_Mozambique-20c76876`). País `["mz"]`.
