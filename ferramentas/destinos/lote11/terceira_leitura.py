"""Terceira leitura do lote 11 (24/12/2026): trocas nos eNNN.py da conta 2, nas 4 línguas.
JÁ APLICADO. Rodar de novo não muda nada (pula o que já está trocado). Fontes e motivos: APLICAR.md, nesta pasta."""
import os, sys
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../conta2')
T = {}
def t(n, *pares): T.setdefault(n, []).extend(pares)

# ---------- e288 Kuélap: fronteira com o Equador (Canadá e Austrália) e número da ambulância
t(288,
 ('Chachapoyas e Kuélap ficam fora dessas áreas. Não confunda:', 'O Canadá também pede para evitar viagem não essencial a até 20 km da fronteira com o Equador, onde há minas terrestres, e a Austrália cita ali a região Amazonas. Chachapoyas e Kuélap ficam fora dessas áreas, a mais de 150 km dessa fronteira, pela nossa conta. Não confunda:'),
 ('Chachapoyas and Kuélap are outside those areas. Do not mix them up:', 'Canada also advises against non-essential travel within 20 km of the border with Ecuador, where there are landmines, and Australia names the Amazonas region there. Chachapoyas and Kuélap are outside those areas, more than 150 km from that border by our own measurement. Do not mix them up:'),
 ('Chachapoyas y Kuélap están fuera de esas zonas. No te confundas:', 'Canadá también pide evitar los viajes no esenciales a menos de 20 km de la frontera con Ecuador, donde hay minas terrestres, y Australia cita allí la región Amazonas. Chachapoyas y Kuélap están fuera de esas zonas, a más de 150 km de esa frontera según nuestro cálculo. No te confundas:'),
 ('Chachapoyas et Kuélap sont hors de ces zones. Ne vous y trompez pas :', 'Le Canada demande aussi d’éviter les voyages non essentiels à moins de 20 km de la frontière avec l’Équateur, où il y a des mines terrestres, et l’Australie y cite la région Amazonas. Chachapoyas et Kuélap sont hors de ces zones, à plus de 150 km de cette frontière selon notre calcul. Ne vous y trompez pas :'),
 ('ambulância 106, bombeiros 116. Fora', 'ambulância 106, bombeiros 116. Para ambulância, o Canadá indica o 116 e a Austrália, o 117. Fora'),
 ('ambulance 106, fire 116. Outside', 'ambulance 106, fire 116. For an ambulance, Canada gives 116 and Australia gives 117. Outside'),
 ('ambulancia 106, bomberos 116. Fuera', 'ambulancia 106, bomberos 116. Para una ambulancia, Canadá indica el 116 y Australia, el 117. Fuera'),
 ('ambulance 106, pompiers 116. Hors', 'ambulance 106, pompiers 116. Pour une ambulance, le Canada indique le 116 et l’Australie, le 117. Hors'))
# ---------- e289 Potosí: segurança das agências da mina; página britânica
t(289,
 ('O capacete não resolve isso.', 'O capacete não resolve isso. O Canadá avisa que não há norma oficial mínima de segurança para as agências de passeio, e a Austrália cita os passeios às minas de Potosí entre as atividades em que a segurança pode falhar.'),
 ('A helmet does not solve that.', 'A helmet does not solve that. Canada warns that there are no official minimum safety standards for tour operators, and Australia lists the Potosí mine tours among the activities where safety may fall short.'),
 ('El casco no arregla eso.', 'El casco no arregla eso. Canadá avisa de que no hay normas oficiales mínimas de seguridad para las agencias de excursiones, y Australia cita las visitas a las minas de Potosí entre las actividades en las que la seguridad puede fallar.'),
 ('Un casque n’y change rien.', 'Un casque n’y change rien. Le Canada prévient qu’il n’existe pas de norme officielle minimale de sécurité pour les agences d’excursions, et l’Australie cite les visites des mines de Potosí parmi les activités où la sécurité peut laisser à désirer.'),
 ('em Santa Cruz, no dia 12. Em Potosí', 'em Santa Cruz, no dia 12. A página britânica ainda falava nele em 24 de dezembro. Em Potosí'),
 ('in Santa Cruz, on the 12th. In Potosí', 'in Santa Cruz, on the 12th. The British page still mentioned it on 24 December. In Potosí'),
 ('en Santa Cruz, el día 12. En Potosí', 'en Santa Cruz, el día 12. La página británica aún lo mencionaba el 24 de diciembre. En Potosí'),
 ('à Santa Cruz, le 12. À Potosí', 'à Santa Cruz, le 12. La page britannique le mentionnait encore le 24 décembre. À Potosí'))
# ---------- e290 Colônia: telefones fora de Montevidéu
t(290,
 ('diz o aviso americano. Emergência: 911.', 'diz o aviso americano. Emergência: 911. A Austrália manda discar 02911 fora de Montevidéu, e o Canadá indica também o 105 para ambulância e o 104 para bombeiros.'),
 ('says the US advisory. Emergency: 911.', 'says the US advisory. Emergency: 911. Australia says to dial 02911 outside Montevideo, and Canada also gives 105 for an ambulance and 104 for the fire service.'),
 ('dice el aviso estadounidense. Emergencia: 911.', 'dice el aviso estadounidense. Emergencia: 911. Australia indica marcar 02911 fuera de Montevideo, y Canadá da también el 105 para la ambulancia y el 104 para los bomberos.'),
 ('dit l’avis américain. Urgences : 911.', 'dit l’avis américain. Urgences : 911. L’Australie indique de composer le 02911 hors de Montevideo, et le Canada donne aussi le 105 pour l’ambulance et le 104 pour les pompiers.'))
# ---------- e292 Sequoia: a estrada entre os parques fecha de janeiro a março; Cedar Grove abre mais tarde
t(292,
 ('pode fechar com neve, como em novembro de 2026.', 'pode fechar com neve, como em novembro de 2026, e em geral fica fechada do começo de janeiro a meados de março, diz o parque.'),
 ('can close with snow, as it did in November 2026.', 'can close with snow, as it did in November 2026, and is usually closed from early January to mid-March, the park says.'),
 ('puede cerrar por nieve, como en noviembre de 2026.', 'puede cerrar por nieve, como en noviembre de 2026, y suele estar cerrada de principios de enero a mediados de marzo, dice el parque.'),
 ('peut fermer à cause de la neige, comme en novembre 2026.', 'peut fermer à cause de la neige, comme en novembre 2026, et elle est en général fermée de début janvier à mi-mars, dit le parc.'),
 ('A estrada de Cedar Grove costuma reabrir em abril.', 'A estrada de Cedar Grove costuma reabrir no fim de abril ou no começo de maio.'),
 ('The Cedar Grove road usually reopens in April.', 'The Cedar Grove road usually reopens in late April or early May.'),
 ('La carretera de Cedar Grove suele reabrir en abril.', 'La carretera de Cedar Grove suele reabrir a finales de abril o principios de mayo.'),
 ('La route de Cedar Grove rouvre en général en avril.', 'La route de Cedar Grove rouvre en général fin avril ou début mai.'))
# ---------- e302 Grande Zimbábue: telefones
t(302,
 ('Emergência: 112 pelo celular.', 'Emergência: 999, ou 112 pelo celular (114 na rede NetOne). O socorro pode ser limitado.'),
 ('Emergencies: 112 from a mobile.', 'Emergencies: 999, or 112 from a mobile (114 on the NetOne network). Help may be limited.'),
 ('Emergencias: 112 desde el móvil.', 'Emergencias: 999, o 112 desde el móvil (114 en la red NetOne). La ayuda puede ser limitada.'),
 ('Urgences : 112 depuis un portable.', 'Urgences : 999, ou 112 depuis un portable (114 sur le réseau NetOne). Les secours peuvent être limités.'))
# ---------- e305 Ayutthaya e Sukhothai: Canadá e Austrália são mais duros na fronteira
t(305,
 ('Ayutthaya e Sukhothai ficam fora de todas essas áreas.', 'O Canadá pede para evitar toda viagem a essa faixa de 20 km, e a Austrália diz para não viajar a até 50 km da fronteira. Ayutthaya e Sukhothai ficam fora de todas essas áreas.'),
 ('Ayutthaya and Sukhothai are outside all of these areas.', 'Canada says to avoid all travel to that 20 km strip, and Australia says do not travel within 50 km of the border. Ayutthaya and Sukhothai are outside all of these areas.'),
 ('Ayutthaya y Sukhothai quedan fuera de todas esas zonas.', 'Canadá pide evitar todo viaje a esa franja de 20 km, y Australia dice que no se viaje a menos de 50 km de la frontera. Ayutthaya y Sukhothai quedan fuera de todas esas zonas.'),
 ('Ayutthaya et Sukhothai sont hors de toutes ces zones.', 'Le Canada demande d’éviter tout voyage dans cette bande de 20 km, et l’Australie dit de ne pas voyager à moins de 50 km de la frontière. Ayutthaya et Sukhothai sont hors de toutes ces zones.'))
# ---------- e304 Luang Prabang: o barco lento sai de Huay Xai, em Bokeo
t(304,
 ('Luang Prabang — templos, monges e o barco lento do Mekong', 'Luang Prabang — templos e monges à beira do Mekong'),
 ('Luang Prabang — temples, monks and the slow boat on the Mekong', 'Luang Prabang — temples and monks on the Mekong'),
 ('Luang Prabang — templos, monjes y el barco lento del Mekong', 'Luang Prabang — templos y monjes a orillas del Mekong'),
 ('Luang Prabang — temples, moines et bateau lent sur le Mékong', 'Luang Prabang — temples et moines au bord du Mékong'),
 ('Luang Prabang: barco, trem, preços e segurança | WAS', 'Luang Prabang: trem, visto, preços e segurança | WAS'),
 ('Luang Prabang: slow boat, train, prices and safety | WAS', 'Luang Prabang: train, visa, prices and safety | WAS'),
 ('Luang Prabang: barco, tren, precios y seguridad | WAS', 'Luang Prabang: tren, visado, precios y seguridad | WAS'),
 ('Luang Prabang : bateau, train, prix et sécurité | WAS', 'Luang Prabang : train, visa, prix et sécurité | WAS'),
 ('Guia de Luang Prabang: barco lento do Mekong, trem, visto,', 'Guia de Luang Prabang: trem, visto, riscos do barco lento,'),
 ('Luang Prabang guide: Mekong slow boat, train, visa,', 'Luang Prabang guide: train, visa, slow boat risks,'),
 ('Guía de Luang Prabang: barco lento del Mekong, tren, visado,', 'Guía de Luang Prabang: tren, visado, riesgos del barco lento,'),
 ('Guide de Luang Prabang : bateau lent du Mékong, train, visa,', 'Guide de Luang Prabang : train, visa, risques du bateau lent,'),
 ('evitar a província de Xaisomboun.', 'evitar a província de Xaisomboun e a fronteira de Bokeo.'),
 ('say to avoid Xaisomboun province.', 'say to avoid Xaisomboun province and the Bokeo border.'),
 ('evitar la provincia de Xaisomboun.', 'evitar la provincia de Xaisomboun y la frontera de Bokeo.'),
 ('évitez la province de Xaisomboun.', 'évitez la province de Xaisomboun et la frontière de Bokeo.'),
 ('O barco lento você compra no cais.', 'Por ora, não recomendamos vir de barco lento pelo Mekong: o motivo está em “Como chegar”.'),
 ('You buy the slow boat at the pier.', 'For now we do not recommend coming by slow boat on the Mekong: the reason is under “Getting there”.'),
 ('El barco lento lo compras en el muelle.', 'Por ahora no recomendamos venir en barco lento por el Mekong: el motivo está en “Cómo llegar”.'),
 ('Le bateau lent s’achète au quai.', 'Pour l’instant, nous ne conseillons pas de venir en bateau lent par le Mékong : la raison est dans « Comment s’y rendre ».'),
 ("'3 dias, mais 2 se você vier de barco'", "'3 dias'"), ("'3 days, plus 2 if you come by boat'", "'3 days'"),
 ("'3 días, más 2 si llegas en barco'", "'3 días'"), ("'3 jours, plus 2 si vous venez en bateau'", "'3 jours'"),
 ("('2 dias', 'de barco lento desde Huay Xai')", "('60 m', 'de altura tem a queda principal de Kuang Si')"),
 ("('2 days', 'by slow boat from Huay Xai')", "('60 m', 'is the height of the main fall at Kuang Si')"),
 ("('2 días', 'en barco lento desde Huay Xai')", "('60 m', 'de altura tiene el salto principal de Kuang Si')"),
 ("('2 jours', 'en bateau lent depuis Huay Xai')", "('60 m', 'de haut pour la chute principale de Kuang Si')"),
 ('É também a época mais cheia, sobretudo no barco lento.', 'É também a época mais cheia.'),
 ('It is also the busiest time, above all on the slow boat.', 'It is also the busiest time.'),
 ('Es también la época más llena, sobre todo en el barco lento.', 'Es también la época más llena.'),
 ('C’est aussi la période la plus chargée, surtout sur le bateau lent.', 'C’est aussi la période la plus chargée.'),
 ('São três caminhos bons: o rio, o trem e o avião.', 'Venha de trem ou de avião. O barco lento, que os guias antigos indicam, sai de uma área que pede cautela.'),
 ('There are three good ways in: the river, the train and the plane.', 'Come by train or by plane. The slow boat, which older guides suggest, leaves from an area that calls for caution.'),
 ('Hay tres buenos caminos: el río, el tren y el avión.', 'Ven en tren o en avión. El barco lento, que recomiendan las guías antiguas, sale de una zona que pide cautela.'),
 ('Il y a trois bons chemins : le fleuve, le train et l’avion.', 'Venez en train ou en avion. Le bateau lent, conseillé par les anciens guides, part d’une zone qui demande de la prudence.'),
 ('Na chegada, no aeroporto de Luang Prabang e na ponte de Huay Xai, conte', 'Na chegada, no aeroporto de Luang Prabang, conte'),
 ('On arrival, at Luang Prabang airport and at the Huay Xai bridge, allow', 'On arrival, at Luang Prabang airport, allow'),
 ('A la llegada, en el aeropuerto de Luang Prabang y en el puente de Huay Xai, calcula', 'A la llegada, en el aeropuerto de Luang Prabang, calcula'),
 ('À l’arrivée, à l’aéroport de Luang Prabang et au pont de Huay Xai, comptez', 'À l’arrivée, à l’aéroport de Luang Prabang, comptez'),
 ('As fontes não concordam: o CDC, dos Estados Unidos, diz que o Laos o exige de quem vem de país com risco; o Canadá diz que não.', 'O CDC, dos Estados Unidos, e o Canadá dizem que o Laos não o exige (páginas lidas em 24 de dezembro de 2026), mas há guias que dizem que sim: leve por precaução.'),
 ('Sources disagree: the US CDC says Laos requires it from people coming from a country with risk; Canada says it does not.', 'The US CDC and Canada say Laos does not require it (pages read on 24 December 2026), but some guides say it does: carry it to be safe.'),
 ('Las fuentes no coinciden: el CDC, de Estados Unidos, dice que Laos lo exige a quien viene de un país con riesgo; Canadá dice que no.', 'El CDC, de Estados Unidos, y Canadá dicen que Laos no lo exige (páginas leídas el 24 de diciembre de 2026), pero hay guías que dicen que sí: llévalo por precaución.'),
 ('Les sources ne sont pas d’accord : le CDC, aux États-Unis, dit que le Laos l’exige de ceux qui viennent d’un pays à risque ; le Canada dit que non.', 'Le CDC, aux États-Unis, et le Canada disent que le Laos ne l’exige pas (pages lues le 24 décembre 2026), mais certains guides disent le contraire : prenez-le par précaution.'),
 ('(página de 19 de novembro de 2026). Luang Prabang fica fora dessa área.', '(página de 19 de novembro de 2026). O Canadá também pede para evitar viagem não essencial à província de Bokeo a até 10 km da Tailândia e de Mianmar. Os Estados Unidos mandam evitar as zonas econômicas especiais de Bokeo, no Triângulo Dourado, e de Boten, por crime e sequestro. A cidade de Luang Prabang fica fora dessas áreas.'),
 ('(page of 19 November 2026). Luang Prabang is outside that area.', '(page of 19 November 2026). Canada also advises against non-essential travel to Bokeo province within 10 km of Thailand and Myanmar. The United States says to avoid the special economic zones of Bokeo, in the Golden Triangle, and Boten, because of crime and kidnapping. The town of Luang Prabang is outside those areas.'),
 ('(página del 19 de noviembre de 2026). Luang Prabang queda fuera de esa zona.', '(página del 19 de noviembre de 2026). Canadá también pide evitar los viajes no esenciales a la provincia de Bokeo a menos de 10 km de Tailandia y Myanmar. Estados Unidos dice que se eviten las zonas económicas especiales de Bokeo, en el Triángulo de Oro, y de Boten, por delincuencia y secuestros. La ciudad de Luang Prabang queda fuera de esas zonas.'),
 ('(page du 19 novembre 2026). Luang Prabang est hors de cette zone.', '(page du 19 novembre 2026). Le Canada demande aussi d’éviter les voyages non essentiels dans la province de Bokeo à moins de 10 km de la Thaïlande et du Myanmar. Les États-Unis disent d’éviter les zones économiques spéciales de Bokeo, dans le Triangle d’or, et de Boten, à cause de la criminalité et des enlèvements. La ville de Luang Prabang est hors de ces zones.'),
 ('No rio, só entre em barco com colete e sem lotação.', 'No rio, só entre em barco com colete para todos e sem lotação.'),
 ('On the river, only board a boat with life jackets and no overcrowding.', 'On the river, only board a boat with a life jacket for everyone and no overcrowding.'),
 ('En el río, sube solo a barcos con chaleco y sin exceso de gente.', 'En el río, sube solo a barcos con chaleco para todos y sin exceso de gente.'),
 ('Sur le fleuve, ne montez que dans un bateau avec gilets et sans surcharge.', 'Sur le fleuve, ne montez que dans un bateau avec un gilet pour chacun et sans surcharge.'),
 ('Faça seguro com remoção médica.', 'Cães com raiva são comuns no país, diz o CDC: se um cão morder ou arranhar você, procure um hospital no mesmo dia. Faça seguro com remoção médica.'),
 ('Buy insurance that covers medical evacuation.', 'Dogs with rabies are common in the country, the CDC says: if a dog bites or scratches you, go to a hospital the same day. Buy insurance that covers medical evacuation.'),
 ('Contrata un seguro con evacuación médica.', 'Los perros con rabia son comunes en el país, dice el CDC: si un perro te muerde o te araña, ve a un hospital el mismo día. Contrata un seguro con evacuación médica.'),
 ('Prenez une assurance avec évacuation médicale.', 'Les chiens enragés sont courants dans le pays, dit le CDC : si un chien vous mord ou vous griffe, allez à l’hôpital le jour même. Prenez une assurance avec évacuation médicale.'),
 ('Dividir o barco com um grupo sai mais barato.', 'Dividir o barco com um grupo sai mais barato. Foi perto daqui que um barco bateu em pedras e afundou em dezembro de 2025: vá de dia e só embarque se houver colete para todos.'),
 ('Sharing the boat with a group is cheaper.', 'Sharing the boat with a group is cheaper. It was near here that a boat hit rocks and sank in December 2025: go by day, and board only if there is a life jacket for everyone.'),
 ('Compartir el barco con un grupo sale más barato.', 'Compartir el barco con un grupo sale más barato. Cerca de aquí un barco chocó con rocas y se hundió en diciembre de 2025: ve de día y sube solo si hay chaleco para todos.'),
 ('Partager le bateau avec un groupe revient moins cher.', 'Partager le bateau avec un groupe revient moins cher. C’est près d’ici qu’un bateau a heurté des rochers et coulé en décembre 2025 : allez-y de jour et n’embarquez que s’il y a un gilet pour chacun.'),
 # fontes: saem os dois guias que ensinam a rota do barco; entram as páginas oficiais
 (" _c('https://www.backpackerswanderlust.com/slow-boat-laos/', 'Backpackers Wanderlust', 'barco lento, preço e fronteira', 'slow boat, price and border', 'barco lento, precio y frontera', 'bateau lent, prix et frontière', '24/08/2026'),\n",
  " _c('https://gov.uk/foreign-travel-advice/laos/regional-risks', UK, 'riscos na província de Bokeo, de onde sai o barco lento', 'risks in Bokeo province, where the slow boat starts', 'riesgos en la provincia de Bokeo, de donde sale el barco lento', 'risques dans la province de Bokeo, d’où part le bateau lent', '19/11/2026'),\n"),
 (" _c('https://unrushtravel.com/en/laos/on-the-ground/the-slow-boat-down-the-mekong-huay-xai-to-luang-prabang', 'Unrush Travel', 'guia prático do barco lento', 'practical guide to the slow boat', 'guía práctica del barco lento', 'guide pratique du bateau lent', '22/12/2026'),\n",
  " _c('https://laotiantimes.com/2025/12/23/one-child-found-dead-after-luang-prabang-slow-boat-accident-search-continues-for-second-child/', 'The Laotian Times', 'naufrágio do barco lento perto de Pak Ou', 'slow boat sinking near Pak Ou', 'naufragio del barco lento cerca de Pak Ou', 'naufrage du bateau lent près de Pak Ou', '23/12/2025'),\n _c('https://wwwnc.cdc.gov/travel/destinations/traveler/children.chronic.extended_student.immune_compromised.pregnant.vfr/Laos', 'CDC', 'vacinas e saúde no Laos', 'vaccines and health in Laos', 'vacunas y salud en Laos', 'vaccins et santé au Laos'),\n"))
NOVO = {
 'pt': ('De barco lento: por ora, não', 'O barco lento sai de Huay Xai, na fronteira com a Tailândia, na província de Bokeo. O Canadá pede para evitar viagem não essencial a até 10 km dessa fronteira, por causa do crime (página de 15 de outubro de 2026). O Reino Unido pede cautela extrema em Bokeo e cita combates recentes entre o exército e grupos armados (página de 19 de novembro de 2026). O rio também tem perigo: em 18 de dezembro de 2025, um barco lento de Pakbeng a Luang Prabang, com 147 pessoas, bateu em pedras perto de Pak Ou e afundou em 20 a 30 minutos. Uma mãe e duas filhas morreram, e sobreviventes disseram que havia poucos coletes. Por isso não damos aqui o roteiro.'),
 'en': ('By slow boat: not for now', 'The slow boat leaves from Huay Xai, on the Thai border, in Bokeo province. Canada advises against non-essential travel within 10 km of that border, because of crime (page of 15 October 2026). The United Kingdom asks for extreme caution in Bokeo and mentions recent fighting between the army and armed groups (page of 19 November 2026). The river is dangerous too: on 18 December 2025 a slow boat from Pakbeng to Luang Prabang, with 147 people, hit rocks near Pak Ou and sank in 20 to 30 minutes. A mother and two daughters died, and survivors said there were few life jackets. That is why we give no route here.'),
 'es': ('En barco lento: por ahora, no', 'El barco lento sale de Huay Xai, en la frontera con Tailandia, en la provincia de Bokeo. Canadá pide evitar los viajes no esenciales a menos de 10 km de esa frontera, por la delincuencia (página del 15 de octubre de 2026). El Reino Unido pide extrema cautela en Bokeo y cita combates recientes entre el ejército y grupos armados (página del 19 de noviembre de 2026). El río también tiene peligro: el 18 de diciembre de 2025, un barco lento de Pakbeng a Luang Prabang, con 147 personas, chocó con rocas cerca de Pak Ou y se hundió en 20 a 30 minutos. Murieron una madre y dos hijas, y los supervivientes dijeron que había pocos chalecos. Por eso no damos aquí la ruta.'),
 'fr': ('En bateau lent : pas pour l’instant', 'Le bateau lent part de Huay Xai, à la frontière thaïlandaise, dans la province de Bokeo. Le Canada demande d’éviter les voyages non essentiels à moins de 10 km de cette frontière, à cause de la criminalité (page du 15 octobre 2026). Le Royaume-Uni demande une extrême prudence dans le Bokeo et cite des combats récents entre l’armée et des groupes armés (page du 19 novembre 2026). Le fleuve aussi est dangereux : le 18 décembre 2025, un bateau lent de Pakbeng à Luang Prabang, avec 147 personnes, a heurté des rochers près de Pak Ou et a coulé en 20 à 30 minutes. Une mère et ses deux filles sont mortes, et des rescapés ont dit qu’il y avait peu de gilets. C’est pourquoi nous ne donnons pas ici l’itinéraire.')}

def carrega(n):
    g = {}; exec(compile(open(f'{P}/e{n}.py', encoding='utf8').read(), f'e{n}', 'exec'), g); return g['D']

if __name__ == '__main__':
    for n, pares in T.items():
        f = f'{P}/e{n}.py'; s = open(f, encoding='utf8').read(); feitas = 0
        for a, b in pares:
            if b in s: continue
            assert s.count(a) == 1, (n, s.count(a), a[:90]); s = s.replace(a, b); feitas += 1
        if n == 304 and NOVO['pt'][0] not in s:  # troca o cartão do barco e passa-o para o fim: primeiro o trem e o avião
            D = carrega(304)
            for l in NOVO:
                c = D[l]['get']; assert len(c) == 3
                for (h, x), novo in ((c[0], '§0'), (c[1], '§1'), (c[2], '§2')):
                    v = f"({h!r}, {x!r})"; assert s.count(v) == 1, (l, v[:80]); s = s.replace(v, novo)
                s = s.replace('§0', f'({c[1][0]!r}, {c[1][1]!r})').replace('§1', f'({c[2][0]!r}, {c[2][1]!r})').replace('§2', f'({NOVO[l][0]!r}, {NOVO[l][1]!r})'); feitas += 1
        open(f, 'w', encoding='utf8').write(s); D = carrega(n)
        assert all(len(D['pt'][k]) == len(D[l][k]) for k in D['pt'] if isinstance(D['pt'][k], list) for l in ('en', 'es', 'fr'))
        print(n, 'trocas feitas agora:', feitas, 'de', len(pares) + (4 if n == 304 else 0))
