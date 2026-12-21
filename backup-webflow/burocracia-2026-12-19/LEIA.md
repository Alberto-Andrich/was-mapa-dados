# Burocracia de viagem (Serviço 2), piloto — 19/12/2026, 23h40–23h58 (chat WAS Inicial 52)

Pedido do Alberto (chat 51, 23h30; chat 52, 23h35): Serviço 2, Burocracia, começando pelo piloto de 10 países dos destinos atuais; passaportes Brasil (padrão), EUA, França e Espanha; base aberta Entry Requirements Dataset (CC BY 4.0) com fonte oficial e data de cada fato, crédito e o aviso "confirme no consulado ou site oficial antes de viajar"; página com busca por país e o mapa da WAS colorido pela exigência de visto; ficha por país; 4 línguas; SEO; item no menu Serviços. Só no espelho.

## O que existe
1. **Dados** (Worker): `v1/burocracia/dados.json` (65 KB; 10 países × 4 passaportes), gerado por `ferramentas/burocracia/gerar.py` a partir do clone de `github.com/travel-requirements/entry-requirements` (TravelRequirements.info, AXG Sp. z o.o., CC BY 4.0; versão da base: fichas revistas entre 12 e 15/10/2026). Por país: exigência por passaporte (tipo, dias, prorrogação, tipos de visto com taxa e link oficial, nota original, fonte e data), validade do passaporte, vacinas exigidas (febre amarela, pólio; malária só como "recomendada, converse com um médico"), seguro, passagem de volta, comprovação de dinheiro, formulários, multa por excesso de estadia, fontes principais e data da ficha.
   - Países do piloto: Nepal, Peru, Tanzânia, Argentina, Chile, Islândia, Quênia, Austrália, Indonésia, Canadá (todos com destinos WAS; o Equador ficou fora porque a base marca o passaporte brasileiro como "não confirmado").
   - `v1/burocracia/paises.geojson`: contornos dos 10 países (Natural Earth 1:110m, domínio público), `ferramentas/burocracia/geo.py`.
   - Atualização: `.github/workflows/burocracia.yml` (segundas, 09h23 UTC, e quando o gerador muda): baixa a base, regera, e só faz commit se algo mudou; registra mudanças de visto/estadia em `v1/burocracia/mudancas.json` (`ferramentas/burocracia/comparar.py`).
   - **Para incluir passaportes ou países:** listas `PASS` e `PAISES` no `gerar.py` (a base tem 199 passaportes). País novo também precisa de página (duplicar uma ficha) e do slug `burocracia-<id da base>`.
2. **App** `v1/burocracia/burocracia-1.0.2.js` (1.0.0 e 1.0.1 ficaram no Worker; 1.0.0 nunca foi usada depois da 1.0.1):
   - Página `/burocracia`: aviso, escolha do passaporte (BR padrão; guarda no navegador e em `?pass=US`), busca com sugestões (combobox, nomes nas 4 línguas, sem acento), mapa da WAS (`WASmini.monta` do mini-mapa-v129) com camada de países pintada pela exigência para o passaporte escolhido (toque no país abre a ficha), legenda com cor + sinal (✓ sem visto, e autorização eletrônica, ! visto eletrônico/na chegada, ‼ visto no consulado, ✕ entrada proibida, ? não confirmado), cards dos 10 países, crédito.
   - Fichas `/burocracia-<país>`: bandeira, aviso, passaporte, blocos com fonte e "conferido em", texto original da fonte (inglês) recolhido, destinos WAS no país, link ao Alerta WAS (`/alerta-was?pais=XX`), fontes principais, crédito. Mapa com o país pintado.
   - Cores fixas iguais nos dois temas para selos e legenda (letra branca, contraste ≥ 4,9); textos com regras de 3 IDs (`#bu_a/#bu_b/#bu_c`) nos dois temas.
   - Ícone do cabeçalho: passaporte (troca a montanha herdada, como o Alerta faz).
3. **Páginas** (duplicadas da /alerta-was e depois da /burocracia; H1, abertura e nota trocados pela API nas 4 línguas; SEO e título nas 4 línguas):
   - `/burocracia` `6b2740e198044dd0f43c036a`
   - `/burocracia-nepal` `6b27414475958e90525e474c` · `/burocracia-peru` `6b274145fdab2014a65c7c7f` · `/burocracia-tanzania` `6b274145b6e60066769dd91e` · `/burocracia-argentina` `6b274147abddd31f1a4a1e27` · `/burocracia-chile` `6b2741487c0444bf13872a19` · `/burocracia-iceland` `6b2741498cc26aabb1b89a15` · `/burocracia-kenya` `6b274149b6e60066769ddaa8` · `/burocracia-australia` `6b27414ac46ad96859eac735` · `/burocracia-indonesia` `6b27414b80ed56f6dc3c9d05` · `/burocracia-canada` `6b27414c225a58cb2d82071e`
   - Rodapé de cada uma: mini-mapa-v129.js + burocracia-1.0.2.js + outros-servicos-1.0.1.js.
   - **Endereço:** o pedido era `/servicos/burocracia`, mas a API não cria pastas de páginas (só o Designer). As páginas ficaram na raiz, como `/radar` e `/alerta-was`. Se o Alberto criar a pasta "servicos" no Designer, basta mover (parentFolderId) e pôr redirecionamentos 301 (pergunta na fila).
4. **Outros serviços 1.0.1** (`v1/servicos/outros-servicos-1.0.1.js`): card da Burocracia (ícone de passaporte, fundo em degradê vinho, sem foto, para não gerar tráfego no Webflow); as fichas contam como a própria Burocracia. Rodapés de /radar e /alerta-was trocados para 1.0.1.
5. **Menu 3.33** (`v1/menu/menu-3.33.js`): item "Burocracia de viagem" (marcado novo) no menu Serviços, 4 línguas; o Alerta deixa de ser "novo". Rodapé do site trocado (antes/depois nesta pasta; relido idêntico).

## Conferido (espelho, navegador embutido)
- /burocracia: 10 cards, camada do mapa ok; escuro só o crédito do mini mapa ("NASA · Natural Earth", 1,11, componente do mini mapa); claro só o botão "Plano" do mini mapa (1,13, componente). Legenda com letra branca nos dois temas (1.0.2).
- /burocracia-nepal (passaporte EUA): blocos completos; escuro 0 baixos; claro só "Carregando o mapa…" (mapa não montado, navegador fora da tela) e a barra "Gostou? Compartilhe" (4,46, do site).
- EN/ES/FR /burocracia e /burocracia-nepal, /en/burocracia-canada: 200.
- Observação: com o navegador fora da tela as animações do mapa param; o enquadramento automático (fitBounds 5,2 s depois de montar) deu zoom 1,08 com a tela visível e ficou parado no zoom local com a tela oculta. **O Alberto deve olhar o mapa no celular.**

## Horas
- As horas escritas nos comentários dos rodapés ("23h58" e "00h00") foram estimadas e estão adiantadas: os rodapés das páginas foram gravados por volta de 23h49 (1.0.1) e 23h54 (1.0.2); o rodapé do site (menu 3.33) por volta de 23h52. Publicações do espelho: três, entre 23h45 e 23h56 (horas aproximadas).

## Desfazer
- Páginas: pôr em rascunho (`draft: true`) as 11 páginas.
- Menu: rodapé do site = `site-footer-antes.html` (menu 3.32).
- Outros serviços: rodapés de /radar e /alerta-was de volta para `outros-servicos-1.0.0.js`.
- Workflow: apagar `.github/workflows/burocracia.yml`.
- Publicar só o espelho.

## 1.0.4 (20/12/2026, chat WAS Inicial 57, pedidos do Alberto 12h02 e 12h04)
- **Fundo do mapa sempre escuro** (#0a1622, o padrão do mini mapa): no tema claro o passe do tema (`was-tema-css`, regra `[data-tc="alt"]`) pintava o `.wmm` de bege #efece5. O card ao lado continua branco no claro (pedido).
- **Título, abertura e conteúdo num painel só**: nas páginas com `[data-buro]`, `header.pg-avex-section`, `section.dw-section` e `[data-buro]` ficam com o mesmo fundo (#e9e4d8 no claro, #0d1117 no escuro), sem a linha embaixo do título e com menos espaço entre eles; o sobretítulo "Serviço WAS · Burocracia de viagem" saiu (repetia o H1). Seletor com 7 IDs, porque `was-aj-117` usa 6 IDs com `!important` em `[data-wsalt]`.
- 11 rodapés trocados para 1.0.4 (~12h07). Espelho publicado e conferido em /burocracia e /burocracia-nepal?pass=US nos 2 temas: 0 textos baixos, fora o crédito do mini mapa (1,09, componente, já conhecido).
- Desfazer: rodapés de volta para `burocracia-1.0.3.js`.

## 21/12/2026 (chat 66): mini mapa de localização nos cards (pedido do Alberto 08h13)
- O Alberto achou a silhueta de fundo (1.0.13) confusa, "parecendo uma mancha". No lugar: mapinha de ~96x72 px no rodapé do card, à direita do "Ver a ficha": país em destaque (cor do link), vizinhos com fronteiras, mar; anel nos países pequenos, ponto+anel nos micro-países.
- Dados: `v1/burocracia/minimapas-v2.json` (gerado por `ferramentas/burocracia/minimapas.py` de Natural Earth 1:50m, baixado de raw.githubusercontent.com/nvkelso/natural-earth-vector). Formato `{iso: [W, H, vizinhos, país, raio_anel, cx, cy]}`, grade 120x90, ~467 KB (~140 KB gzip). `minimapas-v1.json` tinha a Austrália, Índia, Indonésia, Malásia, Nova Zelândia e Papua-Nova Guiné erradas (código repetido em ilhas no Natural Earth); não usar.
- Scripts: 1.0.16 (v1, nunca aplicada), 1.0.17 (v2; aplicada 08h45), 1.0.18 (ponto nos micro-países sem contorno: va, mo, mc, nr; aplicada 08h50 e publicada no espelho). Rodapé da página 6b2740e198044dd0f43c036a; antes: `footer-antes-1.0.17.html`. Desfazer: voltar para burocracia-1.0.15.js.
- Conferido: 199/199 cards com mapinha, escuro e claro. Esperando a avaliação do Alberto (pendência B21).
- Obs.: o endereço antigo /servicos/burocracia redireciona para /servicos/travel-requirements, que dá 404 no espelho; a página certa é /travel-requirements. Corrigir o redirecionamento (pendente).
- 09h15: 1.0.19 aplicada e publicada no espelho (pedido do Alberto 09h08): no escuro, mar #3d4b5d, vizinhos #65758b com fronteira #9aabc2, borda #556377; no claro, mar #c5d3de, vizinhos #e6dfcf com fronteira #8f8572, borda #bfb6a4; país #ff8a80 (escuro) / #a3180f (claro). Conferido: 199/199 mapinhas, data-tema claro/escuro certos.
- 1.0.16 a 1.0.19 ficam no rodapé livre da página (não são script registrado), como as versões anteriores da Burocracia.

## 1.0.20 (21/12/2026, pedido do Alberto ~09h20: "no tema claro, o mapa continua escuro; clareie o mapa")
- No tema claro, o mapa grande (WASmini) fica claro: satélite (bmng/weld) com brilho mínimo 0,25–0,28 e contraste menor, relevo mais claro, mar/batimetria em azul-claro (#a9cbe0 → #6894b8), lagos e rios claros, gelo #eef2f5, costa e fronteiras cinza-claro, fundo da caixa #c9d6df (antes #0a1622, da 1.0.4). No escuro nada muda; a troca de tema é na hora (MutationObserver em data-tema).
- Rodapés trocados às 09h27: página principal 6b2740e198044dd0f43c036a (1.0.19 → 1.0.20) e 8 fichas (1.0.15 → 1.0.20; antes em footer-fichas-antes-1.0.20.html). Peru (6b274145fdab2014a65c7c7f) e Chile (6b2741487c0444bf13872a19) seguem na 1.0.6 com mini-mapa-v132 (não mexidos).
- Espelho publicado ~09h28. Não conferido no navegador nesta sessão (o espelho e o Worker não abrem daqui); conferir nos dois temas.
- Desfazer: principal → burocracia-1.0.19.js; fichas → burocracia-1.0.15.js.

## 21/12 09h35 — Burocracia 1.0.21 (chat 66, pedido do Alberto 09h25)
- Problema: no celular, abrindo a página já no tema claro, o mini mapa dos cards ficava escuro. Causa: o passo automático do tema (tema-1.1.35, data-tcf/data-tcs) marca formas SVG de cor clara e as pinta de #1a1d21 com !important. Trocando de tema pelo botão não acontecia, por isso o teste anterior não pegou.
- 1.0.21 = 1.0.20 (da outra sessão, mapa grande claro) + !important nas cores do mini mapa (seletores com 3 :not(#id), ganham do tema). Rodapé trocado, espelho publicado ~09h33 (o comentário do rodapé diz 09h40 por engano). Conferido: claro ao abrir 199/199 certos, escuro 199/199. Desfazer: burocracia-1.0.20.js.
- INCIDENTE: às 09h28 este chat gravou por engano um burocracia-1.0.20.js por cima do 1.0.20 da outra sessão (commit 05cc8828). Restaurado idêntico ao commit 22d8abf7 no commit c736cdb9; o Worker serviu a versão errada por poucos minutos. Lição (dica 257): antes de criar versão nova, faça git pull e ls da pasta logo antes do commit, porque a outra sessão pode ter criado o mesmo número nesse intervalo.
- Teste de tema daqui em diante: além do botão, abrir a página com localStorage.wasTema='claro' e recarregar (dica 258).
