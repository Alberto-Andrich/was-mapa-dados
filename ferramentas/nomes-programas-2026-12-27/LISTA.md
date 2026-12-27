# Nomes de programas escritos juntos (27/12/2026)

Regra do Alberto (27/12, 16h32): nos textos, sempre separado: **WAS Lives, WAS Conservation, WAS Culture, WAS Champions, WAS Brothers, WAS Bases, WAS Camp, WAS Campus, WAS Rescue, WAS Science, WAS Sentinel**. Junto, só no logo.
Só leitura. Fora da conta: endereços, nomes de arquivo, código, comentários de código e logotipos.

## Aparece hoje para o visitante
| Onde | O que está junto | Conserto |
|---|---|---|
| `/lives`, texto da página (`v1/lives/pagina-1.1.0-*.js`) | não aparece no texto; "WASlives" está nos dados estruturados | 1.2.0 pronta |
| `/lives`, no Webflow | H1, título de SEO e Open Graph: "WASlives", 4 línguas | `ferramentas/lives-artes-2026-12-27/seo.json` |
| `/about/what-we-do` (`v1/site/o-que-fazemos-1.0.1.js`) | WASlives, WASculture, WASconservation, 4 línguas | 1.1.0 pronta |
| Menu, Acervo > Para ver (`v1/menu/menu-3.66.js`, linha 70) | "WASlives" | já saiu na `menu-3.67.js` (só sobrou no comentário) |
| Teaser (`v1/teaser/teaser-3.1.20.js`, linha 95) | "WASlives", 4 línguas | já saiu na `teaser-3.1.21.js` |
| Busca (`v1/busca/indice.json`, `/lives`) | "WASlives" no título (4 línguas) e no H1 (pt) | rodar o índice com `forcar` = `/lives`, depois do SEO novo |

## No Webflow, escondido (não aparece, mas volta se alguém religar)
Página `/about/what-we-do`, as caixas antigas dos 13 programas: WASbases, WAScamp, WAScampus, WASconservation, WASculture, WASchampions, WASbrothers, WASlives, WASrescue, WASscience. A leitura de 26/12 mostra as 10. **Não mexer agora:** estão escondidas e a página nova tomou o lugar. Se um dia forem religadas, trocar o nome antes.

## Dados internos que alimentam outras coisas
- `atualizacoes/atualizacoes.json`, linha 219: "WASlives, as conversas de 2020" (lista de novidades, `publicado: false`). Trocar por "WAS Lives, as conversas de 2020".
- `ferramentas/rss/datas.json`, linha 1599: título copiado da busca; muda sozinho quando a busca for relida.
- `ENTRADAS-NO-SITE.md`, linha 1029: registro interno.
- Coleção do Webflow "WASLives" (7 itens antigos, com desvio no porteiro): nome interno, o visitante não vê.

## CMS: nenhum caso achado, por isso não há fila
Procurei em todas as cópias de `backup-webflow` (933 itens distintos do CMS, inclusive os comprimidos), nas filas de `ferramentas/cms/fila` e nas 400 cópias das páginas do site oficial de 22/12. Fora da página "O que fazemos", nenhum texto traz nome de programa junto. A notícia sobre as lives já escreve "As Lives da WAS".
**Limite:** o portal tem 1.983 páginas no índice da busca, e as cópias não cobrem todos os itens. Para fechar, uma busca por `WAS(lives|conservation|culture|champions|brothers|bases|camp|campus|rescue|science)` pela API do CMS.

## À parte: grafia própria e o que não é programa
- **wasBOOKS e wasFILMS:** nenhum texto publicado em `v1/` ou `worker/` usa a forma junta. Os mini-mapas escrevem "WAS Books".
- **WASDOC:** é sigla de código nos créditos; o visitante lê "acervo do documentário da WAS".
- **Hashtags:** #WASIndia, #WASMission e #WASGlobalChallenge estão no campo `tags` da notícia do Histórico "Sete Cumes: embaixador da WAS na Índia", nas 4 línguas; #WASLiveSeries, só na cópia do site antigo. Hashtag não aceita espaço, e nenhuma é nome de programa da lista.

## Achado no caminho, para decidir
1. **Contradição de data.** A notícia do Histórico "WAS inova com lives" diz, nas 4 línguas, que a série começou em **13 de maio de 2020**, com Celso Cavallini. A página `/lives` 1.2.0 diz abril, e liga para essa notícia em "Como as lives começaram". Sugestão para o texto em português: "Em abril de 2020, a World Adventure Society (WAS) deu início..." e, no segundo parágrafo, "Em uma das primeiras lives, comandada pelo presidente...". Não preparei a fila porque não estava no pedido.
2. **H1 de `/lives` em en, es e fr.** No índice da busca (27/12, 18h47 UTC) o H1 dessas línguas é "What we do", "Qué hacemos" e "Ce que nous faisons", herança da página copiada. Conferir no Webflow e trocar por "WAS Lives" nas 4.
