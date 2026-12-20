# Radar: "Última semana" com 0 (pedido do Alberto 20/12 16h18) — chat 59

## Parte (b), código: FEITO 20/12 16h35
- `v1/radar/radar-home-1.0.13.js` (base 1.0.12): as abas "Última semana" e "Último mês" somem quando têm 0; se a aba inicial sumir, abre em Último mês ou Todos.
- Script registrado `wasradarhome9` versão 1.0.13 (SRI sha384-cmjBs0lqmB+qJZhzwJ9RNFRLjet5qEtNVunh2nV+WLOSTgDVcM9sGGpSihDKB9Jo) aplicado na Home (`64deae254b5dc28b31804160`, antes 1.0.12) e na página Radar (`6b098554864ce792bcfd2c31`, antes 1.0.11). Espelho publicado; conferido: home abre em "Último mês 13", sem a aba de 0; /radar idem; fotos carregam.
- Desfazer: `add_page_script` com version 1.0.12 (home) e 1.0.11 (radar) e publicar o espelho.

## Parte (a), conteúdo: EM ANDAMENTO
- Notícia da semana já confirmada: 16/12, Departamento do Interior corta "fee-free days" dos parques nacionais dos EUA em 2027 (abc7/CNN Wire).
- Propostas de 12/12 ainda fora do ar: Lago Manly (Death Valley) e Wiinipaakw (baía James) em `v1/radar/radar-propostas-2026-12-12.json`.
- Falta: mais notícias de 13–20/12, páginas no CMS Radar (4 línguas, foto pelo Worker), `radar-dados.json` com pub/atu novos e `radar-fr.json`.
