# Linha do tempo 1.9.0 e 1.9.1 — 13/12/2026

Pedido do Alberto (15h11), feito em `linha-do-tempo-1.9.0.js` e `1.9.1.js`. A base foi a 1.8.9, que continua com a correção do FILT.

## Botões novos
Os dois ficam ao lado de ‹ − + ›, depois de um divisor fino:
- **Ver tudo:** afasta até a história inteira, com todos os marcos.
- **Zoom máximo:** aproxima ao máximo no marco escolhido, que fica no centro.
  - O zoom máximo é o limite do script, cerca de 3 dias.
  - Para marcos de duração longa, como uma rota, a janela cobre a duração inteira mais 15%.
  - Sem marco escolhido, aproxima no centro da tela.
- **Rótulos:** título e aria-label nas 4 línguas.
- **Seleção:** o texto dos botões não pode ser selecionado.
- **Teclado:** contorno vermelho no foco.

## Zoom ancorado
Vale para os botões + e −, a rodinha, o teclado e a pinça. Com um marco escolhido e visível na tela, ele fica sempre no centro. Se o marco escolhido saiu da tela por arrasto, o zoom volta ao comportamento anterior: aproxima no cursor ou no centro.

## Tutorial
- **Passos novos:** dois, logo depois de "Botões de navegação": "Ver tudo" e "Zoom máximo", nas 4 línguas.
- **Passos atualizados:** "Andar no tempo" e "Botões de navegação" ganharam uma frase sobre o zoom ancorado e os dois botões.

## 1.9.1
- **Defeito corrigido:** no tema claro, os temas ligados apareciam em vermelho cheio. A causa era a regra geral de botão pressionado do tema.
- **Como ficou:** no claro, os temas ligados ficam brancos, com a bolinha da cor; os desligados ficam esmaecidos.
- **Alcance:** a regra vale só dentro de `#linha-do-tempo`. O tema escuro não mudou.

## Webflow
- **Embed alterado:** o da home, página 64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152.
- **Mudança:** `F` passou de 1.8.9 para 1.9.1.
- **Publicação:** só no espelho.

## Como desfazer
1. Cole `embed-home-antes.html` (a 1.8.9) de volta no embed.
2. Publique só o espelho.
