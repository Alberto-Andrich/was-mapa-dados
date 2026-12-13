# Neste dia na aventura: +108 fatos (13/12, Alberto 18h02)

- Entraram 108 dos 113 candidatos de `backup-webflow/neste-dia-cobertura-2026-12-13.md`: 52 pesquisados (status ok/verificado) + 56 atalhos da Linha do tempo. Ficaram fora os 5 marcados "conferir" (Callahan 05/02, Tschiffely 23/04, Pedra de Roseta 15/07, morte de J. Piccard 01/11, Slocum 14/11).
- Textos em PT/EN/ES em `v1/neste-dia/neste-dia-dados.json` e FR em `v1/neste-dia/neste-dia-fr.json` (chave FNV-1a do texto PT). Fonte dos 52: `ferramentas/neste-dia/novos-2026-12-13.json`.
- 18h25: por ordem do Alberto (fato sem imagem ou sem contexto não entra), os 108 novos e 21 antigos sem foto saíram: ficam 759. Lista: PENDENTES-SEM-FOTO.md.
- Os sites leem os dados pelo Worker (WAS_ND_DADOS), sem mudar nenhuma página.

## Como desfazer
Copiar `neste-dia-dados.json` e `neste-dia-fr.json` desta pasta de volta para `v1/neste-dia/`, commit e push.

## Lote 1 (13/12, ~19h): +34 fatos com foto e texto completo (760 → 794)
- Os 14 dias fracos (28/06 e 23/11 sem fato; 01/01, 23/01, 30/01, 20/02, 03/03, 26/03, 23/04, 17/06, 07/07, 10/07, 15/08 e 31/12 com 1) agora têm 3 fatos cada.
- Voltaram com foto 17 dos 21 antigos (faltam Erden Eruç 10/07/2007, Jacques Mayol 23/11/1976, MS Explorer 23/11/2007, Tori Murden 03/12/1999: sem foto livre boa) e 5 dos pesquisados (Weddell, Gago Coutinho, Tham Luang, Poon Lim, Ellsworth; textos de Weddell, Tham Luang, Poon Lim e Ellsworth reescritos com contexto).
- 12 novos: Ceres 1801, Pioneer 10 2003, Cook a 71°10′ S 1774, Apollo 9 1969, Explorer 3 1958, morte de Hamelin 1839, naufrágio do Norge 1904, Solar Impulse 2010, Vale da Morte 56,7 °C 1913, Nansen na Groenlândia 1888, Tu-144 1968, rinoceronte-de-sumatra Iman 2019.
- Todas as fotos conferidas no Commons (existem, licença livre). FR no neste-dia-fr.json.
- Como desfazer: copiar `antes-lote1-dados.json` e `antes-lote1-fr.json` desta pasta para `v1/neste-dia/neste-dia-dados.json` e `neste-dia-fr.json`; commit e push.
- 13/12 18h55: datas conferidas em fonte: Nansen inicia a travessia da Groenlândia em 15/08/1888 (RSGS, Spectator 1891); Solar Impulse decola para o primeiro voo noturno em 07/07/2010 (swissinfo, AFP).

## Lote janeiro (13/12, 18h55): +24 fatos, todos os dias de janeiro com 3 ou mais (794 → 818)
- Regra do Alberto (18h45): cada data e fato conferido em fonte confiável. Fontes por fato:
  - 02/01/1886 Cherry-Garrard nasce: https://www.lindahall.org/about/news/scientist-of-the-day/apsley-cherry-garrard/
  - 03/01/1810 Antoine d'Abbadie nasce em Dublin: https://en.wikipedia.org/wiki/Antoine_Thomson_d%27Abbadie ; https://www.newadvent.org/advent/cathen/01006e.htm
  - 04/01/2004 Spirit pousa em Marte: https://www.nasa.gov/image-article/ten-years-ago-spirit-rover-lands-mars ; https://www.jpl.nasa.gov/news/decade-old-rover-adventure-continues-on-mars-and-earth/
  - 05/01/1779 Zebulon Pike nasce: https://www.lindahall.org/zebulon-pike/ ; nunca chegou ao cume: https://www.earthmagazine.org/article/benchmarks-july-15-1806-zebulon-pike-launches-southwest-expedition/
  - 06/01/1919 Roosevelt morre em Sagamore Hill: https://www.nps.gov/articles/000/theodore-roosevelt-biography.htm ; Rio Teodoro: https://paperspast.natlib.govt.nz/newspapers/CHP19190108.2.52
  - 07/01/1610 Galileu e as luas de Júpiter (Pádua): https://www.nasa.gov/general/415-years-ago-astronomer-galileo-discovers-jupiters-moons ; https://www.jpl.nasa.gov/videos/whats-up-february-2010-galileos-first-telescopic-view-of-jupiter
  - 08/01/1994 Polyakov parte para a Mir (437 dias): https://www.guinnessworldrecords.com/world-records/66119-longest-manned-spaceflight
  - 09/01/1793 Blanchard na Filadélfia: https://www.faa.gov/blog/clearedfortakeoff/first-flight-america ; https://www.thisdayinaviation.com/9-january-1793/ ; carta de Washington: https://founders.archives.gov/documents/Washington/05-11-02-0383
  - 10/01/1970 Belyayev morre: https://spacefacts.de/bios/cosmonauts/english/belyayev_pavel.htm ; https://en.wikipedia.org/wiki/Pavel_Belyayev
  - 11/01/1908 Grand Canyon monumento nacional (818.560 acres): https://www.nps.gov/articles/lee-story-proclamation.htm ; https://www.presidency.ucsb.edu/node/395115
  - 13/01/1888 Fundação da National Geographic Society: https://education.nationalgeographic.org/resource/national-geographic-society-founded
  - 16/01/2021 Primeira escalada de inverno do K2: https://www.thebmc.co.uk/News.aspx?id=9120 ; https://explorersweb.com/?p=45951
  - 17/01/2002 Erupção do Nyiragongo: https://earthobservatory.nasa.gov/images/2111/nyiragongo-volcano-erupts-in-the-congo ; https://www.cambridge.org/core/books/global-volcanic-hazards-and-risk/nyiragongo-democratic-republic-of-congo-january-2002-a-major-eruption-in-the-midst-of-a-complex-humanitarian-emergency/EE7145DB04301FDF97555A1DF86834C4
  - 18/01/1788 HMS Supply chega a Botany Bay: https://adb.anu.edu.au/essay/21 ; https://mhnsw.au/stories/first-fleet-ships/first-fleet-ships/
  - 19/01/1937 Howard Hughes, recorde transcontinental: https://airandspace.si.edu/collection-objects/hughes-h-1-racer/nasm_A19750840000 ; máscara de oxigênio: https://webarchive.library.unt.edu/eot2008/20080916072334/http://centennialofflight.gov/essay/Explorers_Record_Setters_and_Daredevils/Hughes/EX28.htm
  - 20/01/1910 Joy Adamson nasce: https://artsandculture.google.com/story/the-legacy-of-joy-adamson-national-museums-of-kenya/3wVB5WcjjvQfIA ; https://encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/adamson-joy-1910-1980
  - 22/01/1968 Apollo 5: https://www.nasa.gov/mission/apollo-5 ; https://airandspace.si.edu/explore/stories/apollo-missions/apollo-5
  - 24/01/1848 Ouro em Sutter's Mill: https://www.loc.gov/collections/california-first-person-narratives/articles-and-essays/early-california-history/discovery-of-gold/
  - 25/01/1912 Amundsen volta a Framheim: https://en.wikipedia.org/wiki/Framheim ; https://rd.springer.com/chapter/10.1007/978-3-030-02692-9_39 (DÚVIDA: chegaram na manhã de 26/01 pelo relógio local; 25/01 é a data do diário de Amundsen, corrigida pela linha de data. Ficou 25/01.)
  - 26/01/1892 Bessie Coleman nasce: https://blog.sciencemuseum.org.uk/happy-birthday-bessie-coleman/ ; https://www.womenshistory.org/education-resources/biographies/bessie-coleman
  - 27/01/1967 Incêndio da Apollo 1: https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo1info.html
  - 28/01/1858 Edgeworth David nasce: https://adb.anu.edu.au/biography/david-sir-tannatt-william-edgeworth-5894 ; https://lindahall.org/about/news/scientist-of-the-day/edgeworth-david
  - 29/01/1873 Duque dos Abruzos nasce em Madri: https://home.nps.gov/wrst/planyourvisit/first-ascent-of-mount-saint-elias.htm ; https://publications.americanalpineclub.org/articles/12193311300/The-Duke-of-Abruzzi-1873-1933 ; https://rsgs.org/explorer-royale-the-duke-of-abruzzi
  - 31/01/1961 Voo do chimpanzé Ham: https://www.nasa.gov/wp-content/uploads/static/history/SP-4201/ch10-3.htm ; https://www.nasa.gov/image-feature/chimpanzee-ham-with-trainers
- Reaproveitados da lista PENDENTES-SEM-FOTO: Cherry-Garrard, Roosevelt e K2 no inverno (textos reescritos com contexto). Os outros pendentes de janeiro (incêndios de LA 2025, Brumadinho 2019) seguem fora.
- Explorer 3 (26/03/1958): foto de 528 px trocada por Explorer_3_Flight_Recorder.jpg (5472 px, CC BY-SA 4.0).
- Fotos com lugar/grupo em vez de retrato: RETRATOS-PARA-ILUSTRAR.md.
- Todas as 25 fotos conferidas no Commons (existem, licença livre). FR no neste-dia-fr.json. Script: ferramentas/neste-dia/janeiro-2026-12-13.py.
- Como desfazer: copiar `antes-janeiro-dados.json` e `antes-janeiro-fr.json` desta pasta para `v1/neste-dia/neste-dia-dados.json` e `neste-dia-fr.json`; commit e push.

## Lote de fevereiro (13/12, 20h45): +26 fatos, todos os dias de fevereiro com 3 ou mais (818 → 844)
- Dias completados: 02-01, 02-02, 02-04 a 02-13, 02-15 a 02-19, 02-21 a 02-29 (1 fato novo em cada). Fatos existentes não foram alterados.
- Script: ferramentas/neste-dia/fevereiro-2026-12-13.py (mesmo padrão do de janeiro). FR em neste-dia-fr.json.
- Fontes por fato:
  - 01/02/1814 Erupção do Mayon (~1.200 mortos, PHIVOLCS): https://mb.com.ph/2021/02/02/ph-marks-207th-year-since-the-most-deadly-eruption-of-mayon-volcano/ ; https://www.gmanetwork.com/news/scitech/science/367635/phivolcs-marks-200th-anniversary-of-deadly-mayon-eruption-with-disaster-preparedness-planning/story
  - 02/02/1952 Primeira ascensão do Fitz Roy (Terray e Magnone): https://publications.americanalpineclub.org/articles/12196545700 ; Alpine Journal 1952 (AJ58 406-412) ; frase de Terray: https://www.montagna.tv/195025/settantanni-fa-la-vittoria-di-guido-magnone-e-lionel-terray-sul-fitz-roy/
  - 04/02/1902 Lindbergh nasce em Detroit: https://www.thisdayinaviation.com/tag/o215724 ; https://www.historytoday.com/archive/birth-charles-lindbergh
  - 05/02/1974 Mariner 10 passa por Vênus (primeiro estilingue gravitacional entre planetas): legenda NASA/MSFC no Commons (Venus as captured by Mariner 10) ; https://photojournal.jpl.nasa.gov/catalog/PIA23791
  - 06/02/2018 Primeiro voo do Falcon Heavy (propulsores laterais pousam; Tesla com manequim): fotos e legendas oficiais da SpaceX (Flickr, CC0) no Commons ; https://www.nasa.gov (KSC)
  - 07/02/1999 Lançamento da Stardust: legenda KSC (foto de 06/02/1999, lançamento previsto 4:06 p.m.) https://mediaarchive.ksc.nasa.gov/#/Detail/29702 ; https://science.nasa.gov/mission/stardust/
  - 08/02/1974 Skylab 4 desce no Pacífico após 84 dias: https://www.nasa.gov/history/50-years-ago-skylab-4-astronauts-return-from-record-breaking-spaceflight/ ; https://www.nasa.gov/image-article/40-years-ago-this-week/
  - 09/02/2009 Primeira invernal do Makalu (Moro e Urubko): https://explorersweb.com/?p=112024 ; https://thebmc.co.uk/makalu-climbed-in-winter-at-last ; https://publications.americanalpineclub.org/articles/12200907200
  - 10/02/2020 Lançamento da Solar Orbiter (DÚVIDA DE DATA: 23h03 EST de 9/2 = 04h03 UTC de 10/2 = 01h03 de Brasília de 10/2; texto explica): https://science.nasa.gov/blogs/solar-orbiter/2020/02/10/solar-orbiter-embarks-on-ambitious-mission-to-face-the-sun/ ; https://www.esa.int/ESA_Multimedia/Videos/2020/02/Solar_Orbiter_launch_highlights
  - 11/02/2000 STS-99 / SRTM: legendas NASA/JPL no Commons (Shuttle Radar Topographic Mission Illustration; Mount meru topography, PIA03356) ; https://www2.jpl.nasa.gov/srtm/
  - 12/02/1947 Queda do meteorito Sikhote-Alin (10h38, >23 t): https://meteorites.asu.edu/meteorites/sikhote-alin ; https://www.amnh.org/exhibitions/permanent/meteorites/meteorite-impacts/sikhote-alin
  - 13/02/1923 Chuck Yeager nasce em Myra: https://airandspace.si.edu/stories/editorial/record-breaking-chuck-yeager-pilot-right-stuff
  - 15/02/2013 Meteoro de Tcheliabinsk: legendas de testemunhas no Commons (A. Alishevskikh; N. Plekhanov; J. St. John, lago Chebarkul). Detalhe de tamanho/energia ficou fora por não ter sido conferido.
  - 16/02/1834 Ernst Haeckel nasce em Potsdam: https://www.lindahall.org/ernst-haeckel/
  - 17/02/1869 Gago Coutinho nasce em Lisboa; travessia de 1922 e sextante: https://dichp.bnportugal.gov.pt/imagens/gago_coutinho.pdf ; https://cultura.marinha.pt/pt/museumarinha_web/multimedia_web/Paginas/gago-coutinho-150-anos.aspx ; https://www.infopedia.pt/artigos/$gago-coutinho
  - 18/02/2021 Pouso do Perseverance em Jezero: legenda NASA/JPL no Commons (Perseverance Landing Skycrane) ; https://science.nasa.gov/mission/mars-2020-perseverance/
  - 19/02/1986 Módulo central da Mir (DÚVIDA DE DATA: 21h28 UTC de 19/2 = 00h28 de Moscou de 20/2; texto explica): https://www.nasa.gov/history/35-years-ago-launch-of-mir-space-stations-first-module ; https://www.russianspaceweb.com/mir_1986.html
  - 21/02/1918 Morre Incas, último periquito-da-carolina: https://www.smithsonianmag.com/smart-news/the-last-member-of-this-bird-species-died-in-captivity-on-this-day-in-1918-180986054/ ; https://johnjames.audubon.org/node/4306
  - 22/02/1928 Hinkler chega a Darwin (primeiro voo solo Inglaterra–Austrália): https://www.sl.nsw.gov.au/stories/hustling-hinkler ; https://blog.qm.qld.gov.au/2018/02/22/hustling-hinkler ; https://www.rafmuseum.org.uk (British Military Aviation in 1928)
  - 23/02/1987 Supernova 1987A (DÚVIDA DE DATA: luz/neutrinos 23/2; descoberta na noite de 23 para 24, anúncio IAU 24/2; texto explica): https://www.sciencenews.org/article/30-year-anniversary-supernova-1987a ; https://pages.uoregon.edu/soper/StarDeath/sn1987a.html ; https://time.com/archive/6708656/supernova
  - 24/02/1949 Bumper WAC (393 km / "250 milhas", recorde até 1957): legenda NASA GPN-2003-00062 no Commons ; linha do tempo da exploração espacial (Wikipedia, primeiro foguete de dois estágios a combustível líquido)
  - 25/02/1969 Mariner 6 (DÚVIDA DE DATA: 20h29 EST de 24/2 = 01h29 UTC de 25/2 = 22h29 de Brasília de 24/2; texto explica): legenda NASA (Flickr NASA on The Commons) ; https://science.nasa.gov/mission/mariner-6-7/
  - 26/02/2016 Primeira invernal do Nanga Parbat: https://publications.americanalpineclub.org/articles/13201213676 ; https://www.guinnessworldrecords.com/world-records/550478-first-winter-ascent-of-nanga-parbat
  - 27/02/1887 Piotr Nesterov nasce (DÚVIDA DE DATA: 15/2 juliano = 27/2 gregoriano; texto explica); loop em 9/9/1913 (27/8 juliano): https://www.thisdayinaviation.com/tag/nesterovs-loop/ ; https://www.themoscowtimes.com/2013/09/09/today-in-history-sept-9 ; https://weekend.rambler.ru/people/47302371-kapitan-v-27-kto-vpervye-sdelal-mertvuyu-petlyu-na-samolete/
  - 28/02/1967 Primeira invernal do Denali (DÚVIDA DE DATA: NPS e relato da expedição dão 28/2 por volta das 19h; nota rápida do AAJ 1967 dizia 1º/3; texto cita as duas): https://www.nps.gov/dena/learn/news/winter-mountaineering-accents-presentation-in-denali.htm ; https://explorersweb.com/mckinley-1967-triumph-and-tragedy-part-i/ ; https://publications.americanalpineclub.org/articles/12196734302
  - 29/02/1936 Jack Lousma nasce em Grand Rapids: https://www.nasa.gov/wp-content/uploads/2016/01/lousma_jack_0.pdf
- Fotos: o WebFetch não conseguiu abrir páginas do commons.wikimedia.org nesta sessão (erro url_not_found em todas, até em arquivos que existem). Por isso cada arquivo foi conferido pela própria página do Commons indexada na busca (WebSearch com allowed_domains=commons.wikimedia.org): existência, dimensões do original, autor e licença. Todas têm licença livre (PD, CC0, CC BY, CC BY-SA, CC BY-SA 3.0 IGO, GFDL).
- Fotos no limite de tamanho: Avro Avian de Hinkler (1024 px, GFDL, Robert Frola), retrato de Nesterov (1276 px), Bumper WAC (1257 px). Alternativas melhores não tinham licença confirmada.
- Fotos de 1922 (partida do Lusitânia, autor desconhecido) e de Nesterov (autor desconhecido, revista de 1914): domínio público pela idade, conforme a página do Commons.
- Como desfazer: copiar `antes-fevereiro-dados.json` e `antes-fevereiro-fr.json` desta pasta para `v1/neste-dia/neste-dia-dados.json` e `v1/neste-dia/neste-dia-fr.json`; commit e push.
