# Ícones no quadrado vermelho do cabeçalho (24/12/2026)

Levantamento e desenho. NADA foi aplicado: sem commit, sem publicação, sem gravação no Webflow.

## Resumo
- 93 modelos conferidos: 29 modelos de coleção e 64 páginas fixas.
- 38 já têm ícone próprio.
- 10 têm ícone, mas emprestado de outra seção (a bússola, o troféu ou o documento).
- **23 estão com o quadrado vazio**: 5 modelos de coleção e 18 páginas fixas (11 delas são as categorias de exploradores).
- 22 não têm quadrado vermelho: outro desenho de cabeçalho.
- Celular: em nenhuma página há ícone. Até 767 px o quadrado vira uma barra vermelha de 6 px. É assim no desenho do site, não é defeito.
- 54 ícones desenhados: 21 entram agora, 9 são trocas opcionais, 24 são reserva. Pasta `v1/icones-cabecalho/`.

## Como o quadrado é feito
- O quadrado não é uma imagem: é o `::before` do bloco do título, com fundo vermelho. 96 px no computador, 66 px no tablet (até 991 px), barra de 6 px no celular (até 767 px).
- O ícone é uma imagem separada, classe `ds-head-icon`, por cima do quadrado (60 px úteis no computador, 42 no tablet, escondida no celular).
- Nas coleções a imagem vem do campo `icone-do-cabecalho`. Pela API, em português, nenhum item está sem ícone em Destinos (485), Exploradores (251), Perrengues, Descobertas e Radar. EN, ES e FR não foram contados.
- Nos serviços o script da página troca a imagem ao abrir.
- Doze classes desenham o quadrado: pg-avex-head-div (a mais comum), pg-historico-header-div, cpg-historico-title-div, cpg-videos-head, cpg-umafoto-head, pg-galeria-titlediv, pg-expedicoes-head, pg-equipe-div, entrevistas-head, pg-blog-title, head-default.pgs-sobre e section-home-head (títulos de seção; fora da regra).

## 1. Quadrado vazio (23)
"Visto" = aberto no navegador. "API" = o modelo tem o quadrado e não tem o elemento do ícone.

| Modelo | Conferência | Ícone proposto |
|---|---|---|
| Uma foto, uma história (/historias/...) | visto | uma-foto-uma-historia |
| Categorias de guias (/guias-de-destino/...) | visto | guias-de-destino |
| Expedições históricas (/historic-expeditions/...) | visto | expedicoes-historicas |
| Histórico de atividades, item | visto | historico-atividades |
| Vídeos, item (não há endereço no índice da busca) | API | videos |
| Lista Guias de destino | API | guias-de-destino |
| Lista Grandes exploradores | visto | grandes-exploradores |
| Lista Exploradores e aventureiros | API | aventureiros |
| Histórico de atividades (/about/activity-history) | visto | historico-atividades |
| Galerias de fotos (/content/photo-galleries) | visto | galerias |
| Linha do tempo (/about/timeline) | API | linha-do-tempo |
| O que fazemos: 2 quadrados, em "Nosso trabalho" e "Nossos programas" | visto o 1º, API o 2º | o-que-fazemos |
| 11 categorias de Grandes exploradores | API em 2 (oceanos, espaço); as outras 9 deduzidas, são cópias da mesma página | explorar-* |

## 2. Ícone emprestado (10)
Áudios, Destaque do dia, lista de Expedições históricas, Heróis invisíveis, Navios da ciência e Astrofotografia usam a bússola. Mapas e Jornais usam o ícone de Documentos. Burocracia e Alerta usam o troféu de Recordes.
As dez fichas de país da Burocracia devem estar iguais à principal (não conferidas; por isso não entram na regra).

## 3. Já têm ícone próprio (38)
- Coleções (8): destinos, exploradores, aventureiros (o elemento existe; os itens não foram contados), perrengues, descobertas, radar, sobreviventes, mistérios.
- Páginas (20): biblioteca, filmoteca, documentos, expedições, expedições parceiras (bússola, combina), territórios, rotas e caminhos, lista de perrengues, lista de descobertas, neste dia, radar, recordes, palavra do presidente, quem somos, onde estamos, enviar mensagem, cadastrar e-mail, reportar erro, busca, e a reportagem Aéropostale (amostra).
- Serviços (8), pelo código do script: plantão, calendário, calculadoras, se eu não voltar, listas de equipamento, para onde ir, emergência, saúde.
- Entradas de Sobreviventes e de Mistérios (2), pelo dossiê das séries.

## 4. Sem quadrado vermelho (22)
- Coleções (16): autores (barra vermelha de 80 px), conteúdo geral (barra), staff, especialidades, departamentos, parceiros, territórios (item), temas, fotos, filmes, coleções da filmoteca, galerias de fotos (item), galerias de vídeos, literatura (item), WASLives, expedições (item).
- Páginas (6): 404, cadastros da área de membros, Conhecendo a WAS, logo, roteiros, Mapa da aventura.
Há ícone de reserva para quase todos, mas pôr um quadrado ali muda o desenho da página: só com pedido do Alberto.

## 5. Não conferido
Modelos de coleção sem uso público (atividades outdoor, categories, elementos, planos, products, SKUs); as outras reportagens de /world; as 10 fichas da Burocracia; páginas em rascunho; loja e pagamento; página com senha. A regra abaixo cobre qualquer quadrado que esteja vazio nelas: entra a bússola.

## Como aplicar (recomendado)
Só CSS, num arquivo do Worker. Não muda nenhuma página, não põe nada no CDN do Webflow, não usa script, não pisca.
O `<html>` de cada página do Webflow traz o número do modelo (`data-wf-page`); a regra escolhe o ícone por ele, por isso não depende do endereço, que muda com a língua. Só o ícone da página aberta é baixado (menos de 1 KB). Se um dia o modelo ganhar o ícone no Webflow, a regra sai da frente sozinha.

Passos:
1. Commit e push de `v1/icones-cabecalho/`; esperar o Worker servir o CSS e um SVG (ver 200).
2. No código do head do site (Webflow, Site settings > Custom code), uma linha depois de `site-head-1.0.0.css`:
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/icones-cabecalho-1.0.0.css">`
   Se o Alberto aprovar as trocas, outra linha com `icones-cabecalho-trocas-1.0.0.css`.
3. Publicar só o espelho. Conferir por amostra: um guia por categoria, uma expedição histórica, Grandes exploradores, Galerias, O que fazemos e uma página em inglês, nos dois temas.
4. Desfazer: tirar a linha e publicar.

**Conferir antes de publicar:** que o `data-wf-page` é o mesmo nas 4 línguas (é o esperado no Webflow, não foi visto). Se numa língua for outro, aparece a bússola, nunca o quadrado vazio.
Navegador antigo, sem `:has()` (antes de Safari 15.4, Chrome 105, Firefox 121): o quadrado fica vazio, como hoje.

Teste feito: página de prova local com as classes do site, em 1366, 820 e 390 px. Vazio recebe o ícone; quem tem ícone não muda; imagem vazia do CMS recebe; no celular nada é baixado. Não foi testado no site.

### Código A: quadrados vazios (`icones-cabecalho-1.0.0.css`)
```css
/* WAS ícones do cabeçalho 1.0.0 (24/12/2026). Põe o ícone branco no quadrado vermelho que está vazio.
   Só CSS: o quadrado é o ::before do bloco do título, e o ícone entra como fundo dele. Cada modelo é
   reconhecido pelo data-wf-page do <html>. Só baixa o ícone da página aberta.
   No celular (até 767 px) o quadrado vira uma barra de 6 px, sem ícone, como já é hoje.
   Desfazer: tirar o <link> do head do site. */
html{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/expedicoes-1.svg")}
html[data-wf-page="64deae254b5dc28b3180422a"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/uma-foto-uma-historia-1.svg")}
html[data-wf-page="6b1a5d8ff97222441280ad12"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/guias-de-destino-1.svg")}
html[data-wf-page="6b1a6137ad18f187d149ac16"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/guias-de-destino-1.svg")}
html[data-wf-page="6b1914422cd4eee437582df8"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/expedicoes-historicas-1.svg")}
html[data-wf-page="6b06eba4a94eb08bc36d10e3"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/grandes-exploradores-1.svg")}
html[data-wf-page="64deae254b5dc28b3180425f"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/aventureiros-1.svg")}
html[data-wf-page="64deae254b5dc28b31804249"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/videos-1.svg")}
html[data-wf-page="64deae254b5dc28b31804268"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/historico-atividades-1.svg")}
html[data-wf-page="64deae254b5dc28b3180422b"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/historico-atividades-1.svg")}
html[data-wf-page="64deae254b5dc28b31804266"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/galerias-1.svg")}
html[data-wf-page="6b07281cd0b10324ea21dc46"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/linha-do-tempo-1.svg")}
html[data-wf-page="64deae254b5dc28b318042a2"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/o-que-fazemos-1.svg")}
html[data-wf-page="6b06f69d37effe81a4904646"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-aviacao-1.svg")}
html[data-wf-page="6b082dde062c95cfb2c69ff7"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-cavernas-1.svg")}
html[data-wf-page="6b06f69f90b17d0290b56ca3"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-ciencia-1.svg")}
html[data-wf-page="6b0787455aa453847bd44a5d"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-desertos-1.svg")}
html[data-wf-page="6b0834a0bab11ca76b92a2d9"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-espaco-1.svg")}
html[data-wf-page="6b06f69fdfd29715e058f7eb"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-montanhas-1.svg")}
html[data-wf-page="6b06f69c0419854805cc699c"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-oceanos-1.svg")}
html[data-wf-page="6b06f69beba49f251069b7e9"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-polos-1.svg")}
html[data-wf-page="6b0823c962cf93e2a3744302"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-rios-1.svg")}
html[data-wf-page="6b081ca5bab11ca76b8dbcc4"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-selvas-1.svg")}
html[data-wf-page="6b06f69f19afdea11e46b37d"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/explorar-sertao-1.svg")}
html[data-wf-page="64deae254b5dc28b31804250"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/entrevistas-1.svg")}
html[data-wf-page="64deae254b5dc28b318041bd"]{--was-ic:url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/conteudo-geral-1.svg")}
/* A. quadrados vazios. Quem já tem ícone (img.ds-head-icon com imagem) não muda. */
@media (min-width:768px){
html[data-wf-page] .pg-avex-head-div:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .pg-historico-header-div:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .cpg-historico-title-div:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .cpg-videos-head:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .cpg-umafoto-head:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .pg-galeria-titlediv:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .pg-expedicoes-head:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .pg-equipe-div:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .entrevistas-head:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .pg-blog-title:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before,
html[data-wf-page] .head-default.pgs-sobre:not(:has(.ds-head-icon:not(.w-dyn-bind-empty)))::before{background-image:var(--was-ic);background-repeat:no-repeat;background-position:50% 50%;background-size:62.5% 62.5%}
}
```

### Código B: trocas opcionais (`icones-cabecalho-trocas-1.0.0.css`)
```css
/* B. OPCIONAL (só com o sim do Alberto): páginas que usam o ícone de outra seção. Esconde o emprestado e põe o próprio. */
@media (min-width:768px){
html[data-wf-page="6b1b192103e58b4daa73b3a2"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b1b192103e58b4daa73b3a2"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/audios-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b13879a104624a9d9a63e50"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b13879a104624a9d9a63e50"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/mapas-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b24966343e5a0682f03e1c2"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b24966343e5a0682f03e1c2"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/jornais-e-revistas-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b1f4bb5ffba7115ce3e5660"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b1f4bb5ffba7115ce3e5660"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/destaque-do-dia-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b190f44c92bf912355b2ebb"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b190f44c92bf912355b2ebb"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/expedicoes-historicas-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b1ed8bdc9fcd0593566d25b"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b1ed8bdc9fcd0593566d25b"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/herois-invisiveis-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b2650aa507dee01bda269d8"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b2650aa507dee01bda269d8"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/navios-da-ciencia-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b217d8fbfa5a36009395d01"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b217d8fbfa5a36009395d01"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/astrofotografia-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b2740e198044dd0f43c036a"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b2740e198044dd0f43c036a"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/burocracia-1.svg") 50% 50%/62.5% 62.5% no-repeat}
html[data-wf-page="6b247dc9699b26eac907a3bb"] .pg-avex-head-div .ds-head-icon{display:none}
html[data-wf-page="6b247dc9699b26eac907a3bb"] .pg-avex-head-div::before{background:#b90000 url("https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/alerta-1.svg") 50% 50%/62.5% 62.5% no-repeat}
}
```

## Visto de passagem (não é deste pedido)
- /content/photo-galleries: a página é mais larga que a tela (barra de rolagem de lado) e corta 7 px do quadrado. Em 500 px o logo fica por cima do título.
- /about/what-we-do: 13 programas estão com "Descrição em breve."
- /about/activity-history: duas notícias de 2020 levam ao site antigo (was-2019.webflow.io).

## Consumo
9 páginas abertas no espelho (limite 30). O navegador embutido estava com o limite de abas cheio, com abas de outras conversas; por isso foi usado o navegador em nuvem. O resto veio da API do Webflow, só leitura.
