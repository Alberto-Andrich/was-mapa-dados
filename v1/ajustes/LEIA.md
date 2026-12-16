# Ajustes do site (v1/ajustes)
Arquivo para pequenas correções de CSS do site inteiro, carregado pelo script de site wasrolagemmelhorar (desde a 1.0.5). Evita reescrever o HEAD a cada ajuste. Nunca editar uma versão publicada: criar ajustes-1.0.x novo e um loader novo.

## ajustes-1.0.0 (13/12/2026, 20h30)
1. Mini mapa em tela cheia ocupa a altura toda (o limite 61.5vh e a proporção 2:1 do tema 1.1.19 valem só fora da tela cheia). Pedido do Alberto, 20h23.
2. Em tela cheia a ficha volta à largura original, clamp(280px,32%,380px); na página continua com 2/3. Pedido do Alberto, 20h25.
Conferido no espelho (Inuit, 1600 px): mapa com 842 de 950 px de altura (o resto é a legenda), ficha com 380 px em tela cheia e 254 px na página.
Desfazer: aplicar de novo o wasrolagemmelhorar 1.0.4 e publicar só o espelho.

## ajustes-1.0.1 (13/12, 20h55)
Selos de idioma no tema escuro: contorno completo (a borda de baixo sumia desde o tema 1.1.27) e mais contraste (contorno #9aa3ad, texto branco; o original em cinza-claro com texto escuro). Loader wasrolagemmelhorar 1.0.6. Desfazer: aplicar de novo o 1.0.5.

## ajustes-1.0.2 (13/12, 22h25)
Foto do Mungo Park nos cards (ex.: seção Rios e grandes descidas) com object-position 50% 8%, para mostrar o rosto. Loader wasrolagemmelhorar 1.0.7. Desfazer: aplicar de novo o 1.0.6.

## ajustes-1.0.3 (13/12, 23h00)
Enquadramento (object-position) dos retratos nos cards: Mercator 50% 20%, Gusmão 10%, Matteo Ricci 8%, Jeanne Baret 0%, Bonpland 15%, Maria Sibylla Merian 5%, Bungaree 0%. Loader wasrolagemmelhorar 1.0.8. Desfazer: aplicar de novo o 1.0.7.

## ajustes-1.0.4 (14/12, 00h40)
Galerias de Fotos: foto ampliada com copia leve inexistente (404) volta ao original. Causa: script "fotos leves" do HEAD troca a foto escondida da galeria pela copia da Cloudflare; como ela nunca carrega, o fallback dele nao roda. 585 de 591 fotos de galeria nao tinham copia; o workflow fotos-galerias.yml gera as copias (lista ferramentas/fotos-leves/galerias-lista.txt). Loader wasrolagemmelhorar 1.0.9. Desfazer: voltar o loader para 1.0.8.

## ajustes-1.0.5 (14/12, 01h00)
Fernão Mendes Pinto: object-position 55% 25% (antes 55% 0%, cortava na boca em cards largos). Loader wasrolagemmelhorar 1.0.10. Desfazer: voltar o loader para 1.0.9.

## ajustes-1.0.6 (14/12, 08h45)
Home, Destinos de aventura: botão "Sortear outros cinco" com o ícone de sorteio (o mesmo de Perrengues, Descobertas e Recordes) no lugar da seta circular. Loader wasrolagemmelhorar 1.0.11. Desfazer: voltar o loader para 1.0.10.

## ajustes-1.0.7 (14/12, 09h15)
Roald Amundsen: retrato com tarja clara no alto, ampliado 5% a partir de baixo (o pai da imagem corta o excesso). Loader wasrolagemmelhorar 1.0.12. Desfazer: voltar o loader para 1.0.11.

## ajustes-1.0.8 (14/12, 09h30)
Amundsen corrigido de novo (pedido do Alberto): sem ampliar; card com a foto no campo inteiro alinhada por baixo (some só o filete); no perfil, recorte de ~2% no alto. A 1.0.7 (ampliação 5% + overflow no link) encolhia a foto no card e cortava os créditos. Loader 1.0.13. Desfazer: loader 1.0.11 (sem nenhuma regra para Amundsen).

## ajustes-1.0.9 (14/12, 09h50)
Linhas do tempo: no tema claro, miolo das bolinhas branco (.dw-tl-dot e .ds-tl-item::before); no escuro continua preto. Padrão para todas. Loader 1.0.14. Desfazer: loader 1.0.13.

## ajustes-1.0.10 (14/12, 10h10)
Mini mapa: título do mapa não passa por baixo do card; legenda e contador do card numa linha própria acima das setas. Loader 1.0.15. Desfazer: loader 1.0.14.

- 1.0.10 (complemento 14/12 10:10): no computador (≥992 px) o painel de cards do mini mapa fica mais largo: `--wf:clamp(260px,30%,340px)` (antes 200–254 px). Chip de título com `inset` ancorado à esquerda do painel. Desfazer: loader de volta a 1.0.14.

- 1.0.11 (14/12 10h55): = 1.0.10 + perfis /explorers/: sorteia 4 livros entre todos os ligados (livros-para-ler) a cada carregamento; com 4 ou menos, só embaralha. Carregado pelo loader wasrolagemmelhorar 1.0.16. Desfazer: loader 1.0.15.

- 1.0.12 (14/12 11h45): = 1.0.11 + seletor de vistas do mini mapa com 3+ opções quebra em linhas sem partir os nomes (travessias de Beto Pandiani). Loader wasrolagemmelhorar 1.0.17. Desfazer: loader 1.0.16.

- 1.0.13 (14/12 12h00): = 1.0.12 + no celular o seletor de vistas do mini mapa vira faixa única com rolagem lateral no alto do mapa. Loader wasrolagemmelhorar 1.0.18. Desfazer: loader 1.0.17.

- 1.0.14 (14/12 13h00): = 1.0.13 + foto de Alberto Andrich quadrada na lista "Outros exploradores e aventureiros" (object-position 23% 50%). Loader wasrolagemmelhorar 1.0.19. Desfazer: loader 1.0.18.

- 1.0.15 (14/12 13h00): = 1.0.14 com a foto de Alberto Andrich em object-position 25% 50% (rosto centrado). Loader wasrolagemmelhorar 1.0.20. Desfazer: loader 1.0.19.

- 1.0.16 (14/12 13h20): = 1.0.15 + foto do Alberto como imagem de fundo (.pg-avex-img, página Exploradores e Aventureiros): rosto centrado por cálculo do tamanho do card. Loader wasrolagemmelhorar 1.0.21. Desfazer: loader 1.0.20.
- 1.0.17 (14/12 15h20): = 1.0.16 + seções das páginas (pedidos 14h42, 14h46, 14h47): todas as seções de nível de página (corpo dw/ds, "Outros exploradores", "Ajude a melhorar" + compartilhar, "Continue a aventura") alternam #f7f5f0/#e9e4d8 (escuro: #000/#11161d) de ponta a ponta, atributo data-wsalt; "Continue a aventura" sai de dentro do rodapé e fica antes dele; sem sombra no rodapé; "Outros exploradores": 60px acima do título e marcador vermelho #a3180f; "Continue a aventura": 4 cards em linha a partir de 768px e fotos inteiras (contain). Loader 1.0.22.
- 1.0.18 (14/12 15h40): = 1.0.17 + rodapé com largura 100% (sem a seção dentro, ele encolhia no tablet). Loader wasrolagemmelhorar 1.0.23. Desfazer tudo: loader 1.0.21.
- 1.0.19 (14/12 16h00): = 1.0.18 + ordem do fim (pedido 15h20): "Continue a aventura" antes de "Outros exploradores e aventureiros"; "Ajude a melhorar este conteúdo" sempre por último, logo antes do rodapé, em qualquer página; o "Compartilhe" fica logo antes dele, na mesma cor. Loader 1.0.24.
- 1.0.20 (14/12 16h15): = 1.0.19 + vigia o body (até 30 correções), porque outro script devolvia o "Compartilhe" para depois do "Ajude a melhorar" ~6 s após carregar. Loader wasrolagemmelhorar 1.0.25. Desfazer só a ordem: loader 1.0.23; desfazer tudo de hoje à tarde: loader 1.0.21.
- 1.0.21 (14/12 16h40): = 1.0.20 + (pedido 15h31) "Outros exploradores e aventureiros" não repete quem está em "Continue a aventura" nem o próprio perfil; os repetidos saem e são repostos por aventureiros sorteados da rota nova do Worker /v1/cms/aventureiros-cards-1.json (só leitura, aventureiros publicados com foto; cache 10 min). Fotos desses cards: quadradas e preenchendo o quadro (aspect-ratio 1/1, cover), sem deformar. Loader wasrolagemmelhorar 1.0.26. Desfazer: loader 1.0.25.
- 1.0.22 (14/12 17h50): = 1.0.21 + mapa em tela cheia sem o recorte (clip-path) das seções alternadas, que o deixava numa faixa. Loader 1.0.27. Desfazer: loader 1.0.26.
- 1.0.24 (14/12 19h00): = 1.0.23 + tema claro: infográficos SVG (feitos para fundo escuro) com painel escuro; Radar 'Altos e baixos' da home com hover claro nos itens e nas abas. Loader 1.0.29. Desfazer: loader 1.0.28.

## 1.0.25 (14/12/2026 21h15)
= 1.0.24 + auditoria do tema claro por amostragem (home, aventureiro, explorador, destino, expedições, galeria, reportagem): rodapé "Cadastre seu e-mail" no hover (branco, nos dois temas); botão "Ver todas as galerias" no tema claro (escuro com borda); "?" da ajuda da Linha do tempo no tema claro (branco). Desfazer = voltar o carregador para ajustes-1.0.24.js.

## 1.0.26 (14/12/2026 22h15)
= 1.0.25 + carrega v1/lacos/lacos-1.0.0.js: "Laços de aventura" no lugar do "Continue a aventura" nas páginas do CFG do arquivo (piloto: Alcides e Tatiana). Sorteia até 6 exploradores por visita; com menos de 6 centraliza; foto 1:1 com rosto centralizado; tipo de laço à esquerda; 4 idiomas. Desfazer = voltar o carregador para ajustes-1.0.25.js (carregador 1.0.30).

## 1.0.27 (14/12/2026 22h40)
= 1.0.26 + "Outros exploradores e aventureiros": crédito da foto sobre a foto (faixa escura, texto branco) e quadro do nome grudado na foto. Desfazer = carregador 1.0.31 (ajustes-1.0.26.js).

## 1.0.29 (15/12/2026 01h10)
= 1.0.28 + Outros exploradores e aventureiros: frase (resumo do perfil, no idioma da página, rota do worker aventureiros-frases-1.json?l=) sob o nome; cards da mesma linha com a mesma altura. Desfazer = carregador 1.0.33 (ajustes-1.0.28.js).

## 1.0.30 (15/12/2026)
= 1.0.29 + links para as 29 páginas antigas /mundo-was/parque-nacional-* e reserva-de-caca-de-moremi (agora rascunho) passam a apontar para /destinations/<slug>, em qualquer idioma. De-para: backup-webflow/paginas-parques-antigas-2026-12-15/de-para.json. Carregador wasrolagemmelhorar 1.0.35. Desfazer = carregador 1.0.34 (ajustes-1.0.29.js).
- 1.0.36 (15/12 19h05): = 1.0.35 + (a) tela cheia das galerias (.galx): legenda e crédito centralizados sob a foto — o WASlegendas 1.0.23 grava margin-left na legenda ao redimensionar; agora um observador desfaz isso só dentro da .galx; (b) tema escuro: hover dos itens do Radar "Altos e baixos" #1f2731 (antes #11161d, quase igual ao fundo); (c) botão de tema: sol #f3d27a (levemente amarelo), lua #7486ad; no Auto, sol em cima à esquerda, lua embaixo à direita e barra diagonal entre eles. Loader 1.0.44. Desfazer: loader 1.0.43.
- 1.0.37 (15/12 20h25): = 1.0.36 + galerias de fotos: a caixa de baixo ganha "Créditos e licenças" (campo copyright + aviso por tipo + lista de crédito e licença de cada foto, que sai de baixo da grade). O aviso fixo antigo ("Copyright © 2016-2023 ... todos os direitos reservados") fica oculto. Tipos: um fotógrafo (perfil ligado) → direitos do autor; Commons → licenças livres; WAS → direitos da WAS; misto → as licenças variam. Na lista, a licença leva ao texto da licença (creativecommons.org / artlibre.org) e "fonte" leva à página do Commons. "Sobre o fotógrafo" some sem fotógrafo ligado. 4 línguas. Loader 1.0.45. Desfazer: loader 1.0.44.
- 1.0.38 (15/12 20h50): = 1.0.37 + galerias: o painel de texto (título, data, descrição) tinha uma animação de entrada presa em translate3d(0,450px,0), que abria um vão de 450 px entre as fotos e o texto e jogava o painel por cima da caixa de baixo, cortando o fim do texto. Agora transform:none, opacity:1 e 28 px de respiro embaixo. Loader 1.0.46. Desfazer: loader 1.0.45.

## 1.0.39 (15/12 20h58)
Galeria da home: quadro escuro atrás das fotos, crédito só sobre a foto e sem a dica (title) repetindo o crédito. Desfazer: carregador wasrolagemmelhorar 1.0.46.

## 1.0.40 (15/12 21h35)
Biblioteca da home: a legenda "Capa: ..." dos livros de capa única saiu da borda do quadro e foi para o texto do card, embaixo dos selos de idioma; a capa agora ocupa o quadro inteiro, sem deslocamento. Conferido nos temas claro e escuro. Desfazer: carregador wasrolagemmelhorar 1.0.47 (ajustes 1.0.39).

## 1.0.41 (15/12 22h35)
Mapas (camada Observação de fauna): foto dos Chimpanzés de Kibale (mapa-fa-w6.jpg) com foco no alto (50% 5%), para não cortar os olhos; e foto dos abelharucos no cartão Observação de aves do guia de Bwindi com foco em 50% 28%. Desfazer: carregador wasrolagemmelhorar 1.0.48 (ajustes 1.0.40).

## 1.0.42 (15/12 22h50)
Abelharucos de Bwindi: foco 50% 46% (antes 50% 28%, sobrava vazio em cima e cortava as aves embaixo nos cartões largos). Desfazer: carregador wasrolagemmelhorar 1.0.49.

## 1.0.43 (15/12 22h55)
Crédito das fotos sobre a faixa escura dos cartões (.wcc) sempre branco; no tema claro estava cinza-escuro e ilegível. Desfazer: carregador wasrolagemmelhorar 1.0.50.
