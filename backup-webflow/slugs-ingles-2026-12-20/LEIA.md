# Endereços em inglês (pedido do Alberto, 20/12 11h31–11h35, chat WAS Inicial 56)

## Decisão
Todas as páginas com endereço em português passam para inglês. Destinos (/destinations) e perfis (/explorers) já eram em inglês.

## Feito (20/12)
- **Pastas renomeadas pelo Alberto no Designer (11h44–11h46):** mundo-was → **world**, conteudo → **content**, sobre-a-was → **about**, contato → **contact**, membros → **membership**, contato/area-restrita → **contact/members-area**. Conferido pela API (list_folders).
- **Ponte (tema 1.1.33, `v1/tema/tema-1.1.33.js`, no head do site):** numa página em /world, /content, /about, /contact ou /membership (com ou sem /en, /es, /fr), troca o endereço mostrado para o antigo em português com `history.replaceState` antes dos outros scripts rodarem, e volta ao endereço novo 2,5 s depois do `load`. Assim os scripts antigos que reconhecem a página pelo endereço (mini mapas v68/v78/v79/v80/v130 com `CFG['mundo-was--<slug>']`, livros, ajustes, fotos leves, mapa da aventura, carregador no CDN) continuam funcionando sem reescrever. **Sai quando todos aceitarem os endereços novos.** Tentativa de pôr a ponte como script registrado do site falhou (limite de 15 scripts por bloco); o script `wasponteenderecos` 1.0.0 ficou registrado e NÃO aplicado.
- **Menu 3.34** (`v1/menu/menu-3.34.js`, rodapé do site): links das pastas novas; regras de seção aceitam /mundo-was e /world.
- **Burocracia 1.0.3** já aceita /travel-requirements, /travel-requirements-<país> e /alerts (links seguem o endereço aberto).
- Head e rodapé do site antes/depois nesta pasta (`site-head-*.html`, `site-footer-*.html`).
- `mapa-slugs.json`: proposta de slug novo para as 141 páginas estáticas (128 mudam). Atenção: `area-restrita` fica DENTRO de contato (o mapa ainda escreve /members-area/... sem /contact: corrigir antes de usar).

## Falta (na ordem)
1. **Alberto:** 6 redirecionamentos 301 com curinga no painel (Site settings → Publishing → 301 redirects): `/mundo-was/(.*)`→`/world/%1`, `/conteudo/(.*)`→`/content/%1`, `/sobre-a-was/(.*)`→`/about/%1`, `/contato/area-restrita/(.*)`→`/contact/members-area/%1`, `/contato/(.*)`→`/contact/%1`, `/membros/(.*)`→`/membership/%1`.
2. Publicar o espelho e conferir: 1 reportagem do Mundo WAS (mini mapa, livros), Burocracia, menu.
3. Slugs das páginas (pela API, `bulk_update_pages`), começando pelas soltas: /burocracia → /travel-requirements (+10 fichas), /alerta-was → /alerts (precisa alerta-was 1.1.8 aceitando /alerts), /guias-de-destino, /reenquadrar etc. Para cada página com script que testa o slug, versão nova antes. Páginas dentro de /world: o mini mapa usa o slug da página como chave (`CFG['mundo-was--'+slug]`): fazer mini-mapa com tabela de apelidos (novo→antigo) ANTES de trocar esses slugs, ou estender a ponte para slugs.
4. Redirecionamentos 301 de cada página renomeada (o Alberto, no painel, ou com curinga quando der).
5. Trocar links antigos nos dados (busca, linha do tempo, Neste dia, recordes, CMS) pelo workflow, com backup, e tirar a ponte no fim.

## Chat 57 (20/12, 12h11–13h10)
- **301 com curinga:** o Webflow NÃO casa hífen no "Old path" com `(.*)` → usar ponto no lugar do hífen (`/mundo.was/(.*)`). Não aceita `|`. Para as línguas: `/(.*)/pasta/(.*)` → `/%1/nova/%2`. Regras exatas (sem curinga) aceitam hífen.
- **Lista limpa importada pelo Alberto (13h08):** `redirects-limpo-2026-12-20.csv` (55 regras; Delete all + Import, com cabeçalho). Backup da lista anterior: `redirects-antes-2026-12-20-1240.csv`. Testadas 19 amostras: todas certas, menos `/conteudo/colunas` → `/content/blog` e `/content/nossos-autores` → `/content/autores` (páginas em rascunho; tirar na próxima lista).
- **Páginas renomeadas (12h48):** /burocracia → /travel-requirements (+10 fichas), /alerta-was → /alerts. Alerta 1.1.8, Outros serviços 1.0.2, menu 3.35. Atenção: logo depois do push, o Worker pode servir 404 em arquivo novo por alguns minutos (cache); recarregar.
- **Fluxo para as próximas trocas:** renomear pela API → gerar CSV novo completo (esta lista + as páginas novas nas 4 línguas) → Alberto: Delete all + Import → publicar espelho e testar amostra.
- Ficam para depois: /guias-de-destino (tem páginas filhas /guias-de-destino/<tema> que são de coleção; ver antes), /reenquadrar, páginas internas (dados-lugares, folha-de-fotos-uso-interno, em-breve-k7x27: wasbusca 1.1.0 testa os nomes antigos).
