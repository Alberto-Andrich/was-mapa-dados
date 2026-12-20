# Tema claro / escuro do site da WAS (tema-1.0.0.js)

Um arquivo só: guarda a escolha, injeta o CSS do tema claro e põe o botão sol/lua no cabeçalho.

## Como usar
No Webflow, Site settings > Custom code > **Head code** (no HEAD, síncrono, sem `defer`/`async`, para a página não piscar escura antes de clarear):

    <script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.0.0.js"></script>

Desfazer: tirar essa linha e publicar. Backup do custom code de antes: `backup-webflow/tema-claro-2026-12-13/`.

## Como funciona
- `<html data-tema="claro|escuro">`: vem de `localStorage.wasTema`; se a pessoa nunca escolheu, segue o sistema (`prefers-color-scheme: light` = claro); senão escuro. Enquanto não houver escolha, acompanha a troca do sistema; sincroniza entre abas.
- `<html data-tema-pag="1">`: só nas páginas da fase 1 (lista abaixo). **Todo o CSS do tema claro exige os dois atributos** (`html[data-tema="claro"][data-tema-pag] …`), então o resto do site continua escuro mesmo com a preferência "claro".
- Ao carregar a página, se não houver conteúdo do tema (`.dw-section`, `.ds-sec-alt`, `.dw-wrap`, `#gp-list`), o `data-tema-pag` sai e o botão não aparece.
- Botão: `<button class="wn-ic wn-tema">` inserido logo depois da lupa do menu (`.wn-bar a.wn-ic[href*="search"]`, o menu é montado pelo script do rodapé do site, "WAS menu v3.x"). Usa o estilo `.wn-ic` do menu (44×44, traço branco). No escuro mostra o sol ("Tema claro"); no claro mostra a lua ("Tema escuro"). `aria-label`/`title` em PT/EN/ES/FR pelo prefixo da URL; `aria-pressed` = claro. Se o menu não aparecer em 5 s, cai num botão redondo fixo no alto à direita (`.was-tema-solto`, top 80px).
- No Mapa da aventura (`/mundo-was/mapa-da-aventura`) nada é aplicado e o botão não aparece.
- Transição de cor (0,25 s) só no momento da troca; nenhuma com `prefers-reduced-motion`.
- O CSS também fica em `window.WAS_TEMA_CSS` / `window.WAS_TEMA.css`; `WAS_TEMA.trocar()` troca por código.

## Paleta clara
| papel | cor | contraste |
|---|---|---|
| fundo | #f7f5f0 | — |
| cartão | #ffffff (contorno 1px #d9d4ca via box-shadow, sem mudar layout) | — |
| seção alternada | #efece5 | — |
| texto | #1a1d21 | 15,5:1 no fundo; 14,3 no alternado |
| secundário | #4a5361 | 7,1 / 6,6 |
| discreto | **#5f6873** (o #6b7480 pedido dava só 4,35:1 no fundo e 4,0 no alternado; trocado para passar AA) | 5,2 / 4,8 |
| linhas | #d9d4ca | decorativo |
| vermelho / links | #a3180f | 7,2 / 6,6; branco sobre ele 7,8 |

## Escopo da fase 1
Vale em: `/destinations/*`, `/explorers/*`, `/historic-expeditions/*`, `/aventureiros-e-exploradores/*`, `/guias-de-destino*`, `/sobre-a-was/*` (menos a Linha do tempo) e `/mundo-was/*` (destinos estáticos tipo parque-nacional-*, Grandes exploradores e categorias, Expedições históricas, Territórios de Aventura), **menos** o Mapa da aventura e as reportagens/páginas especiais listadas em `FORA` no script (joias-vivas-da-costa-rica, morcegos, castles, inuit, yellowstone, antarctica, northwest-passage, huni-kuin, pantanal, o-salto, northeast-greenland, cambridge-bay, incendios-do-pantanal-2020, risco-calculado, previsao-do-tempo, aventura-na-educacao, socotra, brejoes-connection, rota-polar, mundo-por-terra, a-saga-da-navegacao-portuguesa, a-saga-da-aeropostale, costa-rica, rotas-e-caminhos, roteiros, uma-foto-uma-historia, expedicoes, expedicoes-parceiras). Prefixos /en /es /fr valem igual.

Clareia: `.dw-section`, `.ds-sec-alt`, `.dw-alt`; cartões `.dw-card`, `.ds-card`, `.dw-facts`, `.dw-stat`, `.ds-note`, `.ds-m-*`; textos `.dw-h2 .dw-h3 .dw-lead .dw-p .dw-kicker .dw-cap .dw-small .dw-card-h .dw-card-p .dw-card-more .dw-stat-n/-t .dw-fact-l/-v .dw-quote(-src) .dw-tl(-y/-t/-dot) .ds-meta .ds-list .ds-more .eq-*`; links `.dw-link` e links dentro de texto/rich text; `.dw-btn`, `.dw-nav-a`; filtro por país de Grandes exploradores (`#paises .gp-chip/.gp-card`). Texto sem classe dentro das seções herda a cor escura (regra com especificidade zero).

Fica escuro de propósito: barra do menu e painéis (`.wn`), faixa do título da página (`.pg-avex-section`, com o ícone branco), rodapé do site, fotos, vídeos, `iframe`, mini mapas (`.wasmapa`, `figure.dw-fig-map`, `.ds-fig-map`, `[data-mm]`), lightbox das galerias (`.ds-lb`), painéis da fauna (`.wf-pn`, `.we-lb`). Qualquer bloco novo pode ser protegido com a classe `tema-escuro`.

## Como estender (fase 2: home, Linha do tempo, Radar, Biblioteca)
1. Criar `tema-1.1.0.js` (nunca editar o 1.0.0 publicado) e trocar a linha no head.
2. Incluir os caminhos em `DENTRO` / tirar de `FORA` (ex.: `^/$` para a home, `/sobre-a-was/linha-do-tempo`, `/radar`, `/conteudo/literatura-recomendada`).
3. Acrescentar regras no array `CSS`, sempre com o prefixo `P` (`html[data-tema="claro"][data-tema-pag]`) e as variáveis `--tc-*`. Classes a mapear:
   - Home: `ge-home/ge-texto/ge-nome/ge-frase/ge-todos` (#fff/#e6e6e6) e os blocos montados por `v1/home/gehomerodizio5-*.js` e `wasreportagenshome-*.js` (CSS dentro dos scripts).
   - Linha do tempo: CSS dentro de `v1/linha-do-tempo/*`.
   - Radar: `v1/radar/*` (radar-home e template /radar).
   - Biblioteca: `v1/literatura/busca-assunto-*.js` (`.bq-*`, `.bc-*`: #fff, #aeb8c3, #c9d1d9, bordas #3a434e) e os mosaicos de livros (scripts registrados no Webflow).
   - Busca: `v1/busca/wasbusca-*.js` (`.wasb-*`, fundos #11161d).
4. Se um widget tiver cor fixa com `!important`, usar `!important` também na regra do tema.
5. Ajustar `temConteudo()` se a página nova não tiver `.dw-*`.
- (13/12) commit extra para acordar o build do Worker (tema-1.0.0.js).

## 1.0.1 (13/12/2026 ~12h40)
- Botão sol/lua em TODAS as páginas (menos /mundo-was/mapa-da-aventura), em computador, tablet e celular.
- Fora da fase 1 (ex.: início, páginas FORA, 404) a página continua escura; o clique guarda a escolha (`wasTema`) e mostra por 3 s "Tema claro chega em breve nesta página" (PT/EN/ES/FR).
- Claro: botão "Compartilhar este guia" (.wl-shb button) com texto #1a1d21, borda #c9c4b8, hover vermelho; barra do topo (.menu-topbar) preta e sólida.
- 1.0.0 não foi alterado.
- Como desfazer: no Head code do site trocar `tema-1.0.1.js` de volta para `tema-1.0.0.js` e publicar no espelho.

## 1.0.2 (13/12/2026, ~12h45, pedido do Alberto às 12h39)
- No claro: frase "Gostou? Compartilhe com quem ama aventura." mais escura (#4a5361); caixa "Ajude a melhorar este conteúdo" clara (cartão branco, texto escuro, borda vermelha à esquerda, botão "Enviar uma correção" vermelho com texto branco no hover).
- Claro e escuro: botão "Compartilhar esta reportagem/este guia/esta página" fica vermelho (#a3180f) com texto branco no hover/foco.
- Claro e escuro: botões vermelhos (.dw-btn, .rdh-btn, .rx-btn, .pgh-btn, .dah-btn, .wn-bmap, .w-button) com hover (brilho, sombra, sobe 1px) e foco visível.
- Site todo: texto de botões (button, [role=button], tabs, .dw-btn etc., .wn-ic, .dw-nav-a, .gp-chip) não é selecionável (user-select:none). Links dentro de texto continuam selecionáveis.
- Head do site carrega tema-1.0.2.js via jsDelivr fixado no commit 9b684878.
- Como desfazer: no custom code do HEAD do site, trocar as 2 primeiras linhas pelas 2 primeiras de backup-webflow/tema-claro-2026-12-13/site-head-antes-1.0.2.html (volta para a 1.0.1) e republicar só o espelho.

## 1.1.0 (13/12/2026 ~13h20, fase 2, pedido do Alberto às 12h39 e 12h50)
- Tema claro no site todo, menos /mundo-was/mapa-da-aventura (sem botão) e /sobre-a-was/linha-do-tempo (fica escura; o botão guarda a escolha e mostra o aviso "chega em breve").
- Mantém todo o CSS da 1.0.2. Novo "passo automático": lê as cores originais de cada elemento e marca com `data-tc` (fundo: bg/alt/card/inh/in), `data-tct` (texto: tx/sc/mu/v), `data-tcb` (borda), `data-tcf`/`data-tcs` (ícone), `tc-btn`/`tc-btnr` (botões). O CSS só vale com `html[data-tema=claro][data-tema-pag]`; no escuro nada muda.
- Não mexe em: cabeçalho, rodapé, menu, faixa de título (.pg-avex-section), mapa da capa (.wascapa), linha do tempo da capa (#linha-do-tempo), mapas (.wasmapa, [data-mm], .dw-fig-map, .ds-fig-map), iframes, vídeos, fotos, véus e textos sobre fotos (camada absoluta com foto, fundo url(), ::before/::after com foto).
- Botões no claro (contorno, chips, abas, anterior/próximo, CTAs): base legível; hover/foco vermelho #a3180f com texto e ícones brancos; selecionado (aria-selected/pressed/current, .on, .active…) vermelho.
- Conteúdo que chega depois (listas carregadas por script, janelas, abas) é marcado por MutationObserver e por nova varredura 350 ms após cada clique; trabalho em lotes de 12 ms (MessageChannel).
- Head do site carrega tema-1.1.0.js pelo Worker (o jsDelivr passou a recusar o repositório: "Package size exceeded 50 MB").
- `v1/tema/_auto-claro-dev.js` é só rascunho de teste; não é usado no site.
- Como desfazer: no custom code do HEAD do site, trocar as 2 primeiras linhas pelas 2 primeiras de backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.0.html (volta para a 1.0.2) e republicar só o espelho.

## 1.1.1 (13/12/2026 ~13h35)
- Igual à 1.1.0 + revisão tardia (no load +300 ms, 2,5 s e 6 s): fundo que era transparente no primeiro passo e ficou escuro com CSS que chegou depois é marcado de novo; texto marcado que está sobre botão vermelho (que não é tc-btn) volta à cor original e o botão vira tc-btnr (caso "Ver todo o Radar" na capa, que ficava com texto escuro sobre vermelho).
- No claro, a caixa "Ajude a melhorar este conteúdo" tem contorno fino igual nos 4 lados (#d9d4ca, 1px), sem a faixa vermelha à esquerda (pedido do Alberto às 13h20).
- 1.1.0 não foi alterado.
- Como desfazer: no HEAD do site trocar `tema-1.1.1.js` por `tema-1.1.0.js` e publicar só o espelho.

## 1.1.2 (13/12/2026 ~13h45, pedido do Alberto às 13h29)
- Caixa "Ajude a melhorar este conteúdo" (site todo, 4 idiomas): no claro, fundo branco puro #fff e contorno fino 1px #d9d4ca nos 4 lados; no ESCURO, sai a faixa vermelha grossa à esquerda (3px #b90000) e fica contorno fino igual nos 4 lados (1px rgb(38,45,55), a cor dos outros lados). Única mudança deliberada no tema escuro.
- 1.1.1 não foi alterado.
- Como desfazer: no HEAD do site trocar `tema-1.1.2.js` por `tema-1.1.1.js` e publicar só o espelho.

## 1.1.3 (13/12/2026 ~14h05)
- Correção: abrindo a página no escuro e trocando para o claro, a caixa "Ajude a melhorar" ficava transparente (a marca automática `data-tc="inh"` vencia o CSS da fase 1). Agora "inh" tem prioridade menor que o CSS da fase 1 e a caixa tem fundo #fff garantido no claro. Resto igual à 1.1.2.
- 1.1.2 não foi alterado.
- Como desfazer: no HEAD do site trocar `tema-1.1.3.js` por `tema-1.1.2.js` e publicar só o espelho.

## 1.1.4 (13/12/2026, ~14h)
- **Janela "Ajude a melhorar este conteúdo"** (pedido do Alberto às 13h54), nos dois temas:
  - **Fundo:** uma cor só (claro #fff, escuro #0b0f14), sem o painel cinza aninhado e sem o vão em cima.
  - **Alinhamento:** rótulos e campos alinhados na mesma margem.
  - **Tipografia:** títulos de seção iguais (Montserrat 600, 16px), rótulos em Lato 14px e "(opcional)" pequeno.
  - **Rolagem elástica:** o fundo que aparece tem a mesma cor da janela (overscroll-behavior: contain).
  - **Página por trás:** fica visível também no claro (véu rgba(20,22,26,.45) com desfoque).
  - **Passo automático:** não mexe mais na janela (`.wm-modal` entrou no EXC). Dentro do iframe, o formulário detecta que está na janela (`html[data-wm-emb]`) e pula o passo automático; o estilo vem só do CSS novo.
- **Botão sol/lua** (pedido das 13h58): agora é o primeiro item da barra, à esquerda. No computador fica antes de "Destinos e mapas"; no tablet e no celular, logo depois do hambúrguer.
- **Desfazer:** voltar o HEAD para `tema-1.1.3.js` (backup em `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.4.html`) e publicar só o espelho.

## 1.1.5 (13/12/2026, ~14h15)
- **Pedido:** Alberto, às 14h03, com print das abas de Destinos.
- **Abas com contagem** (Destinos da capa `.dsa-tab` e Radar `.rdh-tab`):
  - espaço lateral de cerca de 0,45em em todas as abas, para nada pular quando a seleção muda;
  - o número da contagem não encosta mais na borda.
- **Aba selecionada:** fundo vermelho #a3180f com texto e número brancos, nos dois temas. Antes, no escuro, era só sublinhada.
- **Mesmo fundo vermelho no escuro:** nos meses do Neste dia (`.ndc-meses`) e nos países (`#paises .gp-chip`).
- **Não mudou:** o texto das abas.
- **Desfazer:** voltar o HEAD para `tema-1.1.4.js` (backup em `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.5.html`) e publicar só o espelho.

## 1.1.6 (13/12/2026, ~14h30): teste para o Alberto aprovar ou reverter
- **Pedido:** Alberto, às 14h13.
- **Só o tema claro muda.** O escuro fica como estava.
- **Faixas de título** (`.pg-avex-section`, a faixa preta com o quadrado vermelho e o H1):
  - ficam claras (#efece5), com o título escuro e o quadrado vermelho mantido;
  - as que têm foto de fundo (`data-tcfoto`) continuam como estão.
- **Capa do Mapa da aventura na home:** o fundo do bloco do título (`data-tccapa`) fica claro e os textos ficam escuros. O mapa não muda.
- **Página do Mapa da aventura** (`/mundo-was/mapa-da-aventura`):
  - saiu de FORA, então o botão sol/lua aparece também nessa página;
  - o passo automático passa a clarear os painéis e controles: gaveta, busca, filtros, abas, cartões, botões, zoom, chave Geográfico/Cronológico e tutorial;
  - a imagem do mapa, o globo, os marcadores e os palcos (`.visao`, `.maplibregl-map`, `canvas`, `svg`) ficam como estão;
  - o código do mapa não tem um mapa-base claro, por isso a imagem de satélite continua.
- **Abas com contagem:** um pouco mais de respiro à direita do número.
- **Desfazer:** voltar o HEAD para `tema-1.1.5.js` (as 2 linhas estão em `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.6.html`) e publicar só o espelho.

## 1.1.7 (13/12/2026, ~14h45): correção do teste 1.1.6
- **O problema:** no Mapa da aventura, os palcos (`.wasmapa`, `.palco`, `.mapa-area`) eram pulados junto com tudo o que tinham dentro. Por isso a gaveta ficava escura e com o texto também escuro.
- **A correção:** agora só o próprio palco é pulado, e os painéis dentro dele clareiam.
- **Desfazer:** voltar o HEAD para `tema-1.1.5.js` (para tirar o teste todo) ou para `tema-1.1.6.js` (para voltar só esta correção) e publicar só o espelho.

## 1.1.8 (13/12/2026, ~14h55): teste do mapa refeito
- **O que mudou no Mapa da aventura:** o passo automático voltou a ficar fora de `.wasmapa`, como era antes da 1.1.6.
- **Painéis e controles:** agora ficam claros por CSS próprio. Vale para a gaveta, a busca, as abas, os cartões, os botões, o zoom, a chave Geográfico/Cronológico, o botão "Como usar o mapa" e o tutorial.
- **Fica como estava:** a imagem do mapa e os marcadores.
- **Desfazer:**
  - para tirar o teste todo, voltar o HEAD para `tema-1.1.5.js` (backup em `site-head-antes-1.1.6.html`) e publicar só o espelho;
  - para voltar só esta versão, voltar o HEAD para `tema-1.1.7.js` (backup em `site-head-antes-1.1.8.html`) e publicar só o espelho.
- **Também na 1.1.8 (Alberto, 14h28):** quem ainda não escolheu um tema abre o site no CLARO. A escolha guardada (claro ou escuro) é respeitada.

## 1.1.9 (13/12/2026, ~15h05)
- **Pedido:** Alberto, às 14h29: no tema claro, tudo fica claro, menos a barra do menu e o rodapé.
- **Linha do tempo da aventura no claro:** vale na home e na página /sobre-a-was/linha-do-tempo. A mudança é feita por CSS próprio sobre as classes `.wlt-*`, e o script `linha-do-tempo-1.8.9.js` não muda.
- **FORA:** ficou vazio. Por isso nenhuma página mostra mais o aviso "chega em breve".
- **Inclui tudo da 1.1.8:**
  - o site abre no tema claro por padrão;
  - os painéis do Mapa da aventura ficam claros;
  - as faixas de título e a capa do mapa na home ficam claras.
- **Desfazer:**
  - para voltar para a 1.1.7, voltar o HEAD para `tema-1.1.7.js` (backup em `site-head-antes-1.1.9.html`) e publicar só o espelho;
  - para tirar todos os testes, voltar o HEAD para `tema-1.1.5.js` (backup em `site-head-antes-1.1.6.html`) e publicar só o espelho.

## 1.1.10 (13/12/2026, ~15h15)
- **Linha do tempo no claro:**
  - o fundo da seção (`#linha-do-tempo.wlt`) ficou claro, porque na 1.1.9 o título ficava escuro sobre fundo escuro;
  - os anos dos eventos ficaram um pouco mais escuros;
  - os filtros ligados ficam brancos com contorno, e os desligados ficam esmaecidos.
- **Desfazer:** voltar o HEAD para `tema-1.1.9.js` (backup em `site-head-antes-1.1.10.html`) e publicar só o espelho.

## 1.1.11 (13/12/2026)
Legenda da gaveta do Mapa da aventura no tema claro: os simbolos brancos (Grandes cumes, Polos, mastro das bandeirinhas, borda do Mergulho, "Aa" dos nomes) sumiam no fundo branco e ganharam cor escura. O mapa e os marcadores nao mudam.
Como desfazer: no HEAD do site, trocar tema-1.1.11.js por tema-1.1.10.js (backup em backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.11.html) e publicar so o espelho.


## 1.1.12 (13/12/2026, ~15h05), pedido do Alberto às 14h57 e 14h58
- **Palco da Linha do tempo no claro:** passa do branco puro para o tom quente #e6e2d8.
  - As faixas das eras ficam no mesmo tom, com variação suave (#e0dbd0).
  - A régua das eras fica bege (#e0dbd0 e #d3cdc0). Antes tinha uma tira azul-escura.
- **Cores dos temas, só no claro:** são trocadas por seletor `[style*="--c:#…"]`, porque a cor vem no style inline do script.
  - Polos #dff2ff→#3a7ca5, Oceanos #4fb3f0→#1667b8, Montanhas #e0a96d→#a3561a, Aviação #ff8fb1→#c2185b.
  - Terras #ffcf6b→#946200, Natureza #7cc68a→#2c7d3a, Ciência #5fd3c6→#0b7f74, Primeiras jornadas #b39ddb→#6b4fb3, Tragédias #a0a7b4→#5f6873.
  - Todas passam de 4,5:1 sobre o branco dos rótulos.
- **Outros ajustes do claro:**
  - o intervalo "1380 — 2026" fica escuro e legível;
  - as barras das rotas ficam mais fortes (22% da cor sobre branco) e com texto escuro;
  - os anéis dos pontos e os contadores "+N" ficam no tom do palco.
- **Botão sol/lua, nos dois temas:**
  - borda vermelha #b90000 de 1,5px e raio de 5px, como "Apoie a WAS";
  - vermelho cheio com ícone branco ao passar o mouse.
- **Escuro:** não muda nada.
- **Como desfazer:** trocar `tema-1.1.12.js` por `tema-1.1.11.js` no HEAD do site e publicar só o espelho.

## 1.1.14 (13/12/2026)
- **Menu de compartilhar (`.wl-m`) no tema claro:** agora é branco, com borda clara, texto escuro e vermelho com texto branco no hover. Antes ficava escuro, com texto escuro quase invisível.
- **Ícones de compartilhar:** ficam travados em 18 px (`.wl-shb svg`, `.wl-m svg`), para o ícone nunca aparecer gigante enquanto o CSS da página ainda carrega.
- **O resto:** é igual à 1.1.13.
- **Como desfazer:** trocar `tema-1.1.14.js` por `tema-1.1.13.js` no HEAD do site (o backup está em `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.14.html`) e publicar só o espelho.

## 1.1.15 (13/12/2026)
Pedido do Alberto às 15h41, testando no iPhone.
- **Faixa preta embaixo do mapa da home:** no tema claro, o link `.wascapa-link` tinha fundo preto. Agora fica transparente.
- **Seções vizinhas sempre com fundos alternados, no tema claro:**
  - **Home:** a ordem é mapa → faixas de `#materias-home` → linha do tempo, alternando #f7f5f0 e #e9e4d8.
  - **Outras páginas:** as faixas irmãs claras, com mais de 150 px de altura e de largura total, passam a alternar.
  - **Tema escuro:** já alternava entre preto e #11161d, e não mudou.
- **Como desfazer:** trocar `tema-1.1.15.js` por `tema-1.1.14.js` no HEAD do site. O backup está em `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.15.html`. Depois, publicar só o espelho.

## 1.1.16 (13/12/2026)
Igual a 1.1.15; o carregador dos cards passa a `v1/cards/cards-1.0.1.js` (enquadramento dos retratos). Como desfazer: no HEAD do site, voltar a linha do tema para `tema-1.1.15.js` e publicar so o espelho.

## 1.1.28 (15/12/2026 00h15)
Botão do tema com 3 modos, mostrando o modo ativo: claro (sol branco), escuro (lua azul-noite desbotado) e auto (sol/lua + "AUTO", segue o sistema e muda sozinho). Primeira visita = auto. Se o navegador não informar o tema do sistema, alterna só claro/escuro. Guarda 'claro' | 'escuro' | 'auto'. Como desfazer: no HEAD do site, voltar a linha do tema para `tema-1.1.27.js` e publicar só o espelho.

## 1.1.29 (17/12/2026 19h05)
Pedido do Alberto (18h24, print do celular no claro): no Radar WAS da home, o texto da aba "Último mês" estava com cor diferente da "Última semana". Causa: o passo automático do claro pinta cada aba pela cor que ela tem quando é lida; a aba selecionada no carregamento (branca) virava texto escuro com sublinhado, as outras ficavam cinza claro, e isso não muda quando se troca de aba. Correção: no claro, toda aba não selecionada do Radar (.rdh-tab) e dos Destinos da capa (.dsa-tab) fica #4a5361, sem sublinhado nem fundo, número #5f6873, e escurece para #1a1d21 no hover. A selecionada continua vermelha. É 1.1.28 + um bloco no fim (style#was-tema-129-abas). Como desfazer: no HEAD do site, voltar a linha do tema para `tema-1.1.28.js` e publicar só o espelho.

## 1.1.32 (19/12/2026 21h44, chat 48)
Achado na conferência B2 (páginas especiais no tema claro): na busca (/search), quando a página abria no escuro ou no automático e o tema era trocado para o claro, o fundo ficava PRETO com texto escuro (contraste 1,24 a 2,7). Causa: o colorizador do tema marcava a camada de fundo `#was-fundo-camada` (do `fundo-1.0.1.js`) com `data-tc="inh"`, e a regra `[data-tc="inh"]{background-color:transparent!important}` vencia a cor `--was-fundo-cor`. Ao abrir a página já no claro não acontecia. Correção (`style#was-tema-132-camada`, 8 ids): no claro a camada sempre usa `var(--was-fundo-cor)`. Conferido no espelho (cenário automático → claro): busca claro 0 textos baixos (antes 5) e escuro 0; camada bege na 404; lago Assal sem mudança no escuro.
Como desfazer: no HEAD do site, voltar a linha do tema para `tema-1.1.31.js` e publicar só o espelho. Backup do HEAD antes/depois em `backup-webflow/tema-1.1.32-2026-12-19/`.

## 1.1.31 (19/12/2026 20h55)
Pedido do Alberto (pergunta 28, 20h47): página 404 ilegível no tema claro. Causa: uma regra antiga com 6 ids força `#e6e6e6` em `.home-section-default.black *` (feita para o fundo preto); no claro o fundo é bege `#f7f5f0` (contraste 1,15). Correção (`style#was-tema-131-404`, 8 ids): `.service-pages-head` e `.service-pages---info` em `#1a1d21`; link "clique aqui" em `#a3180f` sublinhado. Medido no espelho: claro 15,52 (texto) e 7,15 (link); escuro sem mudança (16,83 e 6,23); botão "Reportar este erro" 6,86 nos dois.
Segundo defeito achado e corrigido: ao trocar o tema pelo botão, o `fundo-1.0.1.js` lia a cor do body no meio da transição (.25 s) e a camada de fundo (`--was-fundo-cor`) ficava transparente; na 404 o fundo ficava preto no claro. Agora o tema relê a cor sem transição 450 ms depois de cada troca. Conferido também em /destinations/lake-assal (camada = body nos dois temas).
Como desfazer: no HEAD do site, voltar a linha do tema para `tema-1.1.30.js` e publicar só o espelho. Backup do HEAD antes/depois em `backup-webflow/tema-1.1.31-2026-12-19/`.

## 1.1.30 (19/12/2026 17h56; o comentário no HEAD diz 17h58)
Pedido do Alberto (17h30/17h40/17h46): o "Quando ir" dos Destinos mostrava o mês BOM em vermelho. Agora é semáforo, em TODOS os destinos de uma vez (sem regravar páginas): melhor época = verde com ✓; possível = amarelo com !; pior = laranja com − (não é proibição: chuva, neve, vento, calor, frio, logística); vermelho com ✕ reservado para impedimento real, com as classes novas `ds-m-no` (mês) e `ds-key-no` (legenda), que ainda não são usadas por nenhum destino. Cada quadradinho ganha fundo tingido, faixa de cima de 5 px na cor e o sinal em cima do mês; os ■ da legenda viram mini quadradinhos iguais, com o sinal.
Cores — escuro (fundo da célula / faixa e sinal): verde #12301c / #3fb950; amarelo #352a0c / #e3b341; laranja #3a2212 / #f0883e; vermelho #3b1513 / #ff6b61; texto do mês branco. Claro: verde #dcf3e1 / #156f30; amarelo #fff0b3 / #8a6100; laranja #ffe1cc / #a03e00; vermelho #fde0de / #b3261e; texto do mês #1a1d21.
Contraste medido no espelho (lago Assal, Cabo Polonio, Saba): escuro — texto 14,1 a 14,8; sinal 5,6 a 7,3; faixa contra o fundo da seção 7,2 a 9,3. Claro — texto 13,6 a 14,8; sinal 4,85 a 5,4; faixa contra o bege da seção 4,4 a 5,2 (mínimo pedido: 4,5 para texto, 3 para sinal gráfico). Escolha no claro: fundo tingido claro com texto preto (mais visível que branco puro, porque a cor aparece no quadrado inteiro e não só na faixa). Também conferido em 390 px (6 colunas).
Bloco novo no fim do arquivo: `style#was-tema-130-semaforo` (seletores com :not(#w1…) e !important, porque o estilo base do escuro está nas classes do Designer e o passo automático do claro pinta com !important).
Como desfazer: no HEAD do site (`get/set_site_freeform_code`), voltar a linha do tema para `tema-1.1.29.js` e publicar só o espelho. Backup do HEAD antes/depois em `backup-webflow/tema-1.1.30-2026-12-19/`.
