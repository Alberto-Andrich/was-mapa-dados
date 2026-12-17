# Reportagem Auroras: foto enquadrada por baixo (16/12/2026)

Pedido do Alberto (16/12, 23h15): na foto das auroras, mostrar o chão com neve, onde há alguma coisa acontecendo, mesmo que corte um pouco da aurora em cima.

A foto é a mesma de sempre (aurora sobre a Base Aérea de Eielson, Alasca, Joshua Strang, Força Aérea dos EUA, domínio público). Só mudou o enquadramento, nos dois lugares onde ela aparece:

1. Abertura da reportagem (/mundo-was/auroras, página 6b215f3d78cd091d87000ce2, código livre do head): o fundo de header.pg-avex-section passou de "50% 55%/cover" para "50% 100%/cover", ou seja, a foto encostada por baixo. Cópias: head-antes.html e head-depois.html (a única diferença, além do comentário, é essa).
2. Painel da reportagem na Home: arquivo novo v1/home/rodizio-capas-2.2.3.js = 2.2.2 + o campo pos: '50% 100%' na entrada das Auroras e uma linha que aplica esse campo como object-position da imagem do painel. Commit 273fd14, deploy no Worker às 23h31. Rodapé da Home (página 64deae254b5dc28b31804160): só o comentário e o src (2.2.2 -> 2.2.3). Cópias: rodape-home-antes.html e rodape-home-depois.html.

Gravado às 23h32 pela API (head da Auroras e rodapé da Home), releitura igual aos arquivos "depois". Espelho publicado às 23h33 (publishTaskId ee03d082-a221-4bbe-977b-96edf2a83d82).

## Conferência (navegador da nuvem, 1440 px)

- Abertura da reportagem: agora aparecem a estrada com neve, os pinheiros e as luzes da base, com a aurora em cima; o título continua legível sobre o degradê escuro.
- Painel da Home: mesma coisa, chão com neve, árvores e luzes da base visíveis.
- No celular (600 px), antes da mudança, o painel da Home já mostrava quase todo o chão. Depois da mudança, não foi conferido no celular.

## Desfazer

- Abertura: no head da página das Auroras, trocar "50% 100%/cover" de volta para "50% 55%/cover" (texto inteiro de antes em head-antes.html).
- Home: no rodapé da Home, voltar o src para https://was-mapa-dados.albertoandrich.workers.dev/v1/home/rodizio-capas-2.2.2.js (texto inteiro de antes em rodape-home-antes.html).
- Publicar só o espelho.
