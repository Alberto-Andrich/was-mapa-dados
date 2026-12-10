# Áreas (km²) das fichas novas e dos pontos do mapa — 10/12/2026 18h30 (Brasília)

Aprovado pelo Alberto em 10/12 18:24 ("pode corrigir").
- Problema: em 49 fichas do pacote 0912 o número da ficha (Wikipédia) e o do Wikidata não batiam, e a regra do pacote tirou o número. Na maioria, o Wikidata e o ponto do mapa tinham erro de unidade (×10, ×100, hectares). Sem número na ficha, o mapa mostrava o número errado do ponto (ex.: Doi Inthanon 4.824 km², certo 482).
- Feito:
  - 48 fichas voltaram a ter área: 46 com o número da Wikipédia; Fir of Drenovë com o do Wikidata (13,8 km², que bate com o mapa).
  - Pico Bonito (Honduras) ficou sem número: 564 km² (zona núcleo) x 1.073 km² (total), ambíguo.
  - 34 pontos de v1/mapa-areas-protegidas.json corrigidos onde o número diferia por potência de 10 (ou era 0).
- Lista completa: correcoes_2026-12-10.csv.
## Como desfazer
Copiar mapa-areas-protegidas_antes_2026-12-10.json de volta para v1/mapa-areas-protegidas.json e git revert do commit para as fichas.
