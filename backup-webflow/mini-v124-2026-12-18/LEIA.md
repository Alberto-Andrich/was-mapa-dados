# Mini mapa v124 (18/12/2026, 23h27 Brasília)

Item técnico "Ficha do mini mapa de Purja: '3 de 11' para 15 pontos".

- Causa: os pontos de nirmal-purja não diziam a que fase pertencem; o mini mapa põe cada ponto em todas as rotas próximas, e a Fase 1 (Nepal) recebia também Manaslu, Cho Oyu, Shishapangma e Dana.
- Correção: cada ponto leva q[6] = índice da fase (Dana = -1, vai para "Outros lugares"). Gerador: `ferramentas/mini/gerar_v124.py`.
- Resultado conferido no espelho (Chrome, 23h3x): Outros lugares 1 de 1; Fase 1 1–7 de 7; Fase 2 1–6 de 6; Fase 3 1–4 de 4. Temas escuro e claro escolhido; o Chrome voltou ao escuro.
- Rodapé do modelo de Grandes exploradores: antes e depois nesta pasta (o depois foi relido pela API: idêntico).
- Desfazer: rodapé do modelo de volta para `mini-mapa-v123.js` (`rodape-template-antes.html`) e publicar o espelho.
