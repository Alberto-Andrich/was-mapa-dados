# Segunda leitura, quarta rodada: 58 guias prontos para gravar (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** As filas 1 a 4 têm os 38 guias com troca GRAVE. As filas 5 e 6 têm os 20 que só têm trocas leves.

| Fila (`ferramentas/cms/fila/`) | Guias |
|---|---|
| `seg-leitura2d-1.json` (40 itens, 10 guias) | le-morne-brabant, fiordland-national-park, cappadocia-hot-air-balloons, marquesas-islands, uluru-kata-tjuta-national-park, tahiti, banff-national-park, plitvice-lakes-national-park, death-valley, torres-del-paine-national-park |
| `seg-leitura2d-2.json` (40 itens, 10 guias) | churchill-manitoba, utqiagvik, svalbard, christoffelpark, arikok, pitons-saint-lucia, el-yunque, shoal-bay-anguilla, bering-strait, brimstone-hill-fortress |
| `seg-leitura2d-3.json` (36 itens, 9 guias) | carlsbad-caverns, central-suriname-nature-reserve, corcovado-national-park, cumberland-gap-national-historical-park, defensores-del-chaco-national-park, harrisons-cave, kaieteur-national-park, mammoth-cave, nelsons-dockyard |
| `seg-leitura2d-4.json` (36 itens, 9 guias) | northwest-passage, panama-canal, saint-barthelemy, saint-helena-island, tintamarre, tortuguero-national-park, vallee-de-mai-nature-reserve, waitomo-caves, zhangjiajie-national-forest-park |
| `seg-leitura2d-5.json` (40 itens, 10 guias) | alaska, antarctic-peninsula, blue-grotto-capri, cabo-polonio, cape-horn, caves-of-drach, denali-national-park-and-preserve, denman-glacier, drake-passage, eisriesenwelt |
| `seg-leitura2d-6.json` (40 itens, 10 guias) | frasassi-caves, los-glaciares-national-park, milford-track, northeast-greenland-national-park, port-lockroy, postojna-cave, sarek-national-park, skocjan-caves, ushuaia, vernadsky-station |

## Antes de gravar
- A base foi lida do CMS por volta das 11h30 de 24/12 (`base-cms-d.json.gz`) e já traz as filas `seg-convites-*`. **Se alguém gravou um destes guias depois disso, a fila apaga a mudança:** ler a base de novo e rodar `monta.py`.
- Mudam `corpo` e `atualizado-em`; também `resumo` em nenhum; e `descricao-seo` em le-morne-brabant, svalbard, el-yunque. O JSON-LD não muda.
- Refazer: em `ferramentas/destinos/segunda-leitura-d/`, `python3 -B monta.py filas`, `python3 -B testa.py` e `python3 -B relatorio.py`.

## Vence logo: reler
- **le-morne-brabant:** estado da trilha. **banff, torres-del-paine, death-valley, milford-track:** avalanche, trilhas e estradas.
- **mammoth-cave:** a balsa parada em 9/12. **zhangjiajie:** o teleférico longo da Tianmen parado desde 13/10.
- **waitomo-caves, cavernas em geral:** horários de Natal e Ano-Novo.
- **caves-of-drach, blue-grotto-capri, eisriesenwelt, frasassi, postojna, skocjan:** a data do ETIAS (hoje, segundo trimestre de 2027).
- Avisos dos EUA e do Reino Unido: todos levam a data no texto.

## Como foi feito
- 221 trocas da segunda leitura, nas 4 línguas, e 21 ajustes meus para tirar contradições da mesma página (`ajustes.py`).
- Reli cada página em português depois das trocas. **Não reli** a natureza e a história da maioria, nem “Lugares parecidos”, legendas e créditos.
- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças. Só parte foi lida por inteiro.
- Espanhol: tirei também o “usted” que restava em páginas já escritas em “tú” (lista `RESTO` em `es_tu.py`).
- `testa.py`: 232 itens, 58 guias, 0 erros. O teste não julga se o fato está certo.

## Mudei o texto que a outra conta sugeriu

- **pitons-saint-lucia, corcovado-national-park, tortuguero-national-park, panama-canal, central-suriname-nature-reserve:** “Pelas listas de viagem, brasileiros não precisam de visto para visita curta; confirme no consulado.” Motivo: isenção de visto só achada em fonte não oficial.
- **marquesas-islands, tahiti:** “o governo francês informou em 2014 que brasileiros não precisam de visto para menos de 3 meses nos territórios franceses de fora da Europa, menos a Guiana Francesa; confirme no France-Visas” Motivo: resposta do governo à Assembleia Nacional, 11/03/2014.
- **marquesas-islands, tahiti:** “e de ambulância pouco confiável fora do Taiti, de Moorea e de Bora Bora” Motivo: travel.state.gov cita as três ilhas.
- **pitons-saint-lucia:** “Preencha o formulário eletrônico de entrada nos 3 dias antes de chegar.” Motivo: é janela, não prazo: "no more than 3 days before arrival" (gov.uk).
- **central-suriname-nature-reserve:** “em icf.sr, nos 3 dias antes de chegar e outra vez nos 3 dias antes de sair” Motivo: é janela, não prazo (gov.uk).
- **vallee-de-mai-nature-reserve:** “seychelles.govtas.com, nos 30 dias antes da chegada” Motivo: é janela, não prazo (gov.uk); só o português estava ambíguo.
- **pitons-saint-lucia:** “Não faça snorkel sozinho. Em fevereiro de 2025, um turista de 83 anos morreu depois de fazer snorkel em Anse Chastanet, e a polícia investigava afogamento.” Motivo: a fonte fala em afogamento suspeito, em investigação.
- **christoffelpark, arikok, pitons-saint-lucia, defensores-del-chaco-national-park:** “Pele muito quente, seca ou suada” Motivo: CDC: na insolação a pele pode estar seca ou suada.
- **uluru-kata-tjuta-national-park:** “alterne com soro de reidratação” Motivo: a ficha do parque manda alternar com eletrólitos; não fala em sal.
- **fiordland-national-park, milford-track, waitomo-caves:** “e lembram que a chuva forte pode causar enxurrada, deslizamento e bloqueio de estrada a qualquer hora” Motivo: texto do travel.state.gov.
- **le-morne-brabant:** “Em 12 de agosto de 2025, um estudante alemão de 20 anos morreu ao cair” Motivo: data achada na imprensa de Maurício (allAfrica, 17/08/2025).
- **torres-del-paine-national-park:** “em página de dezembro de 2026” Motivo: a página de segurança traz 15 de dezembro.
- **defensores-del-chaco-national-park:** “Na entrada, confira se carimbaram o passaporte: quem sai sem o registro de entrada paga multa.” Motivo: gov.uk, 17/12/2026.
- **kaieteur-national-park:** “Ambulância: 913, segundo o Reino Unido; os EUA indicam o 912. Se um não atender, tente o outro. Anote” Motivo: nenhuma fonte diz que os números falham; as duas divergem na ambulância.
- **denali-national-park-and-preserve:** “e em só 15 dias o parque retirou sete pessoas com mal de altitude grave e cinco com congelamento grave. Acima de 3.000 m, não suba mais de 500 m por dia na altitude de dormir e pare um dia a mais a cada 1.000 m (CDC).” Motivo: balanço do NPS (os números são de 15 dias) e CDC Yellow Book 2026.
- **alaska:** “o nível era 1, sem sinal de deslizamento grande em curso” Motivo: texto do serviço geológico do Alasca.
- **alaska:** “e em agosto de 2026 a cidade mandou moradores se prepararem para sair de casa” Motivo: prefeitura de Juneau, 11/08/2026: aviso de preparação.
- **los-glaciares-national-park, ushuaia:** “até oito semanas depois” Motivo: OMS: de 1 a 8 semanas.
- **antarctic-peninsula:** “até o resgate. Saúde a bordo // Em abril de 2026” Motivo: item separado, como em drake-passage.

## Fontes reabertas por mim em 24/12/2026
A ferramenta de leitura muitas vezes entrega cópia guardada, de alguns dias antes. A data que vai no texto é a da página.

- **Páginas oficiais ou de saúde:** avisos dos EUA (travel.state.gov) e do Reino Unido (gov.uk) de todos os países citados; Nova Zelândia (DOC, imigração, MBIE); Turquia (aviação civil); Polinésia (service-public.pf e boletim de saúde); DAN (mergulho e voo); Austrália (embaixada, parque, meteorologia); Canadá (Parks Canada, imigração, alfândega); parque de Plitvice; NPS (Death Valley, Carlsbad, Cumberland Gap, Denali, Mammoth); boletim 2026-27 de Torres del Paine; CDC (frio, calor, altitude); governador de Svalbard; turismo de Aruba; christoffelpark.org; serviço florestal em El Yunque; TravelHealthPro (febre amarela); Barbados e Antígua (listas de visto); Santa Helena; Seicheles; waitomo.com; Alasca (geologia, meteorologia, Juneau); Tratado da Antártida e IAATO; OMS; museus de Capri; prefeitura de Rocha; Australis; Eisriesenwelt; Frasassi; parques da Argentina; resgate da Groenlândia; UKAHT; naturkartan (ponte de Skárjá).
- **Só imprensa, site local ou guia (fato mais fraco):** trilha do Le Morne; queda da chaminé em Göreme; tubarões nas Marquesas; Johnston Canyon; protocolo do passo John Gardner; limite das 9h no Christoffel (2023); Dos Playa e quadriciclos em Aruba; formulário de Sint Maarten; Slaughter Canyon; grade de inverno do Historic Tour; preço do ESTA e data do ETIAS; teleférico da Tianmen; mortes no Vinciguerra; Cala Varques; a taxa de 250 dólares dos EUA.

## Dúvidas
1. **le-morne-brabant:** não achei página oficial com o estado da trilha hoje. A data do fechamento diverge entre os sites.
2. **Visto de brasileiro** em Santa Lúcia, Costa Rica, Panamá e Suriname: só achei em listas de viagem, e o texto diz isso. Na Polinésia, a base é uma resposta do governo francês de 2014.
3. **christoffelpark:** não sei se o limite das 9h, de 2023, ainda vale.
4. **kaieteur:** ambulância 913 (Reino Unido) ou 912 (EUA). O texto dá os dois.
5. **panama-canal:** as fontes divergem sobre febre amarela, e não confirmei se há trem de passageiros.
6. **waitomo-caves:** a ponte de Mangapohue fechou em outubro de 2022 e não achei reabertura (a página da trilha no DOC não abriu). A Ruakuri aparece com 1h30 no site e 2 horas no guia. O fechamento da Aranui em 25/12 vem da outra conta; por isso o texto só manda confirmar.
7. **cappadocia:** o limite de 10 nós de vento só aparece em site comercial. Não confirmei se o museu de Göreme está aberto.
8. **defensores-del-chaco:** posto de gasolina e distância de terra; a reportagem da Última Hora é de 2023, e o guia a cita como de julho de 2026. Corrigir a data na lista de fontes.
9. **central-suriname:** taxa de 50 ou 54 dólares.
10. **torres-del-paine:** “W fechado em junho e julho” não está no boletim oficial, que só fala em guia obrigatório.
11. **harrisons-cave:** horário e preço não confirmados. **blue-grotto-capri:** barquinho a 12 ou 13 euros.
12. **port-lockroy:** o guia cita 604 ovos e 876 filhotes, mais filhotes que ovos. É o que o UKAHT publica; não mexi.
13. **sarek:** não sei se o boletim de avalanche cobre o parque, e o texto diz isso.
14. **Câmaras hiperbáricas do Caribe e das Marquesas:** nenhuma confirmada.
15. **cape-horn:** a fonte do cruzeiro de 7 noites não aparece mais na tabela da empresa.
16. As fontes novas não entraram como links no fim das páginas.

## Por guia

### le-morne-brabant (Maurício)
- Troca 1 (GRAVE): cume fechado
- Troca 2 (GRAVE): ficha da trilha
- Troca 3 (GRAVE): número de destaque
- Troca 4 (GRAVE): texto de abertura
- Troca 5 (GRAVE): subida ao nascer do sol
- Troca 6 (GRAVE): regra de acesso
- Troca 7 (GRAVE): trecho final
- Troca 8 (GRAVE): entrada, saúde e avisos oficiais
- **Ajustado depois das trocas (pt):**
  - descricao-seo: Guia do Le Morne Brabant em 2026: a montanha de 556 m, com o cume fechado, a história dos quilombolas, o Monumento da Rota do Escravo, a lagoa, quando ir, como chegar, custos, segurança, natureza e história.
- **Sem confirmar, segundo a outra conta:** o comunicado oficial de 06/10/2026 não foi aberto; dois sites locais e uma agência o citam, e a imprensa confirma restrições. Data exata do fechamento: um site diz 3 de outubro, e outro já falava em fechamento em agosto; por isso o texto diz começo de outubro. Exigência de visto para brasileiros não conferida.
- **Fontes das trocas (com data):** https://mornebrabant.org/le-morne-trail-status (site local, 20/12/2026, cita o Le Morne Heritage Trust Fund); https://www.trekkingmauritius.com/guide-to-le-morne-hike/ (agência, cita o comunicado de 06/10/2026); https://fr.allafrica.com/stories/202611260637.html (L’Express, 26/11/2026: acesso com restrições e zona da cruz fechada). Lida em 24/12/2026 / https://mornebrabant.org/le-morne-trail-status (site local, 20/12/2026, cita o Le Morne Heritage Trust Fund); https://www.trekkingmauritius.com/guide-to-le-morne-hike/ (agência, cita o comunicado de 06/10/2026); https://fr.allafrica.com/stories/202611260637.html (L’Express, 26/11/2026: acesso com restrições e zona da cruz fechada); https://hikingmauritius.org/hikes/le-morne-brabant (site de trilhas, 20/12/2026: segundo platô a 260 m, 2,53 km do portão). Lida em 24/12/2026 / https://mornebrabant.org/le-morne-trail-status (site local, 20/12/2026, cita o Le Morne Heritage Trust Fund); https://www.trekkingmauritius.com/guide-to-le-morne-hike/ (agência, cita o comunicado de 06/10/2026); https://fr.allafrica.com/stories/202611260637.html (L’Express, 26/11/2026: acesso com restrições e zona da cruz fechada); morte: https://particle.news/story/german-student-dies-after-125-meter-fall-on-mauritius-le-morne-brabant (agregador de notícias, sem data exata; por isso o texto não dá o ano). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/mauritius.html (aviso de 08/12/2025, orientações de 21/12/2026); https://www.gov.uk/foreign-travel-advice/mauritius (26/11/2026); https://www.gov.uk/foreign-travel-advice/mauritius/entry-requirements (15/12/2026); https://travelhealthpro.org.uk/country/145/mauritius (chikungunya, 24/07/2026; febre amarela, agosto de 2025); telefones: paises-2.json. Lida em 24/12/2026

### fiordland-national-park (Nova Zelândia)
- Troca 1 (GRAVE): Gertrude Saddle
- Troca 2 (leve): avalanche
- Troca 3 (leve): tempestades de dezembro
- Troca 4 (leve): aviso oficial (bloco comum da Nova Zelândia)
- **Sem confirmar, segundo a outra conta:** mortes na Gertrude Saddle: aparecem em títulos da revista Wilderness, mas não abri a matéria; por isso o texto não dá número. Estado da estrada de Milford em 24/12/2026: não achei boletim de hoje.
- **Fontes das trocas (com data):** https://doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/things-to-do/tracks/gertrude-saddle-route (cópia de 24/12/2026). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/new-zealand.html (29/04/2026); https://www.gov.uk/foreign-travel-advice/new-zealand (19/03/2026); https://immigration.govt.nz/visit/what-you-need-to-visit-new-zealand/visa-waiver-countries-and-territories/ (sem data; Brasil na lista); https://www.mbie.govt.nz/immigration-and-tourism/tourism/tourism-funding/international-visitor-conservation-and-tourism-levy/information-for-visitors (2026); 111: paises-2.json. Lida em 24/12/2026 / https://www.doc.govt.nz/news/media-releases/2026-media-releases/effort-to-reopen-tracks-makes-great-progress/ (21/12/2026); https://www.odt.co.nz/news/national/slips-close-only-route-in-and-out-of-milford-sound-after-wild-weather-batters-the-south-na0ica9g (07/12/2026). Lida em 24/12/2026 / https://www.doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/know-before-you-go/be-avalanche-alert-in-fiordland/ (cópia de 22/12/2026); https://www.doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/things-to-do/tracks/milford-track/ (cópia de 23/12/2026); fechamento da estrada por avalanche: odt.co.nz, visto só no resultado da busca. Lida em 24/12/2026

### cappadocia-hot-air-balloons (Turquia)
- Troca 1 (GRAVE): queda de pedra
- Troca 2 (GRAVE): empresa autorizada e acidentes
- Troca 3 (leve): pouso: ficar no cesto
- Troca 4 (leve): avisos oficiais e entrada
- **Ajustado depois das trocas (pt):**
  - Antes: A Igreja Escura guarda as pinturas mais bem conservadas. → A Igreja Escura guarda as pinturas mais bem conservadas. Em outubro de 2026, uma chaminé de fada caiu na entrada e matou três pessoas: confirme se está aberto.
- **Sem confirmar, segundo a outra conta:** limite de 10 nós: só fonte comercial, e outra fala em cerca de 15 km/h (8 nós); o texto pode dizer apenas que a SHGM decide pelo vento. Não achei confirmação de que o museu de Göreme esteja normal hoje; as notícias falam só em isolamento da entrada e do estacionamento, por isso o texto manda perguntar. Isenção de visto para brasileiros por 90 dias: não reaberta em fonte turca. Lista de empresas da SHGM: a página oficial cita um PDF que não consegui ler. Balões em Luxor aparecem em Lugares parecidos sem alerta, mas sem convite a voar.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/turkey.html (09/06/2026); https://www.gov.uk/foreign-travel-advice/turkey (18/11/2026); https://travelhealthpro.org.uk/country/227/turkey (sem data); 112: paises-2.json. Lida em 24/12/2026 / https://web.shgm.gov.tr/en/s/80-balloon-operators (SHGM, sem data); https://hurriyetdailynews.com/one-dead-31-injured-in-two-seperate-hot-air-balloon-crashes-in-ihlara-valley-210328 (16/06/2025); https://www.dailysabah.com/turkiye/pilot-dies-as-hot-air-balloon-makes-hard-landing-in-aksaray-turkiye/news (15/06/2025). Lida em 24/12/2026 / https://www.hurriyetdailynews.com/experts-urge-cappadocia-closures-after-heavy-rain-228799 (fim de outubro de 2026) e https://kureansiklopedi.com/tr/detay/goreme-acik-hava-muzesinde-peribacasi-cokmesi-2026 (chuva forte apontada como causa provável; investigação aberta). O conselho de não entrar em casas abandonadas é redação da WAS. Lida em 24/12/2026 / redação da WAS, a partir do acidente de 2025 (o piloto caiu e ficou preso nas cordas). Lida em 24/12/2026

### marquesas-islands (Polinésia Francesa)
- Troca 1 (GRAVE): febre amarela e visto
- Troca 2 (GRAVE): tubarões
- Troca 3 (GRAVE): mergulho e voo
- Troca 4 (leve): avisos oficiais (bloco comum)
- **Sem confirmar, segundo a outra conta:** onde fica a câmara hiperbárica mais próxima: não confirmado; pergunte ao centro de mergulho. A disputa salarial na Air Tahiti não terminou, então vale manter folga no roteiro, como o guia já diz. Regras de entrada para veleiros não conferidas.
- **Fontes das trocas (com data):** https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (DAN, sem data). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/french-polynesia.html (aviso de 02/12/2024, orientações de 22/10/2026); https://www.gov.uk/foreign-travel-advice/french-polynesia (10/12/2025, ainda atual em 20/12/2026); telefones: paises-2.json. Lida em 24/12/2026 / https://www.lnc.nc/article/pacifique/polynesie-francaise/faits-divers/un-enfant-de-7-ans-mordu-par-un-requin-au-mollet-aux-marquises (06/01/2026) e https://www.lnc.nc/article/pacifique/polynesie-francaise/faits-divers/un-nageur-mordu-au-bras-par-un-requin-aux-iles-marquises (AFP, 11/11/2025); caso de Hiva Oa citado também em https://www.letribunaldunet.fr/faits-divers/fatu-hiva-evacuation-urgence-2026.html (07/01/2026). Entardecer e água turva: cautela da WAS. Lida em 24/12/2026 / https://www.service-public.pf/arass/reglement-sanitaire-international-rsi-pf/ (governo local, 14/10/2026) e https://www.service-public.pf/dsp/wp-content/uploads/sites/12/2026/07/BSS21-S24-2026-La-fievre-jaune-1.pdf (22/06/2026); visto: https://apply.joinsherpa.com/visa/french-polynesia/brazilian-citizens?language=pt-PT (comercial). Brasil como país com risco: lista da OMS. Lida em 24/12/2026

### uluru-kata-tjuta-national-park (Austrália)
- Troca 1 (GRAVE): visto
- Troca 2 (GRAVE): calor
- Troca 3 (leve): aviso e entrada (bloco comum da Austrália)
- **Sem confirmar, segundo a outra conta:** preço de 38 e 50 dólares australianos: a página de preços não foi aberta hoje. A trilha Liru foi fechada em 01/04/2026 por enchente, até novo aviso, e não achei a reabertura; o guia não cita essa trilha. O parque já fechou de repente por luto (25 e 26/06 e 28/08/2026): vale olhar o site antes. Pontos de água nas trilhas: não confirmados hoje, mas o texto já manda levar a sua.
- **Fontes das trocas (com data):** Embaixada da Austrália no Brasil, https://brazil.embassy.gov.au/bras/DIBP_visiting_options.html, sem data; conferida na releitura de Kakadu, não reaberta aqui. Lida em 24/12/2026 / Parks Australia, https://api.parksaustralia.gov.au/sites/default/files/2022-11/document/uktnp-document-fs-extremetemperatures-english.pdf (novembro de 2022) e https://uluru.gov.au/plan/plan-your-trip/staying-safe/ (sem data); temperatura: BOM, https://www.bom.gov.au/climate/dwo/202612/html/IDCJDW8056.202612.shtml (dezembro de 2026). Molhar o corpo é redação da WAS, igual a Kakadu. Lida em 24/12/2026 / bloco comum de kakadu-national-park.md (troca 6): travel.state.gov, 18/08/2026; gov.uk, 21/12/2026; Embaixada da Austrália no Brasil; ficha de febre amarela do governo australiano, abril de 2026; 000: paises-2.json. Abertas na releitura de Kakadu. Lida em 24/12/2026

### tahiti (Polinésia Francesa)
- Troca 1 (GRAVE): febre amarela e visto
- Troca 2 (GRAVE): mergulho e voo
- Troca 3 (leve): Monte Aorai
- Troca 4 (leve): avisos oficiais (bloco comum)
- **Sem confirmar, segundo a outra conta:** se a estrada de terra do vale de Papenoo está aberta: a imprensa local já noticiou fechamento por chuva, sem data que eu pudesse ler. O guia manda ir com guia local, que saberá. Cascatas de Faarumai: fechamento parcial de 24/08 a 04/09/2026 (título oficial); não achei aviso atual.
- **Fontes das trocas (com data):** https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (DAN, sem data). O prazo antes da montanha é cautela da WAS (o cume tem 2.066 m); a página da DAN só fala de voo. Lida em 24/12/2026 / https://tahiti-rando.fr/rando-tahiti-mont-aorai-en.php (guia de trilhas, sem data) e https://tahititourisme.pf/en-pf/activities/points-of-interest/le-mont-aorai-pirae-en-en-pf-5464103 (turismo oficial: trilha seca, nível preto, queda de pedra). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/french-polynesia.html (aviso de 02/12/2024, orientações de 22/10/2026); https://www.gov.uk/foreign-travel-advice/french-polynesia (10/12/2025, ainda atual em 20/12/2026); telefones: paises-2.json. Lida em 24/12/2026 / https://www.service-public.pf/arass/reglement-sanitaire-international-rsi-pf/ (governo local, 14/10/2026) e https://www.service-public.pf/dsp/wp-content/uploads/sites/12/2026/07/BSS21-S24-2026-La-fievre-jaune-1.pdf (22/06/2026); visto: https://apply.joinsherpa.com/visa/french-polynesia/brazilian-citizens?language=pt-PT (comercial). Brasil como país com risco: lista da OMS. Lida em 24/12/2026

### banff-national-park (Canadá)
- Troca 1 (GRAVE): avalanche nas trilhas das casas de chá
- Troca 2 (GRAVE): onde o inverno é perigoso
- Troca 3 (leve): eTA só vale de avião
- Troca 4 (leve): Johnston Canyon com gelo
- Troca 5 (leve): aviso oficial com data
- **Ajustado depois das trocas (pt):**
  - Antes: No verão, o estacionamento lota cedo: o ônibus da Parks Canada é a opção mais tranquila. → No verão, o estacionamento lota cedo: o ônibus da Parks Canada é a opção mais tranquila. Às casas de chá, suba só no verão: de novembro a junho as trilhas cruzam terreno de avalanche.
  - Antes: Dia 2: ônibus cedo para o Lago Moraine e depois o Lago Louise, com subida à casa de chá do Lago Agnes. → Dia 2: ônibus cedo para o Lago Moraine e depois o Lago Louise, com subida à casa de chá do Lago Agnes. A subida é só para o verão.
  - Antes: Dia 5: Plain of Six Glaciers ou Larch Valley, conforme a estação. → Dia 5: Plain of Six Glaciers ou Larch Valley, conforme a estação. Plain of Six Glaciers, só no verão.
- **Sem confirmar, segundo a outra conta:** nível do boletim de avalanche de hoje: avalanche.ca não aberto; a imprensa falou em perigo alto por volta de 10/12, mas a página não abriu. Venda dos ônibus de 2027 em 15 de abril: só um guia de viagem (treader.ca); a página da Parks Canada ainda mostra 2026. Entrada grátis e camping de 2027: não reabertos.
- **Fontes das trocas (com data):** Governo do Canadá, https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/eligibility/eta-x.html, 02/12/2026, lida em 24/12/2026 / Parks Canada, https://parks.canada.ca/pn-np/ab/banff/activ/raquette-snowshoeing/lakelouise, 03/12/2025, e https://parks.canada.ca/pn-np/ab/banff/securite-safety/louise-avalanche, 22/04/2024, lida em 24/12/2026 / Parks Canada, https://parks.canada.ca/pn-np/ab/banff/securite-safety/louise-avalanche, 22/04/2024, lida em 24/12/2026 / https://playcanmore.com/johnston-canyon-closure-2026/, 17/12/2026 (guia local, cita a ordem e o boletim da Parks Canada), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/canada.html, 05/06/2026; https://www.gov.uk/foreign-travel-advice/canada e /safety-and-security, 02/06/2026. Lidas em 24/12/2026. Falta de sinal: o governo dos EUA recomenda telefone por satélite a quem caminha; a frase é redação da WAS

### plitvice-lakes-national-park (Croácia)
- Troca 1 (GRAVE): minas em partes remotas do parque
- Troca 2 (GRAVE): trilhas longas: caminho marcado e guarda
- Troca 3 (leve): regras de entrada
- Troca 4 (leve): aviso oficial
- **Sem confirmar, segundo a outra conta:** a página de condições do parque diz que lagos superiores e inferiores estão abertos, mas não tem data e parece de outono; por isso a frase manda ligar. Preços e horário de inverno: não reabertos.
- **Fontes das trocas (com data):** NP Plitvička jezera, https://np-plitvicka-jezera.hr/en/plan-your-visit/istrazite-jezera/activities/hiking/, sem data; https://www.gov.uk/foreign-travel-advice/croatia/safety-and-security, 18/12/2026. Lidas em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/croatia.html, 18/05/2026 (conferida em e300.py); https://www.gov.uk/foreign-travel-advice/croatia/safety-and-security, 18/12/2026; telefone: https://np-plitvicka-jezera.hr/en/plan-your-visit/current-conditions-alerts/. Lidas em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/croatia/safety-and-security, 18/12/2026, lida em 24/12/2026. O que fazer diante de um objeto é redação da WAS / texto Schengen, EES e ETIAS já conferido em timanfaya-national-park.md e e300.py (https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/, 21/12/2026, não reaberta)

### death-valley (Estados Unidos)
- Troca 1 (GRAVE): calor: frase confusa, sinais e o que fazer
- Troca 2 (GRAVE): quanta água e o que fazer se o carro parar
- Troca 3 (GRAVE): enchente de dezembro de 2026 e estradas fechadas
- Troca 4 (GRAVE): visto e avisos oficiais
- **Sem confirmar, segundo a outra conta:** reabertura de Ubehebe Crater e Dantes View: saíram da lista de fechados, mas o parque não anunciou; o texto novo não as cita. A lista muda toda semana.
- **Fontes das trocas (com data):** NPS, https://home.nps.gov/deva/planyourvisit/summer.htm e https://www.nps.gov/deva/learn/news/remote-travel-in-summer-heat.htm, lida em 24/12/2026 / NPS, https://www.nps.gov/deva/planyourvisit/conditions.htm, 17/12/2026; mesmas estradas em https://www.parkwolf.app/parks/death-valley-national-park/alerts, 22/12/2026. Lidas em 24/12/2026 / NPS, https://www.nps.gov/deva/planyourvisit/safety.htm e https://home.nps.gov/deva/planyourvisit/summer.htm, lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa, 20/11/2026; https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html; https://visasnews.com/en/us-esta-fee-increases-starting-october-16-2026/. Texto já conferido em grand-canyon-national-park.md e e292.py em 24/12/2026, não reaberto aqui

### torres-del-paine-national-park (Chile)
- Troca 1 (GRAVE): hipotermia: sinais e o que fazer
- Troca 2 (GRAVE): Circuito O fecha em 31 de março
- Troca 3 (leve): registro do Circuito O e regras do passo
- Troca 4 (leve): horário limite na Base Torres
- Troca 5 (leve): aviso oficial, minas antigas e telefones
- **Sem confirmar, segundo a outra conta:** W fechada em junho e julho de 2026: o boletim só fala em guia obrigatório de 1º de maio a 15 de setembro; ficou como está. Fonte oficial do protocolo de janeiro de 2026: não aberta.
- **Fontes das trocas (com data):** boletim oficial 2026-2027 (registro); limites: https://viajandochile.com/en/news/torres-del-paine-o-circuit-opens-november-1-2026-guardas-bridge, 01/11/2026, que cita o protocolo do parque de janeiro de 2026 (imprensa; não abri o protocolo). Lidas em 24/12/2026 / boletim oficial 2026-2027 (tabela difícil de ler; por isso a frase manda confirmar), lida em 24/12/2026 / boletim oficial 2026-2027 do parque, https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/English-version-boletin-pntp-2026-2027-3-reduced.pdf, novembro de 2026, lida em 24/12/2026 / https://www.24horas.cl/regiones/zona-sur/magallanes/fiscalia-turistas-de-torres-del-paine-murieron-por-hipotermia-, 20/11/2025; CDC, https://cdc.gov/winter-weather/prevention/index.html, revisada em 25/08/2026, lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/chile/safety-and-security, 03/12/2026, lida em 24/12/2026; https://travel.state.gov/en/international-travel/travel-advisories/chile.html, 19/08/2026, conferida em atacama-desert.md

### churchill-manitoba (Canadá)
- Troca 1 (GRAVE): Cape Merry só com guia
- Troca 2 (GRAVE): Sloop Cove só com guia
- Troca 3 (GRAVE): naufrágio do Ithaca: maré e ursos
- Troca 4 (leve): Miss Piggy
- Troca 5 (GRAVE): quando a eTA vale
- Troca 6 (GRAVE): telefone do alerta de ursos
- Troca 7 (leve): congelamento e hipotermia
- Troca 8 (leve): hospital e aviso oficial
- **Sem confirmar, segundo a outra conta:** preços e datas de 2027: o guia traz os de 2026; a VIA Rail avisa de atrasos grandes nessa linha, sem horário de 2027 na página lida; destino exato dos casos graves (o centro de saúde não diz).
- **Fontes das trocas (com data):** https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / https://parks.canada.ca/lhn-nhs/mb/prince/securite-safety/ours-bear, sem data na leitura, lida em 24/12/2026 / https://parks.canada.ca/lhn-nhs/mb/prince/securite-safety/ours-bear/ours-bear3, sem data na leitura (costa e arredores só com guia); a maré é cautela da WAS, lida em 24/12/2026 / https://parks.canada.ca/lhn-nhs/mb/prince/securite-safety/ours-bear/ours-bear4 e https://parks.canada.ca/lhn-nhs/mb/prince/securite-safety/ours-bear/ours-bear2, sem data na leitura, lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/canada.html, 05/06/2026; https://www.gov.uk/foreign-travel-advice/canada, 02/06/2026, válida em 21/12/2026; https://churchillhealthcentre.com/?p=337, sem data na leitura, lida em 24/12/2026 / https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/eligibility/eta-x.html, 02/12/2026, lida em 24/12/2026

### utqiagvik (Alasca, Estados Unidos)
- Troca 1 (GRAVE): andar na praia com ursos-polares
- Troca 2 (GRAVE): visto para brasileiros
- Troca 3 (leve): congelamento e hipotermia
- Troca 4 (leve): avisos oficiais e entrada
- **Ajustado depois das trocas (pt):**
  - Antes: Na beira da praia ficam barcos antigos e armações de umiaks, os barcos de pele usados na caça à baleia. → Na beira da praia ficam barcos antigos e armações de umiaks, os barcos de pele usados na caça à baleia. Não ande sozinho na praia: ursos-polares passam por ali. Pergunte antes no hotel se há urso por perto.
- **Sem confirmar, segundo a outra conta:** regra atual de bebida alcoólica: o guia já manda conferir; frequência dos voos da Alaska Airlines em 2027; permissão exata para a Ponta Barrow: o texto já exige guia local.
- **Fontes das trocas (com data):** aviso do North Slope Borough, https://www.north-slope.org/wp-content/uploads/2023/07/2023-NSB-Planning-and-SAR-PSA.pdf, julho de 2023 (manter distância, atenção ao urso-polar); o próprio guia já cita ursos na costa, lida em 24/12/2026 / https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa (20/11/2026) e as fontes de cost e safe em e292.py, conferidas hoje; mesmo texto de aleutian-islands, lida em 24/12/2026

### svalbard (Noruega)
- Troca 1 (GRAVE): licença e seguro fora da área central
- Troca 2 (leve): arma: licença e prazo
- Troca 3 (leve): acampamento
- Troca 4 (leve): avalanche, hipotermia, hospital, telefones e aviso oficial
- **Ajustado depois das trocas (pt):**
  - descricao-seo: Guia de Svalbard em 2026: Longyearbyen, geleiras, ursos-polares, regras de 2026, quando ir, como chegar, custos, segurança e a história das expedições polares.
- **Sem confirmar, segundo a outra conta:** quais lugares caem em cada zona de seguro: a página manda ao mapa das regras; o endereço varsom.no é o do serviço norueguês NVE, conhecido, mas não aberto hoje. A exigência de guia aprovado foi adiada para 1º de julho de 2028 (notícia de 22/12/2026) e não precisa entrar no texto.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/norway.html, 06/07/2026; https://www.gov.uk/foreign-travel-advice/norway, 01/12/2026; https://www.unn.no/en/avdelinger/prehospital-klinikk/Longyearbyen-Hospital/; https://www.sysselmesteren.no/en/the-governor-of-svalbard/civil-protection-and-preparedness/local-avalanche-warning-for-longyearbyen; https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026; telefones em paises-2.json, lida em 24/12/2026 / https://www.sysselmesteren.no/en/travel-in-svalbard/, sem data na leitura (a vigia é obrigatória nos acampamentos com licença; nos outros, é conselho da WAS), lida em 24/12/2026 / https://www.sysselmesteren.no/en/travel-in-svalbard/application-and-registration-requirement-for-trips-to-svalbard/ e https://www.sysselmesteren.no/en/news/2025/11/new-regulations-on-field-safety-in-svalbard-from-1-january/, regra de 01/01/2026, lida em 24/12/2026 / https://www.sysselmesteren.no/en/weapon/ e https://www.sysselmesteren.no/en/weapon/renting-firearms/, sem data na leitura, lida em 24/12/2026

### christoffelpark (Curaçao, Reino dos Países Baixos)
- Troca 1 (GRAVE): telefone da ambulância
- Troca 2 (GRAVE): febre amarela e cartão de imigração
- Troca 3 (GRAVE): hora limite da subida e insolação
- Troca 4 (leve): avisos oficiais e Venezuela
- **Sem confirmar, segundo a outra conta:** se o limite de 9h de 2023 ainda vale: um guia local fala em subir antes das 10h, e o site do parque não diz na página que abri. O texto novo usa a regra mais segura e manda perguntar. Horário de 24 a 26 de dezembro e preço.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/curacao.html (09/09/2026); https://www.gov.uk/foreign-travel-advice/curacao (10/12/2025); https://www.wmur.com/article/airspace-and-travel-restrictions-on-much-of-caribbean-airspace-following-us-strikes-on-venezuela/69907883 (03/01/2026) e https://safeairspace.net/summary/ (restrições retiradas), conferidas na releitura de bonaire-marine-park; https://www.curacaochronicle.com/post/unknown/dutch-defense-warns-venezuela-instability-poses-security-risk-to-curacao-and-abc-islands (01/07/2026), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/curacao.html (10/09/2026); telefones: v1/emergencia/paises-2.json; https://www.christoffelpark.org/ (telefone do parque; o site diz 911 para risco de vida), lida em 24/12/2026 / https://travelhealthpro.org.uk/country/44/curaao-caribbean-islands-netherlands (sem data); https://gov.uk/foreign-travel-advice/curacao/entry-requirements; https://www.netherlandsworldwide.nl/caribbean-visa/visa-needed-caribbean (Brasil sem visto, conferida na releitura de bonaire-marine-park); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026 / https://www.curacaochronicle.com/post/local/christoffelberg-no-longer-climbable-after-9-am-due-to-extreme-heat (20/09/2023); https://www.christoffelpark.org/ (abre às 6h); https://www.maine.gov/dhhs/mecdc/healthy-living/health-and-safety/climate-and-health/heat-related-illness/recognize-heat-illness (órgão de saúde do Maine, EUA, sem data), lida em 24/12/2026

### arikok (Aruba, Reino dos Países Baixos)
- Troca 1 (GRAVE): febre amarela e cadastro TRIP Aruba
- Troca 2 (GRAVE): mar perigoso em Dos Playa
- Troca 3 (leve): quadriciclo proibido no parque (Conchi)
- Troca 4 (leve): quadriciclo proibido no parque (passeios)
- Troca 5 (leve): horário do centro de visitantes
- Troca 6 (leve): insolação, telefones, avisos oficiais e Venezuela
- **Sem confirmar, segundo a outra conta:** estado do acesso a Conchi hoje e regra de banho: a fundação não publica na página que abri. A frase das ondas é precaução geral, sem fonte própria. Preço em fonte oficial.
- **Fontes das trocas (com data):** https://www.acf.aw/ (Aruba Conservation Foundation, cópia de 24/12/2026), lida em 24/12/2026 / https://www.aruba.com/br/planeje-sua-visita/vacina-contra-a-febre-amarela (turismo oficial, sem data); https://www.aruba.com/br/noticias/trip-aruba-substitui-o-ed-card-tudo-o-que-voce-precisa-saber (dezembro de 2026); https://www.netherlandsworldwide.nl/caribbean-visa/visa-needed-caribbean (Brasil sem visto, conferida na releitura de bonaire-marine-park), lida em 24/12/2026 / https://www.lonelyplanet.com/articles/guide-to-arikok-national-park (guia de viagem, sem data); https://travel.state.gov/en/international-travel/travel-advisories/aruba.html (13/08/2026: correntes e ondas fortes em algumas praias, mais de janeiro a agosto), lida em 24/12/2026 / https://www.maine.gov/dhhs/mecdc/healthy-living/health-and-safety/climate-and-health/heat-related-illness/recognize-heat-illness (órgão de saúde do Maine, EUA, sem data); https://travel.state.gov/en/international-travel/travel-advisories/aruba.html (20/08/2026); https://www.gov.uk/foreign-travel-advice/aruba (07/07/2026); https://www.wmur.com/article/airspace-and-travel-restrictions-on-much-of-caribbean-airspace-following-us-strikes-on-venezuela/69907883 (03/01/2026) e https://safeairspace.net/summary/ (restrições retiradas), conferidas na releitura de bonaire-marine-park; https://www.curacaochronicle.com/post/unknown/dutch-defense-warns-venezuela-instability-poses-security-risk-to-curacao-and-abc-islands (01/07/2026); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://www.visitaruba.com/arikok-national-park-aruba/ (guia, 2026), lida em 24/12/2026 / https://www.visitaruba.com/arikok-national-park-aruba/ (guia, 2026); https://www.lonelyplanet.com/articles/guide-to-arikok-national-park (sem data), lida em 24/12/2026

### pitons-saint-lucia (Santa Lúcia)
- Troca 1 (GRAVE): febre amarela e formulário de entrada
- Troca 2 (GRAVE): subir antes de mergulhar
- Troca 3 (leve): insolação
- Troca 4 (leve): snorkel e barcos
- Troca 5 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** preço de US$ 50 e hora limite da subida em fonte oficial; se a ilha tem câmara hiperbárica em funcionamento; nível do vulcão hoje (não abri o boletim da UWI).
- **Fontes das trocas (com data):** https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (sem data); https://www.scubadiving.com/altitude-after-diving (regra da DAN para subir, cerca de 600 a 2.400 m; conferida na releitura de sint-eustatius), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/saint-lucia.html (10/07/2026); https://www.gov.uk/foreign-travel-advice/st-lucia (10/12/2025); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/countries/st-lucia (sem data); https://gov.uk/foreign-travel-advice/st-lucia/entry-requirements; https://stlucia.org/en_uk/plan-your-saint-lucia-trip/visa-electronic-entry-form/ (turismo oficial); https://entrybrief.com/br-passport/lc/ (guia comercial, 2026) (sem visto até 42 dias); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026 / https://wicnews.com/saint-lucia/saint-lucia-elderly-american-tourist-drowns-while-snorkelling-in-soufriere (06/02/2025; afogamento suspeito, em investigação); https://www.govt.lc/news/statement-by-prime-minister-hon-philip-j-pierre-on-the-marine-collision-at-anse-cochon (julho de 2026), lida em 24/12/2026 / https://www.maine.gov/dhhs/mecdc/healthy-living/health-and-safety/climate-and-health/heat-related-illness/recognize-heat-illness (órgão de saúde do Maine, EUA, sem data), lida em 24/12/2026

### el-yunque (Porto Rico, Estados Unidos)
- Troca 1 (GRAVE): visto dos EUA
- Troca 2 (GRAVE): trilhas e torre fechadas
- Troca 3 (GRAVE): enxurrada e quedas em poços
- Troca 4 (leve): a reserva acabou
- Troca 5 (leve): entrada grátis
- Troca 6 (leve): avisos oficiais
- **Ajustado depois das trocas (pt):**
  - descricao-seo: Guia de El Yunque em 2026: cachoeiras, trilhas, torres de observação, como chegar de San Juan, regras de acesso, melhor época, segurança, natureza e história de Porto Rico.
- **Sem confirmar, segundo a outra conta:** se a floresta abre em 24 e 25 de dezembro (em 2025 houve aviso de fechamento em feriados; o texto manda confirmar); se dá para chegar ao pico de El Yunque por outra trilha: os avisos não deixam claro. Preço do El Portal.
- **Fontes das trocas (com data):** https://fs.usda.gov/r08/elyunque/conditions (02/12/2026), lida em 24/12/2026 / https://fs.usda.gov/r08/elyunque/conditions (02/12/2026); https://www.recreation.gov/ticket/facility/300017 (sem data), lida em 24/12/2026 / https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visa-waiver-program.html (Brasil fora da lista de isenção) e https://entrybrief.com/br-passport/us/ (guia comercial, 29/11/2026), conferidas na releitura de trunk-bay, lida em 24/12/2026 / https://www.fs.usda.gov/r08/elyunque/alerts/mt-britton-tower-closure (09/11/2026 a 08/01/2027); https://www.fs.usda.gov/r08/elyunque/alerts/forest-trails-status (atualizada em 10/11/2026), lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa (20/11/2026), lida em 24/12/2026 / https://www.recreation.gov/ticket/facility/300017 (portão); https://www.primerahora.com/noticias/policia-tribunales/notas/recuperan-cuerpo-de-joven-que-sufrio-caida-en-el-infinity-pool-de-el-yunque/ (09/09/2025), lida em 24/12/2026

### shoal-bay-anguilla (Anguilla, Reino Unido)
- Troca 1 (GRAVE): febre amarela na conexão por São Martinho
- Troca 2 (GRAVE): mar: snorkel sozinho e barcos
- Troca 3 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** visto de brasileiro: gov.ai manda ver a lista de países e pedir em evisa.gov.ai; um site comercial diz que é isento. O texto manda confirmar. Correnteza em Shoal Bay: não achei registro oficial. Onde fica a câmara hiperbárica mais próxima.
- **Fontes das trocas (com data):** https://anguillafocus.com/visitor-from-india-dies-after-snorkelling-with-underwater-scooter-off-sandy-island/ (morte em 14/07/2026); https://www.gov.uk/maib-reports/swamping-of-small-commercial-vessel-calypso-2-with-loss-of-2-lives (acidente de 11/03/2023); https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (sem data), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/anguilla.html (22/05/2026); https://www.gov.uk/foreign-travel-advice/anguilla (15/05/2025); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/8/anguilla (sem data); https://travelhealthpro.org.uk/country/44/bonaire-caribbean-islands-netherlands (Sint Maarten, sem data); entry.sx: conferido na releitura de sint-maarten; https://travelhealthpro.org.uk/country/209/st-martin (sem data) (lado francês, a partir de 1 ano); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### bering-strait (Alasca, Estados Unidos, e Chukotka, Rússia)
- Troca 1 (GRAVE): visto para brasileiros
- Troca 2 (leve): aviso contra a Rússia
- Troca 3 (leve): queda na água
- Troca 4 (leve): urso-polar em Wales
- Troca 5 (leve): avisos oficiais e entrada
- **Ajustado depois das trocas (pt):**
  - Antes: Confirme as orientações do seu governo antes de pensar em ir. → Não vá: os Estados Unidos e o Reino Unido pedem para não viajar à Rússia.
- **Sem confirmar, segundo a outra conta:** taxa ou licença de visitante em Gambell e na Pequena Diomedes: o guia já manda pedir licença ao conselho tribal; voo de helicóptero para visitantes em 2027.
- **Fontes das trocas (com data):** https://alaskapublic.org/news/2023-01-18/polar-bear-kills-woman-boy-in-western-alaska-village-of-wales, 18/01/2023 (título na busca), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/russia.html, 29/12/2025; https://www.gov.uk/foreign-travel-advice/russia, 01/12/2026, lida em 24/12/2026 / https://weather.gov/safety/coldwater (sem data na leitura), lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa (20/11/2026) e as fontes de cost e safe em e292.py, conferidas hoje; mesmo texto de aleutian-islands, lida em 24/12/2026

### brimstone-hill-fortress (São Cristóvão e Névis)
- Troca 1 (GRAVE): eTA e febre amarela
- Troca 2 (leve): morte na trilha do Liamuiga
- Troca 3 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** se o brasileiro precisa de visto além da eTA: uma fonte comercial se contradiz e outra diz que basta a eTA; o texto manda confirmar. Preço de US$ 15 da fortaleza: a página inicial não mostra. Nível do vulcão hoje: não abri o boletim da UWI.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/saint-kitts-and-nevis.html (07/07/2026); https://www.gov.uk/foreign-travel-advice/st-kitts-and-nevis (05/01/2026); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://www.cbsnews.com/news/cruise-ship-passenger-found-dead-caribbean-island-vanishing-hike/ (03/06/2026), lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/st-kitts-and-nevis (05/01/2026); https://gov.uk/foreign-travel-advice/st-kitts-and-nevis/entry-requirements; https://visasnews.com/en/saint-kitts-and-nevis-launches-eta-system/ (preço); https://travelhealthpro.org.uk/countries/st-kitts-and-nevis (sem data); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### carlsbad-caverns (Estados Unidos)
- Troca 1 (GRAVE): visto e avisos oficiais
- Troca 2 (leve): Slaughter Canyon sem passeio: cartão
- Troca 3 (leve): roteiro de dois dias
- Troca 4 (leve): Para aventureiros
- Troca 5 (leve): Slaughter Canyon em O que há por perto
- Troca 6 (leve): última entrada
- Troca 7 (leve): roupa usada em outra caverna
- **Sem confirmar, segundo a outra conta:** idade mínima da Lower Cave: guia independente diz 12 anos numa linha e 6 em outra; por isso o texto manda conferir. Preço de 15 dólares e reserva de 1 dólar: não reabertos hoje. O horário do NPS é de maio de 2025.
- **Fontes das trocas (com data):** NPS (regra escrita por Cumberland Gap), https://www.nps.gov/cuga/planyourvisit/gap-cave-tours.htm, lida em 24/12/2026 / NPS, https://home.nps.gov/cave/planyourvisit/tour_schedule.htm, 13/05/2026 (só oferece King’s Palace e Lower Cave); trilha fechada: https://carlsbadcavernstrip.com/tours/, 23/12/2026 (guia independente). Lidas em 24/12/2026 / NPS, https://home.nps.gov/cave/planyourvisit/tour_schedule.htm, 13/05/2026, lida em 24/12/2026 / NPS, https://www.nps.gov/cave/planyourvisit/hours.htm, 06/05/2025, lida em 24/12/2026 / as mesmas da troca 2 / https://www.gov.uk/foreign-travel-advice/usa, 20/11/2026; https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html; https://visasnews.com/en/us-esta-fee-increases-starting-october-16-2026/. Texto já conferido em grand-canyon-national-park.md e e292.py em 24/12/2026, não reaberto aqui

### central-suriname-nature-reserve (Suriname)
- Troca 1 (GRAVE): febre amarela, taxa de entrada e formulário
- Troca 2 (leve): malária: a informação mudou
- Troca 3 (leve): confirmar que o passeio acontece
- Troca 4 (leve): avisos oficiais e socorro
- **Sem confirmar, segundo a outra conta:** se a taxa oficial é 50 ou 54 dólares (as fontes divergem; o texto diz quem informa o valor); estado do alojamento em Foengoe hoje; duração do barco.
- **Fontes das trocas (com data):** https://allsurinametours.com/en/tour/raleigh-falls-and-voltzberg-4-days/ (agência, cópia de 24/12/2026), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/suriname.html (08/09/2026); https://www.gov.uk/foreign-travel-advice/suriname (10/12/2025); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/213/suriname (sem data), lida em 24/12/2026 / https://travelhealthpro.org.uk/country/213/suriname (sem data); https://www.gov.uk/foreign-travel-advice/suriname/entry-requirements; https://entrybrief.com/br-passport/sr/ e https://en.wikipedia.org/wiki/Visa_policy_of_Suriname (Brasil sem visto; secundárias), lida em 24/12/2026

### corcovado-national-park (Costa Rica)
- Troca 1 (GRAVE): febre amarela para quem chega do Brasil
- Troca 2 (leve): avisos oficiais, mar e mergulho
- **Sem confirmar, segundo a outra conta:** se Sirena, El Tigre e Los Patos reabriram em novembro: a imprensa não confirma, e o texto já manda confirmar as datas. A lotação ainda depende da Sala Constitucional (ticotimes.net, 04/11/2026): pode mudar. Exigência de seguro para entrar: não encontrei em fonte oficial; não pôr.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/costa-rica.html (02/04/2026); https://www.gov.uk/foreign-travel-advice/costa-rica (19/05/2026); telefones: v1/emergencia/paises-2.json; https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (sem data), lida em 24/12/2026 / https://travelhealthpro.org.uk/country/58/costa-rica (sem data); https://www.gov.uk/foreign-travel-advice/costa-rica/entry-requirements; https://www4.mundodosvistos.com.br/visto/costa-rica/turismo/ (agência de vistos, sem data; brasileiro sem visto até 90 dias, vacina 10 dias antes); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### cumberland-gap-national-historical-park (Estados Unidos)
- Troca 1 (GRAVE): visto e avisos oficiais
- Troca 2 (leve): época da Gap Cave
- Troca 3 (leve): nariz branco: roupa limpa
- Troca 4 (leve): ursos e licença
- Troca 5 (leve): feriados em que o centro fecha
- **Sem confirmar, segundo a outra conta:** distância até White Rocks e Sand Cave pela Ewing Trail: não achei número oficial; o guia não dá número, pode ficar. Preço de Hensley Settlement e do camping: não reabertos.
- **Fontes das trocas (com data):** NPS, https://nps.gov/cuga/planyourvisit/backcountry-camping.htm e https://home.nps.gov/cuga/planyourvisit/safety-in-bear-country.htm, lida em 24/12/2026 / NPS, https://nps.gov/cuga/planyourvisit/hours.htm, 10/06/2025, lida em 24/12/2026 / NPS, https://www.nps.gov/cuga/planyourvisit/gap-cave-tours.htm, lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa, 20/11/2026; https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html; https://visasnews.com/en/us-esta-fee-increases-starting-october-16-2026/. Texto já conferido em grand-canyon-national-park.md e e292.py em 24/12/2026, não reaberto aqui

### defensores-del-chaco-national-park (Paraguai)
- Troca 1 (GRAVE): febre amarela para quem chega do Brasil
- Troca 2 (leve): não contar com o posto de gasolina; água e regras do parque
- Troca 3 (leve): avisos oficiais, tempo severo e insolação
- **Sem confirmar, segundo a outra conta:** se o parque está aberto hoje (o texto já manda perguntar ao MADES); o posto de gasolina e o restaurante; de onde contam os 200 km de terra: a Última Hora diz Filadelfia, o texto diz Mariscal Estigarribia. A matéria da Última Hora citada como "julho de 2026" é de 20/08/2023: corrija a data nas fontes.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/paraguay.html (19/08/2026); https://www.gov.uk/foreign-travel-advice/paraguay (17/12/2026); telefones: v1/emergencia/paises-2.json; https://www.maine.gov/dhhs/mecdc/healthy-living/health-and-safety/climate-and-health/heat-related-illness/recognize-heat-illness (órgão de saúde do Maine, EUA, sem data), lida em 24/12/2026 / https://travelhealthpro.org.uk/countries/paraguay (sem data); https://www.hoy.com.py/nacionales/2026/01/07/recuerdan-validez-de-carnet-de-vacunacion-fisico-y-digital-para-viajar-a-zonas-de-riesgo (07/01/2026); https://gov.uk/foreign-travel-advice/paraguay/entry-requirements (carimbo), lida em 24/12/2026 / https://www.ultimahora.com/un-atardecer-en-la-cima-del-cerro-leon (20/08/2023; água); https://www.hoy.com.py/nacionales/2025/12/26/aclaran-que-los-parques-nacionales-no-son-balnearios (26/12/2025; Resolução 613/25), lida em 24/12/2026

### harrisons-cave (Barbados)
- Troca 1 (GRAVE): febre amarela e formulário de entrada
- Troca 2 (leve): preço do bonde
- Troca 3 (leve): avisos oficiais e telefones
- **Ajustado depois das trocas (pt):**
  - Antes: Compre com antecedência na alta temporada, quando chegam os navios de cruzeiro, e confirme os valores antes de ir. → Compre com antecedência na alta temporada, quando chegam os navios de cruzeiro, e confirme o horário e os valores antes de ir.
- **Sem confirmar, segundo a outra conta:** horário das 8h45 às 15h45: a página da operadora não mostra; o texto manda confirmar os valores, vale somar "e o horário". Se a caverna abre em 25 de dezembro. O "antes era nível 1" vem da nota "o nível subiu para 2".
- **Fontes das trocas (com data):** https://chukka.com/barbados/harrisons-cave-eco-adventure-park (site da operadora; harrisonscave.com leva para lá; sem data), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/barbados.html (11/12/2026); https://www.gov.uk/foreign-travel-advice/barbados (23/01/2026); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/23/barbados (sem data); https://www.gov.uk/foreign-travel-advice/barbados/entry-requirements; https://entrybrief.com/br-passport/bb/ (guia comercial, 2026) (sem visto); https://travel.state.gov/en/international-travel/travel-advisories/barbados.html (passagem de volta); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### kaieteur-national-park (Guiana)
- Troca 1 (GRAVE): nível 3 dos EUA, Venezuela e socorro
- Troca 2 (GRAVE): febre amarela e malária
- Troca 3 (leve): voo em avião pequeno
- **Sem confirmar, segundo a outra conta:** distância mínima da borda: em 2015 o governo proibiu chegar à beira da queda (stabroeknews.com, 23/11/2015), mas não achei a regra atual; o texto manda seguir o guia. Visto de brasileiro em fonte oficial: não confirmado, por isso não entrou. Preço e voos de hoje.
- **Fontes das trocas (com data):** https://kaieteurnewsonline.com/2026/04/14/asl-pilot-found-dead-after-rescue-team-finally-reaches-crash-site/ (14/04/2026), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/guyana.html (26/08/2026); https://www.gov.uk/foreign-travel-advice/guyana (30/12/2025); https://gov.uk/foreign-travel-advice/guyana/safety-and-security; https://jamaicaobserver.com/2026/12/11/guyana-restates-position-regarding-border-dispute-venezuela (11/12/2026); https://en.wikipedia.org/wiki/Potaro-Siparuni (região reivindicada; secundária); telefones: v1/emergencia/paises-2.json (os EUA indicam 912 também para ambulância), lida em 24/12/2026 / https://travelhealthpro.org.uk/country/99/guyana (sem data); https://gov.uk/foreign-travel-advice/guyana/entry-requirements; 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### mammoth-cave (Estados Unidos)
- Troca 1 (GRAVE): visto e avisos oficiais
- Troca 2 (leve): Historic Tour fora do inverno
- Troca 3 (leve): balsa parada
- Troca 4 (leve): roupa usada em outra caverna
- **Ajustado depois das trocas (pt):**
  - Antes: Dia 1: Domes and Dripstones e Historic Tour. → Dia 1: Domes and Dripstones e Historic Tour. Nem todas as visitas funcionam no inverno: confira a grade antes.
  - Antes: Do norte do parque, uma balsa gratuita atravessa o rio Green o ano todo, menos no dia 25 de dezembro. → Do norte do parque, uma balsa gratuita atravessa o rio Green quando o nível da água deixa, e não funciona em 25 de dezembro.
  - Antes: O rio é o melhor lugar para ver a floresta de outro ângulo. → O rio é o melhor lugar para ver a floresta de outro ângulo. Ligue antes: a balsa para quando a água está alta ou baixa demais.
- **Sem confirmar, segundo a outra conta:** situação da balsa hoje: a página do NPS não carrega o alerta; a frase traz a data. Wild Cave Tour: não aparece na lista de inverno do guia independente; o texto já manda conferir a lista. Elevador e passeio acessível parados desde maio de 2026: só o guia independente diz.
- **Fontes das trocas (com data):** NPS (regra escrita por Cumberland Gap), https://www.nps.gov/cuga/planyourvisit/gap-cave-tours.htm, lida em 24/12/2026 / https://deeparrival.com/news/mammoth-cave-green-river-ferry-rising-water-december-2026/, 09/12/2026, que cita o alerta do NPS; telefone: https://www.nps.gov/maca/planyourvisit/conditions.htm. Lidas em 24/12/2026 / https://shaunagravil.com/blog/taking-holiday-guests-into-mammoth-cave-the-tour-list-shrinks-after-mid-november (guia independente), lida em 24/12/2026. A página do NPS diz que a oferta muda com a época, sem mostrar a lista / https://www.gov.uk/foreign-travel-advice/usa, 20/11/2026; https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html; https://visasnews.com/en/us-esta-fee-increases-starting-october-16-2026/. Texto já conferido em grand-canyon-national-park.md e e292.py em 24/12/2026, não reaberto aqui

### nelsons-dockyard (Antígua e Barbuda)
- Troca 1 (GRAVE): febre amarela, visto e passagem de volta
- Troca 2 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** preço de US$ 15 do passe em 2026 e horários: não achei página oficial aberta; o texto já manda confirmar.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/antigua-and-barbuda.html (02/12/2026); https://www.gov.uk/foreign-travel-advice/antigua-and-barbuda (13/03/2026); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/countries/antigua-and-barbuda (sem data); https://gov.uk/foreign-travel-advice/antigua-and-barbuda/entry-requirements; https://entrybrief.com/br-passport/ag/ (guia comercial, 2026) (sem visto); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### northwest-passage (Canadá)
- Troca 1 (GRAVE): visto canadense para quem chega de navio
- Troca 2 (leve): voos fretados à parte
- Troca 3 (leve): queda na água
- Troca 4 (leve): aviso oficial e registro de veleiros
- **Sem confirmar, segundo a outra conta:** se o 911 funciona em todas as vilas de Nunavut: por isso o texto manda perguntar na chegada; estado do gelo na temporada de 2027: só se sabe perto da data.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/canada.html, 05/06/2026; https://www.gov.uk/foreign-travel-advice/canada, 02/06/2026, válida em 21/12/2026; https://www.cbsa-asfc.gc.ca/travel-voyage/pv-vp-eng.html, sem data na leitura, lida em 24/12/2026 / https://weather.gov/safety/coldwater (sem data na leitura), lida em 24/12/2026 / https://www.adventurecanada.com/expedition-cruise/the-northwest-passage/into-the-northwest-passage-2027, sem data na leitura, lida em 24/12/2026 / https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/eligibility/eta-x.html, 02/12/2026; https://visitgreenland.com/plan-your-trip/visa/ (sem data na leitura), lida em 24/12/2026

### panama-canal (Panamá)
- Troca 1 (GRAVE): febre amarela, visto e entrada
- Troca 2 (leve): avisos oficiais e malária
- Troca 3 (leve): preço, horário e obras em Miraflores
- **Ajustado depois das trocas (pt):**
  - Antes: A Panama Canal Railway, aberta em 1855, liga a Cidade do Panamá a Colón em cerca de uma hora, ao lado do canal e do Lago Gatún. → A Panama Canal Railway, aberta em 1855, liga a Cidade do Panamá a Colón em cerca de uma hora, ao lado do canal e do Lago Gatún. Confirme com a ferrovia se há trem de passageiros antes de contar com ele.
- **Sem confirmar, segundo a outra conta:** se o trem de passageiros Panamá–Colón circula hoje: só achei a Wikipedia, com horário de 2018. O roteiro de 2 dias depende dele; vale somar "confirme com a ferrovia". Toque de recolher: em maio de 2026 havia em San Miguelito e David, segundo a Prensa Latina; não achei nada atual sobre Colón, por isso não entrou.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/panama.html (19/08/2026); https://www.gov.uk/foreign-travel-advice/panama (16/12/2026); https://travelhealthpro.org.uk/country/174/panama (sem data) (malária); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/174/panama (sem data); https://gov.uk/foreign-travel-advice/panama/entry-requirements; https://www.tourismpanama.com/plan-your-vacation/travel-requirements (sem data); https://travel.state.gov/en/international-travel/travel-advisories/panama.html (19/08/2026); https://entrybrief.com/br-passport/pa/ (guia comercial, 2026; sem visto até 90 dias), lida em 24/12/2026 / https://visitcanaldepanama.com/en/miraflores-visitor-center (sem data); https://pancanal.com/canal-de-panama-avanza-con-modernizacion-del-centro-de-visitantes-de-miraflores-para-mejorar-experiencia-turistica/ (31/12/2025), lida em 24/12/2026

### saint-barthelemy (Saint-Barthélemy, França)
- Troca 1 (GRAVE): febre amarela, passaporte e conexão
- Troca 2 (leve): avisos oficiais, hospital e mergulho
- **Sem confirmar, segundo a outra conta:** visto de brasileiro para os territórios franceses do Caribe: não achei a lista oficial aberta; o texto manda confirmar. Câmara hiperbárica mais próxima.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/saint-barthelemy.html (20/08/2026); https://www.gov.uk/foreign-travel-advice/st-martin-and-st-barthelemy (10/12/2025); https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (sem data); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/205/st-barthlemy (sem data); https://www.gov.uk/foreign-travel-advice/st-martin-and-st-barthelemy/entry-requirements; https://travelhealthpro.org.uk/country/44/bonaire-caribbean-islands-netherlands (Sint Maarten, sem data); entry.sx: conferido na releitura de sint-maarten; 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### saint-helena-island (Santa Helena, território britânico)
- Troca 1 (GRAVE): febre amarela na conexão
- Troca 2 (leve): visto, passaporte e pagamento
- Troca 3 (leve): mergulho sem câmara hiperbárica
- Troca 4 (leve): escada, telefone e aviso oficial
- **Sem confirmar, segundo a outra conta:** número da ambulância: a página britânica dá 999, e a nossa ficha de emergência dá 911 para Santa Helena, com fonte do governo local; por isso o texto traz os dois. Não achei notícia de voo suspenso em dezembro de 2026, mas também não achei boletim de hoje.
- **Fontes das trocas (com data):** https://atta.travel/resource/st-helena-travel-advisory-update-st-helena-entry-requirement-change.html (30/01/2026); https://southafrica.net/gl/en/travel/article/yellow-fever-vaccination-requirements-for-south-africa-everything-you-need-to-know (turismo oficial, sem data); https://travelhealthpro.org.uk/country/201/south-africa (cópia de 23/12/2026). Lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/st-helena-ascension-and-tristan-da-cunha/entry-requirements (cópia de 19/12/2026); https://sthelenaairport.com/st-helena/arriving/immigration-requirements/ (sem data); https://www.sainthelena.gov.sh/wp-content/uploads/2024/06/Final-Immigration-Policy-240613.pdf (13/06/2024, anexo 3). Lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/st-helena-ascension-and-tristan-da-cunha/health (cópia de 23/12/2026); https://dan.org/health-medicine/health-resource/health-safety-guidelines/guidelines-for-flying-after-diving/ (DAN, sem data). Lida em 24/12/2026 / https://www.sainthelena.gov.sh/?p=88273 (16/06/2026); https://www.gov.uk/foreign-travel-advice/st-helena-ascension-and-tristan-da-cunha (10/09/2026); 999 e 911: paises-2.json. Conselho de saúde: redação da WAS. Lida em 24/12/2026

### tintamarre (Saint-Martin, França)
- Troca 1 (GRAVE): febre amarela e formulário de Sint Maarten
- Troca 2 (leve): mar e socorro
- Troca 3 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** corrente e ondas em Tintamarre: a ficha da reserva não fala; visto de brasileiro no lado francês; valor atual da taxa por passageiro.
- **Fontes das trocas (com data):** https://reservenaturelle-saint-martin.com/sites/default/files/fiches-pdf/site-tintamare.pdf (ilha sem moradores, falésias; sem data). O resto é precaução geral de mar, sem fonte própria, lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/french-saint-martin.html (14/08/2026); https://www.gov.uk/foreign-travel-advice/st-martin-and-st-barthelemy (10/12/2025); telefones: v1/emergencia/paises-2.json e releitura de sint-maarten, lida em 24/12/2026 / https://travelhealthpro.org.uk/country/44/bonaire-caribbean-islands-netherlands (Sint Maarten, sem data); entry.sx: conferido na releitura de sint-maarten; https://travelhealthpro.org.uk/country/209/st-martin (sem data); https://www.gov.uk/foreign-travel-advice/st-martin-and-st-barthelemy/entry-requirements (lado francês: 3 meses de passaporte); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### tortuguero-national-park (Costa Rica)
- Troca 1 (GRAVE): febre amarela para quem chega do Brasil
- Troca 2 (leve): avisos oficiais e malária
- **Sem confirmar, segundo a outra conta:** preço de US$ 15 e o da observação da desova: a página oficial não mostra valores; o texto já manda confirmar. Horários dos barcos de La Pavona hoje.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/costa-rica.html (02/04/2026); https://www.gov.uk/foreign-travel-advice/costa-rica (19/05/2026); telefones: v1/emergencia/paises-2.json; https://travelhealthpro.org.uk/country/58/costa-rica (sem data) (malária), lida em 24/12/2026 / https://travelhealthpro.org.uk/country/58/costa-rica (sem data); https://www.gov.uk/foreign-travel-advice/costa-rica/entry-requirements; https://www4.mundodosvistos.com.br/visto/costa-rica/turismo/ (agência de vistos, sem data; brasileiro sem visto até 90 dias, vacina 10 dias antes); 10 dias: https://www.bahamas.com/entry-requirements (regra geral do certificado), lida em 24/12/2026

### vallee-de-mai-nature-reserve (Seicheles)
- Troca 1 (GRAVE): entrada nas Seicheles
- Troca 2 (leve): preço, horário e dias fechados
- Troca 3 (leve): avisos oficiais e saúde
- **Sem confirmar, segundo a outra conta:** valor da autorização de viagem: os EUA dizem 10,90 euros; não pus no texto porque a página britânica não dá valor. Desde outubro de 2026 há barreira para quem esteve na República Democrática do Congo nos 21 dias anteriores.
- **Fontes das trocas (com data):** https://sif.sc/vdm (site oficial; cópia de 23/12/2026). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/seychelles.html (09/12/2025); https://www.gov.uk/foreign-travel-advice/seychelles (23/10/2026); https://travelhealthpro.org.uk/country/194/seychelles (29/06/2026); telefones: paises-2.json. Lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/seychelles/entry-requirements (cópia de 23/12/2026); https://travel.state.gov/en/international-travel/travel-advisories/seychelles.html (menores de 60 anos; mais de 12 h); https://travelhealthpro.org.uk/country/194/seychelles (atualização de maio de 2025). Lida em 24/12/2026

### waitomo-caves (Nova Zelândia)
- Troca 1 (GRAVE): entrada na Nova Zelândia e aviso oficial (bloco comum)
- Troca 2 (leve): quem não pode fazer o rafting
- **Ajustado depois das trocas (pt):**
  - Antes: Dia 2: Te Anga Road, com a ponte natural de Mangapohue, a caverna de Piripiri e a cachoeira de Marokopa. → Dia 2: Te Anga Road, com a ponte natural de Mangapohue, a caverna de Piripiri e a cachoeira de Marokopa. Confirme antes no DOC se a trilha da ponte reabriu.
  - Antes: A chuva comum não atrapalha; só cheias longas podem suspender o passeio de barco. → Depois de chuva forte, confirme antes de sair: a cheia pode suspender o passeio de barco. Em 25 de dezembro, confirme: a Aranui pode fechar.
  - Antes: Um arco duplo de calcário sobre um riacho, 26 km a oeste de Waitomo. → Um arco duplo de calcário sobre um riacho, 26 km a oeste de Waitomo. A trilha fechou em outubro de 2022, com risco de queda de pedras, e não achamos aviso de reabertura: confirme no Departamento de Conservação (DOC).
- **Sem confirmar, segundo a outra conta:** Ruakuri: a página da empresa diz 1h30 e o guia diz 2 horas. A Aranui fecha em 25 de dezembro, segundo newzealand.com, e o guia diz que as três abrem todos os dias. A trilha da ponte natural de Mangapohue fechou em 2022 por erosão, e não achei aviso de reabertura nem de fechamento atual: conferir no DOC antes de recomendar. A frase sobre chuva comum não atrapalhar não tem fonte oficial aberta.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/new-zealand.html (29/04/2026); https://www.gov.uk/foreign-travel-advice/new-zealand (19/03/2026); https://immigration.govt.nz/visit/what-you-need-to-visit-new-zealand/visa-waiver-countries-and-territories/ (sem data; Brasil na lista); https://www.mbie.govt.nz/immigration-and-tourism/tourism/tourism-funding/international-visitor-conservation-and-tourism-levy/information-for-visitors (2026); 111: paises-2.json. Lida em 24/12/2026 / https://waitomo.com/black-water-rafting (site oficial da empresa, sem data). A pergunta sobre o rio é redação da WAS. Lida em 24/12/2026

### zhangjiajie-national-forest-park (China)
- Troca 1 (GRAVE): entrada na China
- Troca 2 (leve): teleférico de Tianmen parado
- Troca 3 (leve): gelo no parque
- Troca 4 (leve): avisos oficiais
- **Ajustado depois das trocas (pt):**
  - Antes: O Portal do Céu, o teleférico longo e a estrada das 99 curvas, junto da cidade. → O Portal do Céu, o teleférico longo (parado para reforma) e a estrada das 99 curvas, junto da cidade.
- **Sem confirmar, segundo a outra conta:** estado do parque hoje: não achei aviso oficial em chinês. Outro site dá 236 yuans e diz que é preciso reservar horário de entrada pela internet; o guia já manda confirmar o preço. Autoridades fecharam parques em Changsha a partir de 15/12/2026, na mesma província, mas a notícia não cita Zhangjiajie. A ponte de vidro pode fechar com neve (guia de viagem).
- **Fontes das trocas (com data):** https://chinafortravelers.com/guides/zhangjiajie-national-park/ (guia de viagem, 05/12/2026). Lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/china.html (19/10/2026) e https://www.gov.uk/foreign-travel-advice/china (02/12/2026); telefones: paises-2.json. Lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/china/entry-requirements (sem data; cópia de 23/12/2026: certificado exigido de quem vem de país com risco); https://www.brasildefato.com.br/2026/12/01/china-estende-ate-2028-isencao-de-visto-para-o-brasil-e-mais-48-paises/ (01/12/2026, vista só no resultado da busca) e lista de países já conferida em conta2/e286.py. Lida em 24/12/2026 / https://www.zhangjiajieguide.com/travel-notices/ (agência, outubro de 2026) e https://www.chinadiscovery.com/hunan/zhangjiajie/tianmen-mountain/visiting-routes.html (agência; cópia de 23/12/2026). Lida em 24/12/2026

### alaska (Estados Unidos)
- Troca 1 (leve): água gelada, congelamento e hipotermia
- Troca 2 (leve): deslizamento e onda nos fiordes; cheia em Juneau
- Troca 3 (leve): avisos oficiais e entrada
- **Sem confirmar, segundo a outra conta:** estado da Dalton Highway no inverno: o guia não sugere ir de carro nessa época; preços de balsa em 2027 (calendário ainda era rascunho em 30/11/2026, ver aleutian-islands).
- **Fontes das trocas (com data):** https://weather.gov/safety/coldwater (sem data na leitura); https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / https://www.dggs.alaska.gov/hazards/barry-arm-landslide.html, 04/12/2026; https://www.weather.gov/afc/LandslideTsunamiRisk; https://www.usgs.gov/programs/landslide-hazards/science/2025-tracy-arm-landslide-generated-tsunami e https://juneau.org/newsroom-item/2026-juneau-glof-unified-command-responds-to-imminent-glacial-outburst (títulos na busca), lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa (20/11/2026) e as fontes de cost e safe em e292.py, conferidas hoje; mesmo texto de aleutian-islands, lida em 24/12/2026

### antarctic-peninsula (Antártida)
- Troca 1 (leve): distância dos lobos-marinhos
- Troca 2 (leve): gripe aviária, regra de 2026-27
- Troca 3 (leve): aviso oficial, água gelada e hantavírus
- Troca 4 (leve): seguro de saúde na Argentina
- **Sem confirmar, segundo a outra conta:** se a Argentina cobra mesmo o seguro na fronteira: o Reino Unido não cita a exigência, por isso o texto manda confirmar; preço da G Adventures (não reaberto); "não toque em animal doente ou morto" é cautela da WAS, a parte lida do protocolo fala em sentar, deitar e pousar equipamento; alerta vulcânico atual da Ilha Deception: não achei boletim aberto, o navio decide.
- **Fontes das trocas (com data):** decreto argentino 366/2025, por https://www.rionegro.com.ar/?p=4158591, 05/06/2025 (imprensa; a página do governo não foi achada), lida em 24/12/2026 / https://media.gadventures.com/media-server/dynamic/admin/flatpages/ATCM_Visitor_Guidelines_Resolution_4_2025.en.pdf (Tratado da Antártida, Resolução 4, 2025), lida em 24/12/2026 / https://media.gadventures.com/media-server/dynamic/admin/flatpages/iaato_202627_avian_influenza_protocols_letterhead.pdf (protocolo da IAATO, temporada 2026-27), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/antarctica.html, 23/09/2025; https://www.gov.uk/foreign-travel-advice/antarctica-british-antarctic-territory, 10/04/2025, válida em 20/12/2026; https://weather.gov/safety/coldwater (sem data na leitura); https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON599, 04/05/2026; https://www.ctvnews.ca/health/article/who-says-cruise-ship-linked-hantavirus-outbreak-over/, 02/07/2026, lida em 24/12/2026

### blue-grotto-capri (Itália)
- Troca 1 (leve): horário novo e inverno
- Troca 2 (leve): entrada na Itália (bloco comum)
- Troca 3 (leve): avisos oficiais (bloco comum)
- **Sem confirmar, segundo a outra conta:** preço do barquinho: o regulamento de agosto diz 12 euros e o capri.com diz 13; a diferença é pequena e o guia já manda confirmar. Horário oficial: duas páginas do mesmo Ministério não batem; vale perguntar pelo telefone +39 081 236 1558. Ferimento de 2011 no pescoço: não procurei fonte.
- **Fontes das trocas (com data):** bloco comum de mount-etna.md (troca 10): https://travel.state.gov/en/international-travel/travel-advisories/italy.html (10/09/2026) e https://www.gov.uk/foreign-travel-advice/italy (18/12/2026); telefones: paises-2.json. As duas páginas foram abertas hoje na releitura do Etna, não de novo aqui. Lida em 24/12/2026 / bloco comum de mount-etna.md (troca 9), com o texto Schengen de conta2/e295.py; não reaberta aqui. Lida em 24/12/2026 / https://museicapri.cultura.gov.it/wp-content/uploads/2026/08/Regolamento-di-visita.pdf (regulamento dos museus de Capri, agosto de 2026) e https://www.capri.com/en/s/la-grotta-azzurra (guia de viagem, sem data). A página do Ministério, de 14/12/2026, ainda mostra o horário antigo; usei o regulamento, que coincide com o capri.com. Lida em 24/12/2026

### cabo-polonio (Uruguai)
- Troca 1 (leve): mar: só com salva-vidas
- Troca 2 (leve): travessia desde Valizas: arroio e orientação
- Troca 3 (leve): preços e regras do transporte
- Troca 4 (leve): avisos oficiais
- **Sem confirmar, segundo a outra conta:** se há salva-vidas em Cabo Polonio nesta temporada e em que praia (o texto novo manda ficar fora da água sem eles); se há barqueiro no arroio Valizas hoje; posto de saúde na vila.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/uruguay.html (28/07/2026); https://www.gov.uk/foreign-travel-advice/uruguay (10/12/2025); https://travelhealthpro.org.uk/countries/uruguay (sem data); telefones: v1/emergencia/paises-2.json, lida em 24/12/2026 / https://turismorocha.gub.uy/en/schedules-cabo-polonio-uruguay (página diz "07/04/2026": pode ser 7 de abril ou 4 de julho), lida em 24/12/2026 / https://www.infocasas.com.uy/blog/?p=1330 (guia local, 08/08/2017), lida em 24/12/2026 / https://www.montevideo.com.uy/Tiempo-libre/-Que-significa-la-bandera-amarilla-roja-que-se-ve-esta-temporada-en-playas-de-Rocha--uc877012 (17/01/2024), lida em 24/12/2026

### cape-horn (Chile)
- Troca 1 (leve): duração do cruzeiro
- Troca 2 (leve): preço do cruzeiro
- Troca 3 (leve): taxa portuária
- Troca 4 (leve): o que fecha no inverno
- Troca 5 (leve): água gelada e pedido de socorro
- Troca 6 (leve): aviso oficial do Chile
- **Ajustado depois das trocas (pt):**
  - Antes: ■ temporada de barcos  ·  ■ começo e fim da temporada, com mais vento  ·  ■ inverno, parque fechado → ■ temporada de barcos  ·  ■ começo e fim da temporada, com mais vento  ·  ■ inverno, trilha do farol fechada
- **Sem confirmar, segundo a outra conta:** cruzeiro de 7 noites em 2026-27: a tabela atual só traz rotas de 4 noites; tirar da lista de fontes a página antiga. A legenda do calendário também diz "inverno, parque fechado": pode virar "inverno, trilha do farol fechada". Quem administra o parque: o Chile está passando os parques da CONAF para um novo serviço, sem confirmação da data aqui.
- **Fontes das trocas (com data):** https://eldesconcierto.cl (endereço da troca 4), 29/10/2026; https://weather.gov/safety/coldwater (sem data na leitura), lida em 24/12/2026 / https://eldesconcierto.cl/medio-ambiente/parque-nacional-cabo-hornos-como-llegar-al-area-protegida-mas-austral-del-planeta-y-que-se-puede-ver-n5463538, 29/10/2026, lida em 24/12/2026 / https://mp.australis.com/mp/wp-content/uploads/2025/07/Tarifario_2026-2027_ES.pdf, tabela 2026-27, lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/chile.html, 19/08/2026; https://www.gov.uk/foreign-travel-advice/chile, 03/12/2026; telefones em paises-2.json; mesmo texto dos outros guias do Chile, lida em 24/12/2026

### caves-of-drach (Espanha)
- Troca 1 (leve): Cala Varques no roteiro
- Troca 2 (leve): Cala Varques em O que há por perto
- Troca 3 (leve): regras de entrada (bloco comum da Espanha)
- Troca 4 (leve): avisos oficiais (bloco comum da Espanha)
- **Sem confirmar, segundo a outra conta:** preço: o guia diz 18,50 e 11,50 euros do site oficial em 06/12/2026; Click Mallorca diz 18 e 11. A página oficial de tarifas não abriu; ficou, porque o texto traz data e manda confirmar.
- **Fontes das trocas (com data):** Majorca Daily Bulletin, https://www.majorcadailybulletin.com/news/local/2026/03/19/141015/mallorca-council-limits-access-cala-varques-amid-summer-congestion-concerns.html, 19/03/2026, lida em 24/12/2026 / a mesma da troca 1 / bloco de timanfaya-national-park.md, conferido em 24/12/2026 / bloco de timanfaya-national-park.md: https://travel.state.gov/en/international-travel/travel-advisories/spain.html, 01/08/2026, e https://www.gov.uk/foreign-travel-advice/spain, 18/12/2026

### denali-national-park-and-preserve (Alasca, Estados Unidos)
- Troca 1 (leve): centro Eielson fechado e data dos ônibus
- Troca 2 (leve): reservas já abertas
- Troca 3 (leve): passe anual do Denali é só para quem mora nos EUA
- Troca 4 (leve): hipotermia e congelamento
- Troca 5 (leve): mal de altitude e mortes de 2026
- Troca 6 (leve): avisos oficiais e entrada
- **Sem confirmar, segundo a outra conta:** taxa extra de US$ 100 no Denali: a página de taxas não a cita, e o parque não está na lista de 11; data exata da abertura até Kantishna e de Wonder Lake em 2027 (a página dá 8 de junho como regra geral, sem ano).
- **Fontes das trocas (com data):** https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / https://home.nps.gov/dena/planyourvisit/fees.htm, 03/11/2026, lida em 24/12/2026 / https://www.gov.uk/foreign-travel-advice/usa (20/11/2026) e as fontes de cost e safe em e292.py, conferidas hoje; mesmo texto de aleutian-islands, lida em 24/12/2026 / https://www.nps.gov/dena/blogs/2026-season-wrap-up.htm (números preliminares de 2026) e https://home.nps.gov/dena/planyourvisit/mountainfaqs.htm, 09/10/2026; sinais: CDC, Yellow Book, como em vinson-massif, lida em 24/12/2026 / https://www.nps.gov/dena/planyourvisit/conditions.htm, 18/11/2026, lida em 24/12/2026

### denman-glacier (Antártida)
- Troca 1 (leve): aviso oficial
- **Ajustado depois das trocas (pt):**
  - Antes: Siga as regras de biossegurança contra a gripe aviária, que chegou à fauna da região. → Siga as regras de biossegurança contra a gripe aviária, que chegou à fauna da Antártida.
- **Sem confirmar, segundo a outra conta:** gripe aviária "na fauna da região": não achei confirmação para a costa da Denman; trocar "da região" por "da Antártida" seria mais seguro. Medidas do cânion e do recuo não foram reabertas.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/antarctica.html, 23/09/2025; https://www.gov.uk/foreign-travel-advice/antarctica-british-antarctic-territory, 10/04/2025, válida em 20/12/2026, lida em 24/12/2026

### drake-passage (Antártida)
- Troca 1 (leve): aviso oficial e hantavírus
- **Sem confirmar, segundo a outra conta:** preços da temporada 2026-27 (não reabertos, têm data no texto); seguro de saúde na Argentina: ver a troca 4 de antarctic-peninsula.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/antarctica.html, 23/09/2025; https://www.gov.uk/foreign-travel-advice/antarctica-british-antarctic-territory, 10/04/2025, válida em 20/12/2026; https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON599, 04/05/2026; https://www.ctvnews.ca/health/article/who-says-cruise-ship-linked-hantavirus-outbreak-over/, 02/07/2026, lida em 24/12/2026

### eisriesenwelt (Áustria)
- Troca 1 (leve): fechada agora; datas de 2027
- Troca 2 (leve): não subir fora da temporada
- Troca 3 (leve): regras de entrada
- Troca 4 (leve): aviso oficial e resgate
- **Ajustado depois das trocas (pt):**
  - Antes: A caverna abre de 1º de maio ao fim de outubro. → A caverna abre de 1º de maio a 1º de novembro em 2027.
- **Sem confirmar, segundo a outra conta:** queda de pedra no acesso: a página oficial aberta não fala; o guia não afirma nada.
- **Fontes das trocas (com data):** Eisriesenwelt, https://www.eisriesenwelt.at/en/plan-your-visit/all-at-a-glance, temporada 2027 e faixa de caverna fechada, lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/austria.html, 21/08/2026; https://www.gov.uk/foreign-travel-advice/austria/safety-and-security, 18/12/2026. Lidas em 24/12/2026; 140: paises-2.json / redação da WAS, a partir do perigo de neve e avalanche já dito no guia; https://travel.state.gov/en/international-travel/travel-advisories/austria.html (avalanche de novembro a abril), lida em 24/12/2026 / texto Schengen, EES e ETIAS já conferido em timanfaya-national-park.md e e300.py (https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/, 21/12/2026, não reaberta)

### frasassi-caves (Itália)
- Troca 1 (leve): horário de inverno
- Troca 2 (leve): entrada na Itália (bloco comum)
- Troca 3 (leve): avisos oficiais (bloco comum)
- **Sem confirmar, segundo a outra conta:** o aviso para quem tem problema cardíaco e o limite para cadeira de rodas não estão na página oficial de horários; são prudentes e podem ficar. O santuário e os museus também fecham em janeiro (museus de 10 a 30).
- **Fontes das trocas (com data):** bloco comum de mount-etna.md (troca 10): https://travel.state.gov/en/international-travel/travel-advisories/italy.html (10/09/2026) e https://www.gov.uk/foreign-travel-advice/italy (18/12/2026); telefones: paises-2.json. As duas páginas foram abertas hoje na releitura do Etna, não de novo aqui. Lida em 24/12/2026 / bloco comum de mount-etna.md (troca 9), com o texto Schengen de conta2/e295.py; não reaberta aqui. Lida em 24/12/2026 / https://www.frasassi.com/orari-costi.aspx (site oficial, sem data; cópia de 23/12/2026). Lida em 24/12/2026

### los-glaciares-national-park (Argentina)
- Troca 1 (leve): acampamentos pagos e com reserva
- Troca 2 (leve): sinais de hipotermia
- Troca 3 (leve): fogo pode fechar trilhas
- Troca 4 (leve): seguro de saúde
- Troca 5 (leve): aviso oficial com nível, motivo e data
- **Sem confirmar, segundo a outra conta:** casos de hantavírus em Santa Cruz: não achei dado oficial aberto; o texto novo não afirma nada sobre a província. A regra da APN sobre o registro de trekking não foi reaberta hoje. Não achei fechamento de trilha em dezembro de 2026, mas também não abri uma página oficial de alertas.
- **Fontes das trocas (com data):** CDC, https://cdc.gov/winter-weather/prevention/index.html, revisada em 25/08/2026, lida em 24/12/2026 / Chancelaria argentina, https://esuec.cancilleria.gob.ar/en/node/80608; https://www.rionegro.com.ar/?p=4158591. Já conferidas em valdes-peninsula.md, não reabertas aqui / https://amigospnlosglaciares.org/campamentos/, sem data na leitura; reabertura em 09/10/2026: https://www.chetoba.com.ar/el-chalten-reabre-senderos-prevencion-incendios-trekking-patagonia. Lidas em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/argentina.html, 10/07/2026; https://www.gov.uk/foreign-travel-advice/argentina, 07/05/2026 (as duas conferidas em valdes-peninsula.md, 24/12/2026); telefones: paises-2.json / https://www.chetoba.com.ar/el-chalten-reabre-senderos-prevencion-incendios-trekking-patagonia, 09/10/2026, lida em 24/12/2026

### milford-track (Nova Zelândia)
- Troca 1 (leve): avalanche até dezembro
- Troca 2 (leve): enchente e tempestades de dezembro
- Troca 3 (leve): subida extra ao passo
- Troca 4 (leve): aviso oficial (bloco comum da Nova Zelândia)
- **Sem confirmar, segundo a outra conta:** se há aviso de fechamento novo no Natal: a página da trilha é uma cópia de 23/12/2026. O DOC não recomenda a trilha para menores de 10 anos; pode entrar no guia se houver espaço. O DOC cita também o nome maori do passo, Omanui.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/new-zealand.html (29/04/2026); https://www.gov.uk/foreign-travel-advice/new-zealand (19/03/2026); https://immigration.govt.nz/visit/what-you-need-to-visit-new-zealand/visa-waiver-countries-and-territories/ (sem data; Brasil na lista); https://www.mbie.govt.nz/immigration-and-tourism/tourism/tourism-funding/international-visitor-conservation-and-tourism-levy/information-for-visitors (2026); 111: paises-2.json. Lida em 24/12/2026 / https://www.doc.govt.nz/news/media-releases/2026-media-releases/effort-to-reopen-tracks-makes-great-progress/ (21/12/2026) e https://www.doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/things-to-do/tracks/milford-track/ (cópia de 23/12/2026). Lida em 24/12/2026 / https://www.doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/things-to-do/tracks/milford-track/ (17,5 km, cerca de 6 h no dia 2). O conselho de falar com o guarda é redação da WAS. Lida em 24/12/2026 / https://www.doc.govt.nz/parks-and-recreation/places-to-go/fiordland/places/fiordland-national-park/things-to-do/tracks/milford-track/ (cópia de 23/12/2026). Não parar nos trechos com placa: regra comum de avalanche, redação da WAS. Lida em 24/12/2026

### northeast-greenland-national-park (Groenlândia)
- Troca 1 (leve): entrada de brasileiros
- Troca 2 (leve): hipotermia e congelamento
- Troca 3 (leve): aviso oficial e telefones
- **Sem confirmar, segundo a outra conta:** preços de cruzeiro (não reabertos, têm data no texto); regras de licença para 2027: não achei página nova, o texto já manda ao site do governo; ao sul de 78°, o seguro de evacuação citado é de US$ 39 mil (Explorersweb, sem data).
- **Fontes das trocas (com data):** https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / https://nyidanmark.dk/en-GB/You-want-to-apply/Short-stay-visa/Visa-to-the-Faroe-Island-or-Greenland e https://visitgreenland.com/plan-your-trip/visa/ (o Brasil está na lista), sem data na leitura, lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/greenland.html, 23/11/2026; https://www.gov.uk/foreign-travel-advice/denmark, 01/12/2026; telefone em paises-2.json e na licença KNNO D-26-03 (zackenberg.dk), lida em 24/12/2026

### port-lockroy (Antártida)
- Troca 1 (leve): quantos desembarcam
- Troca 2 (leve): distância dos animais
- Troca 3 (leve): água gelada, gripe aviária, obras e aviso oficial
- **Sem confirmar, segundo a outra conta:** "604 ovos e 876 filhotes": é o que o UKAHT publica, mas há mais filhotes que ovos; sugiro tirar os dois números ou dizer que são do UKAHT. Datas exatas da temporada 2026-27: a página do UKAHT não dá.
- **Fontes das trocas (com data):** https://media.gadventures.com/media-server/dynamic/admin/flatpages/ATCM_Visitor_Guidelines_Resolution_4_2025.en.pdf (Tratado da Antártida, Resolução 4, 2025), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/antarctica.html, 23/09/2025; https://www.gov.uk/foreign-travel-advice/antarctica-british-antarctic-territory, 10/04/2025, válida em 20/12/2026; https://media.gadventures.com/media-server/dynamic/admin/flatpages/iaato_202627_avian_influenza_protocols_letterhead.pdf (protocolo da IAATO, temporada 2026-27); https://weather.gov/safety/coldwater (sem data na leitura); https://ukaht.org/places/port-lockroy/ (sem data na leitura), lida em 24/12/2026 / https://ukaht.org/latest-news/port-lockroy-2026-vital-statistics/, temporada 2025-26, lida em 24/12/2026

### postojna-cave (Eslovênia)
- Troca 1 (leve): regras de entrada (bloco comum da Eslovênia)
- Troca 2 (leve): aviso oficial (bloco comum da Eslovênia)
- **Sem confirmar, segundo a outra conta:** horários das 10h, 12h e 15h no inverno e datas do presépio de 2026: a tabela do site abriu vazia; o texto já diz que são de referência e manda confirmar.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/slovenia.html, 15/05/2026; https://www.gov.uk/foreign-travel-advice/slovenia, 01/12/2026. Lidas em 24/12/2026 / texto Schengen, EES e ETIAS já conferido em timanfaya-national-park.md e e300.py (https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/, 21/12/2026, não reaberta); registro na polícia: https://www.gov.uk/foreign-travel-advice/slovenia/entry-requirements, lida em 24/12/2026

### sarek-national-park (Suécia)
- Troca 1 (leve): ponte e telefone de Skárjá, queda no rio
- Troca 2 (leve): avalanche no esqui
- Troca 3 (leve): aviso oficial
- **Sem confirmar, segundo a outra conta:** se a previsão de avalanche cobre Sarek: não achei a lista de áreas, e o texto diz a dúvida. Horários de barco e ônibus de 2027: ainda não saíram, o texto traz os de 2026 com data. Se o telefone de Skárjá funciona no inverno: perguntar à Laponiatjuottjudus. A abertura do guia diz "nem pontes": pode ficar, com a exceção explicada na segurança.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/sweden.html, 18/05/2026; https://www.gov.uk/foreign-travel-advice/sweden, 18/12/2026, lida em 24/12/2026 / https://www.naturkartan.se/en/norrbottens-lan/skarjabron e https://www.naturkartan.se/en/norrbottens-lan/vindskydd-laponia-skarja (governo do condado), sem data na leitura; https://cdc.gov/winter-weather/prevention/index.html, 25/08/2026, lida em 24/12/2026 / serviço sueco de previsão de avalanche (Naturvårdsverket), https://prod-lavin.naturvardsverket.se/en/area-overview/abiskoriksgransfjallen, sem data na leitura, lida em 24/12/2026

### skocjan-caves (Eslovênia)
- Troca 1 (leve): regras de entrada (bloco comum da Eslovênia)
- Troca 2 (leve): aviso oficial (bloco comum da Eslovênia)
- **Sem confirmar, segundo a outra conta:** elevador inclinado: a página aberta não cita se funciona hoje; o guia já dá a opção a pé. Nível do rio Reka hoje: não achei aviso.
- **Fontes das trocas (com data):** https://travel.state.gov/en/international-travel/travel-advisories/slovenia.html, 15/05/2026; https://www.gov.uk/foreign-travel-advice/slovenia, 01/12/2026. Lidas em 24/12/2026 / texto Schengen, EES e ETIAS já conferido em timanfaya-national-park.md e e300.py (https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/, 21/12/2026, não reaberta); registro na polícia: https://www.gov.uk/foreign-travel-advice/slovenia/entry-requirements, lida em 24/12/2026

### ushuaia (Argentina)
- Troca 1 (leve): glaciar e caverna de gelo só com guia
- Troca 2 (leve): sinais de hipotermia
- Troca 3 (leve): preço do parque nacional
- Troca 4 (leve): seguro de saúde
- Troca 5 (leve): aviso oficial e hantavírus
- **Sem confirmar, segundo a outra conta:** telefone direto da Comisión de Auxilio: não achei, por isso fica o 911. Preço de cruzeiro à Antártida e datas dos pinguins: não reconferi. Um resgate na Laguna de los Témpanos em 23/12/2026 saiu na imprensa local, mas a página não abriu.
- **Fontes das trocas (com data):** APN, https://www.argentina.gob.ar/parquesnacionales/tarifas, modificada em 11/11/2026, lida em 24/12/2026 / CDC, https://cdc.gov/winter-weather/prevention/index.html, revisada em 25/08/2026, lida em 24/12/2026 / Chancelaria argentina, https://esuec.cancilleria.gob.ar/en/node/80608; https://www.rionegro.com.ar/?p=4158591. Já conferidas em valdes-peninsula.md, não reabertas aqui / La Nación, https://www.lanacion.com.ar/sociedad/los-trekking-mas-riesgosos-de-ushuaia-y-que-tener-en-cuenta-antes-de-salir-a-la-montana-nid14062026/, 14/06/2026; https://19640noticias.com/contenido/105510/15-senderos-tierra-del-fuego-vacaciones-verano-trekking, 07/12/2026. Lidas em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/argentina.html, 10/07/2026; https://www.gov.uk/foreign-travel-advice/argentina, 07/05/2026 (as duas conferidas em valdes-peninsula.md, 24/12/2026); telefones: paises-2.json; surto: https://www.noticiasdelacalle.com.ar/noticias/2026/07/02/179404-la-oms-dio-por-finalizado-el-brote-de-hantavirus-que-comenzo-en-un-crucero, 02/07/2026, lida em 24/12/2026

### vernadsky-station (Antártida)
- Troca 1 (leve): distância dos animais
- Troca 2 (leve): água gelada, gripe aviária e aviso oficial
- **Sem confirmar, segundo a outra conta:** se a base recebe visitas em 2026-27: a página de turismo não tem data; o texto já pede aviso prévio e confirmação com o operador.
- **Fontes das trocas (com data):** https://media.gadventures.com/media-server/dynamic/admin/flatpages/ATCM_Visitor_Guidelines_Resolution_4_2025.en.pdf (Tratado da Antártida, Resolução 4, 2025), lida em 24/12/2026 / https://travel.state.gov/en/international-travel/travel-advisories/antarctica.html, 23/09/2025; https://www.gov.uk/foreign-travel-advice/antarctica-british-antarctic-territory, 10/04/2025, válida em 20/12/2026; https://media.gadventures.com/media-server/dynamic/admin/flatpages/iaato_202627_avian_influenza_protocols_letterhead.pdf (protocolo da IAATO, temporada 2026-27); https://weather.gov/safety/coldwater (sem data na leitura), lida em 24/12/2026
