# Destinos no México (16/12/2026)

Coleção Destinos `6b0837c81c01a8c7356ac72e`, 4 línguas (PT/EN/ES/FR), isDraft false. Mesmo método dos destinos do Caribe (`backup-webflow/destinos-territorios-caribe-2026-12-16`).

**Diferença:** o México fica em **América do Norte** (`238e0940e5cb58e657aef7cd81ef2c80`), não em América Central e Caribe. O kicker do corpo diz "América do Norte / North America / América del Norte / Amérique du Nord".
- O campo `pais-territorios` (referência à coleção Territórios `64deae254b5dc28b31804340`) não é usado por nenhum destino (conferido pela API: 0 itens com valor). Ficou vazio, como nos outros. O país vai só no JSON-LD (`addressCountry: MX`).

## Criado

### Cenotes da Riviera Maya — Sistema Sac Actun (Quintana Roo), 16/12 13h24
- Item `6b22b8fe951d51699665c1e8`, slug `sac-actun`, PT/EN/ES/FR. Categorias Cavernas, Mergulho, Patrimônio histórico (Caves, Diving, Historic heritage / Cuevas, Buceo, Patrimonio histórico / Grottes, Plongée, Patrimoine historique). Ícone caverna.
- Antes de criar: slugs sac-actun, cenotes-riviera-maya, sistema-sac-actun, cenotes-sac-actun, dos-ojos, gran-cenote e nomes com "cenote": nada existia.
- Foto: `Gran cenote Tulum (20767214144).jpg`, dronepicr, CC BY 2.0 (licença lida na API do Commons). Capa `v1/leves-h/Gran_cenote_Tulum__20767214144_-56b216c3-1600.webp` (o workflow gera só a 1600; a 960 não existe, vi a 1600 reduzida antes do alt). Asset Webflow `6b22ba07ee49c8e2d302656e`.
- Obs.: o item foi criado antes do deploy do Worker terminar e a foto veio vazia; depois do deploy (~5 min) a foto foi posta com update no PT.
- Explorador ligado: nenhum. Bill Stone NÃO (não trabalhou no Sac Actun). Pessoas citadas no texto, sem perfil: Alberto Nava, Alejandro Álvarez, Franco Attolini (Hoyo Negro, 2007), Robert Schmittner e Guillermo de Anda (GAM, 2018).
- Fontes: QRSS qrlong.htm (atualizado 19/01/2025: Sac Actun 379.569 m, 119,2 m, 229 cenotes; Ox Bel Ha 496,8 km é o maior); UNAM Global / INAH / GAM e National Geographic en Español 2018 (ligação com Dos Ojos em 10/01/2018, 347 km, Schmittner, De Anda); INAH revista Glifos (Naia e o Hombre del Templo no Sac Actun); ScienceDaily/UNM e Northwestern 2014 (Naia, 12–13 mil anos, Science, Hoyo Negro 2007, Nava/Álvarez/Attolini, mar subiu há ~10 mil anos); Wikipedia Sistema Sac Actun (início em 1987 no Gran Cenote, mastodonte, mortes de 2004) e Naia; NOAA (temporada de furacões).
- Fora ou com "confirme": preços (só "algumas centenas de pesos", guias de 2025); colete/banho/protetor (regras de cada cenote, "confirme"); visitas ao Hoyo Negro (não citadas). O texto diz que o Sac Actun foi anunciado como o maior em 2018 e hoje é o 2º (QRSS).
- Mapa: rótulo "Tulum (sítio maia)" ficou em português nas 4 línguas (o data-mm é o mesmo).
- Espelho publicado ~13h24 (abriu com ?v=1 de primeira). /destinations/sac-actun: verificador sem alertas no claro e no escuro; mini mapa abre no Iucatã; tema resetado. destinos-home-1.json do Worker já lista sac-actun em "América do Norte".
- Payloads: `sac-actun-{pt,en,es,fr}.json`, `sac-actun-pt-criacao.json`; gerador `gerador/e01.py`.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

### Barrancas del Cobre — Sierra Tarahumara (Chihuahua), 16/12 13h38
- Item `6b22bd1aebceb70c26892986`, slug `barranca-del-cobre`, PT/EN/ES/FR (nome EN "Copper Canyon (Barrancas del Cobre) — …"). Categorias Parques nacionais, Trekking, Patrimônio histórico (e equivalentes). Ícone parque-nacional.
- Antes de criar: slugs barranca-del-cobre, barrancas-del-cobre, copper-canyon, barranca-do-cobre, sierra-tarahumara, chepe, basaseachi, cascada-de-basaseachi e slugs com "cobre"/"tarahumara": nada existia.
- Foto: `Cañón del Cobre, CHH.jpg`, Balaenicactus, CC BY-SA 4.0 (licença lida na API do Commons). Capa `v1/leves-h/Ca__n_del_Cobre__CHH-3040febc-1600.webp` (só a 1600). Item criado só depois do workflow e do deploy do Worker (success + ~50 s): a foto veio preenchida de primeira. Asset Webflow `6b22bd1aebceb70c26892980`.
- Explorador ligado: nenhum (sem fonte/perfil). Nenhuma pessoa citada no texto.
- Fontes: México Desconocido (profundidades: Urique 1.879, Sinforosa 1.830, Batopilas 1.800, Candameña 1.750 m; nome vem do ramal com minas de cobre); Wikipedia Copper Canyon (6 cânions, 65 mil km², chuvas a partir de julho, abril–junho quente e seco, rarámuri ~70 mil, rarajípari, Batopilas c. 1632, prata no séc. XVII e escravização, flora/fauna); chepe.mx (inauguração 24/11/1961, rede nacional 1987); AMF/Grupo México (86 túneis, 37 pontes de destaque); México Desconocido Chepe Express (653 km); ziprider.com (2.554 m num só cabo); Expansión 2024 (teleférico ~3 km, 48 km de Creel); Excélsior 2017; FAOLEX/DOF (Parque Nacional Cascada de Bassaseachic, decreto 2/2/1981, Ocampo); Wikipedia Basaseachic (246 m) e Piedra Volada (453 m, sazonal).
- Fora ou com "confirme": preços (nenhum valor), horários do Chepe, taxa CONANP; segurança só manda consultar avisos oficiais e operadores locais. Não afirmei "Parque Nacional Barranca del Cobre" (não confirmado na CONANP). 270 km Chihuahua–Basaseachi vem de guia turístico (aprox.).
- Mapa: rótulos só nomes locais (Divisadero, Cascada de Basaseachi, Piedra Volada, Creel, Urique, Batopilas, Guachochi); posições aproximadas.
- Espelho publicado ~13h38 (?v=1). /destinations/barranca-del-cobre: 1ª rodada do verificador acusou botões/pílulas no claro (transição de 0,15 s); 2ª rodada sem alertas no claro e no escuro. Mini mapa abre na Sierra Tarahumara. Tema resetado.
- Payloads: `barranca-del-cobre-{pt,en,es,fr}.json`, `barranca-del-cobre-pt-criacao.json`; gerador `gerador/e02.py`.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.

## Gerador
Cópia do gerador do Caribe, com `build.py` mudado: região "América do Norte" e `continente` vindo de `D['continente']` (padrão 238e0940…). `mk.py` grava nesta pasta.
- `python3 mk.py eNN create` → payload PT de criação (foto pela URL do Worker; espere o deploy do Worker antes).
- `python3 mk.py eNN rest <item> <fileId> <url>` → `<slug>-{pt,en,es,fr}.json`, `eNN_upd.json`, `eNN_new.json` (e `eNN_new0..2.json`, uma língua por arquivo).
