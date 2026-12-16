# Padrão de cores: tema claro e tema escuro (regra desde 15/12/2026)

Pedido do Alberto: verificar SEMPRE os dois temas em todo conteúdo novo ou alterado, antes de reportar.

## Paleta
| Uso | Escuro | Claro |
|---|---|---|
| Fundo da página | #11161d | #efece5 (bege) |
| Seção alternada | #161c24 | #e6e1d6 |
| Hover de item de lista (fundo) | #1f2731 | #ece6da |
| Card | rgba(255,255,255,.04) | #ffffff |
| Texto principal | #e9ecef | #1a1d21 |
| Texto secundário | #aab2bb | #5f6873 |
| Borda | rgba(255,255,255,.14) | #ddd8cc |
| Vermelho WAS | #d8392b | #a3180f |
| Cabeçalho e rodapé | #000 | #000 (iguais nos dois) |
| Painel de infográfico (SVG com texto claro) | #0b1420 | #0b1420 (sempre escuro) |

## Regras
1. Infográfico SVG com texto claro fica SEMPRE sobre painel escuro (#0b1420), nos dois temas, com seletor forte (html:not(#a1)…:not(#a10)) e !important, porque o tema claro repinta fundos de SVG.
2. Texto em HTML usa variáveis (--au-fg, --au-mu etc.) com valores para os dois temas. Nunca cor fixa clara em texto HTML.
3. Contraste mínimo 4,5:1 (texto comum) e 3:1 (texto grande).
4. Verificação: na página publicada no espelho, carregar https://was-mapa-dados.albertoandrich.workers.dev/v1/verificador/verificar-contraste-1.0.0.js (cópia de ferramentas/tema/verificar-contraste.js) e rodar `await wasVerificarTemas()`. Lista vazia nos dois temas = aprovado. Itens listados = corrigir antes de reportar. Fundos de foto são conferidos a olho, por amostragem.
5. Amostragem (regra de páginas): rodar na página nova/alterada e em no máximo 1–2 páginas do mesmo modelo.
6. Fundo fora da página (Safari 26): já resolvido por v1/fundo/fundo-1.0.1.js (html preto, body transparente, camada com a cor do tema).


## Regras de publicação ligadas (15/12/2026)
- Toda reportagem nova precisa de imagem de compartilhamento (Open Graph): é ela que aparece nos cards "Mais sobre este lugar" das galerias.
- Fotos de galeria: campo "foto" com 1600 px e campo "miniatura" com 960 px de largura (v1/leves-m), para a grade carregar leve.

- Crédito sobre foto (faixa escura .wcc): texto sempre branco, nos dois temas (15/12, ajustes 1.0.43).

- Home: fundos das seções em ciclo de 3 cores, nunca igual ao vizinho (escuro #11161d, #000000, #080b0f; claro #e9e4d8, #f7f5f0, #efece5). Rodízio 2.0.1 (15/12).
- 16/12 07h52: em seções dw-alt dos perfis de exploradores, .dw-tl-y no escuro = #ef5a48 e .dw-cap no claro = #4a5361 (rodapé do modelo).
