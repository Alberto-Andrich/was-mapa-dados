# H1 nas páginas que não têm (25/12/2026)
**Estado: proposta, nada no ar.** Código em `ferramentas/robos/porteiro-h1-proposta.js` (cópia de `worker/porteiro.js`, sha256 341b5f62...). Três páginas resolvidas; falta `/world/itineraries`.

## O que muda
O título que já aparece na tela passa a ser `<h1>`: mesmo texto, mesma língua, mesmas classes. Nada escondido, nenhum texto novo.

| Página (e /en, /es, /fr) | Título na tela | Seletor | De onde vem a confirmação |
|---|---|---|---|
| /world/explorers-and-adventurers | Exploradores e Aventureiros | `.pg-avex-head-div .pg-avex-head-title` (div) | leitura do Webflow de 25/12 (`ferramentas/frances-2026-12-25/expl-fr.json`) e HTML de maio |
| /downloads/was-logo | Clique na imagem para baixar o logo da WAS | `h2.dlds-item-txt` | leitura do Webflow de 25/12 (`logo-fr.json`); é o único texto da página |
| /about/activity-history | Histórico de / Atividades (dois blocos) | `.pg-historico-header-div`; os blocos `.pg-historico-head-txt1` e `-txt2` viram span | bloco: levantamento de 24/12 (`dossies/ICONES-CABECALHO-2026-12-24.md`); os dois blocos de dentro: só no HTML e no CSS de maio |

- Sai o `role="heading"` do título, que fica repetido num H1.
- Página que já tem H1 no código (fora de scripts e comentários) não é tocada. Se o seletor não existir, o título segue como veio.
- O resto do site não passa por este código. As 3 páginas são lidas inteiras na memória antes da troca, por isso só elas.

## Aparência
O H1 padrão do site é vermelho, Montserrat 96 px, com margens. Sem cuidado, o título mudaria. `ESTILO_H1` zera isso com força maior que `h1` e menor que qualquer classe: valem as classes do título, como hoje. As classes, que dão as cores nos dois temas, não mudam.

## Falta: /world/itineraries
Página `6b08de55294819f286eea67d`. O repositório não tem o HTML dela; só se sabe que não há nó de texto, só componentes. A conversa principal precisa ler:
1. Os elementos da página: o título grande no alto está num componente ou num Code Embed? Copiar a etiqueta e a classe dele.
2. O código desse embed e os scripts da página: algum cria um `<h1>` ou desenha o título só no navegador? Se sim, o porteiro não vê o título, e o conserto é no script ou no embed.
3. O texto do título em en, es e fr. Se vier em português nas 4 línguas, usar o caminho da home (`H1` e `titulo`).

Se o título já vier no HTML, basta uma linha em `SEM_H1`: `'/world/itineraries': { h1: '.classe-do-titulo' },`.

## Antes de subir
1. Ler no Webflow os elementos de /about/activity-history (`64deae254b5dc28b31804268`): confirmar os dois blocos e o texto em en, es e fr.
2. Conferir que `worker/porteiro.js` ainda é a versão de sha256 341b5f62...; se mudou, levar só as diferenças (`diff worker/porteiro.js ferramentas/robos/porteiro-h1-proposta.js`: um bloco novo e 2 linhas).
3. Copiar para `worker/porteiro.js`, rodar os testes e subir.
4. Pelo link secreto, ver as 3 páginas no computador e no celular, nos dois temas, e contar os H1 no código-fonte.

Desfazer: tirar `umH1(...)` das 2 linhas. O índice da busca lê o espelho, que não passa pelo porteiro: nele as páginas continuam sem H1.

## Testes de 25/12
- `MF=/pasta/com/node_modules node ferramentas/robos/h1_teste.mjs`, com a pasta onde está o miniflare: 103 de 103, no motor real do Worker, com o HTML de maio. Com o porteiro atual, 43 falham, como esperado.
- `teste_antes_depois.mjs` (25.464 iguais, 0 diferenças), `copia_teste.mjs` (14 de 14), `porteiro_teste.mjs` (44 de 44, com chave de ensaio). Os três apontam para `worker/porteiro.js`; rodaram numa pasta temporária com a cópia nesse lugar. Eles não têm HTMLRewriter: provam que desvios, teaser e cache não mudaram, não o H1.
- Imagem antes e depois idêntica em 1366, 820, 600 e 390 px, só dos três títulos, numa página de prova com as regras lidas do CSS de maio. Sem a regra `ESTILO_H1`, a imagem muda.
