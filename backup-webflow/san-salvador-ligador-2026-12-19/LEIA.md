# Link "San Salvador" no perfil de Colombo (19/12/2026, chat WAS Inicial 48; item B3 do relatório, dica 118)

**Problema:** o ligador automático (xclinks) transformava só "Salvador" de "San Salvador" (ilha das Bahamas do desembarque de 1492) em link para /destinations/salvador (Salvador, Bahia), no perfil /explorers/christopher-columbus, nas 4 línguas.

**Correção (no navegador, geral para qualquer página):** `v1/ajustes/ajustes-1.0.50.js` = 1.0.49 + bloco "1.0.50": link `a.xc-in` com texto exato "Salvador" para /destinations/salvador e precedido de "San " passa a cobrir "San Salvador" e leva a /destinations/san-salvador-island (item `6b1ed675de7f5424a6ec0aa2`), com o prefixo da língua. Carregador `wasrolagemmelhorar` **1.0.59** (registrado e aplicado às 21h51; cópia em `carregador/`). Espelho publicado.

**Conferido:** PT, EN, ES e FR com o link "San Salvador" para a ilha; contraste do link 7,14 no claro e 8,74 no escuro.

**Desfazer:** aplicar de novo o carregador `wasrolagemmelhorar` 1.0.58 (ajustes 1.0.49) e publicar só o espelho.

**Pendente:** levar esta correção (e Piccard/Jones, Spitsbergen/Irvine) para o próprio ligador (#xc-var de /dados-lugares ou xclinks) — item B5.
