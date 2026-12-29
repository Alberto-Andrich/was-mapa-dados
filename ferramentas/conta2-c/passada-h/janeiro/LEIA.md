# Janeiro: Polaris e Zhang Qian nos dados dos mapas (Conta 2 H, 29/12/2026)
**Nada foi aplicado.** Os textos já tinham segunda leitura (PODE) e vêm de `../../passada-final/ERROS-TROCAS.json`.

## O que o script faz
`python3 -B preparar.py` só confere. `python3 -B preparar.py /tmp/saida` escreve os 15 arquivos prontos fora de `v1/` (ele recusa escrever em `v1/`).
Rodado hoje: **72 trocas em 15 arquivos, 0 ruins**; os JSON abrem e os JS passam no `node --check`.

## Quatro arquivos que faltavam em ERROS-TROCAS.json
A frase do Polaris também está nestes, e sem eles o erro continuaria no ar ou voltaria:
- `v1/mapa-rotas.json`: arquivo de origem das rotas. O `globo_tempo.py` e o `rotas_derivados.py` leem dele.
- `v1/i18n/dados-v10-en.json`, `-es` e `-fr`: textos do Mapa da aventura nas outras línguas. Cada um traz a frase em português e na sua língua.

## Aplicar em janeiro
1. Rodar `preparar.py`. Se aparecer CONTAGEM ou JÁ EXISTE, alguém fez versão nova dos arquivos: atualizar os nomes no `ERROS-TROCAS.json` e em `NOVO`, e rodar de novo.
2. Rodar com `/tmp/saida` e copiar para `v1/`.
3. Apontar para as versões novas:

| De | Para | Quem chama |
|---|---|---|
| `mapa-rotas-v5.json`, `i18n/dados-v10-*.json` | v6, v11 | nova versão de `mapa-aventura-v116.js` |
| `mini-mapa-v154`, `-destinos-v93`, `-aventureiros-v9`, `-expedicoes-v2` | v155, v94, v10, v3 | código do site; acrescentar a linha de versão no alto de cada arquivo |
| `site/wasexphistmapas-1.11.0.js` | 1.11.1 | páginas de expedições |
| `rotas-indice-v2.json` | v3 | não achei quem chama; conferir se ainda está em uso |

4. Os sem versão no nome (`mapa-rotas.json`, `rotas-indice.json`, `globo-tempo-dados.json`, `linha-do-tempo-detalhes.json`, `linha-do-tempo-fr.json`) mudam no lugar: guardar cópia e olhar o cache.
5. Ver no espelho, nas 4 línguas e no celular: a rota do Polaris no mapa, no globo e na linha do tempo; o título do mapa de Zhang Qian, que ficou mais comprido.

**Desfazer:** voltar aos nomes antigos e às cópias dos cinco sem versão.
Os arquivos antigos (`dados-v2` a `v9`, `mini-mapa` até v153) também têm a frase velha: não mexer, são histórico.
