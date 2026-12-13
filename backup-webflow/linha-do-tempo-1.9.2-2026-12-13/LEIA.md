# Linha do tempo 1.9.2: rolagem por toque no cartão (13/12/2026)

## Pedido
O Alberto testou no iPhone (15h41). Num tablet acontece o mesmo. No celular, o cartão do marco fica embaixo da linha do tempo. Arrastar o dedo para baixo sobre o cartão dava um efeito elástico dentro dele, e a página não rolava de volta à linha do tempo.

## Causa
A causa estava na própria linha do tempo, e não no tema:
- **No celular (até 991 px):** o `.wlt-cin` tinha altura fixa, `clamp(440px,78vh,680px)`. Isso transformava o `.wlt-fichaw` numa área de rolagem própria, com `overflow-y:auto` e `overscroll-behavior:contain`. O `contain` impedia que o gesto passasse para a página e produzia o elástico.
- **No tema (1.1.13/1.1.14):** o único `overscroll-behavior:contain` é o do véu da janela "Ajude a melhorar". Ele não afeta a linha do tempo.

## Correção (linha-do-tempo-1.9.2.js, base 1.9.1)
- **Até 991 px:** o cartão tem altura natural (`.wlt-cin{height:auto}`, `.wlt-fichaw{overflow:visible}`). Ele não rola sozinho; o gesto vertical rola a página.
- **Acima de 991 px:** o cartão lateral continua com rolagem própria, mas passou para `overscroll-behavior:auto`. Ao chegar ao fim dele, o gesto continua na página. Isso vale para o iPad na horizontal.
- **Palco:** não mudou. Ele já tinha `touch-action:pan-y`, e o arrasto vertical por toque já era passado à página. O arrasto horizontal e a pinça continuam com a linha do tempo.
- **Funções da 1.9.1:** todas mantidas (zoom ancorado, Ver tudo, Zoom máximo, estilo dos temas).

## Webflow
- **Elemento alterado:** o embed da home, página 64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152.
- **Mudança:** `F` passou de 1.9.1 para 1.9.2.
- **Publicação:** só no espelho.

## Como desfazer
1. Cole `embed-home-antes.html` (a 1.9.1) de volta no embed.
2. Publique só o espelho.

## Conferido no espelho (13/12)
- **Versão:** a home publicada carrega a 1.9.2 do Worker. Os marcos aparecem (131 a 133 no palco).
- **390 px (celular):** o cartão tem altura natural (`overflow` visible, `scrollHeight` igual a `clientHeight`) e `overscroll-behavior` auto. A rodinha sobre o cartão rolou a página 300 px para cima, de volta à linha do tempo.
- **820 px (iPad em pé):** o cartão também tem altura natural. A rodinha emulada não rola a página em lugar nenhum nesse tamanho, porque a área de 820×1180 fica maior que o painel. É um limite do teste, não um defeito.
- **1180 px (iPad deitado):** o cartão lateral rola por dentro e, no fim dele, a rodinha seguiu para a página (800 px).
- **Arrasto horizontal no palco:** continua mexendo na linha do tempo (1251–1712 → 1453–1832).
- **Pinça:** o código não foi alterado, mas não dá para emular toque de verdade aqui.
