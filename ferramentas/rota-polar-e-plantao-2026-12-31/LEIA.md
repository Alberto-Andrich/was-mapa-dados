# Rota Polar só com a Rota Polar e destaque fixo no Plantão (31/12/2026, 19h05 e 19h08, pedidos do Alberto)
- `/world/polar-route`: o porteiro tira o bloco "As expedições de Beto Pandiani" e troca a legenda do mapa; `mini-mapa-reportagens-v9.js` tira a camada Travessias, a rota de Amundsen e os navios de Franklin. O texto histórico da matéria fica.
- Home: `home-plantao-1.0.12.js` põe à esquerda o destaque com `"fixo": true` em `v1/plantao/destaques-1.json` (Baffin). À direita, o mais novo dos outros. Soltar: apagar o "fixo".
- Igor Bely: ligado ao perfil por `v1/links/grupos.json`.
- Vale só no domínio oficial. Depois da abertura, levar as trocas para o Webflow e apagar do porteiro.
Desfazer: `patch -R` do porteiro.patch.
