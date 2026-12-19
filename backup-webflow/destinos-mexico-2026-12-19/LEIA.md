# Destinos no México, lote 2 (19/12/2026, chat WAS Inicial 31)

Fila do dossiê 0830, seção 4, item 7 (Filas grandes de destinos; México primeiro). Mesmo método de `backup-webflow/destinos-mexico-2026-12-16/` (gerador copiado para `gerador/`; `mk.py` grava nesta pasta; `build.py` com data da conferência 19/12 e publicado-em 2026-12-19T12:10Z).

## Pico de Orizaba (Citlaltépetl), 19/12 09h10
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
- Gravação: PT criado à mão (09h00); corpo PT + EN/ES/FR por um só assistente; o ES foi regravado (só o corpo) para tirar uma vírgula sobrando no card "Ruta sur".
- Espelho publicado 19/12 ~09h20. Conferido (Chrome, PT): título, foto, mini mapa e link para Annie Smith Peck; verificador de contraste com 137 textos: escuro só o botão Compartilhar (script do site, conhecido) e os quadradinhos coloridos da legenda dos meses; claro só os quadradinhos (4,46, símbolo, como em todos os destinos). EN/ES/FR respondem 200 com o título certo. Tema do Chrome voltou ao escuro.
