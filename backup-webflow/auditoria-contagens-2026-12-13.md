# Auditoria das contagens do site (espelho), 13/12/2026, por volta das 14h40

Pedido do Alberto às 14h28. O Webflow mostra no máximo 100 itens por Collection List, e números escritos à mão ficam velhos.

**Método:**
- Totais reais tirados da API do CMS.
- Páginas lidas pelo HTML publicado no espelho, numa amostra sem varrer o site, para não provocar o bloqueio 1015 da Cloudflare.

## Totais reais do CMS

| Coleção | Itens |
|---|---|
| Destinos | 146 (crescendo com o Caribe) |
| Grandes exploradores | 139 (0 rascunhos) |
| Aventureiros WAS | 38 |
| Livros | 465 |
| Fotos | 591 |
| Galerias | 31 |
| Expedições históricas | 37 |
| Territórios | 43 |
| Perrengues | 30 |
| Descobertas por acaso | 20 |
| Filmes | 14 |
| Radar | 13 |
| Categorias de guias | 12 |

**Coleções acima de 100 itens, que são o risco do limite:** Destinos, Grandes exploradores, Livros e Fotos.

## Tabela

| # | Lugar | Fonte | Mostra | Real | Causa | Correção |
|---|---|---|---|---|---|---|
| 1 | Home, faixa "Destinos de Aventura": abas e "Todos" | 1 Collection List `dst-list` (limite 100) + script do atlas | Todos 100; regiões erradas; cada língua com um conjunto diferente | 146 | Limite de 100 | O script já soma várias listas (outro assistente). **Falta o Designer:** duplicar a lista, começando no item 101 (passos abaixo). Definitivo: contagens do CMS pelo Worker (proposta). |
| 2 | Home, "Literatura recomendada" (1 destaque + 4 sorteados) | Collection List `lvh` com 100 de 465 | Só sorteia entre os 100 primeiros | 465 | Limite de 100 | Não mostra número errado, mas 365 livros nunca entram no sorteio. Designer: listas extras a partir do 101, 201, 301 e 401, ou tirar o sorteio de um JSON. |
| 3 | Literatura recomendada: "464 livros em 8 estantes" e estantes | 8 listas filtradas por estante | 464 (soma das estantes: 17+80+66+50+37+48+99+67) | 465 no CMS | A soma vem das listas exibidas. A estante "Ciência e natureza" tem **99**: no 101º livro dela, os excedentes somem e a contagem trava. Há 1 livro de diferença (rascunho ou sem estante, a conferir). | Designer: segunda lista de "Ciência e natureza" a partir do item 101. Definitivo: `total.livros` do Worker. |
| 4 | Grandes exploradores, cards das 11 categorias na página índice | Texto fixo | Polos 34, Ciência 25, Desertos 14, Sertão 9, Cavernas 4 (as outras certas) | Polos 35, Ciência 26, Desertos 15, Sertão 10, Cavernas 5 | Texto escrito à mão, desatualizado desde Daniel Boone e os últimos perfis | Corrigir o texto agora (Designer ou CMS, conforme onde está). Definitivo: `data-was-conta="por.exploradoresPorCategoria.Polos"` etc. |
| 5 | Páginas de categoria dos exploradores ("N exploradores") | Texto fixo | Polos 34, Ciência 25, Desertos 14 (Sertão 10 certo) | 35 / 26 / 15 | Igual ao 4. Provavelmente a lista da página também não tem os perfis mais novos. | Regenerar essas páginas ou usar a contagem do Worker. |
| 6 | Grandes exploradores, lista "Últimos publicados" | 2 listas (100 + 39) | 139 | 139 | — | Certo até 200. No 201º perfil é preciso uma 3ª lista, a partir do 201. |
| 7 | Guias de destino: os 12 cards ("54 guias"…) e as páginas de categoria | Campo `contagem` + corpo (texto gerado) + lista por MultiRef `guias` | Lista e texto batem entre si (54, 30, 21…) | Os **8 destinos novos da América Central** (e os do Caribe que estão sendo criados) **não estão em nenhuma categoria**; exemplos: Tortuguero, Tikal, Copán, Ometepe, Santa Ana, Great Blue Hole | O processo de criar destino não liga o destino às categorias | Fazer uma passada de CMS **depois que o Caribe terminar**: pôr cada destino novo nas categorias certas (pelo campo `categorias`) e atualizar `contagem` e o número no corpo nas 4 línguas. O Worker também lista os destinos sem categoria (`destinosSemCategoriaDeGuia`). |
| 8 | Home, chamada do mapa: "Quase 300 rotas" | Texto fixo | "Quase 300" | 300 (`mapa-rotas.json`) | Texto velho | Trocar por "300 rotas" ou ligar ao dado. |
| 9 | Home, chamada do mapa: "mais de 6 mil áreas protegidas" | Texto fixo | > 6 mil | 6.172 | — | Certo. |
| 10 | Home, chamada do mapa: "mais de 500 lugares de aventura" | Texto fixo | > 500 | Não conferido: o arquivo dos lugares fica dentro do script do mapa | — | Conferir na próxima revisão do mapa. |
| 11 | Expedições históricas: "37 expedições" | Texto fixo | 37 | 37 | — | Certo hoje; fica velho com a próxima. Ligar a `total.expedicoesHistoricas`. |
| 12 | Exploradores da WAS (/mundo-was/exploradores-e-aventureiros) | 1 lista | 32 cards | 38 no CMS | Provavelmente rascunhos ou filtro (não conferido) | Conferir quais 6 não aparecem. |
| 13 | Perrengues, Descobertas, Radar, Filmoteca | Listas de 30, 20 e 13 | Iguais ao CMS | — | — | Certo. |
| 14 | Galerias de fotos | Listas de 29 e 16 na página das galerias | 31 galerias | — | Nenhuma lista de fotos amostrada chegou a 90 | Vigiar: a coleção Fotos tem 591 itens; nenhuma galeria pode passar de 100 fotos numa lista só. |

## Passos no Designer (só o Alberto, ou o Claude com o MCP Bridge aberto)

**A. Destinos da home** (item 1)
1. Abrir a página Home no Designer e, no Navigator, achar `destinos-home` → Collection List `dst-list`.
2. Selecionar a Collection List Wrapper e duplicar (Cmd+D). A cópia aparece logo abaixo.
3. Na cópia, ir em Settings (engrenagem) → Collection List Settings → Limit items: **Show 100 items, Start at item 101**. Manter os mesmos filtros e a mesma ordenação da original.
4. Publicar só o espelho (webflow.io).
5. A cópia pode ficar invisível, porque o script só lê os itens: dar à cópia a classe `dst-list` e `display:none`.
6. Quando passar de 200 destinos, repetir com "Start at item 201".

**B. Livros da home** (item 2): o mesmo processo com `lvh` dentro de `livros-home`, nas cópias "Start at item 101", "201", "301" e "401", todas ocultas.

**C. Estante "Ciência e natureza"** (item 3): duplicar a lista da estante com "Start at item 101", visível, logo abaixo da original.

## Definitivo (proposta, ainda não está no ar)

Pôr as contagens direto do CMS pelo Worker. O código e os passos estão em `dev/worker-cms/LEIA.md`.

Depende de o Alberto:
1. criar um token **só de leitura** do CMS no Webflow;
2. guardar esse token como segredo `WEBFLOW_TOKEN` na Cloudflare.

Nunca vemos nem guardamos o token.
