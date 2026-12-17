# Home, Destinos de Aventura: abas de região só na horizontal (17/12/2026)

- Pedido do Alberto (10h47, no celular; vale também para o tablet): o seletor de região rolava também na vertical; tem de rolar só na horizontal.
- Causa: `#destinos-home .dsa-tabs` tinha `overflow-x:auto`; com isso o navegador trata o eixo vertical como `auto` também, e as abas (margem de -1 px e o número em sobrescrito) passavam um pouco da caixa, o que deixava a faixa rolar na vertical.
- Correção (`v1/home/destinos-atlas-1.0.1.js` = 1.0.0 + um bloco de estilo no começo): `overflow-y:hidden` e `overscroll-behavior-x:contain` na faixa; a linha cinza de baixo virou sombra interna (`box-shadow: inset 0 -1px 0 var(--dl)`) e a aba perdeu a margem negativa, para manter o mesmo desenho.
- Rodapé da Home (página 64deae254b5dc28b31804160) às 10h53: src de 1.0.0 para 1.0.1, com comentário; releitura igual ao arquivo `home-footer-depois.html`. Antes: `home-footer-antes.html`.
- Espelho publicado às 10h54 (publishTaskId 6d505704-d1cf-4412-a0c9-54a10ae54d06). Conferido às 10h54 no navegador da nuvem em largura de celular: abas visíveis, aba ativa inteira, linha de baixo contínua.
- Desfazer: no rodapé da Home, voltar o src para `destinos-atlas-1.0.0.js` e publicar só o espelho.
