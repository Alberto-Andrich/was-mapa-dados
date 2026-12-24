# Mini-mapa das reportagens (24/12/2026)
- `mini-mapa-reportagens-v1.js`: código do v135 só com os mapas de 14 reportagens. Aceita /world/<novo> e /mundo-was/<antigo>. Hash: sha384-Fr/cz/jVOfjVBq0eB/fyr4Br9v8FxTCpPS/nf32LoHQ65zE/VJcGd3Muj8JOfM10
- Registro no Webflow: wasminimapa 201.0.0 (13 páginas); na Antártica, a linha fica no rodapé da página.
- Causa em Aéropostale e Navegadores: o v78.js foi regravado em 20/12 (commit 2947d8b2) e deixou de bater com o hash do registro 78.0.0; o navegador recusa o arquivo.
- Mapa novo ou mudado: arquivo novo (v2) e registro novo. Gerador: ferramentas/mini/gerar_reportagens_v1.py
- Legendas: `v1/legendas/waslegendas-1.0.25.js` (hash sha384-GMEttG+ZXzMpeHRnR1xu38RpNzKupN8OmzLdlEF08NJux2km/Jwx5ZNhG0GWKeZH) lê primeiro i18n/legendas/world_<nome>.json.
- Desfazer: wasminimapa 68.0.0 (80.0.0 em World by Land; 78.0.0 em Aéropostale e Navegadores volta quebrado, use 80.0.0); Antártica: mini-mapa-v78.js no rodapé; waslegendas 1.0.24.
