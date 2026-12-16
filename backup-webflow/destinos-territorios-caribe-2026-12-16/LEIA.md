# Destinos dos territórios do Caribe (16/12/2026)

Coleção Destinos `6b0837c81c01a8c7356ac72e`, continente América Central e Caribe (`b1781d39465414bac2f2d14da0d8927e`), 4 línguas (PT/EN/ES/FR), isDraft false, **sem publicar** (o espelho é publicado pelo agente principal). Formato igual ao do lote 3 do Caribe (`backup-webflow/destinos-2026-12-13/caribe-lote3`).

## Criado

| Destino | Território | slug | item id | foto |
|---|---|---|---|---|
| El Yunque | Porto Rico | el-yunque | 6b2280f84231a8ce5061c5c2 | La Coca Falls, El Yunque National Forest.jpg — Jami430, CC BY-SA 4.0; asset Webflow 6b2280f84231a8ce5061c53b |
| Stingray City | Ilhas Cayman | stingray-city | 6b2284f89e77e10b9805b49d | Stingray CIty in Grand Cayman.jpg — Kfulgham84, CC BY-SA 3.0; asset Webflow 6b2284f89e77e10b9805b45d |

- Explorador no destino (campo do destino, não do explorador): Colombo `6b0856235f93b80c34cee04c`.
- Payloads: `el-yunque-{pt,en,es,fr}.json` (finais) e `el-yunque-pt-criacao.json` (criação, sem corpo).
- Fontes: USDA Forest Service (fs.usda.gov/elyunque), Wikipedia (El Yunque National Forest), U.S. Fish and Wildlife Service (papagaio de Porto Rico), recreation.gov (reserva da PR-191, mencionada como "confirme antes de ir").
- Pendência de explorador: Colombo passou por Porto Rico (1493); o campo `lugares-por-onde-passou` dele NÃO foi alterado (regra de convivência). Juan Ponce de León é citado no texto; não verifiquei se existe item de explorador dele.

### Stingray City (Ilhas Cayman), 16/12 09h40
- Item `6b2284f89e77e10b9805b49d`, slug `stingray-city`, PT/EN/ES/FR, categoria Mergulho/Diving/Buceo/Plongée, ícone mergulho. Gerador `gerador/e02.py`; payloads `stingray-city-{pt,en,es,fr}.json` e `stingray-city-pt-criacao.json`.
- Explorador no campo do destino: Colombo `6b0856235f93b80c34cee04c` (avistou as ilhas em 1503). Campo do explorador NÃO alterado (pendência).
- Fontes: doe.ky/marine/stingrays (zonas de interação, licença anual dos operadores, regras de 2007); Wikipedia (Stingray City; Cayman Islands: Colombo 1503, Tratado de Madri 1670, Ten Sail 1794, separação da Jamaica 1962, Ivan 2004); Cayman Compass 2019 (censo recorde, 113 raias) e 2013 (lei de 2007, queda de 2012); bepress/NSU (alimentação desde 1986). Preços (US$ 50–120) de agências em 2026, marcados "confirme".
- Espelho publicado ~09h38. Conferência em /destinations/stingray-city: claro e escuro OK. O verificador acusou o botão "Compartilhar este guia" e o retrato de Colombo, mas são falsos positivos (transição de 0,15 s do botão; retrato lazy ainda não carregado). Valores finais: claro rgb(26,29,33) sobre fundo claro, escuro branco sobre escuro.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Grace Bay (Turks e Caicos), 16/12 09h48
- Item `6b22871cbb94c9e143b215c3`, slug `grace-bay`, PT/EN/ES/FR, categorias Mergulho + Vida selvagem (Diving, Wildlife / Buceo, Vida silvestre / Plongée, Faune sauvage), ícone parque nacional. Gerador `gerador/e03.py`; payloads `grace-bay-{pt,en,es,fr}.json` e `grace-bay-pt-criacao.json`. Foto: asset `6b22871cbb94c9e143b215af` (Jason Boldero, CC BY 2.0).
- Explorador no destino: nenhum. O primeiro europeu é incerto (Colombo 1492 ou Ponce de León 1512); o texto diz "não confirmado" e não liga a ninguém (pendência: decidir se liga Colombo/Ponce de León).
- Fontes: visittci.com (Parque Nacional Princess Alexandra: 1992, 3.842 ha, regras, recifes; Grace Bay Beach: pouco mais de 4,8 km; Little Water Cay: 456 m, iguanas, National Trust); Wikipedia (Turks and Caicos Islands: lucaios, Colombo/Ponce de León, sal das Bermudas, 1766, 1973); Fodor's (taxa US$ 5 e ~2.000 iguanas, marcados "confirme"/"segundo guias"); visittci (lei dos parques 1975). Irma 2017: conhecimento geral, sem fonte própria no texto.
- Espelho publicado ~09h47. /destinations/grace-bay: verificador claro e escuro sem alertas; tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Trunk Bay (Ilhas Virgens Americanas), 16/12 10h53
- Item `6b22961c1b27bb11969e5a2b`, slug `trunk-bay`, PT/EN/ES/FR, categorias Mergulho + Vida selvagem, ícone parque nacional. Gerador `gerador/e04.py`; payloads `trunk-bay-{pt,en,es,fr}.json` e `trunk-bay-pt-criacao.json`. Foto: asset `6b22961b1b27bb11969e59df` (St John Trunk Bay 3.jpg, Fred Hsu, CC BY-SA 3.0); imagem vista antes do alt.
- Antes de criar, conferi slugs trunk-bay, virgin-islands-national-park, st-john e parecidos (contains trunk/virgin/john): nada existia; o assistente anterior não chegou a criar item.
- Explorador no destino: Colombo `6b0856235f93b80c34cee04c` (passou pelas ilhas em 1493 e lhes deu o nome). Campo do explorador NÃO alterado (pendência).
- Fontes: nps.gov/viis (places to go: trilha de 225 jardas, praia de 0,3 milha, estrutura; fees: US$ 5 para 16+, sem dinheiro desde 1/10/2026; hours: 8h-16h, sem salva-vidas; directions: STT, Red Hook, Cruz Bay; timeline: revolta de 1733, Rockefeller); nps.gov/thingstodo (trilha 30-60 min, pets não); NPS FAQ (alta temporada nov-abr, aluguéis em Cinnamon/Maho, capim marinho e tartarugas); NPS article contact-period (colonização dinamarquesa 1718, taínos); NPS intro (lei de 2/8/1956, abertura 1/12/1956, Hassel 1978); nps.gov/places (monumento de 2001, 12.708 acres); folheto NPS 1960 (Colombo 1493, Santa Úrsula, petróglifos); Wikipedia (quase 60% da ilha). Proposta de aumento de taxas (2024) citada como "confirme".
- Espelho publicado ~10h51. /destinations/trunk-bay: claro e escuro OK; o verificador só acusou o alt do retrato de Colombo ainda não carregado (falso positivo conhecido). Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### The Baths (Ilhas Virgens Britânicas), 16/12 11h01
- Item `6b22980c504b622a6877f6e7`, slug `the-baths`, PT/EN/ES/FR, categoria Mergulho/Diving/Buceo/Plongée, ícone parque nacional. Gerador `gerador/e05.py`; payloads `the-baths-{pt,en,es,fr}.json` e `the-baths-pt-criacao.json`. Foto: asset `6b22980b504b622a6877f686` (Virgin Gorda - The Baths 3.jpg, P. Hughes, CC BY-SA 4.0); imagem vista antes do alt (gruta entre rochas, luz dourada, poça).
- Antes de criar, conferi slugs contendo "bath" e "gorda": nada existia.
- Explorador no destino: Colombo `6b0856235f93b80c34cee04c` (avistou Virgin Gorda em 1493 e deu o nome). Campo do explorador NÃO alterado (pendência).
- Fontes: bvinationalparkstrust.org (The Baths NP: 1990, 6,91 acres; Devil's Bay NP: 1963, 58 acres, praia calma com guarda-sóis; Greater Baths = Devil's Bay, The Baths, Stoney Bay, Spring Bay; Trust desde 1961); bvi.gov.vg 2021 (residentes grátis com documento, multa até US$ 5.000); BVI News 2021 (taxa de US$ 3, marcada "confirme"); Wikipedia (The Baths: 1,9 km de Spanish Town, granito, rochas de ~12 m sem citação na página; Virgin Gorda: taínos 100–300, Colombo 1493, nome, holandeses 1631; BVI: Tortola 1672, dólar desde 1959, Irma 2017, aeroporto de Beef Island, furacões jun–nov); Lonely Planet (estrutura da praia, táxis, trilha das grutas). Idade do granito: "não confirmada" (só Lonely Planet cita 70 milhões de anos). Escada/cordas e regra de mão única da trilha: só guias/velejadores; mão única ficou fora. Mar agitado no inverno e chegar às 8h: AAA (guia), sem fonte oficial.
- Espelho publicado ~10h59. /destinations/the-baths: verificador escuro sem alertas; claro só acusou o alt do retrato de Colombo não carregado (falso positivo conhecido). Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### La Soufrière (Guadalupe), 16/12 11h22
- Item `6b229d434fe688a87512992b`, slug `la-soufriere-guadeloupe` (distinto do `la-soufriere-and-tobago-cays` de São Vicente; conferido antes com contains soufri/guadel), nome "La Soufrière (Guadalupe)" / "(Guadeloupe)" em EN/FR. PT/EN/ES/FR, categorias Vulcões, Parques nacionais, Trekking (Volcanoes, National parks, Trekking / Volcanes, Parques nacionales, Trekking / Volcans, Parcs nationaux, Trekking), ícone vulcão. Gerador `gerador/e06.py`; payloads `la-soufriere-guadeloupe-{pt,en,es,fr}.json` e `la-soufriere-guadeloupe-pt-criacao.json`. Foto: asset `6b229d424fe688a8751298fc` (La Soufrière.JPG, Anthony Simonet, CC BY-SA 3.0); imagem vista antes do alt (cúpula verde entre nuvens, mata, palmeiras, campo).
- Explorador no destino: Colombo `6b0856235f93b80c34cee04c` (chegou em nov. 1493). Campo do explorador NÃO alterado (pendência).
- Fontes: ficha oficial da trilha do Parc national (geotrek 2506, 2026: 6 km ida e volta, 4h30, 510 m, difícil, Bains Jaunes 1887, Grande Faille ~100 m, explosão de 1798 sobre Matouba, guia obrigatório nas crateras desde 2019, estacionamento Savane à Mulets fechado desde o sismo de 2004, portaria de acesso regulado ao topo por aumento de atividade desde 2018, gases tóxicos); livreto do parque (criação 1989); pôster OVSG-IPGP (complexo ~200 mil anos, fase Soufrière 8.500 anos, dôme da última erupção magmática: 1440 no pôster x 1530±30 em Wikipedia/Komorowski 2008, por isso o texto diz "cerca de 500 anos; data varia"); DEAL Guadeloupe (OVSG vigia 24h, 73.600 retirados em 1976); Wikipedia (1.467 m, ponto mais alto das Pequenas Antilhas, 8/7/1976; Guadeloupe: Karukera, Colombo nov. 1493, 1635, escravidão 1794/1802/1848, departamento 1946, aeroporto Pointe-à-Pitre); France.fr (Bains Jaunes a 5 km de Saint-Claude). Rádio RCI (15/8/1976, três meses e meio) usado só como apoio. Nenhum nível de alerta citado; o texto manda consultar Parque e OVSG antes de ir. Taxa do parque: "não confirmado". Estação seca jan–abr e furacões jun–nov: conhecimento geral, sem fonte própria.
- Espelho publicado ~11h21. /destinations/la-soufriere-guadeloupe: verificador escuro sem alertas; claro só acusou o alt do retrato de Colombo não carregado (falso positivo conhecido). Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Montagne Pelée (Martinica), 16/12 11h32
- Item `6b229f903c313292a8bb7a85`, slug `montagne-pelee` (conferido antes: nenhum slug com "pel" ou "martin"), PT/EN/ES/FR, categorias Vulcões, Trekking (Volcanoes / Volcanes / Volcans, Trekking), ícone vulcão. Gerador `gerador/e07.py`; payloads `montagne-pelee-{pt,en,es,fr}.json` e `montagne-pelee-pt-criacao.json`. Foto: asset `6b229f903c313292a8bb7a7e` (Montagne Pelée.JPG, Eugénie Peigné, CC BY-SA 3.0); imagem vista antes do alt (vulcão ao entardecer, topo laranja, nuvens rosadas, canaviais, morro de mata, capim em primeiro plano).
- Explorador no destino: Colombo `6b0856235f93b80c34cee04c` (avistou a ilha em 1493, desembarcou em 15/6/1502). Campo do explorador NÃO alterado (pendência).
- Fontes: UNESCO decisão 45 COM 8B.4 (inscrição 2023, 13.980 ha, duas partes, 1.397 m, critérios viii e x); ecologie.gouv.fr (12% da ilha, todos os tipos florestais, 90% das árvores endêmicas das Pequenas Antilhas); UICN World Heritage Outlook (referência mundial de vulcões de subducção); IPGP/OVSM (vigilância confiada ao IPGP em 1946; primeiro observatório após 1902; boletins semanais/mensais); Wikipedia Mount Pelée (8/5/1902, 29–30 mil mortos, três sobreviventes conhecidos com Sylbaris, erupção 1929–1932 com evacuação imediata); IRMA (Saint-Pierre com 28 mil hab., lahar de 5/5 com 25 mortos na usina Guérin, erupção mais mortal do séc. XX); Hérodote (tipo "peleano"); Wikipedia Martinique (Madiana/Madinina, Colombo 1493/1502, Saint-Pierre 1635, abolição 1848, departamento 1946, aeroporto Aimé Césaire, capital para Fort-de-France); Météo-France Martinique (carême meados jan–abr, hivernage jun–nov com ciclones); Routard (Aileron a partir de Morne-Rouge, Grande Savane, Beauséjour; museus e mergulho em Saint-Pierre); Lonely Planet (Aileron ~7 km ida e volta, 4 h, 600 m). Nenhum nível de alerta citado; o texto manda consultar OVSM-IPGP e autoridades. Taxa: "não confirmado". Ficaram fora: nome "Pelée" (etimologia só em fontes fracas), cume "Le Chinois", Caldeira.
- Espelho publicado ~11h31 (primeiro acesso deu 404 por propagação; ok ~40 s depois). /destinations/montagne-pelee: escuro sem alertas; claro acusou links do sumário, botões e retrato de Colombo, mas após 1,5 s os links e o botão "Enviar uma correção" estão rgb(26,29,33) sobre claro (falsos positivos de transição; retrato lazy não carregado). Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Parque Nacional Arikok (Aruba), 16/12 11h47
- Item `6b22a34610ce885c7f6e4cd7`, slug `arikok` (conferido antes: nenhum slug com "arikok" ou "aruba"), nome "Parque Nacional Arikok" / "Arikok National Park" / "Parc national d’Arikok". PT/EN/ES/FR, categorias Parques nacionais, Trekking, Vida selvagem (National parks, Trekking, Wildlife / Parques nacionales, Trekking, Vida silvestre / Parcs nationaux, Trekking, Faune sauvage), ícone parque nacional. Gerador `gerador/e08.py`; payloads `arikok-{pt,en,es,fr}.json` e `arikok-pt-criacao.json`. Foto: asset `6b22a34610ce885c7f6e4cd1` (Arikok National Park, Aruba - panoramio (3).jpg, Vlad Podvorny, CC BY-SA 3.0); imagem vista antes do alt (planície árida de terra avermelhada e pedras, estrada de terra, ônibus colorido, mar azul-escuro, céu com nuvens).
- Explorador no destino: nenhum. Alonso de Ojeda (1499, segundo aruba.com) não tem perfil; Américo Vespúcio (`6b0855ebb1f592d5339b872a`) viajou com Ojeda em 1499, mas só uma versão antiga da Wikipedia diz que ele esteve em Aruba (a atual não), por isso não foi ligado (pendência).
- Fontes: Wikipedia Arikok National Park (2000, 34 km² na ficha x 7.907 acres/32 km² no texto, ~20%, ACF ex-FPNA, três formações geológicas, Miralamar fechada em 1916, Fontein só com guia, endêmicas cascabel/santanero/kododo blauw/shoco/prikichi, desova em Boca Prins, Dos Playa para surfe, Cunucu Arikok/cas di torto); Aruba Today com texto do parque (34 km², ~18%, Conchi só a pé, cavalo, quadriciclo ou 4x4, pinturas caquetías em Cunucu Arikok e Fontein); aruba.com notícia da FPNA (entradas San Fuego, Shete e Vader Piet; 8h–16h todos os dias); aruba.com história (Ojeda 1499); Wikipedia Aruba (1636, ouro 1824, 1986, aeroporto Rainha Beatriz, florim atrelado ao dólar, ~500 mm, chuvas set–jan, fora da zona principal de furacões); Wikipedia Natural Pool; Lonely Planet (taxa US$ 11, grátis até 17, marcado "confirme"); Frommer’s (Quadirikiri: duas salas com aberturas, morcegos); AAA (4x4 e limite de 20 km/h, "segundo guias"). Caquetíos via Venezuela ~1000 e 27 km: Wikipedia Caquetio/Aruba. Ficaram fora: altura de Jamanota, idade das rochas, regras de banho em Conchi/praias (sem fonte oficial). Taxa atual não confirmada em fonte oficial (site do parque não abriu).
- Espelho publicado ~11h46 (404 por ~1 min de propagação). /destinations/arikok: verificador claro e escuro sem alertas. Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Parque Nacional Christoffel (Curaçao), 16/12 12h10
- Item `6b22a81a1952c5078fce6695`, slug `christoffelpark` (conferido antes: nenhum slug com "christoff" ou "curac"), nome "Parque Nacional Christoffel" / "Christoffel National Park" / "Parque Nacional Christoffel" / "Parc national Christoffel". PT/EN/ES/FR, categorias Parques nacionais, Trekking, Vida selvagem, ícone parque nacional. Payloads finais `christoffelpark-{pt,en,es,fr}.json` e `gerador/e09_upd.json`/`e09_new*.json` (são o registro). O `gerador/e09.py` deste destino foi sobrescrito por um agente paralelo (cr9k4) que fez o mesmo destino ao mesmo tempo; o arquivo dele ficou como `gerador/e09_dup_cr9k4.py.txt` (não é o texto publicado). Foto: asset `6b22a8191952c5078fce666c` (MT. CHRISTOFFEL IN CHRISTOFFEL PARK.jpg, Jerrye and Roy Klotz MD, CC BY-SA 3.0); imagem vista antes do alt (mata seca verde densa, pequeno espelho d’água à esquerda, morros e pico rochoso do Christoffel ao fundo, céu azul com nuvens).
- Explorador no destino: nenhum (Ojeda, 1499, sem perfil).
- DUPLICADO: o agente paralelo criou o item `6b22a83fc7efee5d42a1f266` (slug `christoffelpark-ccf89`, nome "DUPLICADO - Christoffelpark (nao usar)", só PT, rascunho, nunca publicado). Não foi apagado (regra: nunca apagar). Pendência: decidir se arquiva/apaga.
- Fontes: CARMABI press kit (mais de 2.300 ha, 372 m, veado Odocoileus virginianus curassavicus, 200+ aves, kadushi, Museu Savonet); christoffelpark.org (8 trilhas, atendimento 6h–14h, bilheteria até 13h30, emergência +5999 520-1685, safári de jipe, aves, exposição Nos Naturalesa); Wikipedia Christoffelpark (1978, 1.860 ha, Savonet/Zorgvlied/Zevenbergen/Newton, endêmicas Myrcia curassavica e Maytenus versluysii, coruja Tyto alba bargei, orquídeas, IBA, subida proibida após 10h, passeio dos veados ao pôr do sol); Wikipedia Christoffelberg; Wikipedia Savonet Museum; Wikipedia Curaçao (arawaks/caquetíos, Ojeda 1499, WIC 1634, tráfico 1662, revolta de 1795 até 4.000, abolição 1863, país 2010, aeroporto Hato, XCG, 450–570 mm, fora da zona principal de furacões, 65 km da Venezuela). Área divergente (2.300 x 1.860 ha): texto cita as duas. Taxas: não confirmadas (página de tarifas do parque não lida); horário e corte das 10h marcados "confirme". Meses de chuva (out–dez) no gráfico seguem o padrão de Aruba, sem fonte própria.
- Espelho publicado ~12h07 (404 por ~2 min de propagação). /destinations/christoffelpark: verificador claro e escuro sem alertas. Tema resetado.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

## Como desfazer
Nunca apagar. Marcar o item `6b2280f84231a8ce5061c5c2` como rascunho (isDraft true) nas 4 línguas e republicar só o espelho.

## Gerador
`gerador/build.py` (corpo dw-/ds-, datas 16/12), `gerador/mk.py` e `gerador/e01.py` (conteúdo de El Yunque, modelo para os próximos).
- `python3 mk.py eNN create` → payload PT de criação (foto pela URL do Worker). Criar, ler `foto-principal.fileId/url`.
- `python3 mk.py eNN rest <item> <fileId> <url>` → grava `<slug>-{pt,en,es,fr}.json` aqui e `eNN_upd.json`/`eNN_new.json`.

## Fotos já prontas para os territórios que faltam (licenças conferidas, imagens vistas, capas no Worker)
Todas em `ferramentas/fotos-leves/commons-capas.txt` → `v1/leves-h/<chave>-1600.webp`.

| Território | Destino sugerido | Arquivo Commons | Autor, licença | chave |
|---|---|---|---|---|
| Ilhas Cayman | Stingray City (Grand Cayman) | Stingray CIty in Grand Cayman.jpg | Kfulgham84, CC BY-SA 3.0 | Stingray_CIty_in_Grand_Cayman-2027297c |
| Turks e Caicos | Grace Bay / Princess Alexandra National Park | Sunset in Grace Bay, Turks and Caicos Islands.jpg | Jason Boldero, CC BY 2.0 | Sunset_in_Grace_Bay__Turks_and_Caicos_Islands-f410429a |
| Ilhas Virgens Americanas | Virgin Islands National Park (Trunk Bay, St. John) | St John Trunk Bay 3.jpg | Fred Hsu, CC BY-SA 3.0 (também GFDL) | St_John_Trunk_Bay_3-13878c8d |
| Ilhas Virgens Britânicas | The Baths, Virgin Gorda | Virgin Gorda - The Baths 3.jpg | P. Hughes, CC BY-SA 4.0 | Virgin_Gorda_-_The_Baths_3-11a0f030 |
| Guadalupe | La Soufrière / Parc national | La Soufrière.JPG | Anthony Simonet, CC BY-SA 3.0 (reserva: Sommet de la Soufrière 2.jpg, Yves G, CC BY-SA 2.0) | La_Soufri_re-74907ef |
| Martinica | Montagne Pelée | Montagne Pelée.JPG | Eugénie Peigné, CC BY-SA 3.0 | Montagne_Pel_e-a5f2cca9 |
| Aruba | Arikok National Park | Arikok National Park, Aruba - panoramio (3).jpg | Vlad Podvorny, CC BY-SA 3.0 | Arikok_National_Park__Aruba_-_panoramio__3_-1f565a0b |
| Curaçao (feito) | Christoffelpark | MT. CHRISTOFFEL IN CHRISTOFFEL PARK.jpg | Jerrye and Roy Klotz MD, CC BY-SA 3.0 | MT__CHRISTOFFEL_IN_CHRISTOFFEL_PARK-9f099b2e |
| Bonaire | Bonaire National Marine Park | Shore Diving Bonaire (223112289).jpeg | Kris Mikael Krister, CC BY 3.0 | Shore_Diving_Bonaire__223112289_-f74a367b |
| São Martinho | Réserve naturelle (Tintamarre) e Pic Paradis | Tintamarre Island.jpg | maggieandcharles (Flickr), CC BY-SA 2.0 (reserva: Pic Paradis.jpg, Emile Traendlin, CC BY-SA 4.0) | Tintamarre_Island-966a1d3b |
| Anguilla | Shoal Bay | Anguilla Shoal Bay is the BEST beach in the Caribbean. - panoramio.jpg | onj, CC BY 3.0 | Anguilla_Shoal_Bay_is_the_BEST_beach_in_the_Caribbean__-_pan-e64320f7 |
| Montserrat | Soufrière Hills (zona de exclusão) | Soufrière Hills volcano (Aerial views, Montserrat, 2007) 01.jpg | Andrew Shiva / Wikipedia (Godot13), CC BY-SA 4.0 | Soufri_re_Hills_volcano__Aerial_views__Montserrat__2007__01-c0ba0b14 |

Obs.: as capas de Stingray City, Grace Bay, Trunk Bay, The Baths e Tintamarre entraram no commit 694046d0; conferir o deploy do Worker antes de usar.

## Pendências
- 5 territórios ainda sem destino (Cayman, Turks e Caicos, Ilhas Virgens Americanas, Ilhas Virgens Britânicas, Guadalupe, Martinica, Aruba e Curaçao feitos) (tabela acima). Parado por custo: cada destino nas 4 línguas leva cerca de 75 KB de texto que precisa passar inteiro pela ferramenta do Webflow (e volta inteiro na resposta).
