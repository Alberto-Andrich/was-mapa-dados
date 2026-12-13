# Busca no tema claro (13/12/2026, pedido do Alberto às 16h49)

- Página /search (Webflow page 64deae254b5dc28b318042c8), custom code do HEAD da página.
- Antes: só `<meta name="robots" content="noindex, follow">`.
- Agora: a mesma meta + bloco `<style>` entre os comentários "13/12/2026 (Alberto 16h49) Busca no tema claro" e "fim busca claro":
  - texto digitado na caixa (.wasb-in) escuro #1a1d21 no claro (estava branco #fff sobre a caixa branca: invisível); placeholder #5f6873;
  - faixa do título "Busca" (.pg-avex-section) com o fundo da página #f7f5f0 no claro (sem o quadro mais escuro #efece5).
- Escuro: não muda. Tema do site (tema-1.1.16.js) não foi mexido.
- Publicado só no espelho.
- Desfazer: no HEAD da página /search, apagar o bloco entre os dois comentários e publicar só o espelho.

## Atualização do índice
- `.github/workflows/busca-indice.yml`: além de manual, agora roda a cada 3 h e sozinho a cada push que mude ENTRADAS-NO-SITE.md
  (no máximo 1 rodada esperando). Antes era 1x por dia. Índice anterior: gerado 13/12 00:37 UTC, 1434 páginas.
