# Correções levadas para o ligador automático (19/12/2026, chat WAS Inicial 48; item B5 do relatório)

**Achado:** a tabela `#xc-var` da página /dados-lugares (só editável no Designer) mandava TODO "Svalbard" e "Spitsbergen" do site para `/mundo-was/o-salto` (expedição de caiaque da WAS), e não para o destino `/destinations/svalbard` criado depois. O ligador (`xclinks1` 1.0.3) dava prioridade à tabela, então o `grupos.json` não conseguia corrigir.

**Feito:**
1. `xclinks1` **1.0.4** (script registrado do site, rodapé; cópia em `xclinks1-1.0.4.js`, antes `xclinks1-1.0.3.js`): lê um campo novo `o` do `v1/links/grupos.json` (nome exato -> endereço) e o aplica por cima da tabela, só se o endereço existir em /dados-lugares. Cache novo `xclx5`. Registrado, relido idêntico (1.997 caracteres; limite 2.000) e aplicado; espelho publicado.
2. `v1/links/grupos.json`, campo `o`: Svalbard, Spitsbergen, Spitzbergen, Spitzberg, Spitsberg (FR) -> /destinations/svalbard; San Salvador -> /destinations/san-salvador-island.

**Conferido:** Andrew Irvine em PT, EN, ES e FR: "Spitsbergen"/"Spitsberg" -> /destinations/svalbard (com prefixo da língua); Colombo: "San Salvador" -> /destinations/san-salvador-island. Mesmo estilo de link (contraste 7,1 claro / 8,7 escuro, medido no Colombo).

**Continua no ajustes (no navegador):** "Piccard" no perfil de Brian Jones -> Bertrand Piccard. É uma correção de UMA página, e o ligador não tem regra por página (em outras páginas "Piccard" sozinho segue para Auguste). Os blocos 1.0.49 (Irvine) e 1.0.50 (San Salvador) do ajustes ficaram inofensivos (não acham mais o que trocar); podem sair numa versão futura.

**Atenção:** "San Salvador" agora liga à ilha das Bahamas em qualquer página; se um dia o site falar de San Salvador, capital de El Salvador, tirar essa linha do `o`.

**Desfazer:** aplicar de novo `xclinks1` 1.0.3 no rodapé do site (ou apagar o campo `o` do grupos.json) e publicar só o espelho.
