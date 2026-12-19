# Destinos no México, lote 2 (19/12/2026, chat WAS Inicial 31)

Fila do dossiê 0830, seção 4, item 7 (Filas grandes de destinos; México primeiro). Mesmo método de `backup-webflow/destinos-mexico-2026-12-16/` (gerador copiado para `gerador/`; `mk.py` grava nesta pasta; `build.py` com data da conferência 19/12 e publicado-em 2026-12-19T12:10Z).

## Pico de Orizaba (Citlaltépetl), 19/12 08h57
- Item `6b26713a8b7e843b2626c94b`, slug `pico-de-orizaba`, PT/EN/ES/FR. Continente América do Norte. Ícone vulcão. Categorias Vulcões, Montanhismo, Parques nacionais (e equivalentes; FR "Alpinisme").
- Antes de criar: slugs pico-de-orizaba, orizaba, citlaltepetl, pico-orizaba, pico-de-orizaba-national-park e nomes com "Orizaba": nada existia.
- Explorador ligado: Annie Smith Peck (`6b22a02950091ad6eba6bc67`, subiu em 1897), também com link no texto da História nas 4 línguas.
- Foto: `Pico de Orizaba glacier ascent.jpg`, Nick Moyes, CC BY-SA 3.0 (licença lida pela API da Wikipédia/Commons via `hemeroteca/busca/perfil-wpimg-orizaba.txt`). Capa `v1/leves-h/Pico_de_Orizaba_glacier_ascent-64d9ae17-1600.webp`; vista antes do alt (um montanhista de casaco laranja com corda no glaciar). Asset `6b2671581a861bb24dbe0222`. A 1ª criação veio com foto `null` (Worker ainda subindo); posta depois com update.
- Altura "depende da fonte": 5.610 m (INEGI 2014/2020) e 5.636 m (muitas fontes, Wikipedia, guias); o texto mostra as duas. Smithsonian dá 5.564 m (não citado no texto).
- Fontes: INEGI 2020 (5.610 m); DOF/CONANP (decreto de 4/1/1937); Smithsonian GVP (erupções 1687 e 1846); Wikipedia Pico de Orizaba (3ª da América do Norte, nove geleiras, Gran Glaciar Norte, Iztactépetl, 1ª subida 1848 Maynard e Raynolds); SummitPost (Tlachichuca ~2.600 m, Piedra Grande, estação seca nov–mar, refúgio gratuito); Mexconnect (naturalistas desde 1838); México Desconocido (Sierra Negra e o Gran Telescopio Milimétrico); Rev. Mex. Cienc. Forestales 2024 (Pinus hartwegii); Ecoticias (água para 6 municípios de Puebla e 25 de Veracruz); RMI Guides (aclimatação em La Malinche e Iztaccíhuatl); Culture Trip (refúgio a 4.260 m, rota sul mais curta e íngreme). Perfil Annie Smith Peck (1897).
- Fora ou com "confirme": preços (nenhum valor); permissão/taxas (guias dizem que não há permissão formal; "confirme com a CONANP"); a disputa Puebla × Veracruz pelo cume não foi tratada (só "divisa").
- `v1/alerta/destinos-paises.json`: `"pico-de-orizaba":["mx"]`.
- Payloads: `pico-de-orizaba-{pt,en,es,fr}.json`, `pico-de-orizaba-pt-criacao.json`; gerador `gerador/e03.py` (envio: `e03_upd.json`, `e03_new0..2.json`).
- Desfazer: `data_publish_tool > unpublish_collection_items` com o id acima (isDraft sozinho não tira do ar). Nunca apagar.
- Gravação: PT criado à mão (08h57); corpo PT + EN/ES/FR por um só assistente; o ES foi regravado (só o corpo) para tirar uma vírgula sobrando no card "Ruta sur".
- Espelho publicado 19/12 09h04. Conferido (Chrome, PT): título, foto, mini mapa e link para Annie Smith Peck; verificador de contraste com 137 textos: escuro só o botão Compartilhar (script do site, conhecido) e os quadradinhos coloridos da legenda dos meses; claro só os quadradinhos (4,46, símbolo, como em todos os destinos). EN/ES/FR respondem 200 com o título certo. Tema do Chrome voltou ao escuro.

## Reserva da Biosfera da Mariposa-Monarca, 19/12 (chat WAS Inicial 32)
- Item `6b2675b7e9ea6f911e26f582`, slug `mariposa-monarca`, PT/EN/ES/FR. Continente América do Norte. Ícone parque nacional. Categorias Vida selvagem, Trekking (e equivalentes). Sem explorador ligado (não há perfil de Catalina Trail, Ken Brugger nem dos Urquhart: candidatos a perfil).
- Antes de criar: o índice da busca não tinha nada com monarca/mariposa/butterfly entre os destinos.
- Foto: `Monarch butterflies (Danaus plexippus plexippus) on Oyamel fir (Abies religiosa) Piedra Herrada.jpg`, Charles J. Sharp, CC BY-SA 4.0 (licença lida em `hemeroteca/busca/perfil-wpimg-monarca.txt`). Capa `v1/leves-h/Monarch_butterflies__Danaus_plexippus_plexippus__on_Oyamel_f-663e3c54-1600.webp`; vista antes do alt. Asset `6b2675b7e9ea6f911e26f57c` (veio certo na 1ª criação: esperei o "Workers Builds"). Outra candidata gerada e não usada: `Mariposa_Monarca__El_Rosario__Michoac_n-f6824f4e` (Maricint, uma borboleta só).
- Números: 56.259 ha (zona núcleo ~13.500 ha; fontes dão 13.551 e 13.554); ocupação 2025-2026 = 2,93 ha (+64%; 9 colônias, 5 dentro da reserva; maior em El Rosario, 1,62 ha); recorde 18,19 ha (1996-97); mínimo 0,67 ha (2013-14); dano 2,55 ha em 2024-25. Descoberta científica 2/1/1975 (Catalina Aguado/Trail e Ken Brugger, para os Urquhart); National Geographic ago/1976. Decretos 1980, 1986 (16.110 ha), 2000 (ampliação). UNESCO 2008.
- Fora ou com "confirme": preços (nenhum valor), santuários abertos (mudam por temporada; 2025-26: El Rosario, Senguio, Sierra Chincua, Piedra Herrada, San Mateo Almomoloa), horário 8h–17h de 2025-26. "~120 km da Cidade do México em linha reta" é medida minha (coordenadas). Wikidata não posto no sameAs (QID não conferido).
- `v1/alerta/destinos-paises.json`: `"mariposa-monarca":["mx"]`.
- Payloads: `mariposa-monarca-{pt,en,es,fr}.json`, `mariposa-monarca-pt-criacao.json`; gerador `gerador/e04.py` (envio `e04_upd.json`, `e04_new0..2.json`). Gravação: PT criado à mão; corpo PT + EN/ES/FR por um só assistente, sem erro.
- Desfazer: `data_publish_tool > unpublish_collection_items` com o id acima. Nunca apagar.
- Espelho publicado 19/12 ~09h20 (a página deu 404 por ~1 min, como já visto). Conferido no Chrome (PT): título, foto 1600 px, 10 seções, mini mapa abre; contraste em 134 textos: claro só os quadradinhos da legenda dos meses (4,46), escuro só os quadradinhos (símbolos, como em todos os destinos). EN/ES/FR 200 com o título certo. Tema do Chrome voltou ao escuro.

## Sótano de las Golondrinas, 19/12 (chat WAS Inicial 32)
- Item `6b2679b6543eb466b4823a97`, slug `sotano-de-las-golondrinas`, PT/EN/ES/FR (EN "Cave of Swallows", FR "Gouffre des Hirondelles" no nome). Ícone caverna. Categorias Cavernas, Vida selvagem (e equivalentes). Sem explorador ligado.
- Antes de criar: o índice da busca não tinha golondrinas/swallows/sotano/aquismon.
- Foto: `Golondrinas top2.jpg`, Dave Bunnell, CC BY-SA 4.0 (boca vista do lado baixo, com espeleólogos para escala; licença em `hemeroteca/busca/perfil-cm-golondrinas.txt`). Capa `v1/leves-h/Golondrinas_top2-66f06556-1600.webp`. Asset `6b2679b6543eb466b4823a91`. Outra candidata gerada e não usada: `Golondrinas_Entrance_Cavers-c646d680` (Stubb, Licença Arte Livre, mais mata que abismo).
- Números: queda livre 333 m (lado baixo) a 376 m (lado alto); total ~512 m (Wikipedia 515 m) pela fenda achada em 1969; fundo ~135 × 305 m; boca ~50 × 60 m. 27/12/1966 Evans, Borland e Sterns levados à boca; 1ª descida documentada 4/4/1967. Aves: andorinhões-de-coleira-branca e periquitos-verdes (o estudo da SEGAM diz "Apus apus", que é erro: não usado).
- Fora ou com "confirme": preços, horários (guias dão 6h–16h, mas a volta das aves é ao entardecer), ano do decreto do monumento natural (não confirmado; o texto só diz "monumento natural"), proibição de salto BASE (não tratada). "Torre Eiffel caberia dentro" é comparação de altura (330 m < 376 m).
- `v1/alerta/destinos-paises.json`: `"sotano-de-las-golondrinas":["mx"]`.
- Gerador `gerador/e05.py` (envio `e05_upd.json`, `e05_new0..2.json`).
- Desfazer: `data_publish_tool > unpublish_collection_items` com o id acima. Nunca apagar.
- Espelho publicado 19/12 ~09h40. Conferido no Chrome (PT): título, foto 1600 px, 10 seções, mini mapa; contraste em 125 textos: só os quadradinhos da legenda dos meses (como sempre). EN/ES/FR 200 com título certo. Tema voltou ao escuro.
