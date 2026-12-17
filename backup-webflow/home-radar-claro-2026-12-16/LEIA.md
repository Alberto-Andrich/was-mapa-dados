# Home: Radar com a cor do ciclo no tema claro (16/12/2026)

Pedido do Alberto (16/12, 23h13): no tema claro, o guia do Thistlegorm e o Radar ("Altos e baixos no mundo da aventura"), um logo abaixo do outro, tinham a mesma cor de fundo. No tema escuro já estavam diferentes.

## Causa

O rodízio (v1/home/rodizio-capas-2.2.1.js) dá a cada seção da home uma das três cores do ciclo (atributo data-was-cor). O Radar fica em #faixa-radar, que recebia a cor 3 (#efece5). Dentro dele, o bloco #radar-home (classe .rdh) tem fundo escuro próprio (#0b0f14); no tema claro, o tema (v1/tema/tema-1.1.28.js) troca esse fundo escuro por #f7f5f0 (marca data-tc="bg"), e esse bloco cobria a faixa inteira. Resultado: o Radar aparecia em #f7f5f0, a cor 2, a mesma do Thistlegorm acima.

## Correção

Arquivo novo v1/home/rodizio-capas-2.2.2.js = 2.2.1 + uma regra de CSS: no tema claro, dentro de uma seção com cor do ciclo, #radar-home/.rdh fica com fundo transparente e deixa aparecer a cor da faixa. Nada mais mudou. Commit f7336e8, deploy no Worker às 23h24.

Rodapé da Home (código livre, página 64deae254b5dc28b31804160): só o comentário e o src do rodízio (2.2.1 -> 2.2.2), às 23h25; releitura igual ao arquivo. Cópias: rodape-home-antes.html e rodape-home-depois.html.

Espelho publicado às 23h26 (publishTaskId 9c113c5b-7446-41be-b546-0e5ac2b0d0b0).

## Conferência (navegador da nuvem, 1440 px, cor medida nos pixels)

- Antes da correção, no tema claro, as outras 20 seções da home já seguiam o ciclo; só o Radar fugia.
- Tema claro, logo depois da publicação: Thistlegorm #f7f5f0 (cor 2), Radar #efece5 (cor 3), Auroras #e9e4d8 (cor 1).
- Tema escuro (23h34): Thistlegorm #000000 (cor 2), Radar #080b0f (cor 3), Auroras #11161d (cor 1).

## Desfazer

No rodapé da Home, voltar o src para https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.2.1.js (o texto inteiro de antes está em rodape-home-antes.html) e publicar só o espelho.

Observação: às 23h32 o rodapé passou para a 2.2.3 (foto das Auroras; backup-webflow/auroras-abertura-2026-12-16/LEIA.md), que já contém esta correção. Para desfazer só o Radar, a partir da 2.2.3, seria preciso uma versão nova sem a regra; voltar para a 2.2.1 desfaz as duas coisas.
