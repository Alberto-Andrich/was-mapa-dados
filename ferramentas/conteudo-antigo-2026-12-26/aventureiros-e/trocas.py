"""Trocas do lote 14. Cada mudança: (motivo com link, {lingua: (antes, depois)}). Texto do campo "corpo"."""
TRIB = '[Tribuna do Paraná, 1/9/2014](https://www.tribunapr.com.br/cacadores-de-noticias/curitiba/cacador-de-aurora-boreal/)'
ISTOE = '[IstoÉ](https://istoe.com.br/eu-respiro-aurora-boreal-e-algo-tao-magico)'
CATR = '[Catraca Livre, 8/2/2025](https://catracalivre.com.br/viagem-livre/dicas-para-nao-cair-no-golpe-da-falsa-aurora-boreal/)'
FAP = '[Pesquisa FAPESP](https://revistapesquisa.fapesp.br/seres-das-profundezas-2/)'
JAM = '[JAMSTEC, lista de mergulhos](https://www.godac.jamstec.go.jp/darwin_cruise/metadata/08b47904-43ae-4528-ae01-3d3336dbef4d/YK13-04_leg2_summary_eng.pdf)'
EXW = '[ExplorersWeb, março de 2018](https://explorersweb.com/interview-maximo-kausch-on-the-underexplored-andes-2018-03-13-11904-2/)'
CDC = '[CDC Yellow Book, edição de 2026](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html)'
A35 = '[página oficial do concurso](https://35awards.com/page/contests/num/913)'
LNI = '[NOAA, manual de segurança de mergulho, maio de 2023, seção 9: cavernas e naufrágios](https://www.omao.noaa.gov/sites/default/files/2023-05/NDSSM%20MAY%202023%20FINAL.pdf)'
BEM = '[Bem Paraná, 18/5/2025](https://www.bemparana.com.br/noticias/parana/paranaense-desiste-da-missao-de-alcancar-o-topo-do-everest-maior-montanha-do-mundo/amp/)'
ALT = {'pt': " Quem pensa em subir precisa de tempo para se aclimatar: ganhar altitude rápido demais pode causar doença da altitude, que pode matar.",
       'en': " Anyone thinking of climbing needs time to acclimatise: gaining height too fast can cause altitude illness, which can kill.",
       'es': " Quien piense en subir necesita tiempo para aclimatarse: ganar altura demasiado rápido puede causar mal de altura, que puede matar.",
       'fr': " Qui pense y monter doit prendre le temps de s’acclimater : gagner de l’altitude trop vite peut provoquer le mal d’altitude, qui peut tuer."}
mais = lambda d, extra: {l: (a, a + extra[l]) for l, a in d.items()}
T = {}
T['marco-brotto'] = [
('A viagem de setembro de 2014 estava marcada, não feita, quando a reportagem saiu; e ela diz "boa parte", não "a maioria" (' + TRIB + ')', {
 'pt': ("Em setembro de 2014, levou à Noruega um grupo de cerca de 14 pessoas, a maioria mulheres com mais de 60 anos.", "Para setembro de 2014, tinha marcada uma viagem à Noruega com cerca de 14 pessoas, boa parte delas mulheres com mais de 60 anos."),
 'en': ("In September 2014 he took a group of about 14 people to Norway, most of them women over 60.", "For September 2014 he had a trip to Norway planned with about 14 people, many of them women over 60."),
 'es': ("En septiembre de 2014 llevó a Noruega un grupo de unas 14 personas, la mayoría mujeres de más de 60 años.", "Para septiembre de 2014 tenía programado un viaje a Noruega con unas 14 personas, buena parte de ellas mujeres de más de 60 años."),
 'fr': ("En septembre 2014, il emmène en Norvège un groupe d’environ 14 personnes, pour la plupart des femmes de plus de 60 ans.", "Pour septembre 2014, il avait prévu un voyage en Norvège avec environ 14 personnes, dont beaucoup de femmes de plus de 60 ans.")}),
('Idem, na linha do tempo', {
 'pt': ("Leva um grupo à Noruega.", "Organiza uma viagem em grupo à Noruega."), 'en': ("Takes a group to Norway.", "Organises a group trip to Norway."),
 'es': ("Lleva un grupo a Noruega.", "Organiza un viaje en grupo a Noruega."), 'fr': ("Emmène un groupe en Norvège.", "Organise un voyage de groupe en Norvège.")}),
('2008 é o ano da conversa com o amigo; a fonte não dá o ano da viagem ao Alasca (' + ISTOE + ')', {
 'pt': ("Um amigo lhe descreve a aurora; primeira viagem, ao Alasca, sem ver o fenômeno.", "Um amigo lhe descreve a aurora; depois vem a primeira viagem, ao Alasca, sem ver o fenômeno."),
 'en': ("A friend describes the aurora to him; first trip, to Alaska, without seeing it.", "A friend describes the aurora to him; then comes the first trip, to Alaska, without seeing it."),
 'es': ("Un amigo le describe la aurora; primer viaje, a Alaska, sin verla.", "Un amigo le describe la aurora; después llega el primer viaje, a Alaska, sin verla."),
 'fr': ("Un ami lui décrit l’aurore ; premier voyage, en Alaska, sans la voir.", "Un ami lui décrit l’aurore ; vient ensuite le premier voyage, en Alaska, sans la voir.")}),
('Número velho: 82 é de 2021; em 2025 eram mais de 160 (' + CATR + ')', {
 'pt': ("82 ao Ártico até 2021, segundo ele, com aurora vista em todas", "82 ao Ártico até 2021, segundo ele, com aurora vista em todas; mais de 160 até 2025, segundo a imprensa"),
 'en': ("82 to the Arctic by 2021, by his count, seeing the aurora on every one", "82 to the Arctic by 2021, by his count, seeing the aurora on every one; more than 160 by 2025, according to the press"),
 'es': ("82 al Ártico hasta 2021, según él, con aurora vista en todas", "82 al Ártico hasta 2021, según él, con aurora vista en todas; más de 160 hasta 2025, según la prensa"),
 'fr': ("82 dans l’Arctique jusqu’en 2021, selon lui, avec l’aurore vue à chaque fois", "82 dans l’Arctique jusqu’en 2021, selon lui, avec l’aurore vue à chaque fois ; plus de 160 jusqu’en 2025, selon la presse")}),
('Fonte do número novo', {
 'pt': ("“Eu respiro aurora boreal”); WAS,", "“Eu respiro aurora boreal”); Catraca Livre (08/02/2025, sobre as mais de 160 expedições); WAS,"),
 'en': ("“Eu respiro aurora boreal”); WAS,", "“Eu respiro aurora boreal”); Catraca Livre (8 Feb 2025, on the more than 160 expeditions); WAS,"),
 'es': ("“Eu respiro aurora boreal”); WAS,", "“Eu respiro aurora boreal”); Catraca Livre (08/02/2025, sobre las más de 160 expediciones); WAS,"),
 'fr': ("« Eu respiro aurora boreal ») ; WAS,", "« Eu respiro aurora boreal ») ; Catraca Livre (8 février 2025, sur les plus de 160 expéditions) ; WAS,")}),
]
T['marcos-palhares'] = [
('Falso: Paulo Sumida, da USP, já tinha descido a 1.200 metros em 1999, no Alvin (' + FAP + '), e quatro cientistas de instituições brasileiras mergulharam no Shinkai 6500 em maio de 2013 (' + JAM + '), num cruzeiro que passou de 4 mil metros. A única fonte da frase era o perfil antigo da própria WAS. Sai só a frase do recorde; o mergulho dele fica', {
 'pt': ("Segundo o perfil anterior da WAS, foi o brasileiro que chegou mais fundo no oceano. Ele também é mergulhador", "Ele também é mergulhador"),
 'en': ("According to the earlier WAS profile, that made him the Brazilian who had gone deepest in the ocean. He is also a PADI", "He is also a PADI"),
 'es': ("Según el perfil anterior de la WAS, fue el brasileño que llegó más hondo en el océano. También es buceador", "También es buceador"),
 'fr': ("Selon l’ancien profil de la WAS, aucun Brésilien n’était descendu aussi profond dans l’océan. Il est aussi plongeur", "Il est aussi plongeur")}),
]
T['max-fercondini'] = [
('A frase manda o leitor a uma reportagem que está fora do ar desde 25/12, por decisão do dono (`ferramentas/huni-kuin-fora/CORTAR.md`: frase que só convida sai inteira). Volta quando a reportagem voltar', {
 'pt': (". A história completa dessa viagem está na reportagem da WAS sobre os Huni Kuin.", "."),
 'en': (". The full story of that trip is in the WAS feature on the Huni Kuin.", "."),
 'es': (". La historia completa de ese viaje está en el reportaje de la WAS sobre los huni kuin.", "."),
 'fr': (". L’histoire complète de ce voyage se trouve dans le reportage de la WAS sur les Huni Kuin.", ".")}),
]
T['maximo-kausch'] = [
('"Quase todos" não bate com a lista dele: dos 104, pelo menos 38 ficam na Bolívia (15) e no Peru (23 que faltavam em 2018), longe da Puna (' + EXW + ' e [Wikipédia](https://en.wikipedia.org/wiki/Maximo_Kausch))', {
 'pt': ("Os seis mil andinos ficam quase todos em lugares remotos e secos,", "Muitos dos seis mil andinos ficam em lugares remotos e secos,"),
 'en': ("Almost all the Andean six-thousanders stand in remote,", "Many of the Andean six-thousanders stand in remote,"),
 'es': ("Los seismiles andinos están casi todos en lugares remotos y secos,", "Muchos de los seismiles andinos están en lugares remotos y secos,"),
 'fr': ("Les six-mille andins se trouvent presque tous dans des lieux reculés et arides,", "Beaucoup de six-mille andins se trouvent dans des lieux reculés et arides,")}),
('Segurança: o texto convida a conhecer as montanhas e o cartão leva ao Aconcágua. Fonte: ' + CDC, mais({
 'pt': "Conheça as montanhas desta história e quem esteve nelas antes dele.", 'en': "Explore the mountains in this story and the people who were there before him.",
 'es': "Conoce las montañas de esta historia y a quienes estuvieron en ellas antes que él.", 'fr': "Découvrez les montagnes de cette histoire et ceux qui les ont gravies avant lui."}, ALT)),
('Fonte da frase de segurança', {
 'pt': ("Unofficial Networks (agosto de 2018).", "Unofficial Networks (agosto de 2018); CDC dos Estados Unidos (edição de 2026, sobre altitude)."),
 'en': ("Unofficial Networks (August 2018).", "Unofficial Networks (August 2018); US CDC (2026 edition, on altitude)."),
 'es': ("Unofficial Networks (agosto de 2018).", "Unofficial Networks (agosto de 2018); CDC de Estados Unidos (edición de 2026, sobre la altitud)."),
 'fr': ("Unofficial Networks (août 2018).", "Unofficial Networks (août 2018) ; CDC des États-Unis (édition 2026, sur l’altitude).")}),
('Espanhol: "subió solo 30 montañas" se lê "subiu só 30 montanhas"', {'es': ("En una temporada subió solo 30 montañas.", "En una temporada subió en solitario 30 montañas.")}),
('Espanhol: ele é o recordista, não "o recorde" (título da página)', {'es': ("Montañista y guía, récord de los seismiles de los Andes", "Montañista y guía, recordista de los seismiles de los Andes")}),
('Idem, no título dos dados estruturados', {'es': ("Maximo Kausch: el récord de los seismiles", "Maximo Kausch: el recordista de los seismiles")}),
]
T['ruver-bandeira'] = [
('"Um dos mais premiados do Brasil" é elogio sem fonte que compare; os prêmios internacionais têm fonte', {
 'pt': ("Ruver Bandeira é um dos fotógrafos submarinos mais premiados do Brasil.", "Ruver Bandeira é fotógrafo submarino, com prêmios em concursos internacionais."),
 'en': ("Ruver Bandeira is one of Brazil’s most awarded underwater photographers.", "Ruver Bandeira is an underwater photographer with awards from international contests."),
 'es': ("Ruver Bandeira es uno de los fotógrafos submarinos más premiados de Brasil.", "Ruver Bandeira es fotógrafo submarino, con premios en concursos internacionales."),
 'fr': ("Ruver Bandeira est l’un des photographes sous-marins les plus primés du Brésil.", "Ruver Bandeira est un photographe sous-marin primé dans des concours internationaux.")}),
('Ele venceu um concurso temático, não um título mundial (' + A35 + ')', {
 'pt': ("O melhor do mundo em 2025", "O melhor fotógrafo do concurso em 2025"), 'en': ("The world’s best in 2025", "The contest’s best photographer in 2025"),
 'es': ("El mejor del mundo en 2025", "El mejor fotógrafo del concurso en 2025"), 'fr': ("Le meilleur du monde en 2025", "Le meilleur photographe du concours en 2025")}),
('A foto não foi "a melhor": o selo Best of Contest foi dado a várias, de autores diferentes, e a dele é uma delas (' + A35 + '). O título de melhor fotógrafo está certo: ele é o primeiro da lista', {
 'pt': ("“Entre as Sombras do Abismo” ficou com o título de melhor foto.", "“Entre as Sombras do Abismo” foi uma das fotos com o selo Best of Contest (melhores do concurso)."),
 'en': ("“Between the Shadows of the Abyss” won best photo.", "“Between the Shadows of the Abyss” was one of the photos labelled Best of Contest."),
 'es': ("“Entre las sombras del abismo” se llevó el título de mejor foto.", "“Entre las sombras del abismo” fue una de las fotos con el sello Best of Contest (las mejores del concurso)."),
 'fr': ("« Entre les ombres de l’abîme » a reçu le titre de meilleure photo.", "« Entre les ombres de l’abîme » a été l’une des photos distinguées Best of Contest (les meilleures du concours).")}),
('Idem, na linha do tempo', {
 'pt': ("Melhor fotógrafo e melhor foto do 35AWARDS Diving & Freediving, com “Entre", "Melhor fotógrafo do 35AWARDS Diving & Freediving e selo Best of Contest para “Entre"),
 'en': ("Best photographer and best photo of 35AWARDS Diving & Freediving, with “Between", "Best photographer of 35AWARDS Diving & Freediving, and a Best of Contest label for “Between"),
 'es': ("Mejor fotógrafo y mejor foto del 35AWARDS Diving & Freediving, con “Entre", "Mejor fotógrafo del 35AWARDS Diving & Freediving y sello Best of Contest para “Entre"),
 'fr': ("Meilleur photographe et meilleure photo du 35AWARDS Diving & Freediving, avec « Entre", "Meilleur photographe du 35AWARDS Diving & Freediving et distinction Best of Contest pour « Entre")}),
('Segurança: o texto convida a ver navios afundados de perto, numa página sobre cavernas alagadas. Fonte: ' + LNI, mais({
 'pt': "sempre sem tocar nem retirar nada.", 'en': "always without touching or taking anything.", 'es': "siempre sin tocar ni llevarse nada.", 'fr': "toujours sans rien toucher ni emporter."}, {
 'pt': " Entrar num navio afundado ou numa caverna alagada exige treino e equipamento próprios: não há saída direta para a superfície.",
 'en': " Going inside a sunken ship or a flooded cave requires specific training and equipment: there is no direct way up to the surface.",
 'es': " Entrar en un barco hundido o en una cueva inundada exige formación y equipo específicos: no hay salida directa a la superficie.",
 'fr': " Entrer dans une épave ou une grotte noyée exige une formation et un équipement spécifiques : il n’y a pas de remontée directe vers la surface."})),
('Fontes das correções acima', {
 'pt': ("Campo Grande News; perfil", "Campo Grande News; 35AWARDS (página do concurso Diving & Freediving); NOAA (manual de mergulho, maio de 2023, sobre cavernas e naufrágios); perfil"),
 'en': ("Campo Grande News; previous", "Campo Grande News; 35AWARDS (Diving & Freediving contest page); NOAA (diving manual, May 2023, on caves and wrecks); previous"),
 'es': ("Campo Grande News; perfil", "Campo Grande News; 35AWARDS (página del concurso Diving & Freediving); NOAA (manual de buceo, mayo de 2023, sobre cuevas y naufragios); perfil"),
 'fr': ("Campo Grande News ; ancien", "Campo Grande News ; 35AWARDS (page du concours Diving & Freediving) ; NOAA (manuel de plongée, mai 2023, sur les grottes et les épaves) ; ancien")}),
]
for q, a, d in (('português', "“Entre as Sombras do Abismo”, a melhor foto do 35AWARDS", "“Entre as Sombras do Abismo”, uma das fotos Best of Contest do 35AWARDS"),
                ('inglês', "“Between the Shadows of the Abyss”, the best photo of 35AWARDS", "“Between the Shadows of the Abyss”, one of the Best of Contest photos of 35AWARDS"),
                ('espanhol', "“Entre las sombras del abismo”, la mejor foto del 35AWARDS", "“Entre las sombras del abismo”, una de las fotos Best of Contest del 35AWARDS"),
                ('francês', "« Entre les ombres de l’abîme », meilleure photo du 35AWARDS", "«\u00a0Entre les ombres de l’abîme\u00a0», l’une des photos Best of Contest du 35AWARDS")):
    T['ruver-bandeira'].append((f'Idem, na ficha do mapa, texto em {q} (cada página guarda as 4 línguas do mapa)', {l: (a, d) for l in ('pt', 'en', 'es', 'fr')}))
T['waldemar-niclevicz'] = [
('Faltava dizer que ele não chegou ao cume em 2025: recuou a cerca de 8 mil metros, em meados de maio, por causa do vento (' + BEM + '; o [Himalayan Database](https://himalayan-database.climbing-history.org/expedition/EVER25102/2025) dá 7.950 m e sem cume; as fontes variam entre 12 e 13 de maio)', {
 'pt': ("pela face sul, no Nepal.", "pela face sul, no Nepal. Em meados de maio chegou a cerca de 8 mil metros e recuou por causa do vento forte, sem ir ao cume."),
 'en': ("on the south side, in Nepal.", "on the south side, in Nepal. In mid-May he reached about 8,000 metres and turned back because of strong wind, without going to the summit."),
 'es': ("por la vertiente sur, en Nepal.", "por la vertiente sur, en Nepal. A mediados de mayo llegó a unos 8.000 metros y se retiró por el viento fuerte, sin ir a la cima."),
 'fr': ("par la face sud, au Népal.", "par la face sud, au Népal. À la mi-mai, il a atteint environ 8 000 mètres et fait demi-tour à cause du vent fort, sans aller au sommet.")}),
('Idem, na linha do tempo', {
 'pt': ("Lidera uma expedição ao Everest, 30 anos depois da primeira subida.", "Lidera uma expedição ao Everest, 30 anos depois da primeira subida, e recua a cerca de 8 mil metros por causa do vento."),
 'en': ("Leads an Everest expedition, 30 years after his first ascent.", "Leads an Everest expedition, 30 years after his first ascent, and turns back at about 8,000 metres because of the wind."),
 'es': ("Lidera una expedición al Everest, 30 años después de su primera subida.", "Lidera una expedición al Everest, 30 años después de su primera subida, y se retira a unos 8.000 metros por el viento."),
 'fr': ("Dirige une expédition à l’Everest, 30 ans après sa première ascension.", "Dirige une expédition à l’Everest, 30 ans après sa première ascension, et fait demi-tour vers 8 000 mètres à cause du vent.")}),
('Segurança: o texto convida a conhecer as montanhas e os cartões levam ao Everest, ao Aconcágua e ao Vinson. Fonte: ' + CDC, mais({
 'pt': "Conheça as montanhas desta história e quem esteve nelas antes e depois dele.", 'en': "Discover the mountains in this story and the people who climbed them before and after him.",
 'es': "Conoce las montañas de esta historia y a quienes estuvieron en ellas antes y después de él.", 'fr': "Découvrez les montagnes de cette histoire et ceux qui les ont gravies avant et après lui."}, ALT)),
('Fontes das correções acima', {
 'pt': ("Everest Chronicle e 8K Expeditions (2025);", "Everest Chronicle e 8K Expeditions (2025); Bem Paraná (18 de maio de 2025); CDC dos Estados Unidos (edição de 2026, sobre altitude);"),
 'en': ("Everest Chronicle and 8K Expeditions (2025);", "Everest Chronicle and 8K Expeditions (2025); Bem Paraná (18 May 2025); US CDC (2026 edition, on altitude);"),
 'es': ("Everest Chronicle y 8K Expeditions (2025);", "Everest Chronicle y 8K Expeditions (2025); Bem Paraná (18 de mayo de 2025); CDC de Estados Unidos (edición de 2026, sobre la altitud);"),
 'fr': ("Everest Chronicle et 8K Expeditions (2025) ;", "Everest Chronicle et 8K Expeditions (2025) ; Bem Paraná (18 mai 2025) ; CDC des États-Unis (édition 2026, sur l’altitude) ;")}),
('Francês: "à la belle étoile" é dormir ao ar livre por gosto; ele passou a noite sem abrigo a 8.400 metros', {'fr': ("il a passé la nuit à la belle étoile vers", "il a passé la nuit dehors vers")}),
('Francês: "serra" ficou em português', {'fr': ("la serra proche de Curitiba", "la chaîne de montagnes proche de Curitiba")}),
]
SEO = {}     # descricao-seo: {slug: {lingua: (antes, depois)}}. As 24 descrições foram lidas e nenhuma repete os erros
RESUMO = {  # segunda leitura, 26/12: lidos os 24 resumos no backup do teste
 # o corpo fala em visitas; treino, só o ATX, no Kennedy Space Center
 'marcos-palhares': {'pt': ("treinou em centros", "passou por centros"), 'en': ("trained at NASA", "visited NASA"), 'es': ("entrenó en centros", "pasó por centros"), 'fr': ("s’est entraîné dans des centres", "est passé par des centres")},
 # ele é o recordista, não "o recorde"
 'maximo-kausch': {'es': ("Récord Guinness en montañas", "Recordista Guinness de montañas")}}
TITULO = {'maximo-kausch': {'es': ("el récord de los seismiles", "el recordista de los seismiles")}}  # titulo-seo, igual ao título dos dados estruturados
