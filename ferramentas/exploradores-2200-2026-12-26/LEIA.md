# Mais sete Exploradores WAS (Alberto, 26/12/2026, 22h00)
Arthur Simões, Celso Cavallini, Marcos Palhares, Max Fercondini, Mike O'Shea, Sanner Moraes e Silvio Martins. **Nada foi gravado nem publicado. Falta a segunda leitura.**

## O padrão da 14ª rodada
Veio da fila `exploradores-rotulo-2026-12-26` (gravada em 26/12, cópia das 21h47) e da `exploradores-cartoes` (21h51), feitas por `ferramentas/respostas-1801-2026-12-26/monta.py`. O LEIA da rodada 14 não fala do rótulo.
| Onde | pt | en | es | fr |
|---|---|---|---|---|
| Linha acima do texto de abertura (`dw-kicker`, no `corpo`): sempre plural | Exploradores WAS · ... | WAS Explorers · ... | Exploradores WAS · ... | Explorateurs WAS · ... |
| Cartão que leva ao perfil (`ds-meta`): plural | Exploradores WAS | WAS Explorers | Exploradores WAS | Explorateurs WAS |
| Frase em "Na World Adventure Society": singular | explorador da WAS | WAS explorer | explorador de la WAS | explorateur de la WAS |
| Cartões de `v1/`: singular (casal no plural) | Explorador WAS | WAS Explorer | Explorador WAS | Explorateur WAS |

"Aventuriers de la WAS", em francês, também vira "Explorateurs WAS". "Aventureiro" como ofício ou descrição da pessoa não muda.

## Fila `../cms/fila/exploradores-2200-rotulo.json` (32 itens, 52 trocas, só no `corpo`)
**Os sete já tinham o rótulo "Aventureiros WAS" na linha de abertura**, não só Celso e Max.
| Perfil | Linha de abertura | Frase |
|---|---|---|
| arthur-simoes | sim | não há ("autor e fotógrafo da WAS" fica) |
| celso-cavallini | sim | "faz parte da galeria de exploradores da WAS desde 2019" |
| marcos-palhares | sim | "é explorador da WAS e membro do conselho da entidade": **o conselho fica** |
| max-fercondini | sim | "é um dos exploradores da WAS" |
| mike-oshea | sim | "é um dos exploradores da WAS" |
| sanner-moraes | sim | "é explorador da WAS" |
| silvio-martins | sim | não há ("embaixador da WAS para a Antártica e o Peru" fica) |
| danilo-espana-e-luah-galvao | não (seguem Aventureiros) | só o cartão que leva ao Arthur |

## Ordem
1. Gravar antes a `so-ano-aventureiros-*`, se ela for hoje: a trava dela compara o texto inteiro e recusaria depois desta. Esta aceita as duas ordens.
2. `gravar.py` em teste.
3. `python3 ferramentas/exploradores-2200-2026-12-26/confere_rotulo.py ferramentas/cms/fila/exploradores-2200-rotulo.json <cópia do teste>`. Gravar só com PODE GRAVAR. **Não usar `confere_trava.py`:** a fila não leva `antes_sha256` (para conviver com a so-ano), e ele aprovaria qualquer coisa.
4. Copiar `v1-novos/` para `v1/`, esperar 200 nos `.json`, trocar os dois scripts.
5. Publicar o espelho, olhar 2 perfis e 1 destino no claro, no escuro e no celular; depois o oficial.
6. Rodar o fluxo `busca-indice` com `forcar` = `/aventureiros-e-exploradores/`.

Nenhuma troca toca em nascimento: a mais próxima de um texto com ano fica a 796 letras.

## Versões novas de `v1/`
| Novo | Sai | Onde | O que muda | sha384 |
|---|---|---|---|---|
| `sugestoes/wassugestoes06.json` | wassugestoes05 | wascontinue | rótulo dos 7, 4 línguas | `sha384-9IhhzJu8Y+s+OR5bvIKOLb6QrBiXxBeW2OALF3mczN6MEbWtt+nvxmAex574KrYv` |
| `sugestoes/wascontinue-1.1.7.js` | 1.1.6 | script registrado `wascontinue`, modelos Aventureiros e Grandes exploradores | dados 06 | `sha384-eGQJjUv34GJ3C+CLP8V99lZM9vBRXOH1RaMGcLU3/4fZZV33S2CdzgV1rXkPvnsg` |
| `destinos/wasdestav-dados-5.json` | dados-4 | wasdestav | rótulo de Arthur, Max, Mike e Sanner (os outros 3 não estão ali) | `sha384-Mb4sSWKI4JYzyShKZaFJJ4JScGHOBwffvEFZRN18YwDgYKScPhZAxX1oJGrTyNEj` |
| `destinos/wasdestav-1.0.5.js` | 1.0.4 | script registrado `wasdestav`, modelo Destinos | dados-5 | `sha384-lzummYi6nZ4XZ3cIOFN/4odKgm/Gf8cs4SBqzVMWTRKCuNCBzV06qUX6gwn6lss2` |

## Os outros lugares
| Lugar | O que muda |
|---|---|
| Menu 3.64 | Nada: fala em "Exploradores da WAS", sem nome de nenhum dos 7 |
| Página Exploradores e Aventureiros | Nada: uma lista só, do CMS, sem rótulo por pessoa (vi o endereço, o título e a cópia do site antigo; não há cópia da página nova) |
| "Outros exploradores e aventureiros" (`ajustes`, Worker `aventureiros-cards-1` e `aventureiros-frases-1`) | Nada: nome, foto e resumo, sem rótulo |
| Laços de aventura (`lacos-1.0.9`) | Nada: sem rótulo |
| `mini-mapa-aventureiros-v5`, `mini-mapa-v144`, `mini-mapa-destinos-v88` | Nada: citam os 7, sem rótulo. Não toquei |
| Busca (`busca/indice.json`) | Os 7 aparecem como "Aventureiros WAS" no título e na linha de abertura, 4 línguas. Refazer depois de publicar, não à mão |
| Título da aba | Nada: desde a 16ª rodada vem do `titulo-seo`, que não traz rótulo nos 7 |
| Dados estruturados | Nada: sem rótulo da WAS (o do Mike diz "aventureiro" como ofício) |
| Contagens | Nada: a auditoria de 13/12 só traz o total da coleção, sem separar exploradores e aventureiros |
| Quem somos | Nada, sem rótulo. Na cópia de 26/12, o Conselho Técnico traz Marcos Palhares (Aeroespacial) e também Arthur, Celso, Mike, Sanner e Silvio em outras áreas (só o Max não vi): manter todos. A pendência 102 diz que Marcos não aparece na página: o bloco pode estar oculto, conferir |
| Onde estamos | Nada: Celso e Marcos estão numa lista de nomes da equipe, sem rótulo |
| Uma foto, uma história (`entrada-1.1.6`) | Não mudei. A abertura diz "Fotografias de aventureiros da WAS", e há fotos de Exploradores. Perguntar ao Alberto: "de exploradores e aventureiros da WAS"? |
| Histórico e galeria (CMS) | Não mudei: "renomado explorador e aventureiro" (Celso, AMAN), "notável aventureiro" (Celso, lives), "grande aventureiro" (Mike, Nepal) descrevem a pessoa |
| Perfil do Mike | Não mudei "Um aventureiro de Kerry", o ofício e a descrição de busca: é a profissão dele |

## Conferido
`python3 -B testes.py`: `gravar.py` e a trava de verdade contra um CMS de mentira. Passa com o texto de hoje e com o texto mexido por outra fila; grava igual; desfazer as trocas devolve o texto letra por letra; repetir ou mexer no rótulo é recusado. A fila `so-ano-aventureiros-*` ainda não existia: rodar de novo quando existir, o teste a pega sozinho. JSON de `v1-novos/` comparado com o anterior: só os rótulos mudam.

## Não conferido
O CMS e o site de hoje, e a tela. Perfis e guias sem cópia no repositório podem ter cartão para um dos sete.

Refazer: `monta_filas.py`, `monta_v1.py`, `testes.py`.
