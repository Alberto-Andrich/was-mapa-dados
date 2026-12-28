# Beto Pandiani e Igor Bely fora de Grandes exploradores (28/12/2026)
Pedido do Alberto: os dois ficam só em Exploradores WAS (/aventureiros-e-exploradores/beto-pandiani e /igor-bely).
- CMS Grandes exploradores (6b0837c0a87db1ef502abe95): itens 6b1ef1d1308ef738e3eb5076 (beto-pandiani) e 6b1ef28b324727c95a9bd9ca (igor-bely) despublicados e em rascunho nas 4 línguas. Nada apagado.
- Porteiro (worker/porteiro.js, PERFIS_FORA): /explorers/beto-pandiani e /explorers/igor-bely, nas 4 línguas, desviam para o perfil da WAS; os links nas páginas passam a apontar para lá.
- Busca: os dois endereços saem do índice (ferramentas/busca/gerar_indice.py, EXCL).
- Cartões nas listas de categoria (v1/exploradores/cat-9, Oceanos e navegação) continuam, levando ao perfil da WAS (como na proposta das três colunas: quem é da WAS aparece na categoria com o perfil da WAS).
- Texto de antes: textos-antes.json. Voltar: isDraft false e publicar os 2 itens; tirar as 2 linhas do PERFIS_FORA e o trecho do EXCL.
