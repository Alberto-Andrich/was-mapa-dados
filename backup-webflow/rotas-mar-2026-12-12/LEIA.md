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
