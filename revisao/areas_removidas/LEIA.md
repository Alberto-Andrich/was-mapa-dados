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

## 11/12/2026 00h40 (Brasília) — limpeza da varredura (ordem do Alberto: "Pode", itens 1, 2 e 3 de varredura_2026-12-11.md)
- 11 repetidas tiradas (ficou a versão com artigo na Wikipédia).
- 17 extintas cuja sucessora já estava no mapa tiradas. As 5 fotos de Blue Lake passaram para Naree Budjong Djara, que não tinha foto; as outras sucessoras já tinham.
- 6 extintas sem sucessora tiradas: Buffalo, Wawaskesy, Sacred Falls, Ipperwash, Hochatown, Bonneville Salt Flats State Park.
- Skaftafell e Jökulsárgljúfur trocados pelo Parque Nacional Vatnajökull (Q1353292, 14.967 km², 2008, IUCN II), com ficha completa nos 4 idiomas e as 5 fotos dos dois antigos.
- Reclassificadas (nome e tipo no mapa): Te Urewera (G, ficha nova, fim do parque nacional em 2014), Reserva da Biosfera Elbtalaue (G, texto novo), Paisagem Protegida do Abeto de Drenovë-Sinicë (G), Parque Natural do Passo de Shtamë (G), Reserva Natural da Rusizi (G, texto novo), Sleaford Mere Conservation Park (S, texto novo).
- Total: 36 áreas a menos e 1 a mais no mapa (6.207 → 6.172).
- Cópia de tudo o que saiu ou mudou: limpeza_antes_2026-12-11.json. Script: aplicar_limpeza.py.
- Ficou para depois (item 4 da varredura): registro 1544205 do Great Australian Bight, parques marinhos da ilha Kangaroo e West Coast Bays, parques estaduais antigos de Nova Gales do Sul.

### Como desfazer
git revert do commit "Mapa: limpeza de áreas repetidas, extintas e reclassificadas".
