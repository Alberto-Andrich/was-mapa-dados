# Rotas pelo mar — 12/12/2026

Backup feito antes de corrigir os traçados das rotas marítimas que atravessavam terra (penínsulas, cabos, ilhas, o Chifre da África, a Groenlândia etc.) e de conferir a partida e a chegada das rotas.

## O que mudou

- `v1/mapa-rotas.json`: 130 rotas com traçado novo (mesmas chaves e o mesmo formato; `pc` atualizado). Os pontos do itinerário continuam lá. Só os trechos que cruzavam terra foram trocados por um caminho pelo mar entre os mesmos dois pontos: A* numa grade de 0,02° feita com a Natural Earth 10m (terra + ilhas menores + plataformas de gelo da Antártida), com o Bósforo aberto, mais custo perto da costa e a linha depois esticada e afinada. Os canais (Suez, Panamá, Kiel, Corinto) ficam fechados. Só o Panamá foi aberto, e só em belov-1980, belov-2022 e pa-william-beebe-0-0, que dizem no texto que passaram pelo canal.
  - Pontos do traçado antigo que caíam em terra numa linha reta (atalhos sobre a Groenlândia, a Austrália, Chukotka, o sul da Noruega, a Somália etc.) foram tirados, e o trecho foi refeito pelo mar.
  - Pontos de escala um pouco dentro da terra (até 15 km) foram levados para a água mais próxima. Os marcadores de paradas não mudaram.
  - Rios, travessias por terra (o istmo do Panamá de Muir, Suez–Nilo na Rota das Especiarias, a Geórgia do Sul de Shackleton) e trechos com paradas no meio ficaram como estavam.
- Correções de itinerário à mão (`log-correcoes-manuais.json`): a Belgica agora parte de Antuérpia, passa pela Madeira e segue para o Rio (antes começava perto de Salvador). Hudson 1607, 1608 e 1610 e Frobisher 1576 saem pelo Tâmisa (antes cruzavam a Inglaterra por terra). Hudson 1609 e Barentsz saem de Amsterdã pelo Zuiderzee e por Texel. A deriva do Polaris começa perto da ilha Littleton. Franklin sobe pela costa oeste da Groenlândia. O ponto de d'Urville em Fiji foi para Levuka.
- `v1/mapa-paradas.json` e `v1/rotas-paradas.json`: a Belgica ganhou a parada de partida "Antuérpia" (i), e o Rio passou a ser uma escala (p).
- `ferramentas/globo_tempo.py`:
  1. Respeita `pc`, ou seja, as partes separadas do traçado, e não liga mais o fim de uma parte ao começo da seguinte.
  2. Simplifica com Douglas–Peucker de 0,03° em vez de pular pontos a cada 0,35°, que cortava cabos. O globo ficou mais fiel e menor: 1,22 MB → cerca de 1,0 MB.
- `v1/globo-tempo/globo-tempo-dados.json`: gerado de novo.

## Como desfazer

```
cp backup-webflow/rotas-mar-2026-12-12/mapa-rotas.json   v1/mapa-rotas.json
cp backup-webflow/rotas-mar-2026-12-12/mapa-paradas.json v1/mapa-paradas.json
cp backup-webflow/rotas-mar-2026-12-12/rotas-paradas.json v1/rotas-paradas.json
cp backup-webflow/rotas-mar-2026-12-12/globo_tempo-antes.py ferramentas/globo_tempo.py
python3 ferramentas/globo_tempo.py
```

Não copie de volta o `globo-tempo-dados.json` deste backup. Ele é de antes da camada Tragédias. Gere o globo de novo com o script.

## Arquivos

- `antes-depois/*.png`: antes (vermelho) e depois (azul) de Gama, Magalhães, Zheng He, Cook, Franklin e Colombo.
- `log-ajuste.json`: tudo o que o ajuste fez, rota por rota (trechos refeitos, pontos tirados ou movidos, trechos mantidos por serem rio ou travessia por terra).
- `scripts/`: os scripts usados (geo.py, router.py, manual.py, fix.py, config.json). Eles precisam da Natural Earth 10m (`ne_10m_land`, `ne_10m_minor_islands`, `ne_10m_antarctic_ice_shelves_polys`, `ne_10m_lakes`, do repositório nvkelso/natural-earth-vector) e de shapely, rasterio, scikit-image e scipy.

## Bellingshausen (segunda etapa, mesmo dia)

A rota `bellingshausen` foi refeita inteira e conferida em Wikipedia ("First Russian Antarctic Expedition"), Te Ara (DNZB, biografia 1b17) e ADB. As datas estão no calendário gregoriano; as fontes russas usam o juliano, 12 dias antes.
- Parte 1: Kronstadt (16/7/1819) → Copenhague → Portsmouth → Tenerife → Rio (nov. 1819) → Geórgia do Sul → Sandwich do Sul → ao longo do gelo (barreira vista em 28/1/1820, 69° S e 2° O) → Sydney (11/4/1820).
- Parte 2: Sydney (20/5/1820) → Queen Charlotte Sound → estreito de Cook → Rapa → Tuamotu → Taiti → Vostok → Rakahanga → Ono-i-Lau (Fiji) → Sydney (set. 1820).
- Parte 3: Sydney (12/11/1820) → ilha Macquarie → ao longo do gelo → ilha Pedro I (22/1/1821) → Terra de Alexandre I, vista do mar (29/1/1821) → Shetland do Sul → Rio (mar.–mai. 1821) → Lisboa → Copenhague → Kronstadt (5/8/1821).
- As três partes começam onde a anterior termina, em Sydney, e vão todas pelo mar.
- Também mudaram: as paradas (19, nos 4 idiomas), o `dados` ("Kronstadt, ida e volta · 19 paradas") e o `txt` nos 4 idiomas, em mapa-rotas, rotas-indice, i18n, detalhes e FR da linha do tempo.
- Ferramenta nova: `ferramentas/rotas_derivados.py`. Ela atualiza `g`, `km` e `bb` de rotas-indice, o `g` dos detalhes da linha do tempo e o `bb` da linha do tempo a partir do mapa-rotas. Foi rodada para todas as rotas, menos mpt*, porque esses índices ainda tinham os traçados antigos.

Como desfazer: copie de volta os arquivos de `bellingshausen-antes/` para `v1/` (nos caminhos de origem: i18n/, linha-do-tempo/, globo-tempo/) e rode `python3 ferramentas/globo_tempo.py`. Se a linha do tempo tiver mudado depois, restaure só a rota e as entradas da Bellingshausen.

## Revisão rota a rota (lotes)

Antes de cada lote da revisão, os arquivos foram copiados para `revisao-loteN-antes/` (mapa-rotas, rotas-indice, mapa-paradas, rotas-paradas, detalhes e FR da linha do tempo, i18n/). O que mudou em cada rota, com a fonte, está em `REVISAO-ROTA-A-ROTA.md`.

Como desfazer um lote: copie os arquivos de `revisao-loteN-antes/` de volta para `v1/` (i18n/ para `v1/i18n/`, os dois da linha do tempo para `v1/linha-do-tempo/`) e rode `python3 ferramentas/rotas_derivados.py` e `python3 ferramentas/globo_tempo.py`. Isso também desfaz os lotes posteriores; para desfazer só uma rota, copie apenas as entradas dela.
