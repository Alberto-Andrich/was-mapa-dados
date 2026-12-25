# Rostos cortados nas fotos (25/12/2026)

Nada foi publicado, nem mexido no Webflow. Todos os arquivos são novos. O Plantão já estava consertado e não foi tocado; o mapa da aventura ficou de fora.

## O que trocar, nesta ordem
Antes, os arquivos novos precisam responder no Worker.

| # | Onde | Sai | Entra | Desfazer |
|---|---|---|---|---|
| 1 | Home, rodapé | `v1/site/home-registrados-1.0.0.js` | `v1/site/home-registrados-1.0.1.js` | voltar à 1.0.0 |
| 2 | `/on-this-day`, rodapé | `v1/neste-dia/calendario-1.2.1.js` | `v1/neste-dia/calendario-1.2.2.js` | voltar à 1.2.1 |
| 3 | Site todo (head ou rodapé do site) | nada | `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/cards/rostos-1.0.0.js" defer></script>` | tirar a linha |

A troca 3 vale para busca, heróis e todos os modelos do CMS (Exploradores, Aventureiros, Destinos), sem mexer em cada um.

## Arquivos novos
- `v1/neste-dia/foco-1.0.0.json` (330 fotos), `neste-dia-1.1.7.js`, `calendario-1.2.2.js`
- `v1/site/home-registrados-1.0.1.js`: igual à 1.0.0, mas pede a neste-dia 1.1.7 e, se falhar, a 1.1.6
- `v1/cards/rostos-1.0.0.js` e `rostos-1.0.0.json` (796 fotos, 29 KB, 11 KB compactado)
- `ferramentas/cortes/`: `rostos.py` (conta), `neste-dia.py` e `site.py` (geram os dados), `teste.py` e `teste-site.py`

## Como o rostos-1.0.0.js decide
Mede o quadro real em cada tela. Se o rosto já aparece, não mexe. Se corta mais de 5%, desloca a foto. Posição escolhida à mão só muda se cortar mais de 25% (inline) ou 40% (`!important`). Foto fora da lista não muda. Para excluir um lugar: `data-rosto="nao"`.

## Por família
"Medido" = detector nas fotos do repositório. Formato = largura/altura do quadro.

| Família | Versão em uso | Quadro (390 / 768 / 1440 / 2560) | Corta? | Conserto |
|---|---|---|---|---|
| neste-dia, miniaturas da home | 1.1.6 (backup de 21/12) | 84x56 / 108x68 / 108x68 / 108x68 | SIM: 273 de 562 fotos medidas perdem mais de 5% do rosto; 107, mais da metade | troca 1 |
| neste-dia, foto grande | 1.1.6 | 4:3, `contain` | não | nenhum |
| calendário | 1.2.1 (backup de 22/12) | 172x108 / 223x139 / 250x156 / 225x140 | SIM, as mesmas fotos | troca 2 |
| busca | 1.1.5 (suposição: a mais alta; o dossiê de 25/12 diz 1.1.4 no ar) | 1,91 / 1,18 / 1,18 / 1,18 | SIM: em "navegador", 8 de 9 rostos no celular e 5 de 9 nas outras telas | troca 3 |
| heróis | 1.0.3 (suposição: a mais alta) | 1,33 em todas | SIM: 4 de 17 (Pedro Nunes, James Chuma, Kintup, Zacuto) | troca 3 |
| cartões de Exploradores e Aventureiros, 1:1 | cards 1.0.1, pelo tema 1.1.37 | 1,00 em todas | quase nada: 3 de 253 | troca 3 (ficam 2, com 10%) |
| os mesmos, em 3:2 | emb-expl-xc 1.0.0 | 1,50 em todas | SIM: 159 de 253 pelo meio | troca 3 (ficam 14; os piores, 2, com cerca de 40%: rosto quase do tamanho do quadro) |
| os mesmos, em 16:9 | sem lugar confirmado | 1,78 em todas | SIM: 204 de 253 pelo meio | troca 3 (ficam 41, 2 acima de 40%) |
| fotos de fundo (`.pg-avex-img`) | ajustes 1.0.50 | o quadro real vem do Webflow; testado a 130 px de altura | SIM no teste | troca 3 |
| Destinos: aventureiros no guia (wasdestav) | 1.0.2 (suposição) | 1:1 | não | nenhum |
| capas dos Destinos | CMS | várias | não: nenhum rosto nas 227 medidas de 502 | nenhum |
| recordes | 1.0.3 | 1,52 em todas | não: retrato em pé já usa `contain` | nenhum |
| radar-home | 1.0.13 | 3:2 | não | nenhum |
| reportagens da home | 1.1.9 | 16:10 (suposição) | não: 1 rosto em 19 fotos, inteiro | nenhum |
| serie-home | 1.1.0 (suposição: a mais alta) | 16:10 | não: 29 fotos medidas; só a de Colombo cortaria, e já tem posição à mão (50% 14%) | nenhum |
| destinos-atlas (1.0.36), rodízio de capas (2.3.0), mosaico (1.0.5), menu (3.55) | as do dossiê de 25/12 ou a mais alta | 3:2, 16:10, 4:3, 16:9 | não | nenhum |
| laços | 1.0.5 | 1:1, posição por foto | não nas 2 fotos medidas; as outras não foram | troca 3 cobre as da lista |
| quando ir | 1.0.1 | 8:5 | não: 3 rostos em 450 fotos | nenhum |
| filmes | 1.0.1 | 16:9 | 2 cartazes, cerca de 25% do rosto | troca 3 |
| linha-do-tempo (1.10.0), wascontinue (1.1.3), sugestao (1.0.11) | a mais alta | `contain` (o fundo borrado não conta) | não | nenhum |
| literatura | 1.2.3 (suposição) | 2:3, capas de livro | fora de propósito: capa não é retrato | nenhum |
| alerta, saúde, emergência, burocracia | a mais alta | bandeiras | não é foto de pessoa | nenhum |
| destaque (1.0.3) | suposição | 1:1, 50% 20% | não testado à parte | troca 3 |
| acervo (jornais 1.1.0, mapas 1.0.0) | a mais alta | 3:4 pelo topo; capas | não medido | nenhum |

## Testado
Chromium local, 390, 768, 1440 e 2560, com o tema 1.1.37:
- Neste dia, heróis: claro e escuro nas quatro larguras. Calendário: idem.
- Busca, cartões 1:1, 3:2 e 16:9, recordes, radar e quando: escuro nas quatro, claro só em 390 e 1440.
- Nenhum erro de script. Carga dupla do rostos, mudança de largura da janela e folha de estilo que chega depois: certo. Neste dia 1.1.7 junto com o rostos (390 e 1440, claro): certo.
- Conferência no olho: 273 cortes do Neste dia, 364 detecções (fotos deitadas ou rosto pequeno) e 330 cartões em 3:2. Seis falsos rostos (pedra, coral, mapa, água) foram tirados; 18 gravuras, estátuas e máscaras foram marcadas à mão.

## Não testado
- O site real, as versões realmente no ar e as páginas do CMS: os cartões dos modelos foram imitados com as classes do repositório.
- Recordes, radar e quando rodaram antes do último ajuste do script (não havia rosto cortado neles).
- Fotos de fundo: só 1440, escuro.
- 299 fotos do Neste dia sem cópia no repositório. Em 49, que pelo nome são retratos, a posição é 14% por suposição; as outras ficam pelo meio.
- 11 retratos de Aventureiros e autores e 2 de Exploradores (Charles Lindbergh, Igor Bely) sem cópia no repositório: ficam como estão.
- Mini-mapas (v138, destinos v83, reportagens v2): balão em 16:9, não achei no arquivo como medir as fotos. A troca 3 só age nas que estiverem na lista.
- Safari e Firefox.

## Fotos novas
Foto nova não entra sozinha na lista. Rodar `python3 ferramentas/cortes/site.py 1.0.1` (6 minutos) ou `neste-dia.py 1.0.1` e fazer versão nova do script que lê o arquivo.

## Vistos no caminho, sem mexer
- Calendário, tema claro, 390: o número do dia sobre a foto sai escuro no escuro.
- Busca, tema claro, 390: o texto digitado sai branco sobre o bege na página de teste. Conferir no site.
