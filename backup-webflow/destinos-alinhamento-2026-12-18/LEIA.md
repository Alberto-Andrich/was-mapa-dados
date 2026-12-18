# Destinos: alinhamento das seções (18/12/2026, 18h14, Brasília)
Pedido do Alberto às 17h45 (Mar Morto): em "Como chegar" e "Segurança", os cartões e a lista começavam na margem esquerda, enquanto o título e o parágrafo ficam na coluna de leitura (820 px, centralizada; variável `--was-·-largura-de-leitura-texto` do estilo do site).
- Causa: `.dw-h2` e `.dw-p` têm `max-width` = largura de leitura com margem automática; `.dw-cards` e `.ds-list` usam a largura toda do `.dw-wrap` (1.380 px). Com 2 cartões numa grade de 3 colunas e com a lista de texto, o desalinhamento aparece.
- Correção (head do modelo de Destinos, página `6b0837c91c01a8c7356ac753`, bloco `<style id="was-dest-alinha-1-0-0">`): `.ds-list` e as grades com 1 ou 2 cartões passam a usar a coluna de leitura (2 colunas; 1 no celular). Grades com 3 ou mais cartões (ex.: "O que fazer") seguem largas.
- O rodapé do modelo (mini mapa v77) não foi tocado: relido e comparado byte a byte (`footer-antes.html`).
- Espelho publicado às 18h14; conferido no Mar Morto em 2.504 px: título, parágrafo, cartões e lista em 842/820 px; claro escolhido e escuro corretos.
## Desfazer
Gravar o head do modelo de Destinos vazio (`head-antes.html` está vazio) e publicar o espelho.
