# Home: "Navios da ciência" na vaga da última grande reportagem (19/12/2026, chat WAS Inicial 31)

Pedido do Alberto (08h47): a reportagem nova não tinha ido para a Home.

## Causa
O rodízio da Home (`v1/home/rodizio-capas-*.js`, rodapé da Home) põe na vaga 2 a última grande reportagem e na vaga 5 a penúltima, pela data de cada painel; as outras são sorteadas nas vagas 10, 14, 18 e 22. Guias de destino: vagas 3 e 6 (último e penúltimo), o resto sorteado nas 8, 12, 16 e 20. Reportagens sem faixa no Designer (Auroras, Astrofotografia) entram pela lista `NOVOS` + tabela `DATA` dentro do script. A dos Navios (19/12 07h03) não tinha sido somada.

## O que mudou
- `v1/home/rodizio-capas-2.2.4.js` = 2.2.3 + `navios-da-ciencia` em DATA (2026-12-19T07:03) e em NOVOS (4 línguas; foto do Beagle no estreito de Magalhães, R. T. Pritchett 1890, domínio público, `v1/leves-h/PSM_V57_D097_Hms_beagle_in_the_straits_of_magellan-5eef7f5f-1600.webp`).
- Rodapé da Home (página `64deae254b5dc28b31804160`): src 2.2.3 → 2.2.4 + comentário. Antes/depois aqui (`home-footer-antes.html`, `home-footer-depois.html`).
- Espelho publicado 19/12 08h51 (o comentário no rodapé diz 08h55; não vale republicar só por isso).

## Conferido (08h53, Chrome, Home PT)
Ordem: Navios da ciência (1º painel) … Astrofotografia (vaga 5); Auroras foram para o sorteio. Foto carregada. Contraste do painel: escuro 6,86 a 18,16; claro 6,13 a 13,33 (bege #e9e4d8). Tema do Chrome voltou ao escuro.

## Reportagem nova daqui em diante
Somar uma linha em DATA e um painel em NOVOS numa versão nova do rodízio (ou criar a faixa no Designer com data-capa e data-data).

## Desfazer
Rodapé da Home: voltar o src para `rodizio-capas-2.2.3.js` (conteúdo em `home-footer-antes.html`) e publicar o espelho.
