# Proposta da coleção “O Tribunal da História” (24/12/2026). Nada foi criado no Webflow.
Molde: a coleção Mistérios sem Resposta (6b2c800ee0488ff0c5f956ec) e o modelo dela (6b2c800ee0488ff0c5f956f2). Endereço: `/court-of-history/<slug em inglês>`; página de entrada `/court-of-history`.
A lista de campos veio de dossies/series/LEIA-sobreviventes-e-misterios.md e do que ferramentas/series/monta.py grava. O backup de 24/12 guarda o desenho do modelo, não a lista de campos: conferir na API antes de criar.

| Campo | Tipo | Igual a Mistérios? | Para quê |
|---|---|---|---|
| name | texto | sim | a pergunta (vira o H1) |
| slug | endereço | sim | em inglês, o mesmo nas 4 línguas |
| chapeu | texto | sim | “O Tribunal da História · lugar” |
| resumo | texto, até 300 | sim | texto do card e da busca |
| titulo-seo | texto, até 65 | sim | ligado ao título do modelo |
| descricao-seo | texto, até 160 | sim | ligado à descrição do modelo |
| corpo | texto rico | sim | a página toda |
| quando / onde | texto | sim | linha do card |
| foto-do-worker | link | sim | foto de abertura |
| foto-de-compartilhamento-worker | texto | sim | cartão e og:image. Tem de existir ANTES de gravar |
| atualizado-em | data | sim | muda quando sai prova nova |
| **balanca** | texto | troca o `selo` | “Empate”, “Pende para um lado”, “Quase todos de um lado”, “Depende do critério” |
| **frase-do-card** | texto, até 70 | novo | a provocação curta do card |
| icone-do-cabecalho | imagem | conferir se Mistérios tem | a balança (icone/tribunal-1.svg) |

Modelo: copiar o de Mistérios (menu, H1 ligado ao Name, estilo, corpo ligado, rodapé). O selo aparece no corpo como `data-selo="1"`; o script da entrada (v1/series/series-1.0.0.js) lê os selos dos Mistérios, então as quatro etiquetas novas pedem uma versão nova dele e do CSS.
Ícone: `icone/tribunal-1.svg` (quadrado vermelho) vai para `v1/icones-cabecalho/`; `icone/tribunal-menu-1.svg` usa a cor do texto (currentColor).
Ordem: criar coleção e campos; modelo; foto e id de cada caso; leitura final por outra pessoa; só então gerar a fila.
