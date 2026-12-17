# Recordes e extremos: páginas próprias para os 24 recordes sem página (17/12/2026, conta que recebeu o dossiê)

Pedido de Alberto (17/12 12:03): cada recorde tem de ter página própria; da página, links para o que o site tem ligado ao tema; e passar pelos outros cards e páginas pondo links de contexto.

Levantamento (pela API, v1/recordes/recordes-dados.json 1.1.0): 91 recordes, 67 com link (campo `l`), 24 sem. Lista e destino planejado:
- Destinos (coleção 6b0837c81c01a8c7356ac72e), 12: lut, vale-da-morte, cherrapunji, baikal, denman, chimborazo, uyuni, atacama, la-rinconada, mar-morto, marajo, kola.
- Grandes exploradores, 6 perfis (7 pessoas): gabeira, harila-tenjen (dupla: 2 perfis), eustace, gabr, molchanov, gabart, kononenko.
- Expedições históricas (6b1914422cd4eee437582df2), 3: apollo-10, artemis-ii, sodebo.
- vescovo: já tem perfil (/explorers/victor-vescovo), só ligar o card.
- megaflash (raio mais longo): sem coleção que sirva; pergunta ao Alberto no fim da fila.

## 1. SEO dos modelos (17/12 12h12)
- Conferido pela API: os modelos de Grandes exploradores e Destinos puxam título SEO, descrição SEO e imagem de compartilhamento (foto principal) dos campos; os locais EN/ES/FR herdam.
- O modelo de Expedições históricas (página 6b1914422cd4eee437582df8) estava sem nada. Às 12h12 o título e a descrição SEO foram ligados aos campos titulo-seo e descricao-seo (OG copia dos dois). Antes: seo {} e openGraph sem imagem. Desfazer: update_page_settings com seo vazio.
- A imagem de compartilhamento (og:image) ligada a um campo não pode ser posta pela API (recusa valor que não seja URL). Fica para o Alberto, no Designer: Page settings do modelo > Open Graph image > ligar a "Foto principal". Mesma falta nos modelos de Descobertas por Acaso, Perrengues, Radar WAS e Filmes; Fotos e Coleções da Filmoteca não têm SEO ligado (ver PERGUNTAS-PENDENTES).

## 2. Deserto de Lut (recorde "lut"), 17/12 12h40
- Item `6b23fe03357557fe5610ad1b`, coleção Destinos, slug `lut-desert`, PT/EN/ES/FR, continente Ásia (`0a3cdd631394d6dfc8e90c02ad27061a`). Ícone parque-nacional. Categorias "Desertos, Patrimônio Mundial, Recordes" (e equivalentes).
- Antes de criar: slugs lut-desert e dasht-e-lut não existiam (API, filtro por slug).
- Foto: a mesma do card do recorde, `Desierto de Lut, Irán, 2016-09-22, DD 15.jpg`, Diego Delso, CC BY-SA 4.0 (licença relida na API do Commons em 17/12, consulta única para as 12 fotos). Capa `v1/leves-h/rec-lut-1600.webp` (crop 0,0,1,1). Vi a foto antes do alt: kalut ao entardecer. Asset `6b23fe03357557fe5610ad03`.
- Fato com critério (apresentado com as duas opções): chão mais quente 70,7 °C (MODIS, 2005; é o número do card) e 80,8 °C (estudos de 2020 e 2021, dado de 2018; o de 2021 empata com o Deserto de Sonora). O card do recorde ainda diz só 70,7 °C: ajustar o texto do card na passada de links (versão nova dos dados).
- Fontes: UNESCO 1505 (área do bem, kaluts 155 m e 40 km, dunas 475 m, nebkhas 12 m, ventos jun–out, 70,7 °C); NASA Earth Observatory 2024; MODIS (Azarderakhsh et al. 2020, 80,83 °C em 2018); Wikipedia Dasht-e Lut (51.800 km², 87 sítios). Práticas (Shahdad ~95–100 km de Kerman, kaluts 40–50 km de Shahdad, sem taxa de entrada, melhor época nov–fev) vêm de guias de viagem e ficaram com "cerca de" ou "guias dizem".
- Fora: preços (moeda instável); exploradores ligados (nenhum perfil da WAS cita o Lut).
- Mapa: rótulos sem tradução (Dasht-e Lut, Kaluts, Gandom Beryan, Shahdad, Kerman), posições aproximadas.
- Gerador novo (`gerador/`, cópia do do México): região pelo campo continente (dicionário REG), data por D["data"], legenda dos meses por D["mkey"], seção "Para continuar na WAS" (links com prefixo de língua e volta ao card `/records#rec-<id>`), créditos alternam a cor com ela. Dados: `gerador/r01_lut.py`.
- Conferência: os ecos das 4 gravações (que devolvem o que ficou salvo) bateram com os JSON; nenhuma leitura extra para não gastar.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho. Não apagar.
- O link para /destinations/death-valley fica quebrado até o destino Vale da Morte ser criado (próximo da fila).

## 3. Vale da Morte (recorde "vale-da-morte"), 17/12 13h00
- Item `6b24002b4a5634251a69374d`, slug `death-valley`, PT/EN/ES/FR, continente América do Norte. Ícone parque-nacional. Categorias "Desertos, Parques nacionais, Recordes".
- Slug conferido livre pela API antes de criar. Foto do card: `Death Valley Temperature July.JPG`, Tobias1983, CC BY-SA 3.0 (API do Commons). Vi a foto: termômetro de mostrador em Furnace Creek marcando ~120 °F. Asset `6b24002b4a5634251a693748`.
- Fato com critério (as opções): 56,7 °C em 10/7/1913 é o recorde oficial da OMM; Burt e Reid (2016) dizem que é quase impossível; estudo recente (Live Science) estima ~49 °C naquele dia; 54,4 °C em 2020 e 2021 com instrumentos modernos, à espera de validação. Chão: 93,9 °C (201 °F) em 15/7/1972 (NPS), com a ressalva de não comparar com o satélite do Lut.
- Fontes: NPS clima e taxas (30/25/15 dólares, só cartão, tabela de jan/2026), Wikipedia (parque: 13.848 km², Badwater −86 m, Telescope 3.368 m, 1849, 1933, 1994, Timbisha, pupfish; maior temperatura), Live Science, notícias de 2020 (NPR/AFP).
- Mapa: rótulos sem tradução (Death Valley, Badwater, Zabriskie Point, Mesquite Flat, Racetrack Playa, Furnace Creek, Stovepipe Wells).
- Conferência pelos ecos das 4 gravações. Dados: `gerador/r02_vale_da_morte.py`.
- Desfazer: isDraft true nas 4 línguas e republicar só o espelho.
- Espelho publicado ~12h46 (publishTask 81a5a0e9) com Lut e Vale da Morte.

## 4. Sohra (Cherrapunji) (recorde "cherrapunji"), 17/12 13h10
- Item `6b240244a2aa634b9f5fa3db`, slug `cherrapunji` (sohra e cherrapunji livres), PT/EN/ES/FR, continente Ásia. Ícone parque-nacional. Categorias "Cachoeiras, Trekking, Recordes".
- Foto do card `Cherrapunji 5.jpg`, Sumanjit100, CC BY-SA 4.0 (API do Commons). Vi a foto: nuvens descendo sobre vale de floresta. Asset `6b240244a2aa634b9f5fa3c4`.
- Fontes: OMM (arquivo de extremos: 26,47 m, 8/8/1860–7/7/1861; 48 h: 2.493 mm em 1995), BoM (tabela OMM: 9.300 mm em julho de 1861), Meghalaya Tourism (Nongriat, ~3.000–3.500 degraus, 54 km de Shillong, out–mar), Incredible India, Wikipedia Sohra (médias Sohra 11.777 e Mawsynram 11.873 mm). Lista indicativa da Unesco em 2022 (Incredible India diz "recently added"; o ano 2022 é de memória, conferir na passada de links).
- Mapa sem tradução: Sohra, Nohkalikai, Nongriat, Mawsmai, Mawsynram, Shillong.
- Erros de digitação corrigidos: FR saiu com o JSON-LD quebrado (dateModified) e foi regravado às 12h45. ES ficou com "Pontes de raíces vivas" no alternateName do JSON-LD (devia ser "raízes", invisível na página): corrigir na passada de links.
- Desfazer: isDraft true nas 4 línguas.
- Observação: no navegador da nuvem, o mini mapa das páginas de destino aparece como uma faixa escura acima da foto (o mesmo acontece no Sac Actun, de 16/12). Não é destas páginas; conferir num aparelho real.

## 5. Lago Baikal (recorde "baikal"), 17/12 13h45
- Item `6b2411322bb1210623432b9b`, slug `lake-baikal` (estava livre), PT/EN/ES/FR, continente Ásia. Ícone parque-nacional. Categorias "Lagos, Gelo, Recordes".
- Foto do card: Lake Baikal, Maloye More Strait at sunrise, de Vyacheslav Argenberg, CC BY 4.0. Vi a foto: ondas escuras sob nuvens rosadas. Asset `6b2411322bb1210623432b81`.
- Fontes: Unesco 754 (1996; 1.700 m na ficha antiga; ~20% da água doce não congelada), Wikipedia Lake Baikal (1.642 m, 31.722 km², 636 x 79 km, 25–30 milhões de anos, 330 rios, Angara, gelo de jan. a mai. com 0,5–1,4 m, Circumbaikal 1896–1902 com 200 pontes e 33 túneis, represa de 1956 com +1,4 m, fábrica de 1966 a 2013, Olkhon 72 km), Departamento de Estado dos EUA (nível 4, 29/12/2025; cartões dos EUA não funcionam por sanções). Cerca de 70 km entre Listvyanka e Irkutsk e balsa de Sakhyurta são dados conhecidos sem fonte na página; conferir na passada de links.
- NOVO no build.py: campo opcional `alert` (título, texto) gera a caixa `ds-alerta` (⚠, borda âmbar, estilo inline, funciona nos dois temas) logo após o lead. Primeiro uso: Baikal (guerra e sanções na Rússia). Usar em Kola e no Mar Morto.
- Legenda dos meses: "Gelo instável" no lugar de "Mais chuva".
- Desfazer: isDraft true nas 4 línguas.

## 6. Cânion da Geleira Denman (recorde "denman"), 17/12 14h00
- Item `6b2413a800ba87469988434c`, slug `denman-glacier`, PT/EN/ES/FR, continente Antártida. Ícone polo. Explorador ligado: Douglas Mawson (`6b0855de3bc97bf13e5cf19c`).
- Foto do card: Denman Glacier.jpg, de NASA/J. Sonntag, domínio público. Vi a foto: vista aérea da geleira cheia de fendas. Asset `6b2413a800ba874699884330`.
- Dois números, os dois apresentados: cerca de 3.500 m (BedMachine, Morlighem et al., UC Irvine, 2019/2020) e 3.400 m (reconstrução local de Brancato et al., GRL, 2020).
- Fontes: Nature Geoscience (BedMachine), ADS (Brancato 2020: recuo de 5,4 km entre 1996 e 2018; 1,5 m de nível do mar), UC Irvine, Wikipedia (110 km x 11–16 km; descoberta em nov. 1912 pela base oeste da expedição de Mawson; nome de Lord Denman; ilha de gelo Pobeda).
- Sem fonte específica na página (conhecimento geral, conferir na passada de links): cruzeiros ao leste da Antártida saindo de Hobart e da Nova Zelândia, posições aproximadas de Mirny e Casey.
- NOVO no build.py: `photo_lic` pode ser um dict por língua (para "domínio público").
- Desfazer: isDraft true nas 4 línguas.

## 7. Chimborazo (recorde "chimborazo"), 17/12 14h10
- Item `6b2415df01d2a8f29e33651a`, slug `chimborazo`, PT/EN/ES/FR, continente América do Sul. Ícone cume.
- Foto do card: Chimborazo, aspecto norte, de Dick Culbert, CC BY 2.0. Vi a foto: vulcão nevado visto do norte, com páramo. Asset `6b2415df01d2a8f29e336515`.
- Critérios apresentados juntos: Everest (acima do nível do mar), Mauna Kea (da base no fundo do mar ao topo), Chimborazo (distância ao centro da Terra; Huascarán logo atrás).
- Fontes: Wikipedia Chimborazo (6.263,47 m por GPS em fev. 2016, IRD e IGM; 6.384,4 km; 2,1 km além do Everest; proeminência 4.118 m; Whymper em 4/1/1880; Humboldt cerca de 5.875 m em jun. 1802; refúgios Carrel 4.850 m e Whymper 5.000 m; rotas PD; melhores épocas dez.–jan. e jun.–jul.; Riobamba cerca de 30 km; hieleros) e aviso de viagem dos EUA (Equador nível 2, áreas de nível 4 longe da serra).
- Sem fonte específica na página (conferir na passada de links): os Carrel no cume de 1880, cerca de quatro horas de Quito a Riobamba, descidas de bicicleta. Não liguei o perfil de Humboldt no campo de exploradores (a busca do id devolve o perfil inteiro); o link está na seção de relacionados.
- NOVO no build.py: se o terceiro rótulo da legenda dos meses estiver vazio, a legenda mostra só dois itens.
- Desfazer: isDraft true nas 4 línguas.

## 8. Salar de Uyuni (recorde "uyuni"), 17/12 17h50
- Item `6b2449bf36886cce854c82de`, slug `salar-de-uyuni`, PT/EN/ES/FR, continente América do Sul. Ícone travessia.
- Foto do card: pôr do sol sobre o salar coberto de água, de Luca Galuzzi, CC BY-SA 2.5. Vi a foto: silhueta de pessoa sobre a lâmina d'água refletindo o céu laranja. Asset `6b2449be36886cce854c82d9`.
- Fontes: Wikipedia Salar de Uyuni (10.582 km²; 3.656–3.663 m conforme a medição; variação < 1 m; lagos Minchin e Tauca; crosta até cerca de 8 m, fontes divergem; Bolívia com cerca de 22% do lítio conhecido; cactos de Incahuasi até cerca de 12 m; cemitério de trens a 3 km; ferrovias 1888–1892; primeiro hotel de sal 1993–1995, desmontado em 2002; calibração do ICESat-2 e dos Sentinel; chuva até 80 mm em janeiro; 1 a 3 mm de abril a novembro; −9 a 5 °C).
- Liga a expedição oficial da WAS de 2017 (histórico de atividades), a galeria e o tema Salar de Uyuni, a Bolívia, o guia de desertos e o Chimborazo.
- Sem fonte específica na página (conferir na passada de links): bloqueios de estradas na Bolívia, taxa de entrada de Incahuasi, voos de La Paz e trem de Oruro, travessias a partir de San Pedro de Atacama.
- "< 1 m" foi escrito como `&lt; 1 m` no HTML.
- Desfazer: isDraft true nas 4 línguas.

## 9. Deserto do Atacama (recorde "atacama"), 17/12 18h05
- Item `6b244c959cd647597ce1ab2a`, slug `atacama-desert`, PT/EN/ES/FR, continente América do Sul. Ícone parque nacional (como os outros desertos).
- Foto do card: Laguna Miscanti, de Luca Galuzzi, CC BY-SA 2.5. Vi a foto: lagoa de margens brancas de sal ao pé de montanhas avermelhadas, estrada de terra e capim amarelo. Asset `6b244c959cd647597ce1aaf7`.
- Fontes (Wikipedia): Atacama Desert (105 mil km², até 128 mil; 1.600 km; média de 15 mm, 1 a 3 mm em alguns lugares, estações sem registro de chuva; sombra de chuva dos dois lados, corrente de Humboldt, Mioceno Médio; Yungay 2003; camanchaca; mais de 200 noites sem nuvens; ALMA, Paranal, ELT; deserto florido set.–nov.; Chinchorro 7000–1500 a.C.; salitre, Guerra do Pacífico, cerca de 170 vilas abandonadas), El Tatio (4.320 m; 3º do mundo, 1º do Hemisfério Sul; manhã cedo; água a 80–85 °C; Toconce e Caspana), Miscanti Lake (4.140 m; Los Flamencos; três flamingos; Socaire com a CONAF), Humberstone (abandonadas em 1960; UNESCO 2005), San Pedro de Atacama (2.407 m; Calama a cerca de 100 km; ônibus para Santiago e Salta; 38 mm, quase tudo em fevereiro; máximas de 24,5 °C, mínimas até −10 °C; Pukará de Quitor no séc. XII; igreja de 1577) e ALMA (cerca de 5.000 m; 66 antenas; inaugurado em 2013).
- Liga o livro "Imagining the Atacama Desert", o Chile, o tema e o guia de desertos, o Salar de Uyuni (os dois se ligam agora), o Lut e o Vale da Morte.
- Sem fonte específica na página: travessias de vários dias entre Uyuni e San Pedro. Data da Guerra do Pacífico ficou de fora por não estar na fonte.
- Pendente na passada de links: pôr o Atacama nos relacionados do Uyuni (hoje o Uyuni cita San Pedro só em texto).
- Desfazer: isDraft true nas 4 línguas.

## 10. La Rinconada (recorde "la-rinconada"), 17/12 18h10
- Item `6b244e9375a6aa1ed74956da`, slug `la-rinconada`, PT/EN/ES/FR, continente América do Sul. Ícone cume. Com caixa ⚠ de alerta (não é destino turístico; "cidade sem lei"; tráfico de pessoas; mercúrio; Peru nível 2 nos EUA).
- Foto do card: Rinconadapuno.JPG, de IJISCAY ("yo" na página do Commons), CC0, 20/12/2011. Vi a foto: casas de metal e tijolo na encosta, abaixo de uma grande geleira. Asset `6b244e9375a6aa1ed74956b1`.
- ATENÇÃO na passada de links: no recordes-dados.json o autor desta foto está como "Autor do Commons"; trocar por "IJISCAY" (em versão nova do arquivo, nunca editando o publicado).
- Fontes: Wikipedia La Rinconada, Peru (4.900–5.100 m; Ananea, San Antonio de Putina, Puno; geleira Auchita / Bella Durmiente; cachorreo; Corporación Ananea; pallaqueras; mercúrio, pH 4,5 contra 8; sem esgoto, uma clínica; "cidade sem lei"; Reuters 2019, 68 vítimas; clima ET, 1,3 °C, 707 mm, 11 °C em outubro, −11,6 °C em junho; Science 2019, 25% com hipóxia; censos 1981, 2007, 2017; estimativas de 2009 e 2024; Juliaca 3.825 m e aeroporto Inca Manco Cápac) e aviso de viagem dos EUA para o Peru (nível 2).
- Tom: a página diz que não é roteiro de turismo. Conselhos de segurança (guia local, de dia, água engarrafada, seguro com remoção) são orientação da WAS, sem fonte específica.
- Desfazer: isDraft true nas 4 línguas.

## 11. Mar Morto (recorde "mar-morto"), 17/12 18h20
- Item `6b24504e75a6aa1ed74a1627`, slug `dead-sea`, PT/EN/ES/FR, continente Ásia. Ícone parque nacional. Com caixa ⚠ de alerta (EUA, ago. 2026: Israel, Cisjordânia e Jordânia nível 3; Gaza nível 4).
- Tom neutro: as margens são descritas como na fonte (Jordânia a leste, Cisjordânia ocupada por Israel a oeste, Israel a sudoeste). Sem país único no JSON-LD (campo address omitido de propósito).
- NOVO no build.py: o campo address do JSON-LD só sai se o gerador tiver cc; páginas sem país único ficam sem ele.
- Foto do card: Israel Dead Sea shore, de Marc Tarlock, CC BY-SA 2.0. Vi a foto: barco ancorado em água verde-azulada, margem pedregosa e estrada costeira. Asset `6b24504d75a6aa1ed74a15f4`.
- Fontes: Wikipedia Dead Sea (−439,78 m em 2025; queda de mais de 1 m por ano; 34%; densidade 1,24 kg/L; profundidade ~300 m; 605 km² em 2016 contra 1.050 em 1930; Aqueduto Nacional de 1964; um sexto da vazão; dolinas em Ein Gedi; Ein Bokek; hotéis da margem jordaniana; < 50 mm; 32–39 °C no verão, 20–23 °C no inverno; 192 dias acima de 30 °C; Massada 73/74 d.C.; Qumran a 1,6 km; aqueduto mar Vermelho–Mar Morto de 2013, abandonado em 2021; Aristóteles) e avisos dos EUA.
- Sensível: o fim do cerco de Massada é dado só com a data, sem detalhar as mortes.
- Pendente na passada de links: o card diz "cerca de −430 m"; a página diz −439,78 m (2025). Atualizar o card para "cerca de −440 m".
- Desfazer: isDraft true nas 4 línguas.

## 12. Ilha de Marajó (recorde "marajo"), 17/12 18h25
- Item `6b245236c639fe16007245c6`, slug `marajo-island`, PT/EN/ES/FR, continente América do Sul, cc BR. Ícone parque nacional. Sem alerta.
- Foto do card: Mouths of amazon geocover 1990, NASA, domínio público. Vi a imagem: satélite em cores falsas, canais azuis entre terras verdes e rosadas. A legenda e o alt dizem "cores falsas". Asset `6b245236c639fe16007245c0`.
- Fontes: Wikipedia Marajó (40.100 km²; arquipélago 49.602 km²; 402.290 hab. em 2015; 16 municípios; ~450 mil búfalos, espécie invasora; balsa Soure–Belém; leste savana a ~6 m, oeste várzea; APA de 1989 com 59.985 km²; pororoca de até 4 m; ~90% dos indígenas mortos por doenças após o séc. XVI; nome "Mibaraió") e Wikipedia Marajoara culture (400 a.C.–1600 d.C.; fases Ananatuba ~1100 a.C. a Aruã 1200–1500; mais de 100 mil pessoas no auge; tesos sobre elevações naturais). Clima (chuvas dez.–mai., seca jun.–nov.) em Toda Matéria, fonte secundária.
- Critério: a origem dos búfalos tem duas versões (importação da Ásia por volta de 1890, InfoEscola; naufrágio na costa, Portal São Francisco). A página mostra as duas, sem escolher.
- Sem preços: a WAS não conferiu tarifas de balsa e hospedagem; a página manda conferir com empresas e prefeituras.
- Links: /temas/ilhas, filme Amazonas, expedições de Orellana e de Pedro Teixeira, lago Baikal. Não existe página de Brasil nem de Belém.
- Desfazer: isDraft true nas 4 línguas.

## 13. Poço Superprofundo de Kola (recorde "kola"), 17/12 18h35
- Item `6b24541c9f88219af365e28a`, slug `kola-superdeep-borehole`, PT/EN/ES/FR, continente Europa, cc RU. Ícone expedição. Com caixa ⚠ de alerta (EUA: Rússia nível 4, aviso de 29/12/2025, sem mudança de nível).
- Foto do card: Кольская сверхглубокая скважина.jpg, de Andre Belozeroff, CC BY-SA 3.0 (conferido na página do Commons; Panoramio revisado em 2010). Vi a foto: torre clara sozinha numa colina, tundra laranja e vermelha, céu nublado, setembro de 2007. Asset `6b24541b9f88219af365e254`.
- Fontes: Wikipedia Kola Superdeep Borehole (Pechengsky, Murmansk; início 24/05/1970; 5 furos; 12.262 m em 1989; 23 cm; 4º furo parado em 1992 a 11.882 m com 180 °C; fim em 1995 por verba; empresa liquidada em 2008; sem basalto, mais granito, sem a transição de ~7 km; água a 3–6 km; lama "fervendo" com hidrogênio; plâncton fóssil a 6 km; ponto artificial mais fundo desde 1979; Al Shaheen, 2008, mais comprido mas não mais fundo; "poço para o inferno" é lenda urbana), ZME Science e Daily Galaxy (tampa de metal soldada; acervo de testemunhos em Zapolyarny, a ~10 km).
- Prudência: a frase sobre autorização em zona de fronteira está como "podem exigir; confirme", sem afirmar regra.
- Links: Murmansk, /paises/russia, /temas/artico, Victor Vescovo, Mar Morto.
- Com isso, os 12 destinos dos recordes estão prontos.
- Desfazer: isDraft true nas 4 línguas.

## Busca interna, 17/12 14h30 (pedido do Alberto às 14h22)
- Diagnóstico: o índice já roda sozinho a cada 3 horas e a cada registro em ENTRADAS. Os problemas eram três. (1) Rodadas falhavam por conflito no indice.json quando duas se cruzavam (15h12 e 15h45 de hoje). (2) A rodada disparada pelo registro lia o espelho antes da publicação, então a página nova ficava de fora até a próxima rodada. (3) 444 páginas sem imagem: o gerador só aceitava fotos com src entre aspas duplas e do CDN do Webflow; muitos corpos usam aspas simples e fotos do Worker.
- Correções: `.github/workflows/busca-indice.yml` (espera 4 min nas rodadas de push; publicação sem rebase, a partir do main mais recente, 5 tentativas) e `ferramentas/busca/gerar_indice.py` (foto de reserva aceita aspas simples ou duplas, data-src, CDN do Webflow, Worker da WAS e Wikimedia).
- Sem tarefa agendada: o Alberto cancelou às 14h27 (as rodadas a cada 3 horas e a cada atualização bastam).
- Desfazer: git revert do commit "Busca: rodadas não falham mais por conflito; mais fotos no índice".
