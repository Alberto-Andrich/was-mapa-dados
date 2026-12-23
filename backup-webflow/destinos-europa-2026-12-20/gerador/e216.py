# Antelope Canyon e Horseshoe Bend (Page, Arizona), conta 2, 23/12/2026. Cânion só com guia navajo. Lower Antelope: dois guias de reserva falam em fechamento de 9 a 22/01/2027, mas o site da Dixie's (17/12/2026) diz que abre todo o inverno: tratado como dúvida no texto. Reino Unido não desaconselha nenhuma área dos EUA (página de 20/11/2026, conferida em e202).
D = dict(
 data='2026-12-23', slug='antelope-canyon-horseshoe-bend', cc='US', geo=(36.862, -111.374), key='Horseshoe_Bend_Arizona_dllu-ad45bdc7',
 continente='238e0940e5cb58e657aef7cd81ef2c80',
 photo_author='Dllu', photo_lic='CC BY-SA 4.0', photo_page='https://commons.wikimedia.org/wiki/File:Horseshoe_Bend_Arizona_dllu.jpg',
 photo_file='Horseshoe Bend Arizona dllu.jpg', icon='caverna', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Antelope_Canyon', 'https://en.wikipedia.org/wiki/Horseshoe_Bend_(Arizona)', 'https://navajonationparks.org/tribal-parks/lake-powell/'],
 alt_names=['Antelope Canyon', 'Horseshoe Bend', 'Upper Antelope Canyon', 'Lower Antelope Canyon', 'Antelope Canyon X', 'Canyon X', 'Tsé bighánílíní', 'Cânion do Antílope', 'Cañón del Antílope', 'Lake Powell', 'Lago Powell', 'Lac Powell', 'Glen Canyon', 'Page', 'LeChee', 'Navajo Nation', 'Arizona'],
 mm={'k': 'D', 'c': [-111.37435, 36.86198, 'Upper Antelope Canyon'], 'bb': [-111.58, -111.30, 36.82, 36.97],
     'pts': [[-111.41344, 36.90314, 'Lower Antelope', 'poi'], [-111.5104, 36.8791, 'Horseshoe Bend', 'poi'], [-111.44833, 36.92611, 'Page', 'poi']]},
 months=['lo', 'lo', 'mid', 'hi', 'hi', 'mid', 'lo', 'lo', 'mid', 'hi', 'mid', 'lo'],
 legend={'pt': ('Dias amenos, abr., maio e out.', 'Mais frio em mar. e nov., calor em jun. e set.', 'Calor e tempestades, jul. e ago., ou frio, dez. a fev.'),
         'en': ('Mild days, Apr, May and Oct', 'Cooler in Mar and Nov, hot in Jun and Sep', 'Heat and storms, Jul and Aug, or cold, Dec to Feb'),
         'es': ('Días suaves, abr., mayo y oct.', 'Más frío en mar. y nov., calor en jun. y sept.', 'Calor y tormentas, jul. y ago., o frío, dic. a feb.'),
         'fr': ('Journées douces, avr., mai et oct.', 'Plus frais en mars et nov., chaud en juin et sept.', 'Chaleur et orages, juil. et août, ou froid, déc. à fév.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://navajonationparks.org/guided-tour-operators/antelope-canyon-tour-operators/', _s(
  'Navajo Nation Parks: operadores autorizados e taxa de 15 dólares, consultado em 23/12/2026', 'Navajo Nation Parks: listed operators and the $15 fee, checked on 23/12/2026',
  'Navajo Nation Parks: operadores autorizados y tasa de 15 dólares, consultado el 23/12/2026', 'Navajo Nation Parks : opérateurs agréés et droit de 15 dollars, consulté le 23/12/2026')),
 ('https://navajonationparks.org/tribal-parks/lake-powell/', _s(
  'Navajo Nation Parks: regras, feriados e história do parque, consultado em 23/12/2026', 'Navajo Nation Parks: rules, holidays and history of the park, checked on 23/12/2026',
  'Navajo Nation Parks: normas, festivos e historia del parque, consultado el 23/12/2026', 'Navajo Nation Parks : règles, jours fériés et histoire du parc, consulté le 23/12/2026')),
 ('https://navajonationparks.org/rules-regulations/', _s(
  'Navajo Nation Parks: regras, consultado em 23/12/2026', 'Navajo Nation Parks: rules, checked on 23/12/2026', 'Navajo Nation Parks: normas, consultado el 23/12/2026', 'Navajo Nation Parks : règlement, consulté le 23/12/2026')),
 ('https://navajotours.com/tour-packages/', _s(
  'Antelope Canyon Navajo Tours: preços e regras do Upper em 2026, consultado em 23/12/2026', 'Antelope Canyon Navajo Tours: Upper prices and rules in 2026, checked on 23/12/2026',
  'Antelope Canyon Navajo Tours: precios y normas del Upper en 2026, consultado el 23/12/2026', 'Antelope Canyon Navajo Tours : tarifs et règles de l’Upper en 2026, consulté le 23/12/2026')),
 ('https://antelopecanyon.com/faq', _s(
  'Antelope Canyon Tours: preço do Upper e desconto de inverno de 2027', 'Antelope Canyon Tours: Upper price and 2027 winter discount', 'Antelope Canyon Tours: precio del Upper y descuento de invierno de 2027', 'Antelope Canyon Tours : tarif de l’Upper et remise d’hiver 2027')),
 ('https://lowerantelope.com/general-tour/', _s(
  'Ken’s Tours: passeio e preço do Lower', 'Ken’s Tours: Lower tour and price', 'Ken’s Tours: visita y precio del Lower', 'Ken’s Tours : visite et tarif du Lower')),
 ('https://lowerantelope.com/terms-of-service/', _s(
  'Ken’s Tours: regras de bolsa, vídeo e horário, consultado em 23/12/2026', 'Ken’s Tours: rules on bags, video and time, checked on 23/12/2026', 'Ken’s Tours: normas de bolsos, vídeo y hora, consultado el 23/12/2026', 'Ken’s Tours : règles sur les sacs, la vidéo et l’heure, consulté le 23/12/2026')),
 ('https://www.antelopelowercanyon.com', _s(
  'Dixie’s Lower Antelope Canyon Tours: preço e horários', 'Dixie’s Lower Antelope Canyon Tours: price and hours', 'Dixie’s Lower Antelope Canyon Tours: precio y horarios', 'Dixie’s Lower Antelope Canyon Tours : tarif et horaires')),
 ('https://www.antelopelowercanyon.com/blog/antelope-canyon-during-off-peak-season', _s(
  'Dixie’s: passeios no inverno (17/12/2026)', 'Dixie’s: winter tours (17/12/2026)', 'Dixie’s: visitas en invierno (17/12/2026)', 'Dixie’s : visites en hiver (17/12/2026)')),
 ('https://lower-antelope-canyon.com/lower-antelope-canyon-december-january-february.html', _s(
  'Lower-antelope-canyon.com: fechamento anunciado de 9 a 22/01/2027', 'Lower-antelope-canyon.com: reported closure, 9 to 22/01/2027', 'Lower-antelope-canyon.com: cierre anunciado del 9 al 22/01/2027', 'Lower-antelope-canyon.com : fermeture annoncée du 9 au 22/01/2027')),
 ('https://gentlyyonder.com/articles/where-to-book-antelope-canyon-tour.html', _s(
  'Gently Yonder: preços para 16/01/2027, lidos em 10/12/2026', 'Gently Yonder: prices for 16/01/2027, read on 10/12/2026', 'Gently Yonder: precios para el 16/01/2027, leídos el 10/12/2026', 'Gently Yonder : tarifs pour le 16/01/2027, relevés le 10/12/2026')),
 ('https://www.headout.com/tour/29647/united-states/page/antelope-canyon-x-admission-ticket', _s(
  'Headout: preço e regras do Canyon X', 'Headout: Canyon X price and rules', 'Headout: precio y normas de Canyon X', 'Headout : tarif et règles de Canyon X')),
 ('https://adventuresofaplusk.com/antelope-canyon-x-tour/', _s(
  'Adventures of A+K: como reservar o Canyon X (07/06/2026)', 'Adventures of A+K: how to book Canyon X (07/06/2026)', 'Adventures of A+K: cómo reservar Canyon X (07/06/2026)', 'Adventures of A+K : comment réserver Canyon X (07/06/2026)')),
 ('https://slotcanyonguide.com/antelope-canyon/', _s(
  'Slot Canyon Guide: feixes de luz e quando reservar', 'Slot Canyon Guide: light beams and when to book', 'Slot Canyon Guide: rayos de luz y cuándo reservar', 'Slot Canyon Guide : rayons de lumière et quand réserver')),
 ('https://slotcanyonguide.com/page-arizona/weather/', _s(
  'Slot Canyon Guide: clima de Page, mês a mês', 'Slot Canyon Guide: Page weather month by month', 'Slot Canyon Guide: clima de Page, mes a mes', 'Slot Canyon Guide : climat de Page, mois par mois')),
 ('https://pixidia.com/en/upper-or-lower-antelope-canyon-which-to-book-2026/', _s(
  'Pixidia: Upper ou Lower, comparação (22/10/2026)', 'Pixidia: Upper or Lower compared (22/10/2026)', 'Pixidia: Upper o Lower, comparación (22/10/2026)', 'Pixidia : Upper ou Lower, comparaison (22/10/2026)')),
 ('https://www.pagearizona.com/kayaking-lake-powell', _s(
  'PageArizona.com: caiaque no Lake Powell, distâncias e preços', 'PageArizona.com: kayaking Lake Powell, distances and prices', 'PageArizona.com: kayak en Lake Powell, distancias y precios', 'PageArizona.com : kayak sur le lac Powell, distances et prix')),
 ('https://lakepowellnavigator.com/blog/antelope-canyon-by-boat/', _s(
  'Lake Powell Navigator: barco e caiaque (08/12/2026)', 'Lake Powell Navigator: boat and kayak (08/12/2026)', 'Lake Powell Navigator: barco y kayak (08/12/2026)', 'Lake Powell Navigator : bateau et kayak (08/12/2026)')),
 ('https://horseshoebend.com/parking-fees/', _s(
  'Horseshoe Bend: estacionamento da cidade de Page (18/06/2026)', 'Horseshoe Bend: City of Page parking (18/06/2026)', 'Horseshoe Bend: aparcamiento de la ciudad de Page (18/06/2026)', 'Horseshoe Bend : parking de la ville de Page (18/06/2026)')),
 ('https://cityofpage.org/wp-content/uploads/2026/07/2026-Consolidated-Fee-Schedule-FINAL.pdf', _s(
  'Cidade de Page: tabela de taxas aprovada em 10/06/2026', 'City of Page: fee schedule adopted on 10/06/2026', 'Ciudad de Page: tabla de tasas aprobada el 10/06/2026', 'Ville de Page : barème adopté le 10/06/2026')),
 ('https://www.nps.gov/glca/planyourvisit/horseshoe-bend.htm', _s(
  'Serviço de Parques dos EUA: trilha, grades e calor em Horseshoe Bend', 'US National Park Service: trail, railings and heat at Horseshoe Bend', 'Servicio de Parques de EE. UU.: sendero, barandillas y calor en Horseshoe Bend', 'Service des parcs des États-Unis : sentier, garde-corps et chaleur à Horseshoe Bend')),
 ('https://www.nps.gov/glca/learn/news/20220303.htm', _s(
  'Serviço de Parques dos EUA: queda fatal em 14/02/2022', 'US National Park Service: fatal fall on 14/02/2022', 'Servicio de Parques de EE. UU.: caída mortal el 14/02/2022', 'Service des parcs des États-Unis : chute mortelle le 14/02/2022')),
 ('https://navajotimes.com/reznews/blotter/man-dies-in-fall-from-horseshoe-bend', _s(
  'Navajo Times: queda fatal em maio de 2018', 'Navajo Times: fatal fall in May 2018', 'Navajo Times: caída mortal en mayo de 2018', 'Navajo Times : chute mortelle en mai 2018')),
 ('https://www.ksl.com/article/46456413/california-girl-dies-in-fall-from-scenic-arizona-utah-overlook', _s(
  'KSL: queda fatal em dezembro de 2018', 'KSL: fatal fall in December 2018', 'KSL: caída mortal en diciembre de 2018', 'KSL : chute mortelle en décembre 2018')),
 ('https://antelopeslotcanyon.tours/guides/antelope-canyon-flash-floods/', _s(
  'Antelopeslotcanyon.tours: enchentes, alerta de 26/06/2026 e reembolso', 'Antelopeslotcanyon.tours: floods, the 26/06/2026 warning and refunds', 'Antelopeslotcanyon.tours: crecidas, alerta del 26/06/2026 y reembolso', 'Antelopeslotcanyon.tours : crues, alerte du 26/06/2026 et remboursement')),
 ('https://navajotours.com/blog/lake-powell-rainfall-antelope-canyon-tours/', _s(
  'Navajo Tours: as chuvas de outubro e o parque aberto (02/11/2026)', 'Navajo Tours: the October rains and the park open (02/11/2026)', 'Navajo Tours: las lluvias de octubre y el parque abierto (02/11/2026)', 'Navajo Tours : les pluies d’octobre et le parc ouvert (02/11/2026)')),
 ('https://www.pbs.org/newshour/nation/lake-powell-hits-record-low-threatening-key-water-and-electricity-supply-for-millions', _s(
  'AP, na PBS: recorde de baixa do Lake Powell (16/08/2026)', 'AP, via PBS: Lake Powell’s record low (16/08/2026)', 'AP, en PBS: mínimo histórico de Lake Powell (16/08/2026)', 'AP, sur PBS : niveau record du lac Powell (16/08/2026)')),
 ('https://www.usbr.gov/uc/water/crsp/studies/24Month_12_ucb.pdf', _s(
  'Bureau of Reclamation: nível do Lake Powell em novembro de 2026', 'Bureau of Reclamation: Lake Powell level in November 2026', 'Bureau of Reclamation: nivel de Lake Powell en noviembre de 2026', 'Bureau of Reclamation : niveau du lac Powell en novembre 2026')),
 ('https://www.antelopelowercanyon.com/blog/3-great-ways-on-how-to-get-to-page-arizona', _s(
  'Dixie’s: distâncias até Page', 'Dixie’s: distances to Page', 'Dixie’s: distancias a Page', 'Dixie’s : distances jusqu’à Page')),
 ('https://www.cityofpage.org/airport', _s(
  'Cidade de Page: aeroporto e voos', 'City of Page: airport and flights', 'Ciudad de Page: aeropuerto y vuelos', 'Ville de Page : aéroport et vols')),
 ('https://worldairlinenews.com/2026/03/19/contour-airlines-announces-new-nonstop-service-from-page-arizona-to-las-vegas-nevada/', _s(
  'World Airline News: voo de Las Vegas a Page (19/03/2026)', 'World Airline News: Las Vegas to Page flight (19/03/2026)', 'World Airline News: vuelo de Las Vegas a Page (19/03/2026)', 'World Airline News : vol Las Vegas-Page (19/03/2026)')),
 ('https://opvp.navajo-nsn.gov/260307-daylight-savings-times/', _s(
  'Governo da Nação Navajo: horário de verão (março de 2026)', 'Navajo Nation government: daylight saving time (March 2026)', 'Gobierno de la Nación Navajo: horario de verano (marzo de 2026)', 'Gouvernement de la Nation navajo : heure d’été (mars 2026)')),
 ('https://www.gov.uk/foreign-travel-advice/usa', _s(
  'Governo do Reino Unido: conselhos para os Estados Unidos (20/11/2026), consultado em 23/12/2026', 'UK Government: USA travel advice (20/11/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Estados Unidos (20/11/2026), consultado el 23/12/2026', 'Gouvernement du Royaume-Uni : conseils pour les États-Unis (20/11/2026), consulté le 23/12/2026')),
 ('https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visa-waiver-program.html', _s(
  'Departamento de Estado dos EUA: países com isenção de visto', 'U.S. Department of State: Visa Waiver Program countries', 'Departamento de Estado de EE. UU.: países con exención de visado', 'Département d’État des États-Unis : pays exemptés de visa')),
 ('https://travel.state.gov/content/travel/en/us-visas/visa-information-resources/fees/fees-visa-services.html', _s(
  'Departamento de Estado dos EUA: taxas de visto', 'U.S. Department of State: visa fees', 'Departamento de Estado de EE. UU.: tasas de visado', 'Département d’État des États-Unis : frais de visa')),
 ('https://public-inspection.federalregister.gov/2026-20185.pdf', _s(
  'Federal Register: taxa do ESTA para 2027 (01/10/2026)', 'Federal Register: ESTA fee for 2027 (01/10/2026)', 'Federal Register: tasa del ESTA para 2027 (01/10/2026)', 'Federal Register : frais de l’ESTA pour 2027 (01/10/2026)')),
 ('https://en.wikipedia.org/wiki/Antelope_Canyon', _s(
  'Wikipédia: Antelope Canyon, medidas e enchentes de 1997 e 2010', 'Wikipedia: Antelope Canyon, size and the 1997 and 2010 floods', 'Wikipedia: Antelope Canyon, medidas y crecidas de 1997 y 2010', 'Wikipédia : Antelope Canyon, dimensions et crues de 1997 et 2010')),
 ('https://navajotours.com/tourist-resources/antelope-canyon-history/', _s(
  'Navajo Tours: nome e parque tribal em 1997', 'Navajo Tours: the name and the 1997 tribal park', 'Navajo Tours: el nombre y el parque tribal en 1997', 'Navajo Tours : le nom et le parc tribal en 1997')),
 ('https://www.upperantelope.com/article/the-history-of-antelope-canyon-from-navajo-land-to-global-landmark', _s(
  'Upperantelope.com: a origem da rocha e a história oral', 'Upperantelope.com: the origin of the rock and oral history', 'Upperantelope.com: el origen de la roca y la historia oral', 'Upperantelope.com : l’origine de la roche et l’histoire orale')),
 ('https://navajotimes.com/biz/blessing-ceremony-reopens-antelope-canyon/', _s(
  'Navajo Times: reabertura em 12/07/2021 (22/07/2021)', 'Navajo Times: reopening on 12/07/2021 (22/07/2021)', 'Navajo Times: reapertura el 12/07/2021 (22/07/2021)', 'Navajo Times : réouverture le 12/07/2021 (22/07/2021)')),
 ('https://en.wikipedia.org/wiki/Page,_Arizona', _s(
  'Wikipédia: Page, fundação e altitude', 'Wikipedia: Page, founding and elevation', 'Wikipedia: Page, fundación y altitud', 'Wikipédia : Page, fondation et altitude')),
 ('https://en.wikipedia.org/wiki/Glen_Canyon_Dam', _s(
  'Wikipédia: represa de Glen Canyon', 'Wikipedia: Glen Canyon Dam', 'Wikipedia: presa de Glen Canyon', 'Wikipédia : barrage de Glen Canyon')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Antelope Canyon e Horseshoe Bend — o corredor de arenito e a curva do rio Colorado',
 headline='Antelope Canyon e Horseshoe Bend: qual cânion reservar, preço, feixes de luz e regras',
 kick='Cânions · Page, Arizona',
 resumo='No Antelope Canyon só se entra com guia navajo, e convém reservar. Os passeios vão de uns 69 a 120 dólares (dez. 2026). Horseshoe Bend é livre: paga-se 10 dólares pelo carro e anda-se 2,4 km. Abril, maio e outubro são os melhores meses. Chuva forte fecha o cânion.',
 seo_t='Antelope Canyon e Horseshoe Bend: preço e reserva | WAS',
 seo_d='Upper, Lower, Canyon X ou caiaque? Preços, reserva, feixes de luz, regras de bolsa e vídeo, hora certa e como chegar a Antelope Canyon e Horseshoe Bend.',
 cats='Desertos, Cânions, Cultura indígena',
 lead='O caminho termina na beira. Embaixo, o rio Colorado dá a volta inteira numa rocha avermelhada, em forma de ferradura, e a água parece imóvel de tão longe. As pessoas chegam conversando e baixam a voz. A poucos quilômetros dali, outro grupo anda em fila por um corredor de arenito tão estreito que dá para encostar nos dois lados com os braços abertos.',
 alt='Curva do rio Colorado em forma de ferradura vista do alto, com água verde-escura em volta de uma rocha avermelhada, paredões de arenito e céu com nuvens brancas',
 cap='Horseshoe Bend, a curva do rio Colorado perto de Page.',
 intro=['São dois passeios diferentes, com Page como base. O Antelope Canyon fica em terra navajo e só se visita com guia. Horseshoe Bend é um mirante: você estaciona, anda 2,4 km ida e volta e vê sozinho. Dá para fazer os dois no mesmo dia.',
        'Qual cânion escolher? O Upper é plano por dentro e tem os feixes de luz, mas é o mais caro e cheio. O Lower é mais estreito, com escadas de metal. O Canyon X é mais tranquilo e barato. Pelo lago, de caiaque, você rema até a parte de baixo e segue a pé, mas não é o trecho das fotos famosas.'],
 facts=[('Onde', 'Page e LeChee, norte do Arizona'), ('Guia', 'obrigatório no Antelope Canyon'), ('Taxa navajo', '15 dólares por pessoa, por local, por dia'),
        ('Horseshoe Bend', '10 dólares por carro, sem reserva'), ('Temporada', 'abril, maio e outubro'), ('Tempo', 'de 1 a 2 dias')],
 stats=[('300 m', 'de queda em Horseshoe Bend, cerca de'), ('2,4 km', 'de trilha até o mirante, ida e volta'), ('407 m', 'de comprimento no Lower'), ('200 m', 'de comprimento no Upper')],
 todo_p='Reserve no site do operador, e só nos que estão na lista dos parques navajo. Os preços abaixo são por adulto, vistos em dezembro de 2026.',
 todo=[('O mais famoso', 'Upper Antelope Canyon', 'A Navajo Tours cobra 100 dólares com a taxa, e 120 no horário das 11h40. A Antelope Canyon Tours vende a partir de 95. São cerca de 60 minutos no cânion, mais o transporte. A saída tem uns 150 degraus para descer. Cadeira de rodas não entra.'),
       ('O das escadas', 'Lower Antelope Canyon', 'A Ken’s e a Dixie’s cobram 80,50 dólares, com taxas. Dura de 50 a 90 minutos. Dois guias de reserva falam em fechamento para manutenção de 9 a 22 de janeiro de 2027. O site da Dixie’s diz que abre todo o inverno. Se for nessas datas, pergunte antes.'),
       ('O mais calmo', 'Antelope Canyon X', 'Aparece a partir de 69 dólares, com a taxa navajo. São 1 h 30, sem escada de mão. As vagas abrem por trimestre no site da Taadidiin Tours: as de abril a junho, em 1º de janeiro.'),
       ('Pela água', 'Caiaque no Lake Powell', 'Você sai da rampa de Antelope Point e rema uns 8 km, ida e volta. Com guia, são de 4 a 5 horas e de 85 a 120 dólares. O carro paga mais 30 dólares. Também dá para alugar e ir sozinho. A descida até a água é íngreme e cheia de pedras.'),
       ('O mirante', 'Horseshoe Bend', 'Abre do nascer ao pôr do sol, todo dia. O caminho é firme e serve para cadeira de rodas. Não há água nem sombra no mirante. Se o estacionamento lotar, pedem para voltar mais tarde. Não pare na US-89: há multa e guincho.')],
 map_p='O mapa mostra o Upper Antelope Canyon, o Lower Antelope, Horseshoe Bend e Page. Posições aproximadas.',
 map_alt='Mapa da região de Page, no Arizona, com o Upper Antelope Canyon, o Lower Antelope, Horseshoe Bend e Page',
 when=['Abril e outubro têm máxima de 22 °C, e maio, de 27. Em julho faz 36 °C, e de julho a setembro as tempestades podem fechar os cânions. Em janeiro faz 7 °C de dia e 3 abaixo de zero à noite, com pouca gente. Os parques navajo fecham no Dia de Ação de Graças, no dia seguinte, em 25 de dezembro e em 1º de janeiro.',
       'Os feixes de luz são coisa do Upper. Eles aparecem do fim de março ao começo de outubro, entre 11h e 13h, só com sol, e são mais fortes em junho. Ninguém garante. Para esse horário no verão, reserve de 4 a 6 semanas antes. A Navajo Tours só abre vagas de 1 a 2 meses antes.'],
 get_p='Cuidado com o relógio. Page e os passeios usam a hora de Phoenix o ano todo. A Nação Navajo adota o horário de verão e fica uma hora à frente de março a novembro, e Utah também. O celular pode pegar a hora errada: acerte à mão para Phoenix.',
 get=[('De Las Vegas', 'São cerca de 440 km, 4 h 30 de carro. A Contour também voa direto a Page desde 2 de julho de 2026, com quatro voos por semana no anúncio.'),
      ('De Phoenix ou Flagstaff', 'De Phoenix são cerca de 440 km, 4 h 30, e há voo da Contour. De Flagstaff são uns 220 km pela US-89, 2 h 15.'),
      ('De Monument Valley', 'São cerca de 200 km, de 2 h 15 a 2 h 30. É a volta clássica pela região. Lá vale o horário navajo, então refaça as contas antes de marcar o passeio.')],
 cost=['A taxa navajo de 15 dólares às vezes já está no preço, às vezes é paga na hora: pergunte. Ela vale por local e por dia, então dois cânions são duas taxas. Fazer o Upper e o Lower custa uns 180 dólares por pessoa. Para janeiro de 2027, um operador do Upper aparecia por 119 dólares com tudo, e outro anunciava desconto de 5 de janeiro a 28 de fevereiro. Não achamos tabela completa de 2027. Em Horseshoe Bend, carro ou motorhome paga 10 dólares e moto 5. Os passes dos parques nacionais não valem em nenhum dos dois.',
       'Brasileiros precisam do visto de turista, de 185 dólares. Britânicos, franceses, espanhóis e portugueses viajam com o ESTA, de 40,62 dólares, por até 90 dias. O passaporte tem de valer até o fim da viagem. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos não publicam aviso sobre o próprio país. O Reino Unido não desaconselha nenhuma área. A página dele, mudada em 20 de novembro de 2026 para tirar um alerta de atrasos nos voos, considera muito provável uma tentativa de atentado no país e diz que crime violento raramente atinge turistas.',
       'A água é o maior perigo no cânion. Em 12 de agosto de 1997, uma enchente matou onze turistas no Lower. A tempestade caiu a uns 11 km dali, e quase não choveu no local. Hoje os operadores acompanham o tempo e cancelam. Em 26 de junho de 2026 houve alerta de enchente para a área. Se o operador cancela por chuva, devolve o dinheiro.',
       'Em Horseshoe Bend, só a plataforma tem grade. No resto da borda não há nada, e a queda é de cerca de 300 metros. Houve mortes em maio e em dezembro de 2018 e em fevereiro de 2022. Fique longe da beira, segure as crianças e não ande para trás para tirar foto. Leve água: no verão, o chão fica mais quente que o ar.',
       'As regras mudam por operador. No Lower, a Ken’s não deixa entrar bolsa, mochila nem bastão de selfie, e proíbe filmar. No Upper, a Navajo Tours aceita só bolsa transparente e proíbe tripé. Drone, cachorro e bebida alcoólica também não. O lugar é sagrado para os navajos: não risque nem escale. Emergência: 911.'],
 nature=['A rocha é o arenito Navajo, que foi duna há uns 190 milhões de anos. A água das enchentes entrou nas rachaduras e poliu as paredes, e continua fazendo isso. O cânion tem cerca de 37 metros de fundo. Em 30 de julho de 2010, duas enchentes no mesmo dia cercaram visitantes no Upper, sem mortes.',
         'O Lake Powell chegou ao nível mais baixo desde que encheu, 1.072,9 metros acima do mar, em 15 de agosto de 2026. As chuvas do outono ajudaram. No fim de novembro estava em 1.079,4 metros, com 28% da capacidade útil. O passeio de barco de Wahweap ao cânion estava suspenso, e o de Antelope Point funcionava. Pergunte antes.'],
 hist=['O nome navajo do Upper é Tsé bighánílíní, algo como “onde a água corre pela rocha”. As famílias de LeChee usavam a área como pasto de inverno, e antílopes viviam aqui. A história oral conta que uma menina, Sue Tsosie, achou a entrada por volta de 1931, cuidando das ovelhas. Não há registro que confirme.',
       'Page nasceu em 1957, como acampamento de quem construía a represa de Glen Canyon. A obra acabou em 1966, e o lago cobriu cânions inteiros. O Antelope virou parque tribal em 1997, no mesmo ano da enchente. Depois dela vieram escadas fixas e a visita sempre com guia. Na pandemia, ficou 485 dias fechado e reabriu em 12 de julho de 2021, com uma bênção.'],
 tl=[('1957', 'Page nasce como vila da obra da represa.'), ('1966', 'A represa de Glen Canyon fica pronta.'),
     ('1997', 'Uma enchente mata onze pessoas, e o cânion vira parque tribal.'), ('2021', 'O cânion reabre depois de 485 dias.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Antelope Canyon and Horseshoe Bend — the sandstone corridor and the curve of the Colorado',
 headline='Antelope Canyon and Horseshoe Bend: which canyon to book, prices, light beams and rules',
 kick='Canyons · Page, Arizona',
 resumo='You can only enter Antelope Canyon with a Navajo guide, and it is wise to book. Tours run from about $69 to $120 (Dec 2026). Horseshoe Bend is free to walk: $10 to park, then 2.4 km. April, May and October are the best months. Heavy rain closes the canyon.',
 seo_t='Antelope Canyon and Horseshoe Bend: prices, booking | WAS',
 seo_d='Upper, Lower, Canyon X or kayak? Prices, booking, light beams, bag and video rules, the right time zone and how to reach Antelope Canyon and Horseshoe Bend.',
 cats='Deserts, Canyons, Indigenous culture',
 lead='The path ends at the edge. Below, the Colorado River goes all the way round a reddish rock, in the shape of a horseshoe, and from this far up the water looks still. People arrive talking and lower their voices. A few kilometres away, another group walks in single file through a sandstone corridor so narrow that you can touch both sides with your arms out.',
 alt='Horseshoe-shaped bend of the Colorado River seen from above, with dark green water around a reddish rock, sandstone cliffs and a sky with white clouds',
 cap='Horseshoe Bend, the curve of the Colorado River near Page.',
 intro=['These are two different visits, with Page as the base. Antelope Canyon is on Navajo land, and you can only see it with a guide. Horseshoe Bend is a viewpoint: you park, walk 2.4 km there and back, and see it on your own. You can do both in one day.',
        'Which canyon should you pick? Upper is flat inside and has the light beams, but it is the most expensive and the busiest. Lower is narrower, with metal stairs. Canyon X is quieter and cheaper. By kayak, from the lake, you paddle to the lower end and carry on on foot, but it is not the stretch in the famous photos.'],
 facts=[('Where', 'Page and LeChee, northern Arizona'), ('Guide', 'compulsory in Antelope Canyon'), ('Navajo fee', '$15 per person, per location, per day'),
        ('Horseshoe Bend', '$10 per car, no booking'), ('Season', 'April, May and October'), ('Time', '1 to 2 days')],
 stats=[('300 m', 'drop at Horseshoe Bend, about'), ('2.4 km', 'walk to the viewpoint and back'), ('407 m', 'length of Lower'), ('200 m', 'length of Upper')],
 todo_p='Book on the operator’s own site, and only with those on the Navajo parks list. The prices below are per adult, seen in December 2026.',
 todo=[('The famous one', 'Upper Antelope Canyon', 'Navajo Tours charges $100 with the fee, and $120 for the 11.40am slot. Antelope Canyon Tours sells from $95. You get about 60 minutes at the canyon, plus the drive. The way out has some 150 steps down. No wheelchair access.'),
       ('The one with stairs', 'Lower Antelope Canyon', 'Ken’s and Dixie’s both charge $80.50, fees included. It takes 50 to 90 minutes. Two booking guides report a maintenance closure from 9 to 22 January 2027. Dixie’s own site says it stays open all winter. If those are your dates, ask first.'),
       ('The quieter one', 'Antelope Canyon X', 'On sale from $69, Navajo fee included. It takes 1 h 30, with no ladders. Places are released by quarter on the Taadidiin Tours site: those for April to June open on 1 January.'),
       ('By water', 'Kayaking on Lake Powell', 'You set off from the Antelope Point ramp and paddle about 8 km there and back. With a guide it takes 4 to 5 hours and costs $85 to $120. The car pays another $30. You can also rent and go alone. The way down to the water is steep and rocky.'),
       ('The viewpoint', 'Horseshoe Bend', 'Open from sunrise to sunset, every day. The path is firm and works for wheelchairs. There is no water, and no shade at the viewpoint. If the car park is full, you are asked to come back later. Do not stop on US-89: cars are fined and towed.')],
 map_p='The map shows Upper Antelope Canyon, Lower Antelope, Horseshoe Bend and Page. Positions are approximate.',
 map_alt='Map of the Page area in Arizona with Upper Antelope Canyon, Lower Antelope, Horseshoe Bend and Page',
 when=['April and October have highs of 22 °C, and May 27. July reaches 36 °C, and from July to September storms can close the canyons. In January it is 7 °C by day and 3 below zero at night, with few people. Navajo parks close on Thanksgiving, the day after it, 25 December and 1 January.',
       'The light beams belong to Upper. They show from late March to early October, between 11am and 1pm, only in sunshine, and are strongest in June. Nobody guarantees them. For that slot in summer, book 4 to 6 weeks ahead. Navajo Tours only opens places 1 to 2 months ahead.'],
 get_p='Watch the clock. Page and the tours use Phoenix time all year. The Navajo Nation uses daylight saving time and is one hour ahead from March to November, and so is Utah. Your phone may pick up the wrong time: set it to Phoenix by hand.',
 get=[('From Las Vegas', 'It is about 440 km, 4 h 30 by car. Contour has also flown direct to Page since 2 July 2026, with four flights a week when it was announced.'),
      ('From Phoenix or Flagstaff', 'From Phoenix it is about 440 km, 4 h 30, and Contour flies there. From Flagstaff it is some 220 km on US-89, 2 h 15.'),
      ('From Monument Valley', 'It is about 200 km, 2 h 15 to 2 h 30. This is the classic loop of the region. Navajo time applies there, so do the sums again before you book a tour.')],
 cost=['The $15 Navajo fee is sometimes in the price and sometimes paid on the day: ask. It counts per location and per day, so two canyons mean two fees. Doing both Upper and Lower costs about $180 per person. For January 2027 one Upper operator was listed at $119 all in, and another advertised a discount from 5 January to 28 February. We found no full price list for 2027. At Horseshoe Bend a car or motorhome pays $10 and a motorcycle $5. National park passes are not valid at either place.',
       'British, French, Spanish and Portuguese travellers use an ESTA, which costs $40.62 and covers up to 90 days. Brazilians need the tourist visa, at $185. Your passport must be valid until the trip ends. Confirm with immigration before you buy a ticket.'],
 safe=['The United States publishes no advice about its own country. The United Kingdom advises against no area. Its page, changed on 20 November 2026 to remove a notice about flight delays, considers an attempted attack in the country very likely and says violent crime rarely affects tourists.',
       'Water is the biggest danger in the canyon. On 12 August 1997 a flood killed eleven tourists in Lower. The storm fell about 11 km away, and it hardly rained on the spot. Today the operators watch the weather and cancel. On 26 June 2026 there was a flood warning for the area. If the operator cancels for rain, you get your money back.',
       'At Horseshoe Bend only the platform has a railing. Along the rest of the rim there is nothing, and the drop is about 300 metres. People died in May and December 2018 and in February 2022. Keep away from the edge, hold on to children and never step backwards for a photo. Bring water: in summer the ground is hotter than the air.',
       'Rules vary by operator. In Lower, Ken’s allows no bags, backpacks or selfie sticks, and bans filming. In Upper, Navajo Tours accepts only see-through bags and bans tripods. No drones, dogs or alcohol either. The place is sacred to the Navajo: do not scratch or climb the rock. Emergencies: 911.'],
 nature=['The rock is Navajo sandstone, which was dunes some 190 million years ago. Flood water got into the cracks and polished the walls, and it is still doing so. The canyon is about 37 metres deep. On 30 July 2010, two floods on the same day trapped visitors in Upper, with no deaths.',
         'Lake Powell reached its lowest level since it filled, 1,072.9 metres above sea level, on 15 August 2026. The autumn rains helped. At the end of November it stood at 1,079.4 metres, with 28% of its usable capacity. The boat tour from Wahweap to the canyon was suspended, and the one from Antelope Point was running. Ask before you go.'],
 hist=['The Navajo name for Upper is Tsé bighánílíní, roughly “where water runs through rock”. The families of LeChee used the area as winter pasture, and pronghorn antelope lived here. Oral history says a girl, Sue Tsosie, found the entrance around 1931 while herding sheep. No record confirms it.',
       'Page began in 1957 as a camp for the people building Glen Canyon Dam. The work ended in 1966, and the lake covered whole canyons. Antelope became a tribal park in 1997, the same year as the flood. After it came fixed stairs and visits always with a guide. In the pandemic it was closed for 485 days and reopened on 12 July 2021, with a blessing.'],
 tl=[('1957', 'Page begins as a town for the dam workers.'), ('1966', 'Glen Canyon Dam is finished.'),
     ('1997', 'A flood kills eleven people, and the canyon becomes a tribal park.'), ('2021', 'The canyon reopens after 485 days.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Antelope Canyon y Horseshoe Bend — el pasillo de arenisca y la curva del río Colorado',
 headline='Antelope Canyon y Horseshoe Bend: qué cañón reservar, precio, rayos de luz y normas',
 kick='Cañones · Page, Arizona',
 resumo='En Antelope Canyon solo se entra con guía navajo, y conviene reservar. Las visitas van de unos 69 a 120 dólares (dic. 2026). Horseshoe Bend es libre: pagas 10 dólares por el coche y caminas 2,4 km. Abril, mayo y octubre son los mejores meses. La lluvia fuerte cierra el cañón.',
 seo_t='Antelope Canyon y Horseshoe Bend: precio y reserva | WAS',
 seo_d='¿Upper, Lower, Canyon X o kayak? Precios, reserva, rayos de luz, normas de bolsos y vídeo, la hora correcta y cómo llegar a Antelope y Horseshoe Bend.',
 cats='Desiertos, Cañones, Cultura indígena',
 lead='El camino termina en el borde. Abajo, el río Colorado da la vuelta entera a una roca rojiza, en forma de herradura, y el agua parece quieta de tan lejos. La gente llega hablando y baja la voz. A pocos kilómetros, otro grupo camina en fila por un pasillo de arenisca tan estrecho que puedes tocar los dos lados con los brazos abiertos.',
 alt='Curva del río Colorado en forma de herradura vista desde arriba, con agua verde oscura alrededor de una roca rojiza, paredes de arenisca y cielo con nubes blancas',
 cap='Horseshoe Bend, la curva del río Colorado cerca de Page.',
 intro=['Son dos visitas distintas, con Page como base. Antelope Canyon está en tierra navajo y solo se visita con guía. Horseshoe Bend es un mirador: aparcas, caminas 2,4 km ida y vuelta y lo ves por tu cuenta. Puedes hacer los dos el mismo día.',
        '¿Qué cañón elegir? El Upper es llano por dentro y tiene los rayos de luz, pero es el más caro y lleno. El Lower es más estrecho, con escaleras de metal. Canyon X es más tranquilo y barato. Por el lago, en kayak, remas hasta la parte de abajo y sigues a pie, pero no es el tramo de las fotos famosas.'],
 facts=[('Dónde', 'Page y LeChee, norte de Arizona'), ('Guía', 'obligatorio en Antelope Canyon'), ('Tasa navajo', '15 dólares por persona, por lugar y por día'),
        ('Horseshoe Bend', '10 dólares por coche, sin reserva'), ('Temporada', 'abril, mayo y octubre'), ('Tiempo', 'de 1 a 2 días')],
 stats=[('300 m', 'de caída en Horseshoe Bend, más o menos'), ('2,4 km', 'de sendero al mirador, ida y vuelta'), ('407 m', 'de largo en el Lower'), ('200 m', 'de largo en el Upper')],
 todo_p='Reserva en la web del operador, y solo con los que están en la lista de los parques navajo. Los precios de abajo son por adulto, vistos en diciembre de 2026.',
 todo=[('El más famoso', 'Upper Antelope Canyon', 'Navajo Tours cobra 100 dólares con la tasa, y 120 en el turno de las 11:40. Antelope Canyon Tours vende desde 95. Son unos 60 minutos en el cañón, más el transporte. La salida tiene unos 150 escalones de bajada. No entran sillas de ruedas.'),
       ('El de las escaleras', 'Lower Antelope Canyon', 'Ken’s y Dixie’s cobran 80,50 dólares, con tasas. Dura de 50 a 90 minutos. Dos guías de reservas hablan de un cierre por mantenimiento del 9 al 22 de enero de 2027. La web de Dixie’s dice que abre todo el invierno. Si vas en esas fechas, pregunta antes.'),
       ('El más tranquilo', 'Antelope Canyon X', 'Se vende desde 69 dólares, con la tasa navajo. Es 1 h 30, sin escaleras de mano. Las plazas salen por trimestre en la web de Taadidiin Tours: las de abril a junio, el 1 de enero.'),
       ('Por el agua', 'Kayak en Lake Powell', 'Sales de la rampa de Antelope Point y remas unos 8 km, ida y vuelta. Con guía son de 4 a 5 horas y de 85 a 120 dólares. El coche paga 30 dólares más. También puedes alquilar e ir por tu cuenta. La bajada hasta el agua es empinada y con piedras.'),
       ('El mirador', 'Horseshoe Bend', 'Abre del amanecer al atardecer, todos los días. El camino es firme y sirve para sillas de ruedas. No hay agua, ni sombra en el mirador. Si el aparcamiento se llena, te piden volver más tarde. No pares en la US-89: hay multa y grúa.')],
 map_p='El mapa muestra Upper Antelope Canyon, Lower Antelope, Horseshoe Bend y Page. Posiciones aproximadas.',
 map_alt='Mapa de la zona de Page, en Arizona, con Upper Antelope Canyon, Lower Antelope, Horseshoe Bend y Page',
 when=['Abril y octubre tienen máximas de 22 °C, y mayo, de 27. En julio se llega a 36 °C, y de julio a septiembre las tormentas pueden cerrar los cañones. En enero hace 7 °C de día y 3 bajo cero de noche, con poca gente. Los parques navajo cierran el Día de Acción de Gracias, el día siguiente, el 25 de diciembre y el 1 de enero.',
       'Los rayos de luz son cosa del Upper. Aparecen de finales de marzo a principios de octubre, entre las 11:00 y las 13:00, solo con sol, y son más fuertes en junio. Nadie los garantiza. Para ese turno en verano, reserva de 4 a 6 semanas antes. Navajo Tours solo abre plazas de 1 a 2 meses antes.'],
 get_p='Ojo con el reloj. Page y las visitas usan la hora de Phoenix todo el año. La Nación Navajo aplica el horario de verano y va una hora por delante de marzo a noviembre, y Utah también. El móvil puede coger la hora equivocada: ponlo a mano en Phoenix.',
 get=[('Desde Las Vegas', 'Son unos 440 km, 4 h 30 en coche. Contour también vuela directo a Page desde el 2 de julio de 2026, con cuatro vuelos por semana según el anuncio.'),
      ('Desde Phoenix o Flagstaff', 'Desde Phoenix son unos 440 km, 4 h 30, y hay vuelo de Contour. Desde Flagstaff son unos 220 km por la US-89, 2 h 15.'),
      ('Desde Monument Valley', 'Son unos 200 km, de 2 h 15 a 2 h 30. Es la vuelta clásica por la región. Allí vale la hora navajo, así que rehaz las cuentas antes de reservar la visita.')],
 cost=['La tasa navajo de 15 dólares a veces va en el precio y a veces se paga allí: pregunta. Cuenta por lugar y por día, así que dos cañones son dos tasas. Hacer el Upper y el Lower cuesta unos 180 dólares por persona. Para enero de 2027, un operador del Upper aparecía por 119 dólares con todo, y otro anunciaba descuento del 5 de enero al 28 de febrero. No encontramos una tabla completa de 2027. En Horseshoe Bend, un coche o autocaravana paga 10 dólares y una moto 5. Los pases de los parques nacionales no valen en ninguno de los dos.',
       'Españoles, franceses, portugueses y británicos viajan con el ESTA, de 40,62 dólares, hasta 90 días. Los brasileños necesitan el visado de turista, de 185 dólares. El pasaporte tiene que valer hasta el final del viaje. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos no publica avisos sobre su propio país. El Reino Unido no desaconseja ninguna zona. Su página, cambiada el 20 de noviembre de 2026 para quitar una alerta de retrasos en los vuelos, considera muy probable un intento de atentado en el país y dice que la delincuencia violenta rara vez afecta a turistas.',
       'El agua es el mayor peligro en el cañón. El 12 de agosto de 1997, una crecida mató a once turistas en el Lower. La tormenta cayó a unos 11 km, y allí casi no llovió. Hoy los operadores vigilan el tiempo y cancelan. El 26 de junio de 2026 hubo alerta de crecida en la zona. Si el operador cancela por lluvia, te devuelve el dinero.',
       'En Horseshoe Bend solo la plataforma tiene barandilla. En el resto del borde no hay nada, y la caída es de unos 300 metros. Hubo muertes en mayo y en diciembre de 2018 y en febrero de 2022. No te acerques al borde, sujeta a los niños y no camines hacia atrás para hacer una foto. Lleva agua: en verano, el suelo está más caliente que el aire.',
       'Las normas cambian según el operador. En el Lower, Ken’s no deja entrar con bolso, mochila ni palo de selfi, y prohíbe grabar vídeo. En el Upper, Navajo Tours solo acepta bolsos transparentes y prohíbe el trípode. Tampoco drones, perros ni alcohol. El lugar es sagrado para los navajos: no rayes ni escales la roca. Emergencias: 911.'],
 nature=['La roca es la arenisca Navajo, que fue duna hace unos 190 millones de años. El agua de las crecidas entró por las grietas y pulió las paredes, y lo sigue haciendo. El cañón tiene unos 37 metros de hondo. El 30 de julio de 2010, dos crecidas en el mismo día rodearon a visitantes en el Upper, sin muertos.',
         'Lake Powell llegó a su nivel más bajo desde que se llenó, 1072,9 metros sobre el mar, el 15 de agosto de 2026. Las lluvias de otoño ayudaron. A finales de noviembre estaba en 1079,4 metros, con el 28 % de su capacidad útil. El paseo en barco de Wahweap al cañón estaba suspendido, y el de Antelope Point funcionaba. Pregunta antes.'],
 hist=['El nombre navajo del Upper es Tsé bighánílíní, algo así como “donde el agua corre por la roca”. Las familias de LeChee usaban la zona como pasto de invierno, y aquí vivían antílopes. La historia oral cuenta que una niña, Sue Tsosie, encontró la entrada hacia 1931, mientras cuidaba las ovejas. Ningún registro lo confirma.',
       'Page nació en 1957, como campamento de quienes construían la presa de Glen Canyon. La obra acabó en 1966, y el lago cubrió cañones enteros. Antelope pasó a ser parque tribal en 1997, el mismo año de la crecida. Después llegaron las escaleras fijas y la visita siempre con guía. En la pandemia estuvo 485 días cerrado y reabrió el 12 de julio de 2021, con una bendición.'],
 tl=[('1957', 'Page nace como pueblo de la obra de la presa.'), ('1966', 'La presa de Glen Canyon queda terminada.'),
     ('1997', 'Una crecida mata a once personas, y el cañón pasa a ser parque tribal.'), ('2021', 'El cañón reabre tras 485 días.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Antelope Canyon et Horseshoe Bend — le couloir de grès et la boucle du Colorado',
 headline='Antelope Canyon et Horseshoe Bend : quel canyon réserver, prix, rayons de lumière et règles',
 kick='Canyons · Page, Arizona',
 resumo='On n’entre à Antelope Canyon qu’avec un guide navajo, et mieux vaut réserver. Les visites coûtent de 69 à 120 dollars environ (déc. 2026). Horseshoe Bend est libre : 10 dollars de parking, puis 2,4 km à pied. Avril, mai et octobre sont les meilleurs mois. La forte pluie ferme le canyon.',
 seo_t='Antelope Canyon et Horseshoe Bend : prix, réservation | WAS',
 seo_d='Upper, Lower, Canyon X ou kayak ? Prix, réservation, rayons de lumière, règles sur les sacs et la vidéo, heure locale et accès à Antelope et Horseshoe Bend.',
 cats='Déserts, Canyons, Culture autochtone',
 lead='Le chemin s’arrête au bord. En bas, le Colorado fait le tour complet d’un rocher rougeâtre, en forme de fer à cheval, et l’eau paraît immobile tant elle est loin. Les gens arrivent en parlant et baissent la voix. À quelques kilomètres, un autre groupe marche en file dans un couloir de grès si étroit que l’on touche les deux côtés en écartant les bras.',
 alt='Boucle du Colorado en forme de fer à cheval vue d’en haut, avec une eau vert foncé autour d’un rocher rougeâtre, des parois de grès et un ciel aux nuages blancs',
 cap='Horseshoe Bend, la boucle du Colorado près de Page.',
 intro=['Ce sont deux visites différentes, avec Page comme base. Antelope Canyon est en terre navajo et ne se visite qu’avec un guide. Horseshoe Bend est un belvédère : vous vous garez, vous marchez 2,4 km aller-retour et vous regardez par vous-même. Les deux tiennent dans une journée.',
        'Quel canyon choisir ? L’Upper est plat à l’intérieur et a les rayons de lumière, mais c’est le plus cher et le plus fréquenté. Le Lower est plus étroit, avec des escaliers en métal. Canyon X est plus calme et moins cher. Par le lac, en kayak, vous pagayez jusqu’à la partie basse et continuez à pied, mais ce n’est pas le passage des photos célèbres.'],
 facts=[('Où', 'Page et LeChee, nord de l’Arizona'), ('Guide', 'obligatoire à Antelope Canyon'), ('Droit navajo', '15 dollars par personne, par site et par jour'),
        ('Horseshoe Bend', '10 dollars par voiture, sans réservation'), ('Saison', 'avril, mai et octobre'), ('Durée', 'de 1 à 2 jours')],
 stats=[('300 m', 'de vide à Horseshoe Bend, environ'), ('2,4 km', 'de sentier jusqu’au belvédère, aller-retour'), ('407 m', 'de long pour le Lower'), ('200 m', 'de long pour l’Upper')],
 todo_p='Réservez sur le site de l’opérateur, et seulement auprès de ceux qui figurent sur la liste des parcs navajos. Les prix ci-dessous sont par adulte, vus en décembre 2026.',
 todo=[('Le plus célèbre', 'Upper Antelope Canyon', 'Navajo Tours demande 100 dollars avec le droit d’entrée, et 120 pour le créneau de 11 h 40. Antelope Canyon Tours vend à partir de 95. Comptez environ 60 minutes au canyon, plus le transport. La sortie compte quelque 150 marches à descendre. Pas d’accès en fauteuil roulant.'),
       ('Celui des escaliers', 'Lower Antelope Canyon', 'Ken’s et Dixie’s demandent 80,50 dollars, frais compris. La visite dure de 50 à 90 minutes. Deux guides de réservation parlent d’une fermeture pour entretien du 9 au 22 janvier 2027. Le site de Dixie’s dit que le canyon reste ouvert tout l’hiver. Si vous visez ces dates, demandez d’abord.'),
       ('Le plus calme', 'Antelope Canyon X', 'En vente à partir de 69 dollars, droit navajo compris. Comptez 1 h 30, sans échelle. Les places ouvrent par trimestre sur le site de Taadidiin Tours : celles d’avril à juin, le 1er janvier.'),
       ('Par l’eau', 'Kayak sur le lac Powell', 'Vous partez de la rampe d’Antelope Point et pagayez environ 8 km aller-retour. Avec un guide, comptez de 4 à 5 heures et de 85 à 120 dollars. La voiture paie 30 dollars de plus. On peut aussi louer et partir seul. La descente jusqu’à l’eau est raide et caillouteuse.'),
       ('Le belvédère', 'Horseshoe Bend', 'Ouvert du lever au coucher du soleil, tous les jours. Le chemin est ferme et convient aux fauteuils roulants. Il n’y a pas d’eau, ni d’ombre au belvédère. Si le parking est plein, on vous demande de revenir plus tard. Ne vous garez pas sur l’US-89 : amende et fourrière.')],
 map_p='La carte montre Upper Antelope Canyon, Lower Antelope, Horseshoe Bend et Page. Positions approximatives.',
 map_alt='Carte de la région de Page, en Arizona, avec Upper Antelope Canyon, Lower Antelope, Horseshoe Bend et Page',
 when=['Avril et octobre ont des maximales de 22 °C, et mai de 27. En juillet, il fait 36 °C, et de juillet à septembre les orages peuvent fermer les canyons. En janvier, il fait 7 °C le jour et 3 au-dessous de zéro la nuit, avec peu de monde. Les parcs navajos ferment à Thanksgiving, le lendemain, le 25 décembre et le 1er janvier.',
       'Les rayons de lumière, c’est à l’Upper. On les voit de fin mars à début octobre, entre 11 h et 13 h, seulement par beau temps, et ils sont plus forts en juin. Personne ne les garantit. Pour ce créneau en été, réservez de 4 à 6 semaines avant. Navajo Tours n’ouvre les places que de 1 à 2 mois avant.'],
 get_p='Attention à l’heure. Page et les visites suivent l’heure de Phoenix toute l’année. La Nation navajo passe à l’heure d’été et a une heure d’avance de mars à novembre, et l’Utah aussi. Votre téléphone peut capter la mauvaise heure : réglez-le à la main sur Phoenix.',
 get=[('Depuis Las Vegas', 'Comptez environ 440 km, 4 h 30 en voiture. Contour vole aussi sans escale vers Page depuis le 2 juillet 2026, avec quatre vols par semaine selon l’annonce.'),
      ('Depuis Phoenix ou Flagstaff', 'Depuis Phoenix, comptez environ 440 km, 4 h 30, et il y a un vol Contour. Depuis Flagstaff, quelque 220 km par l’US-89, 2 h 15.'),
      ('Depuis Monument Valley', 'Comptez environ 200 km, de 2 h 15 à 2 h 30. C’est la boucle classique de la région. Là-bas, on suit l’heure navajo : refaites le calcul avant de réserver la visite.')],
 cost=['Le droit navajo de 15 dollars est parfois dans le prix, parfois payé sur place : demandez. Il compte par site et par jour, donc deux canyons font deux droits. L’Upper et le Lower reviennent à environ 180 dollars par personne. Pour janvier 2027, un opérateur de l’Upper affichait 119 dollars tout compris, et un autre annonçait une remise du 5 janvier au 28 février. Nous n’avons pas trouvé de grille complète pour 2027. À Horseshoe Bend, une voiture ou un camping-car paie 10 dollars et une moto 5. Les pass des parcs nationaux ne valent dans aucun des deux.',
       'Français, Espagnols, Portugais et Britanniques voyagent avec l’ESTA, à 40,62 dollars, pour 90 jours au plus. Les Brésiliens doivent avoir le visa de tourisme, à 185 dollars. Le passeport doit rester valable jusqu’à la fin du voyage. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis ne publient pas d’avis sur leur propre pays. Le Royaume-Uni ne déconseille aucune zone. Sa page, modifiée le 20 novembre 2026 pour enlever une alerte sur des retards de vols, juge très probable une tentative d’attentat dans le pays et dit que la criminalité violente touche rarement les touristes.',
       'L’eau est le plus grand danger dans le canyon. Le 12 août 1997, une crue a tué onze touristes dans le Lower. L’orage était tombé à environ 11 km, et il n’avait presque pas plu sur place. Aujourd’hui, les opérateurs surveillent le temps et annulent. Le 26 juin 2026, une alerte de crue a visé la zone. Si l’opérateur annule pour la pluie, il vous rembourse.',
       'À Horseshoe Bend, seule la plateforme a un garde-corps. Sur le reste du bord, il n’y a rien, et le vide est d’environ 300 mètres. Des gens sont morts en mai et en décembre 2018 et en février 2022. Restez loin du bord, tenez les enfants et ne reculez jamais pour une photo. Prenez de l’eau : l’été, le sol est plus chaud que l’air.',
       'Les règles changent selon l’opérateur. Au Lower, Ken’s n’accepte ni sac, ni sac à dos, ni perche à selfie, et interdit de filmer. À l’Upper, Navajo Tours n’accepte que les sacs transparents et interdit le trépied. Pas de drone, de chien ni d’alcool non plus. Le lieu est sacré pour les Navajos : ne rayez pas la roche et n’y grimpez pas. Urgences : 911.'],
 nature=['La roche est le grès Navajo, qui était une dune il y a environ 190 millions d’années. L’eau des crues est entrée dans les fissures et a poli les parois, et elle continue. Le canyon a environ 37 mètres de profondeur. Le 30 juillet 2010, deux crues le même jour ont piégé des visiteurs dans l’Upper, sans faire de mort.',
         'Le lac Powell a atteint son niveau le plus bas depuis son remplissage, 1 072,9 mètres au-dessus de la mer, le 15 août 2026. Les pluies d’automne ont aidé. Fin novembre, il était à 1 079,4 mètres, avec 28 % de sa capacité utile. La sortie en bateau de Wahweap au canyon était suspendue, et celle d’Antelope Point fonctionnait. Demandez avant.'],
 hist=['Le nom navajo de l’Upper est Tsé bighánílíní, à peu près « là où l’eau court dans la roche ». Les familles de LeChee y menaient leurs bêtes l’hiver, et des antilopes vivaient ici. L’histoire orale raconte qu’une fillette, Sue Tsosie, a trouvé l’entrée vers 1931, en gardant les moutons. Aucune archive ne le confirme.',
       'Page est née en 1957, comme camp de ceux qui construisaient le barrage de Glen Canyon. Les travaux ont fini en 1966, et le lac a recouvert des canyons entiers. Antelope est devenu parc tribal en 1997, l’année même de la crue. Ensuite sont venus les escaliers fixes et la visite toujours guidée. Pendant la pandémie, il est resté fermé 485 jours et a rouvert le 12 juillet 2021, avec une bénédiction.'],
 tl=[('1957', 'Page naît comme ville du chantier du barrage.'), ('1966', 'Le barrage de Glen Canyon est terminé.'),
     ('1997', 'Une crue tue onze personnes, et le canyon devient parc tribal.'), ('2021', 'Le canyon rouvre après 485 jours.')],
 src=_src('fr'),
)
