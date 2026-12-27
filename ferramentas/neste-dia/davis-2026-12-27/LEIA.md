# Neste dia 29/12/1605: frase sobre John Davis (27/12/2026)
Aprovado pelo Alberto em 27/12, 11h30 (`dossies/DECISOES-ALBERTO.md`). A frase antiga parecia dizer que a ilha de Baffin leva o nome dele. Já aplicado nos arquivos do repositório; falta commit e push.

## O trecho novo
| | Antes | Agora |
|---|---|---|
| pt | explorou o estreito entre a Groenlândia e a ilha de Baffin, que hoje leva seu nome | explorou o mar entre a Groenlândia e a ilha de Baffin, que hoje se chama estreito de Davis em sua homenagem |
| en | explored the strait between Greenland and Baffin Island that now bears his name | explored the sea between Greenland and Baffin Island, now called Davis Strait in his honour |
| es | exploró el estrecho entre Groenlandia y la isla de Baffin, que hoy lleva su nombre | exploró el mar entre Groenlandia y la isla de Baffin, que hoy se llama estrecho de Davis en su honor |
| fr | explora le détroit entre le Groenland et l’île de Baffin qui porte aujourd’hui son nom | explora la mer entre le Groenland et l’île de Baffin, qui s’appelle aujourd’hui détroit de Davis en son honneur |

## Arquivos mudados
| Arquivo | O que mudou |
|---|---|
| `v1/neste-dia/neste-dia-dados.json` | o campo `t` desse fato (pt, en, es) |
| `v1/neste-dia/neste-dia-fr.json` | entra a chave `10597d0b`; a antiga `1745749f` fica, com o texto antigo, como nos outros lotes (já havia 158 assim). Só aparece para quem ainda tiver o português antigo na memória do navegador |
| `ferramentas/neste-dia/dezembro-2026-12-15.py` | o texto de origem do lote, como na correção de Chkalov |

Os dois `.json` têm nome fixo e são mudados no lugar. Cópia de antes dos três: `backup-webflow/neste-dia-davis-2026-12-27/`.

## O que não precisou mudar
- **Contexto (`v1/neste-dia/contexto/`):** só existe para frases com menos de 120 letras; a de Davis é maior. O `gerar.py` rodado antes e depois deu os 48 arquivos iguais aos de v1.
- **Linha do tempo e globo:** este fato não está neles. Os "Davis" de lá são outros (Terra de Davis, capitão John King Davis, estreito de Davis na deriva do Polaris). Por isso não há 1.10.4 nem 1.8.8.
- **Foco das fotos:** a chave é a do nome da foto, que não mudou.
- **Rodapés do Webflow:** nenhuma troca.

## Aplicar e publicar
Na raiz: `python3 -B ferramentas/neste-dia/davis-2026-12-27/aplicar.py conferir` e depois commit e push. Se outro lote sobrescrever os arquivos, rodar de novo com `aplicar`. O `conferir` compara com a cópia de hoje: depois que outros fatos mudarem, ele acusa diferença.

Depois do push, olhar `/on-this-day#12-29` e `/fr/on-this-day#12-29`; em 29/12, a home.

## Desfazer
`python3 -B ferramentas/neste-dia/davis-2026-12-27/aplicar.py desfazer`, commit e push. Testado: os três arquivos voltam idênticos, byte a byte.

## Conferido
1.150 fatos, só 1 mudou, só no campo `t`. Francês: 1.308 textos passaram a 1.309, nenhuma chave sumiu, nenhum fato sem francês. `node --check` certo em neste-dia 1.1.8, calendario 1.2.4, linha-do-tempo 1.10.3 e globo-tempo 1.8.7, que não foram mexidos.
**Não conferido:** a tela, no site ou no navegador.
