# Menu 3.32 (18/12/2026, 16h04, Brasília)

Pedido do Alberto às 15h54: nos itens dos painéis do menu grande, a "orelhinha" (lateral vermelha fixa de 3 px) vira uma tarja vermelha que abre do centro para cima e para baixo, no estilo da linha vermelha do menu de cima. O fundo em degradê continua.

- Arquivo novo: `v1/menu/menu-3.32.js` = 3.31 com a regra `.wn-col li a:hover` trocada por `::before` (3 px, `scaleY(0)` → `scaleY(1)`, origem no centro, 0,22 s; também no foco do teclado; sem animação para quem pede menos movimento).
- Rodapé do site (Custom code › Footer): `menu-3.31.js` → `menu-3.32.js`. Antes e depois nesta pasta.
- Espelho publicado às 16h03. Conferido em "Gente › Sertão e povos indígenas" no tema claro escolhido e no escuro: tarja vermelha (#b90000) aberta, texto branco.

## Desfazer
Gravar `site-footer-antes-3.32.html` no rodapé do site e publicar o espelho.
