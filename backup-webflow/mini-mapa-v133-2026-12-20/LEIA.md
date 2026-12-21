# Mini-mapa v133 / destinos-v81 (20/12/2026 22h48–22h50, chat "WAS Inicial 62")

Pedido do Alberto (22h45): no Plano do Flávio Leão aparecia uma faixa em cima e outra embaixo.
Causa: a imagem `v1/mapa-aventura/mapa-visao-mundial-v1-2048/4096.jpg` tem defeito perto dos polos (faixa escura e quadriculada no alto, ~24 px de 1168; faixa cinza lisa embaixo, ~30 px).
Correção: a visão achatada do Plano para em 83° N e 83° S (`VYV=VPAT(83*VR)` em `visSmin` e `limita`); Groenlândia e Antártica continuam inteiras.

**Alberto 22h52: "É esse aí que é o nosso modelo para todo o site."** Todo mapa plano novo do portal segue este padrão (Patterson + corte em 83°).

Rodapés trocados (antes/depois nesta pasta): modelo de Grandes exploradores (v132→v133), modelo de Destinos (destinos-v80→v81), Burocracia (principal + 8 fichas que carregam o mini-mapa). Espelho publicado 22h50.
Desfazer: colar o `*-antes.html` de cada página no rodapé e publicar só o espelho.
