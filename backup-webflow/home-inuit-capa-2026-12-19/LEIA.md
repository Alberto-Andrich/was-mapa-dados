# Home: foto inteira no painel dos Inuit (rodízio 2.2.5), 19/12/2026 (chat WAS Inicial 32)

Pedido do Alberto às 09h22: a capa da grande reportagem "Inuit: viver onde o mar congela" cortava as laterais (o trenó à esquerda e o cachorro da frente à direita).

- Causa: o painel da Home (faixa do Designer, `#capa-inuit`, foto `inu-treno.webp` 1440 × 960, 3:2) tem altura `clamp(340px, 42vw, 604px)` com `object-fit: cover`, e a interação do Webflow aplica zoom de 1,18 na foto. No computador o zoom cortava os lados; no celular (quadro quase quadrado) o corte era maior.
- Correção: `v1/home/rodizio-capas-2.2.5.js` (= 2.2.4 + 1 regra de CSS): `#capa-inuit .capa-mosaico.capa-unica` com `aspect-ratio: 3/2` e altura automática, e a foto sem zoom (`transform: none`), centrada. A foto aparece inteira em qualquer largura.
- Rodapé da Home (`64deae254b5dc28b31804160`, footer): src 2.2.4 → 2.2.5 + comentário. Antes/depois: `rodape-home-antes.html`, `rodape-home-depois.html`.
- Testado no lugar antes do deploy; espelho publicado ~09h31; conferido no Chrome (painel posto à vista no DOM só para o teste, porque nesta visita o sorteio o deixou na reserva): foto 1440 × 960 sem corte, sem zoom; textos do painel sem contraste abaixo de 4,5 nos temas escuro e claro. Tema do Chrome voltou ao escuro.
- O painel só aparece quando a reportagem dos Inuit cai numa vaga de sorteio (não é a última nem a penúltima).
- Desfazer: src do rodapé da Home para `rodizio-capas-2.2.4.js` e publicar.
