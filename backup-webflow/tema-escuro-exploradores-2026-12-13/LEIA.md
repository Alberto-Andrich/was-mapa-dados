# Tema escuro no perfil Roy Rudnick e Michelle Weiss (Alberto 16h52, 13/12/2026)

## Diagnóstico (espelho, 1440, 1024 e 390 px)
- Testado em escuro carregado direto e depois de trocar claro→escuro (com e sem rolar antes), em PT e EN, no Rudnick/Weiss, Igor Bely, Arthur Simões, Max Fercondini e Sanner Moraes.
- Varredura automática (fundos claros e texto sem contraste no escuro): zero problemas depois da troca.
- Durante a troca há 0,25 s de transição de cor (normal).
- O mini-mapa tem uma abertura animada (globo girando, ~5 s) e só então preenche o card da direita. Por isso o card parece vazio no começo. É o comportamento da v68, não é o tema.
- Achado real 1: grade "As grandes expedições" com 4 cards em 3 colunas deixava 1 card sozinho e um vão escuro à direita. Acontecia nos dois temas.
- Achado real 2: no toque (iPhone/iPad), o botão sol/lua ficava preso vermelho depois do toque (o :hover gruda no toque).

## O que mudou
- Novo `v1/tema/tema-1.1.17.js` = 1.1.16 + um bloco de CSS (id `was-tema-117`):
  - `.dw-cards` com exatamente 4 cards: 4 colunas a partir de 1200 px; 2 colunas de 600 a 1199 px.
  - `@media (hover:none)`: o sol/lua volta ao normal depois do toque. O foco pelo teclado continua vermelho.
  - Também corrige `WAS_TEMA.versao` (dizia 1.1.14).
- HEAD do site: a troca de `tema-1.1.16.js` por `tema-1.1.17.js` fica com o coordenador.

## Como desfazer
No HEAD do site, trocar `tema-1.1.17.js` de volta por `tema-1.1.16.js` e publicar só o espelho. O arquivo 1.1.16 continua intacto.

## 1.1.18 (17h10, tela larga do Mac do Alberto)
Causa real: em telas muito largas (~2500 px) as seções dos perfis Exploradores WAS têm largura limitada e pintam as laterais com box-shadow escuro; no tema claro elas não entravam na alternância (exigia 90% da largura da tela) e ficavam escuras, com texto escuro por cima.
Correção: alternância aceita seções a partir de 900 px; .dw-section/.dw-alt/.pg-avex-section ganham fundo e faixa lateral claros no tema claro.
Como desfazer: no HEAD do site, trocar tema-1.1.18.js por tema-1.1.17.js e publicar só o espelho.

## 1.1.21 (18h30, perfil Paul Pelliot)
Causa: a sombra de 100vmax da 1.1.18 vazava na vertical nas páginas cujas seções não têm clip-path (Grandes exploradores), cobrindo seções vizinhas e a linha vertical da Linha do tempo. Correção: clip-path inset(0 -100vmax) nessas seções no tema claro.
Como desfazer: no HEAD do site, trocar tema-1.1.21.js por tema-1.1.20.js e publicar só o espelho.

## 1.1.22 (18h40, botões vermelhos)
Padrão do hover dos botões vermelhos: só clareia (brightness 1.18), sem translateY e sem sombra; no tema claro o .tc-btnr deixa de escurecer. Desfazer: no HEAD, trocar tema-1.1.22.js por tema-1.1.21.js e publicar só o espelho.

## 1.1.23 (18h58)
Barras das Rotas da Linha do tempo mais fortes no tema claro (saturate 2.2, brightness .8, contorno 1px). Desfazer: no HEAD, voltar para tema-1.1.22.js.

## 1.1.24 (19h02)
Palco da Linha do tempo mais claro (#faf8f4) com contorno no tema claro. Desfazer: no HEAD, voltar para tema-1.1.23.js (ou 1.1.22).

## 1.1.25 (19h08)
Régua das eras da Linha do tempo com nomes visíveis (24px), divisões marcadas, janela vermelha só em contorno; dois temas. Desfazer: no HEAD, voltar para tema-1.1.22.js (última no ar antes destas).

## 1.1.26 (19h58)
Legenda dos mini mapas (.wmm-key) legível no tema claro (texto #3a424d, amostras claras com contorno). Desfazer: no HEAD, voltar para tema-1.1.25.js.

## 1.1.27 (20h02)
Ícone do "Sortear outros cinco" na home 2x maior (28 px). Selos de idioma (.was-idi-c) sem o pontilhado e com mais contraste no tema claro (brancos com contorno; o original em bege mais escuro). Desfazer: no HEAD, voltar para tema-1.1.25.js.
