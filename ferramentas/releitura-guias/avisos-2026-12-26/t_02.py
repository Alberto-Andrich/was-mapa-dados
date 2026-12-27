from comuns import *
T = {}
CICV = fonte('https://www.icrc.org/en/article/democratic-republic-congo-explosive-remnants-war-threaten-lives', """Comitê Internacional da Cruz Vermelha, restos explosivos de guerra no Kivu do Norte (2/6/2025), consultado em 26/12/2026
International Committee of the Red Cross, explosive remnants of war in North Kivu (2/6/2025), checked 26/12/2026
Comité Internacional de la Cruz Roja, restos explosivos de guerra en Kivu del Norte (2/6/2025), consultado el 26/12/2026
Comité international de la Croix-Rouge, restes explosifs de guerre au Nord-Kivu (2/6/2025), consulté le 26/12/2026""")
RDC = canada('congo-kinshasa', 'República Democrática do Congo\nDemocratic Republic of the Congo\nRepública Democrática del Congo\nRépublique démocratique du Congo')
T['mount-nyiragongo'] = dict(seg=[(q4('Munição não detonada\nUnexploded ordnance\nMunición sin detonar\nMunitions non explosées'), q4("""A guerra deixou munição que não explodiu em muitos pontos do Kivu do Norte, inclusive em Goma e Sake, segundo a Cruz Vermelha (junho de 2025). Não saia do caminho conhecido, não toque em objetos no chão e avise as autoridades.
The war left ammunition that did not explode in many places in North Kivu, including Goma and Sake, according to the Red Cross (June 2025). Stay on known paths, do not touch objects on the ground and tell the authorities.
La guerra dejó munición sin explotar en muchos puntos de Kivu del Norte, incluidos Goma y Sake, según la Cruz Roja (junio de 2025). No salga del camino conocido, no toque objetos en el suelo y avise a las autoridades.
La guerre a laissé des munitions qui n’ont pas explosé en de nombreux endroits du Nord-Kivu, y compris à Goma et à Sake, selon la Croix-Rouge (juin 2025). Restez sur les chemins connus, ne touchez pas aux objets au sol et prévenez les autorités.""")), (q4('Malária\nMalaria\nMalaria\nPaludisme'), MAL)], fontes=[CICV, RDC])
T['virunga-national-park'] = dict(nota=nota("""Não viaje para Virunga agora. O parque está fechado ao turismo.
Do not travel to Virunga now. The park is closed to tourism.
No viaje a Virunga ahora. El parque está cerrado al turismo.
Ne vous rendez pas dans les Virunga en ce moment. Le parc est fermé au tourisme.""", """Os Estados Unidos e o Canadá desaconselham qualquer viagem ao país, e o Reino Unido, qualquer viagem ao Kivu do Norte, a província do parque.
The United States and Canada advise against all travel to the country, and the United Kingdom against all travel to North Kivu, the park’s province.
Estados Unidos y Canadá desaconsejan cualquier viaje al país, y el Reino Unido, cualquier viaje a Kivu del Norte, la provincia del parque.
Les États-Unis et le Canada déconseillent tout voyage dans le pays, et le Royaume-Uni tout voyage au Nord-Kivu, la province du parc."""), par=par("""O ebola circula no Kivu do Norte, segundo o centro europeu de controle de doenças (17 de dezembro de 2026): não toque em doentes, corpos nem animais mortos. O Nyiragongo pode entrar em erupção a qualquer momento, avisa o Reino Unido. Perto de Goma, o gás carbônico que sai do chão, o mazuku, se junta em baixadas e pode matar. A guerra deixou munição não detonada na região, segundo a Cruz Vermelha.
Ebola is spreading in North Kivu, according to the European disease control centre (17 December 2026): do not touch sick people, bodies or dead animals. Nyiragongo could erupt at any time, the United Kingdom warns. Near Goma, carbon dioxide seeping from the ground, called mazuku, gathers in low places and can kill. The war left unexploded ordnance in the region, according to the Red Cross.
El ébola circula en Kivu del Norte, según el centro europeo de control de enfermedades (17 de diciembre de 2026): no toque a enfermos, cadáveres ni animales muertos. El Nyiragongo puede entrar en erupción en cualquier momento, advierte el Reino Unido. Cerca de Goma, el dióxido de carbono que sale del suelo, el mazuku, se acumula en zonas bajas y puede matar. La guerra dejó munición sin detonar en la región, según la Cruz Roja.
Ebola circule au Nord-Kivu, selon le centre européen de contrôle des maladies (17 décembre 2026) : ne touchez ni malades, ni corps, ni animaux morts. Le Nyiragongo peut entrer en éruption à tout moment, avertit le Royaume-Uni. Près de Goma, le gaz carbonique qui sort du sol, le mazuku, s’accumule dans les creux et peut tuer. La guerre a laissé des munitions non explosées dans la région, selon la Croix-Rouge.""", MAL),
 fontes=[fonte('https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17', """ECDC, surto de ebola na República Democrática do Congo (17/12/2026), consultado em 26/12/2026
ECDC, Ebola outbreak in the Democratic Republic of the Congo (17/12/2026), checked 26/12/2026
ECDC, brote de ébola en la República Democrática del Congo (17/12/2026), consultado el 26/12/2026
ECDC, flambée d’Ebola en République démocratique du Congo (17/12/2026), consulté le 26/12/2026"""), fonte('https://www.gov.uk/foreign-travel-advice/democratic-republic-of-the-congo/safety-and-security', """Governo do Reino Unido (FCDO), República Democrática do Congo: segurança, consultado em 26/12/2026
UK Government (FCDO), Democratic Republic of the Congo: safety and security, checked 26/12/2026
Gobierno del Reino Unido (FCDO), República Democrática del Congo: seguridad, consultado el 26/12/2026
Gouvernement du Royaume-Uni (FCDO), République démocratique du Congo : sécurité, consulté le 26/12/2026"""), fonte('https://nhess.copernicus.org/articles/26/1141/2026/', """Mafuko-Nyandwi e colegas, os gases mazuku na área de Goma (NHESS, 5/3/2026)
Mafuko-Nyandwi and colleagues, mazuku gases in the Goma area (NHESS, 5/3/2026)
Mafuko-Nyandwi y colegas, los gases mazuku en la zona de Goma (NHESS, 5/3/2026)
Mafuko-Nyandwi et collègues, les gaz mazuku dans la région de Goma (NHESS, 5/3/2026)"""), CICV, RDC])
UKET = fonte('https://www.gov.uk/foreign-travel-advice/ethiopia/safety-and-security', """Governo do Reino Unido (FCDO), Etiópia: segurança e minas (23/12/2026), consultado em 26/12/2026
UK Government (FCDO), Ethiopia: safety, security and landmines (23/12/2026), checked 26/12/2026
Gobierno del Reino Unido (FCDO), Etiopía: seguridad y minas (23/12/2026), consultado el 26/12/2026
Gouvernement du Royaume-Uni (FCDO), Éthiopie : sécurité et mines (23/12/2026), consulté le 26/12/2026""")
CAET = canada('ethiopia', 'Etiópia\nEthiopia\nEtiopía\nÉthiopie', '29/10/2026')
T['erta-ale'] = dict(seg=[(q4('Minas e munição\nLandmines and ordnance\nMinas y munición\nMines et munitions'), q4("""O Reino Unido avisa que há minas e munição não detonada ao longo da fronteira com a Eritreia e no limite entre o Tigré e Amhara. O Canadá, que desaconselha qualquer viagem a Afar, cita a mesma fronteira, outras áreas de fronteira e as regiões atingidas por conflitos. Não saia das estradas principais nem toque em objetos no chão.
The United Kingdom warns of landmines and unexploded ordnance along the border with Eritrea and on the line between Tigray and Amhara. Canada, which advises against all travel to Afar, mentions the same border, other border areas and the regions affected by conflict. Stay on the main roads and do not touch objects on the ground.
El Reino Unido advierte de minas y munición sin detonar a lo largo de la frontera con Eritrea y en el límite entre Tigray y Amhara. Canadá, que desaconseja cualquier viaje a Afar, cita la misma frontera, otras zonas fronterizas y las regiones afectadas por conflictos. No salga de las carreteras principales ni toque objetos en el suelo.
Le Royaume-Uni signale des mines et des munitions non explosées le long de la frontière avec l’Érythrée et à la limite entre le Tigré et l’Amhara. Le Canada, qui déconseille tout voyage en Afar, cite la même frontière, d’autres zones frontalières et les régions touchées par les conflits. Restez sur les routes principales et ne touchez pas aux objets au sol.""")), (q4('Malária\nMalaria\nMalaria\nPaludisme'), MALP)], fontes=[UKET, CAET])
AMH = """Os Estados Unidos, o Reino Unido e o Canadá desaconselham qualquer viagem à região de Amhara, que está em conflito armado.
The United States, the United Kingdom and Canada advise against all travel to the Amhara region, which is in armed conflict.
Estados Unidos, el Reino Unido y Canadá desaconsejan cualquier viaje a la región de Amhara, que está en conflicto armado.
Les États-Unis, le Royaume-Uni et le Canada déconseillent tout voyage dans la région Amhara, en proie à un conflit armé."""
MINA = """O Reino Unido avisa que há minas e munição não detonada no limite entre Amhara e o Tigré, e o Canadá, em várias regiões do país: ninguém deve sair das estradas principais nem tocar em objetos no chão.
The United Kingdom warns of landmines and unexploded ordnance on the line between Amhara and Tigray, and Canada in several regions of the country: nobody should leave the main roads or touch objects on the ground.
El Reino Unido advierte de minas y munición sin detonar en el límite entre Amhara y Tigray, y Canadá, en varias regiones del país: nadie debe salir de las carreteras principales ni tocar objetos en el suelo.
Le Royaume-Uni signale des mines et des munitions non explosées à la limite entre l’Amhara et le Tigré, et le Canada dans plusieurs régions du pays : personne ne doit quitter les routes principales ni toucher aux objets au sol."""
def cola(*t):
    v = [q4(x) for x in t]; return '\n'.join(' '.join(x[l] for x in v) for l in LS)
T['lalibela'] = dict(nota=nota("""Não viaje para Lalibela agora.
Do not travel to Lalibela now.
No viajes a Lalibela ahora.
N’allez pas à Lalibela en ce moment.""", AMH, 'tu'), par=par(cola(MINA, """A cidade fica a uns 2.500 metros, altitude em que o corpo já pode sentir falta de ar, dor de cabeça e enjoo: quem piora deve descer.
The town sits at about 2,500 metres, high enough to bring breathlessness, headache and nausea: anyone who gets worse should go down.
La ciudad está a unos 2.500 metros, altitud en la que ya puede haber falta de aire, dolor de cabeza y náuseas: quien empeore debe bajar.
La ville se trouve à environ 2 500 mètres, une altitude où peuvent déjà apparaître essoufflement, maux de tête et nausées : si l’état s’aggrave, il faut descendre."""), MALP), fontes=[UKET, CAET, CDCALT])
T['simien-mountains'] = dict(nota=nota("""Não viaje para as Montanhas Simien agora.
Do not travel to the Simien Mountains now.
No viajes a las Montañas Simien ahora.
Ne vous rendez pas dans les monts Simien en ce moment.""", AMH, 'tu'), par=par(cola(MINA, """Os penhascos do parque caem até uns 1.500 metros, e a névoa esconde a borda: uma queda ali é fatal.
The park’s cliffs drop as much as 1,500 metres, and mist hides the edge: a fall there is fatal.
Los acantilados del parque caen hasta unos 1.500 metros, y la niebla oculta el borde: una caída allí es mortal.
Les falaises du parc plongent jusqu’à environ 1 500 mètres, et la brume cache le bord : une chute y est mortelle.""")), fontes=[UKET, CAET])
T['band-e-amir-national-park'] = dict(nota=nota("""Não viaje para o Afeganistão agora.
Do not travel to Afghanistan now.
No viaje a Afganistán ahora.
Ne vous rendez pas en Afghanistan en ce moment.""", R3), par=par("""Apesar da limpeza, ainda há minas e munição não detonada em todo o país, avisa o Canadá: não saia da estrada nem do caminho marcado e não toque em objetos no chão. No inverno, com cerca de −20 °C, os lagos congelam: não ande sobre o gelo. De março a maio, a chuva traz enchentes e deslizamentos.
Despite clearing, there are still landmines and unexploded ordnance throughout the country, Canada warns: stay on the road and the marked path and do not touch objects on the ground. In winter, at around −20 °C, the lakes freeze: do not walk on the ice. From March to May, rain brings floods and landslides.
A pesar de la limpieza, todavía hay minas y munición sin detonar en todo el país, advierte Canadá: no se salga de la carretera ni del camino marcado y no toque objetos en el suelo. En invierno, con unos −20 °C, los lagos se congelan: no camine sobre el hielo. De marzo a mayo, la lluvia trae inundaciones y deslizamientos.
Malgré le déminage, il reste des mines et des munitions non explosées dans tout le pays, avertit le Canada : ne quittez ni la route ni le chemin balisé et ne touchez pas aux objets au sol. En hiver, vers −20 °C, les lacs gèlent : ne marchez pas sur la glace. De mars à mai, la pluie provoque des inondations et des glissements de terrain.""", MALP),
 fontes=[canada('afghanistan', 'Afeganistão\nAfghanistan\nAfganistán\nAfghanistan', '14/10/2026')])
T['carpathian-national-nature-park'] = dict(nota=nota("""Não viaje para a Ucrânia agora.
Do not travel to Ukraine now.
No viaje a Ucrania ahora.
Ne vous rendez pas en Ukraine en ce moment.""", """O país está em guerra. Os Estados Unidos e o Canadá desaconselham qualquer viagem, e o Reino Unido só admite viagem essencial à região do parque.
The country is at war. The United States and Canada advise against all travel, and the United Kingdom accepts only essential travel to the park’s region.
El país está en guerra. Estados Unidos y Canadá desaconsejan cualquier viaje, y el Reino Unido solo admite viajes esenciales a la región del parque.
Le pays est en guerre. Les États-Unis et le Canada déconseillent tout voyage, et le Royaume-Uni n’admet que les voyages essentiels dans la région du parc."""), par=par("""Pode haver munição não detonada em qualquer parte da Ucrânia, e o risco é maior no sul e no leste, avisa o Reino Unido: não chegue perto nem toque, guarde o lugar e ligue para 101. No inverno, há avalanches e neve pesada, segundo o Canadá. De abril a novembro, carrapatos transmitem encefalite nas matas de algumas áreas: use calça comprida e examine o corpo.
Unexploded ordnance may be found anywhere in Ukraine, with a higher risk in the south and east, the United Kingdom warns: do not go near or touch it, note the place and call 101. In winter there are avalanches and heavy snow, according to Canada. From April to November, ticks spread encephalitis in the forests of some areas: wear long trousers and check your body.
Puede haber munición sin detonar en cualquier parte de Ucrania, y el riesgo es mayor en el sur y el este, advierte el Reino Unido: no se acerque ni la toque, anote el lugar y llame al 101. En invierno hay avalanchas y nieve intensa, según Canadá. De abril a noviembre, las garrapatas transmiten encefalitis en los bosques de algunas zonas: use pantalón largo y revise el cuerpo.
Des munitions non explosées peuvent se trouver partout en Ukraine, avec un risque plus élevé dans le sud et l’est, avertit le Royaume-Uni : n’approchez pas, ne touchez à rien, notez l’endroit et appelez le 101. En hiver, il y a des avalanches et de fortes chutes de neige, selon le Canada. D’avril à novembre, les tiques transmettent l’encéphalite dans les forêts de certaines zones : portez un pantalon long et inspectez votre corps."""),
 fontes=[fonte('https://www.gov.uk/foreign-travel-advice/ukraine/safety-and-security', """Governo do Reino Unido (FCDO), Ucrânia: segurança e munição não detonada, consultado em 26/12/2026
UK Government (FCDO), Ukraine: safety, security and unexploded ordnance, checked 26/12/2026
Gobierno del Reino Unido (FCDO), Ucrania: seguridad y munición sin detonar, consultado el 26/12/2026
Gouvernement du Royaume-Uni (FCDO), Ukraine : sécurité et munitions non explosées, consulté le 26/12/2026"""), canada('ukraine', 'Ucrânia\nUkraine\nUcrania\nUkraine', '26/5/2026')])
T['inle-lake'] = dict(nota=nota("""Não viaje para o lago Inle agora.
Do not travel to Inle Lake now.
No viaje al lago Inle ahora.
Ne vous rendez pas au lac Inle en ce moment.""", """Os Estados Unidos e o Canadá desaconselham qualquer viagem a Mianmar, e o Reino Unido só admite viagem essencial ao sul e ao leste do estado de Shan.
The United States and Canada advise against all travel to Myanmar, and the United Kingdom accepts only essential travel to southern and eastern Shan State.
Estados Unidos y Canadá desaconsejan cualquier viaje a Myanmar, y el Reino Unido solo admite viajes esenciales al sur y al este del estado de Shan.
Les États-Unis et le Canada déconseillent tout voyage en Birmanie, et le Royaume-Uni n’admet que les voyages essentiels dans le sud et l’est de l’État Shan."""), par=par("""De maio a novembro, chuvas fortes podem causar enxurradas e deslizamentos, segundo o Canadá, e novos tremores de terra são prováveis: não entre em prédios nem estupas com rachaduras. Há cólera em partes do país: beba só água tratada.
From May to November, heavy rain can cause flash floods and landslides, according to Canada, and more earth tremors are likely: do not enter cracked buildings or stupas. Cholera is present in parts of the country: drink only treated water.
De mayo a noviembre, las lluvias fuertes pueden causar crecidas repentinas y deslizamientos, según Canadá, y es probable que haya más temblores: no entre en edificios ni estupas con grietas. Hay cólera en partes del país: beba solo agua tratada.
De mai à novembre, de fortes pluies peuvent provoquer des crues soudaines et des glissements de terrain, selon le Canada, et de nouvelles secousses sont probables : n’entrez pas dans des bâtiments ou des stupas fissurés. Le choléra est présent dans certaines régions : ne buvez que de l’eau traitée.""", MALP),
 fontes=[canada('myanmar', 'Mianmar\nMyanmar\nMyanmar\nBirmanie', '15/10/2026')])
T['citadelle-laferriere'] = dict(nota=nota("""Não viaje para o Haiti agora.
Do not travel to Haiti now.
No viaje a Haití ahora.
Ne vous rendez pas en Haïti en ce moment.""", R3, id='seguranca', nome=SEGN), seg=[(None, q4("""Malária e cólera: os Estados Unidos recomendam remédio preventivo contra a malária a todo viajante, mesmo em estada curta. Fale antes com um médico, use repelente e mosquiteiro, e procure atendimento na hora se tiver febre. Beba só água tratada: há cólera em partes do país.
Malaria and cholera: the United States recommends preventive malaria medicine for every traveler, even on short stays. Talk to a doctor beforehand, use repellent and a mosquito net, and get care at once for any fever. Drink only treated water: cholera is present in parts of the country.
Malaria y cólera: Estados Unidos recomienda medicación preventiva contra la malaria a todo viajero, incluso en estancias cortas. Consulte antes con un médico, use repelente y mosquitero, y pida atención de inmediato si tiene fiebre. Beba solo agua tratada: hay cólera en partes del país.
Paludisme et choléra : les États-Unis recommandent un traitement préventif contre le paludisme à tous les voyageurs, même pour un court séjour. Consultez un médecin avant le départ, utilisez un répulsif et une moustiquaire, et faites-vous soigner sans attendre en cas de fièvre. Ne buvez que de l’eau traitée : le choléra est présent dans certaines régions.""")), (None, q4("""Furacões, enchentes e terremotos: a temporada de furacões vai de junho a novembro, as chuvas podem causar enchentes graves e o país fica em zona de terremotos, segundo o Canadá. Acompanhe a previsão e as ordens das autoridades.
Hurricanes, floods and earthquakes: the hurricane season runs from June to November, rain can cause severe flooding and the country lies in an earthquake zone, according to Canada. Follow the forecast and the authorities’ orders.
Huracanes, inundaciones y terremotos: la temporada de huracanes va de junio a noviembre, las lluvias pueden causar inundaciones graves y el país está en zona de terremotos, según Canadá. Siga el pronóstico y las órdenes de las autoridades.
Ouragans, inondations et séismes : la saison des ouragans va de juin à novembre, les pluies peuvent provoquer de graves inondations et le pays se trouve en zone sismique, selon le Canada. Suivez les prévisions et les consignes des autorités."""))],
 fontes=[fonte('https://www.gov.uk/foreign-travel-advice/haiti', """Governo do Reino Unido (FCDO), aviso de viagem do Haiti, consultado em 26/12/2026
UK Government (FCDO), Haiti travel advice, checked 26/12/2026
Gobierno del Reino Unido (FCDO), aviso de viaje de Haití, consultado el 26/12/2026
Gouvernement du Royaume-Uni (FCDO), conseils aux voyageurs pour Haïti, consulté le 26/12/2026""")])
T['mount-paektu'] = dict(nota=nota("""Não viaje para a Coreia do Norte agora.
Do not travel to North Korea now.
No viaje a Corea del Norte ahora.
Ne vous rendez pas en Corée du Nord en ce moment.""", """Os Estados Unidos e o Canadá desaconselham qualquer viagem ao país, por risco de prisão arbitrária. O Reino Unido só admite viagem essencial.
The United States and Canada advise against all travel to the country, because of the risk of arbitrary detention. The United Kingdom accepts only essential travel.
Estados Unidos y Canadá desaconsejan cualquier viaje al país, por el riesgo de detención arbitraria. El Reino Unido solo admite viajes esenciales.
Les États-Unis et le Canada déconseillent tout voyage dans le pays, en raison du risque de détention arbitraire. Le Royaume-Uni n’admet que les voyages essentiels."""), par=par("""No alto da montanha venta quase sempre e o frio é perigoso: a média do ano fica entre 5 e 7 °C negativos, conforme a fonte, e o inverno é bem mais frio que isso. De fim de junho a agosto, a chuva causa enchentes e deslizamentos, e em agosto e setembro há tufões, segundo o Canadá. Os hospitais são precários: às vezes faltam anestesia e antibiótico, avisa o Reino Unido, que cita também o mal de altitude em partes do país e a cólera. Beba só água fervida ou engarrafada.
High on the mountain the wind rarely stops and the cold is dangerous: the yearly average is between 5 and 7 °C below zero, depending on the source, and winter is much colder than that. From late June to August, rain causes floods and landslides, and there are typhoons in August and September, according to Canada. Hospitals are poor: anaesthetics and antibiotics are sometimes unavailable, warns the United Kingdom, which also mentions altitude sickness in parts of the country and cholera. Drink only boiled or bottled water.
En lo alto de la montaña casi siempre hay viento y el frío es peligroso: la media del año está entre 5 y 7 °C bajo cero, según la fuente, y el invierno es mucho más frío. De fines de junio a agosto, la lluvia causa inundaciones y deslizamientos, y en agosto y septiembre hay tifones, según Canadá. Los hospitales son precarios: a veces faltan anestesia y antibióticos, advierte el Reino Unido, que también cita el mal de altura en partes del país y el cólera. Beba solo agua hervida o embotellada.
En haut de la montagne, le vent ne s’arrête presque jamais et le froid est dangereux : la moyenne annuelle se situe entre 5 et 7 °C au-dessous de zéro, selon les sources, et l’hiver est bien plus froid. De fin juin à août, la pluie provoque des inondations et des glissements de terrain, et il y a des typhons en août et en septembre, selon le Canada. Les hôpitaux sont précaires : anesthésiques et antibiotiques manquent parfois, avertit le Royaume-Uni, qui cite aussi le mal des montagnes dans certaines régions et le choléra. Ne buvez que de l’eau bouillie ou en bouteille."""),
 fontes=[canada('north-korea', 'Coreia do Norte\nNorth Korea\nCorea del Norte\nCorée du Nord'), fonte('https://www.gov.uk/foreign-travel-advice/north-korea/health', """Governo do Reino Unido (FCDO), Coreia do Norte: saúde (10/12/2025), consultado em 26/12/2026
UK Government (FCDO), North Korea: health (10/12/2025), checked 26/12/2026
Gobierno del Reino Unido (FCDO), Corea del Norte: salud (10/12/2025), consultado el 26/12/2026
Gouvernement du Royaume-Uni (FCDO), Corée du Nord : santé (10/12/2025), consulté le 26/12/2026""")])
FILAS = {'02': T}
