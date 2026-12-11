# Áreas removidas do mapa

## 11/12/2026 00h05 (Brasília) — ordem do Alberto ("Tire")
Duas áreas que não existem mais saíram do mapa e das fichas:
- 19873936 Great Australian Bight Marine Park Whale Sanctuary (AU-SA): extinta em 20/10/2016. A ficha ainda repetia os 1.246 km² do Saguenay.
- 6679396 Lord Howe Island Marine Park, águas federais (AU-NSW): substituído em 2012 pela Lord Howe Commonwealth Marine Reserve. Continuam no mapa o parque estadual (1869880) e o Lord Howe Marine Park atual (56275776).

Arquivos mudados: v1/mapa-areas-protegidas.json (2 linhas), v1/fichas/AU-SA.json, v1/fichas/AU-NSW.json, v1/fichas/indice.json.
Não mexido: v1/fauna/trabalho/fila-paises.json (fila de trabalho, não aparece no site).
Cópia do que saiu: removidas_2026-12-11.json (linhas do mapa, fichas e arquivo do índice).

## Como desfazer
git revert do commit "Mapa: remove 2 áreas extintas (Bight Whale Sanctuary, Lord Howe federal)".
