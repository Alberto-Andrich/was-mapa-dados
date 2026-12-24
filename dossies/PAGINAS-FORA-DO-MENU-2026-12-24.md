# Páginas fora do menu (24/12/2026, chat 75, pedido do Alberto às 19h48)

**Resumo:** 4 reportagens não têm entrada em lugar nenhum que eu tenha achado; 12 só apareciam por sorteio na Home ou dentro de Territórios de Aventura. O menu 3.55 resolve as 16. Sobram 42 textos escritos por pessoas (29 + 13) sem página de entrada: a página existe, em rascunho, e precisa de uma decisão.

## Como foi feito
- Lista de páginas: índice da busca de 24/12, 19h22 UTC (1.943 páginas, tiradas do mapa do site) e a lista de páginas do Webflow de 22/12 (mostra os rascunhos).
- Comparada com `v1/menu/menu-3.54.js`, com os links lidos do Webflow em 24/12 na Home e em Territórios (`backup-webflow/socotra-reportagem-2026-12-24/`), com os scripts atuais do Worker e com as filas do CMS.
- **Limite:** o site não abre daqui (o espelho recusa robôs, e não contornei). Onde está "a conferir", é preciso abrir a página de entrada no navegador.

## 1. Pôr no menu: FEITO em `v1/menu/menu-3.55.js`
| Página | Como se chegava | Onde entrou |
|---|---|---|
| /world/weather (O tempo manda) | **sem entrada achada** (saiu da Home em 21/12, com o wasreportagenshome) | Histórias > Gente, história e ciência |
| /world/calculated-risk (O risco calculado) | **sem entrada achada** (idem) | idem |
| /world/adventure-in-education (Fora da sala) | **sem entrada achada** (idem) | idem |
| /world/huni-kuin | **sem entrada achada** | idem |
| /world/science-ships, /world/aeropostale, /world/portuguese-navigators | só no rodízio da Home | idem |
| /world/auroras, /world/astrophotography | só no rodízio da Home | Histórias > Natureza e lugares |
| /world/cambridge-bay, /world/northwest-passage | só em Territórios | Histórias > Gente, história e ciência |
| /world/costa-rica, /world/northeast-greenland, /world/pantanal, /world/pantanal-fires-2020 | só em Territórios | Histórias > Natureza e lugares |
| /world/antarctica | Territórios e rodízio | Histórias > Natureza e lugares |
| /world/great-explorers-caves-and-underground, -jungles-and-rainforests, -rivers-and-great-descents, -space-and-stratosphere | pela página Grandes exploradores (a conferir) | Exploradores > Grandes exploradores |

**Consertado no 3.55:** três cartões do menu iam para endereço antigo: Vatnajökull e Kilimanjaro (páginas em rascunho; quem salvava era um script) e Igor Bely (`igor-belly`; a página é `igor-bely`).

## 2. Ligar de outra página
| Página | Sugestão | Por quê |
|---|---|---|
| **/conteudo-geral/* (29 textos)** | Publicar a entrada **/content/blog** (hoje rascunho), com nome bom (ex.: "Relatos e entrevistas"), e então pôr em Acervo > Para ler | São textos de pessoas da WAS, o que o site tem de mais raro. A entrada está em rascunho: hoje só a busca e as páginas de autor levam a eles. **Decisão do Alberto** |
| **/historias/* (13)** | Publicar **/world/one-photo-one-story** (rascunho) e pôr em Histórias > Séries ("Uma foto, uma história") | Idem. **Decisão do Alberto** |
| /autores/* (18) | Ligar do texto de cada um; /content/authors (rascunho) só depois do item acima | Página de apoio, não é assunto de menu |
| /parceiros-institucionais/* (13) | Ligar de A WAS > O que fazemos, depois de conferir quem ainda é parceiro | 12 têm descrição curta (plano do acervo) |
| /world/highlight-of-the-day | Deixar ligada da faixa Grandes exploradores da Home | Muda todo dia; não serve de item fixo |
| /downloads/was-logo | Ligar de "Fale com a WAS" (imprensa) | Uso raro |
| /world/socotra | **Deixar fora do menu, de propósito** | Está em Territórios e na Home, com aviso. A regra da casa é não convidar para lá agora |

## 3. Deixar como está
| Página | Por quê |
|---|---|
| /destinations, /explorers, /mishaps, /accidental-discoveries, /historic-expeditions, /indicacoes-de-literatura, /films, /galerias, /radar, /survivors, /unsolved-mysteries, /court-of-history (os itens) | Cada um tem página de entrada no menu |
| /travel-requirements-<país> (10) | Saem de Burocracia de viagem (o link é montado pelo script; a conferir) |
| /world/polar-route, /world/world-by-land, /world/the-leap, /world/brejoes-connection, /expedicoes/o-salto-parte-1 e -2 | Pertencem a Expedições (no menu). A conferir se os quatro primeiros e as duas partes de O Salto estão ligados lá |
| /staff/* (159), /paises/* (43), /historico-de-atividades/* (31), /departamentos, /especialidades-do-staff | Saem de Quem somos e do Histórico (a conferir /paises) |
| /temas/* | Fora da busca e do Google, por decisão de 23/12 |
| /membership/*, /contact/members-area/* | Escondidas de propósito (sem apoio nem associação por enquanto, 23/12) |
| /404, /401, /search, /checkout, /order-confirmation, /paypal-checkout, /site-styles/* | Páginas de sistema. A lupa leva à busca |
| teaser, /reframe, /photo-sheet-internal, /places-data | Uso interno ou de lançamento |
| 29 parques antigos em /world/*-national-park | Rascunho desde 15/12; o guia certo está em /destinations |

## 4. Achados para depois
- 38 links do menu ainda usam o endereço em português (`/world/mapa-da-aventura`, `/about/quem-somos`...) e passam por um redirecionamento antes de abrir. Trocar pede cuidado com a "ponte" do tema, que lê os endereços antigos. Não mexi.
- Falta uma página "Todas as reportagens". Com 23 no menu, a próxima já deixa a lista comprida.
- Para refazer: `ferramentas/home/menu-355.py` gera o menu; a lista sai do índice da busca.
