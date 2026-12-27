# Aleixo Belov em Cambridge Bay: agosto de 2022 (27/12/2026)
O ponto dizia "set. 2022" e dez dias preso no gelo ali. Pelas fontes de `ferramentas/series/encontros/textos/CONFERENCIA.md`, ele chegou entre 6 e 9 de agosto, e o gelo foi antes, no norte do Alasca. Nada foi publicado.

`python3 -B gerar.py mostrar | aplicar | desfazer` (já aplicado; rodar de novo não muda nada). Textos em `textos.py`.

| O quê | Arquivos |
|---|---|
| Versão nova | `v1/mapa-rotas-v5.json`, `v1/mapa-paradas-v4.json`, `v1/i18n/dados-v10-{en,es,fr}.json`, `v1/mapa-aventura/mapa-aventura-v114.js` |
| No lugar (site) | `globo-tempo-dados.json`, `linha-do-tempo-detalhes.json`, `linha-do-tempo-fr.json` (chave nova, a antiga fica) |
| No lugar (só geradores leem) | `rotas-paradas.json`, `rotas-indice.json`, `rotas-indice-v2.json` |
| Ficha do explorador | `ferramentas/mapa-exploradores/fichas/vida.json`; o workflow "Mapa: exploradores" leva ao ar |
| Mini-mapa do perfil | `mini-mapa-v150.js`, feito em `ferramentas/exploradores-16-2026-12-27/gerar_mini.py` |

**Trocar no site:** no Mapa da aventura, v113 por v114; no modelo dos exploradores, o mini-mapa por v150.

**Não mudou, de propósito**
- Mini-mapas destinos v93 e aventureiros v9: só a cópia do mapa do perfil do Belov tem o erro, e ela não é usada nessas páginas. Entra na próxima versão deles.
- `mapa-rotas.json`, `mapa-rotas-v2` a `v4`, `mapa-paradas.json` e versões antigas: o mapa e os mini-mapas novos não mostram esse texto.
- Perfil do Belov no CMS (leitura de `so-ano-exploradores-01-0325`): diz só "cerca de dez dias preso no gelo", sem lugar e sem mês. Está certo, não precisa de fila.

**Desfazer:** v113 e mini-mapa v149 nos rodapés, `gerar.py desfazer` e o workflow "Mapa: exploradores".
