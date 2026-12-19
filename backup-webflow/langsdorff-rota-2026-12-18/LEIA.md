# Rota Langsdorff: paradas e item na Linha do tempo (18/12/2026, Brasília)

Item técnico do dossiê 2210 ("rota de Langsdorff sem paradas e sem item na Linha do tempo"). Commit 7ae400d (22h57); conferido às 23h00.

- 7 paradas (Rio de Janeiro set. 1825, Porto Feliz 22/6/1826, Cuiabá 30/1/1827, rio Guaporé jan. 1828 com local aproximado, Salto Augusto 20/5/1828, Santarém 1/7/1828, Belém 1828–1829) em `v1/mapa-paradas.json` e `v1/rotas-paradas.json`; `np` = 7 em `v1/rotas-indice.json`. Gerador: `ferramentas/rotas/paradas_langsdorff.py` (com as fontes).
- Item `x-langsdorff` (1825–1829, Terras, com Natureza) em linha-do-tempo-dados/detalhes/fr, com o retrato de Langsdorff por Florence (domínio público, o mesmo do perfil) e link para o perfil. Gerador: `ferramentas/rotas/linha_tempo_langsdorff.py`; depois `rotas_derivados.py langsdorff`, `globo_tempo.py` e `migrar_duplas/migrar.py` (sem mudanças).
- Conferido no Globo do tempo (`/mundo-was/mapa-da-aventura?modo=tempo&fato=x-langsdorff`): ficha e rota com paradas, temas escuro e claro escolhido.
- **Desfazer:** `git revert 7ae400d` (só arquivos do Worker; nada no Webflow).
