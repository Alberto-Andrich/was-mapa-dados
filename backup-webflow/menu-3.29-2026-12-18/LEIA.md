# Menu 3.29 (18/12/2026)
- Problema: num celular de 360 px (captura de uma colaboradora), o botão do Mapa da aventura (.wn-mapa-btn, posto pelo ajustes ao lado do tema) ficava 10 a 15 px sob o logo.
- Solução A (Alberto, 06h40): em telas < 420 px o botão vai para o grupo da direita, antes da lupa. Em telas maiores, nada muda.
- `v1/menu/menu-3.29.js` = 3.28 + bloco final "v3.29". Testado com jsdom (estreito: vai para a direita; largo: fica no lugar).
- Rodapé do site trocado de menu-3.28.js para menu-3.29.js (06h44), relido pela API e igual a `site-footer-depois-3.29.html`. Espelho publicado.
- O navegador na nuvem não abre com menos de 500 px: conferir num Android estreito.
- Desfazer: rodapé do site = `site-footer-antes-3.28.html` e publicar só o espelho.
- Próximo menu: partir da 3.29 e criar a 3.30.
