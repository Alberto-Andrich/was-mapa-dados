# REGRA DE OURO dos mapas: mini mapa no Plano achatado nos polos (20/12/2026, chat WAS Inicial 60)

Pedido do Alberto (18h58): todo mapa plano do portal achatado nos polos, como o Mapa da aventura.

## O que mudou
- `v1/mini/mini-mapa-v132.js` (exploradores e Burocracia) = v130 + **visão achatada** no Plano: com o mapa afastado (zoom abaixo de ~3), o mundo aparece na projeção de Patterson, com a imagem `v1/mapa-aventura/mapa-visao-mundial-v1-2048/4096.jpg` do Worker (a mesma do Mapa da aventura); Groenlândia e Antártica no tamanho certo. Ao aproximar, volta o plano detalhado do MapLibre. Desenha rotas, pontos, nomes, destaque da ficha aberta e as camadas pintadas da página (países da Burocracia), com clique (ficha, rota, país). Botões, barra de zoom, pinça e Ctrl+roda continuam mexendo no mapa; a visão acompanha.
- Flávio Leão no mapa: Santiago–Lisboa **540 km**, ~**1.400** no total (4 línguas).
- `v1/mini/mini-mapa-destinos-v80.js` (modelo de Destinos) = v78 + a mesma visão.
- v131 (sem as camadas pintadas) e destinos-v79 ficaram no Worker sem uso (não apagar; não editar).
- Fonte da visão: `visao-fonte.js` (inserida antes de `function vistaLocal`; `zAt` do plano = `visZmin(M)`; `visao(M)` depois de `projecao(M)`).

## Rodapés trocados (antes/depois nesta pasta)
- Modelo de Grandes exploradores `6b0837c0a87db1ef502abea0`: v130 → v132.
- Modelo de Destinos `6b0837c91c01a8c7356ac753`: v78 → destinos-v80.
- Burocracia: página principal `6b2740e198044dd0f43c036a` e as 10 fichas (ids no LEIA da burocracia-2026-12-19): v130 → v132.
- Espelho publicado (só subdomínio).

## Testes
- Local (Chrome sem tela + MapLibre 5.24, dados do repositório): Fernão Mendes Pinto (Plano abre na visão; clique em Goa abre a ficha; arrastar; roda aproxima e sai da visão; afasta e volta; Globo volta ao globo), Robert Falcon Scott (polar), Flávio Leão (afastar pelo zoom entra na visão), Kilimanjaro (destinos), celular 390 px, camada de países pintada com clique (Turquia).
- O navegador da nuvem não tem WebGL: nem o v130 desenha lá (aparece a imagem de reserva). Conferência visual no espelho só no aparelho do Alberto.

## Desfazer
Colar o `*-antes.html` de cada página no rodapé e publicar só o espelho.
