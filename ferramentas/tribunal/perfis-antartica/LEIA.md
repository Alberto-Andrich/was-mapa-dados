# Antártica 1820: perfis, dados e mapas de acordo com o caso do Tribunal (27/12/2026)
| Arquivo | O que faz |
|---|---|
| `monta.py` | fila `perfis-antartica-1.json` (Bellingshausen e Bransfield). Já enviada: não refazer |
| `monta_lazarev.py` | fila `perfis-antartica-2.json` (Lazarev) |
| `verifica.py <leitura> <fila>` | aplica a fila sobre a leitura do CMS e confere |
| `dados_v1.py mostrar, aplicar ou desfazer` | Neste dia, Linha do tempo e globo. **Já aplicado em v1/** |
| `confere_dados.py [commit]` | compara v1/ com um commit. Depois do envio, passar o commit de antes |
| `gerar_minis.py [conferir]` | mini-mapa v148, destinos v92, aventureiros v8 (com o resgate do Tegetthoff) |
| `OUTROS-LUGARES.md` | a lista de onde saiu tudo |
| `PROXIMA-VERSAO-MAPA.md` | o que ficou para o Mapa da aventura |

## Por que os dados foram mudados no lugar
Os `.json` têm nome fixo. O Worker os serve com `max-age=0, must-revalidate` (`CLOUDFLARE.md`; `_headers` só fixa `/v1/site/*`), então o navegador confere a cada visita. É o mesmo caminho da troca de John Davis. O globo pede o dado com `?v=20261215-1120`, um número fixo: com esse cabeçalho a troca chega do mesmo jeito, sem versão nova do script.

## Chaves do francês
Dependem da frase em português: mudou o português, muda a chave. Neste dia calcula com unidades UTF-16; a Linha do tempo, com bytes UTF-8, por isso a mesma frase tem duas chaves. A chave nova entra e a antiga fica.
| Frase | Neste dia | Linha do tempo |
|---|---|---|
| 27/01 | `781cefda` → `20fe941b` | `3a0f6983` → `1937ad99` |
| 30/01 | `f0462219` → `e47c6987` | `2f12e18a` → `343d4440` |

O começo das duas frases não mudou: a Linha do tempo usa títulos curtos feitos dele. A frase de 27/01 tem 117 letras de propósito: com 120 ou mais, o texto de contexto do Neste dia sumiria.

## Refazer o contexto do Neste dia
`python3 -B ferramentas/neste-dia/contexto-2026-12-26/gerar.py v1 /tmp/ctx` e copiar `01-{pt,en,es,fr}.json` para `v1/neste-dia/contexto/`. Fazer isso também depois de `desfazer`.
