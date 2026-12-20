# Mini mapa quebrado por apóstrofo reto no `data-mm` (19/12/2026, chat WAS Inicial 47)

**Causa:** o atributo `data-mm` vai entre aspas simples; um nome com apóstrofo reto (') corta o JSON e o mini mapa não aparece (a figura fica com ~63 px de altura, sem mapa).

**Levantamento (backups + HTML ao vivo do espelho):**
- QUEBRADOS (4 línguas cada): `banc-d-arguin-national-park` (Banc d'Arguin), `mount-karthala` (M'vouni), `the-baths` (Devil's Bay).
- FALSO ALARME (JSON válido ao vivo nas 4 línguas): `apollo-10`, `artemis-ii`, `sodebo` (/historic-expeditions/…, usam &quot;).

**Feito:**
- 21h10 Banc d'Arguin (item `6b26e80239313c7314428a55`, coleção Destinos `6b0837c81c01a8c7356ac72e`): ' → ’ só nos nomes do `data-mm` (2 por língua), PT/EN/ES/FR gravados e publicados no espelho. Conferido: mapa aparece (753 px) nos temas claro e escuro; JSON válido em /en, /es, /fr.

- 21h25 Karthala (item `6b26de5cd5543979ef632a32`): M'vouni → M’vouni no `data-mm` (1 por língua), 4 línguas gravadas e publicadas. Conferido: mapa aparece (753 px) nos dois temas; JSON válido em /en, /es, /fr. Obs.: logo após publicar, a aba aberta mostrou a versão antiga em cache; com `?w=77` abriu a nova.

- 21h37 (chat 48) The Baths (item `6b22980c504b622a6877f6e7`): Devil's Bay → Devil’s Bay no `data-mm` (1 por língua), 4 línguas gravadas (corpos relidos pela API: idênticos aos gerados) e publicadas. Conferido: mapa aparece (866 px) nos dois temas, 0 textos com contraste baixo; JSON válido em /en, /es, /fr. A 1ª aba (`?w=48`) mostrou a versão antiga; com `?w=4801` abriu a nova. Antes: `baths-antes-4-linguas.json`.

**B1 CONCLUÍDO:** os 3 destinos quebrados estão consertados.

**Receita:** `list_collection_items` com `allCmsLocales:true` e filtro `slug eq` (limit 4, `_save_result_to_file`) → `python3 ferramentas/minimapa-apostrofo/fix.py <arquivo> <apelido>` (troca só dentro do `data-mm`, valida o JSON e grava um JSON por locale com id, cmsLocaleId, name e corpo) → `update_collection_items` um locale por vez (PT: `name`+`corpo`; EN/ES/FR: só `corpo` com `cmsLocaleId`) → `publish_site` só espelho → conferir no Chrome (altura da figura e canvas/svg, temas claro e escuro, fetch /en /es /fr).

**Desfazer:** regravar o `corpo` de cada locale a partir de `banc-antes-4-linguas.json` (resultado bruto da API antes da troca).
