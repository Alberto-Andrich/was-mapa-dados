"""Ajustes à mão sobre TROCAS.json: o que as 115 trocas não cobrem na mesma página. Fonte de cada um: ferramentas/conta2-c/seguranca/LISTA.md."""
import json, re
LS = ['pt', 'en', 'es', 'fr']
def q(c, s): return re.sub(r'<[^>]+>', lambda m: m[0].replace('"', "'"), s) if "<div class='" in c else s  # as páginas en/es antigas usam aspas simples nas etiquetas
def q4(*v): assert len(v) == 4; return dict(zip(LS, v))
def abertura(c, l, a, d):
    """Aviso em caixa logo depois do rótulo da página, como no guia do Elbrus: a primeira frase do texto continua igual."""
    assert d.endswith(' ' + a); n = d[:-len(a) - 1]; b = re.match(r'.*?[.!](?=\s)', n)[0]
    m = re.search(r'<div class="dw-kicker">[^<]*</div>(?=<p class="dw-lead">)', c); assert m and c[m.end():].startswith('<p class="dw-lead">' + a), (l, a)
    return [(m[0], m[0] + '<div class="ds-note"><strong>' + b + '</strong>' + n[len(b):] + '</div>')]
def soma(antes, mais): return lambda c, l: [(antes[l], antes[l] + ' ' + mais[l])]
def troca(antes, depois): return lambda c, l: [(q(c, antes[l]), q(c, depois[l]))]
TROCA_POR = {n: abertura for n in (14, 20, 27, 34, 112, 113, 114)}
FORA = {97}  # ficha do mapa: ver mapa/
def fonte_ecdc(c, l):
    a = 'https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17'; return [(a, 'https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda')]
def bwindi_topo(c, l):
    """A mesma caixa que já está no ar em Rwenzori, com Bwindi no lugar de 'a área'."""
    R = json.load(open('/tmp/w/estado.json'))['rwenzori-mountains']['l'][l]['fd']['corpo']; b = re.search(r'<div class="ds-note">(<strong>.*?)</div>', R)[1]
    x, y = {'pt': ('não desaconselha a área', 'não desaconselha Bwindi'), 'en': ('does not advise against the area', 'does not advise against Bwindi'), 'es': ('no desaconseja la zona', 'no desaconseja Bwindi'), 'fr': ('ne déconseille pas la zone', 'ne déconseille pas Bwindi')}[l]
    assert b.count(x) == 1; b = b.replace(x, y); i = re.search(r'(Avisos lidos|Advisories read|Avisos leídos|Avis lus) ', b).start()
    b = b[:i] + q4('Antes de reservar, leia a Situação atual, logo abaixo, e o aviso do seu governo.', 'Before you book, read the Current situation section below and your own government’s advice.', 'Antes de reservar, lee la Situación actual, más abajo, y el aviso de tu gobierno.', 'Avant de réserver, lisez la Situation actuelle, plus bas, et l’avis de votre gouvernement.')[l]
    k = re.search(r'<div class=.dw-kicker.>[^<]*</div>', c)[0]; return [(k, k + q(c, '<div class="ds-note">') + b + '</div>')]
def linha(u, t): return f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a></p>'
def fontes_tensao(c, l):
    p = lambda k: next(m[0] for m in re.finditer(r'<p class="dw-small"><a [^>]*>[^<]*</a></p>', c) if k in m[0])
    n, i = p('>The National, '), p('>IBTimes, ')
    return [(n, linha('https://travel.state.gov/en/international-travel/travel-advisories.html', q4('Departamento de Estado dos EUA: níveis de alerta por país, consultado em 27/12/2026', 'US Department of State: advisory levels by country, consulted on 27 Dec 2026', 'Departamento de Estado de EE. UU.: niveles de alerta por país, consultado el 27/12/2026', 'Département d’État des États-Unis : niveaux d’alerte par pays, consulté le 27/12/2026')[l])),
            (i, linha('https://www.ibtimes.com.au/gulf-airports-open-airline-disruptions-iran-war-1881864', q4('IBTimes, 26/12/2026: situação dos aeroportos e dos voos do Golfo', 'IBTimes, 26 Dec 2026: status of Gulf airports and flights', 'IBTimes, 26/12/2026: situación de los aeropuertos y los vuelos del Golfo', 'IBTimes, 26/12/2026 : situation des aéroports et des vols du Golfe')[l])
              + linha('https://www.easa.europa.eu/en/domains/air-operations/czibs', q4('EASA: avisos de zona de conflito para o espaço aéreo, consultado em 27/12/2026', 'EASA: conflict zone bulletins for airspace, consulted on 27 Dec 2026', 'EASA: avisos de zona de conflicto para el espacio aéreo, consultado el 27/12/2026', 'EASA : bulletins de zone de conflit pour l’espace aérien, consulté le 27/12/2026')[l]))]
rotas = troca(q4(*[f'<a href="#roteiros" class="dw-nav-a">{x}</a>' for x in ('Roteiros', 'Itineraries', 'Itinerarios', 'Itinéraires')]), q4(*[f'<a href="#roteiros" class="dw-nav-a">{x}</a>' for x in ('Rotas', 'Routes', 'Rutas', 'Trajets')]))
dia27 = troca(q4('Avisos lidos em 26 de dezembro de 2026', 'Advisories read on 26 December 2026', 'Avisos leídos el 26 de diciembre de 2026', 'Avis lus le 26 décembre 2026'), q4('Avisos lidos em 27 de dezembro de 2026', 'Advisories read on 27 December 2026', 'Avisos leídos el 27 de diciembre de 2026', 'Avis lus le 27 décembre 2026'))
EXTRAS = {
 'murmansk': [rotas], 'northeast-passage': [rotas], 'wrangel-island': [rotas], 'cape-chelyuskin': [rotas],
 'altai-mountains-belukha': [dia27], 'putorana-plateau': [dia27],
 'rwenzori-mountains': [fonte_ecdc],
 'mount-etna': [
  soma(q4('ou num trem que dá a volta na montanha.', 'or on a train that circles the mountain.', 'o en un tren que da la vuelta a la montaña.', 'ou à bord d’un train qui fait le tour de la montagne.'),
       q4('Atenção às crateras do cume: na última informação que achamos, de 12 de outubro de 2026, elas estavam fechadas a todos, até com guia.', 'A warning about the summit craters: in the latest information we found, from 12 October 2026, they were closed to everyone, even with a guide.', 'Atención a los cráteres de la cima: en la última información que encontramos, del 12 de octubre de 2026, estaban cerrados para todos, incluso con guía.', 'Attention aux cratères sommitaux : selon la dernière information trouvée, du 12 octobre 2026, ils étaient fermés à tous, même avec un guide.')),
  troca(q4('Não passe de barreiras nem suba às crateras sem guia:', 'Do not go past barriers or climb to the craters without a guide:', 'No pases las barreras ni subas a los cráteres sin guía:', 'Ne franchissez pas les barrières et ne montez pas aux cratères sans guide :'),
        q4('Não passe de barreiras. Na fase de pré-alerta, ninguém sobe às crateras do cume; quando reabrirem, só com guia:', 'Do not go past barriers. In the pre-alert phase nobody may climb to the summit craters; when they reopen, go only with a guide:', 'No pases las barreras. En la fase de prealerta, nadie sube a los cráteres de la cima; cuando reabran, solo con guía:', 'Ne franchissez pas les barrières. En phase de pré-alerte, personne ne monte aux cratères sommitaux ; quand ils rouvriront, seulement avec un guide :')),
  troca(q4('portarias de Nicolosi (n. 27, 13/11/2023) e Belpasso (n. 135, 10/08/2026)', 'ordinances of Nicolosi (no. 27, 13/11/2023) and Belpasso (no. 135, 10/08/2026)', 'ordenanzas de Nicolosi (n.º 27, 13/11/2023) y Belpasso (n.º 135, 10/08/2026)', 'arrêtés de Nicolosi (n° 27, 13/11/2023) et de Belpasso (n° 135, 10/08/2026)'),
        q4('portarias de Nicolosi (n. 27, 13/11/2023), Belpasso (n. 135, 10/08/2026) e Milo (n. 41, 13/08/2026)', 'ordinances of Nicolosi (no. 27, 13/11/2023), Belpasso (no. 135, 10/08/2026) and Milo (no. 41, 13/08/2026)', 'ordenanzas de Nicolosi (n.º 27, 13/11/2023), Belpasso (n.º 135, 10/08/2026) y Milo (n.º 41, 13/08/2026)', 'arrêtés de Nicolosi (n° 27, 13/11/2023), de Belpasso (n° 135, 10/08/2026) et de Milo (n° 41, 13/08/2026)'))],
 'borobudur-merapi': [soma(q4('para até 4 pessoas (jan. 2026).', 'for up to 4 people (Jan 2026).', 'para hasta 4 personas (en. 2026).', 'pour 4 personnes au plus (janv. 2026).'),
       q4('O Merapi está no nível III: leia Segurança antes de pagar, recuse a rota que entre na zona de perigo e fique fora dos vales de rio, sobretudo com chuva.', 'Merapi is at level III: read Safety before you pay, refuse any route that enters the danger zone and stay out of river valleys, above all in the rain.', 'El Merapi está en el nivel III: lee Seguridad antes de pagar, rechaza la ruta que entre en la zona de peligro y no entres en los valles de los ríos, sobre todo con lluvia.', 'Le Merapi est au niveau III : lisez Sécurité avant de payer, refusez tout parcours qui entre dans la zone de danger et restez hors des vallées des rivières, surtout par temps de pluie.'))],
 'mount-bromo': [
  soma(q4('É a melhor hora para fotos da cratera.', 'It is the best time for photos of the crater.', 'Es la mejor hora para fotografiar el cráter.', 'C’est le meilleur moment pour photographier le cratère.'),
       q4('Fotografe dos mirantes, fora do limite de 1 km.', 'Take them from the viewpoints, outside the 1 km limit.', 'Hazlo desde los miradores, fuera del límite de 1 km.', 'Faites-le depuis les belvédères, hors de la limite de 1 km.')),
  troca(q4('Pessoas com asma ou problemas do coração devem ficar longe da borda.', 'People with asthma or heart problems should stay away from the rim.', 'Las personas con asma o problemas cardíacos deben mantenerse lejos del borde.', 'Les personnes asthmatiques ou souffrant de problèmes cardiaques doivent rester à l’écart du bord.'),
        q4('Enquanto valer o limite de 1 km, a borda está fechada a todos. Quando reabrir, pessoas com asma ou problemas do coração devem ficar longe dela.', 'While the 1 km limit applies, the rim is closed to everyone. When it reopens, people with asthma or heart problems should stay away from it.', 'Mientras rija el límite de 1 km, el borde está cerrado para todos. Cuando reabra, las personas con asma o problemas cardíacos deben mantenerse lejos de él.', 'Tant que la limite de 1 km s’applique, le bord est fermé à tous. À sa réouverture, les personnes asthmatiques ou souffrant de problèmes cardiaques devront en rester à l’écart.'))],
 'karakul-lake-tajikistan': [soma(q4('não pede mais autorização extra para cruzar.', 'no longer needs an extra permit to cross.', 'ya no pide una autorización extra para cruzar.', 'et, depuis juillet 2025, ne demande plus d’autorisation supplémentaire.'),
       q4('Mas as fronteiras do país podem fechar sem aviso: na semana da viagem, confirme com a agência se ela está aberta.', 'But the country’s borders can close without notice: in the week of your trip, check with the agency that it is open.', 'Pero las fronteras del país pueden cerrar sin aviso: en la semana del viaje, confirma con la agencia si está abierto.', 'Mais les frontières du pays peuvent fermer sans préavis : la semaine du voyage, vérifiez auprès de l’agence qu’il est ouvert.'))],
 'bwindi-mountain-gorillas': [bwindi_topo,
  troca(q4('<strong>Reserve cedo:</strong> as permissões', '<strong>Book early:</strong> permits', '<strong>Reserva con tiempo:</strong> los permisos', '<strong>Réservez tôt :</strong> les permis'),
        q4('<strong>Antes de reservar, leia os avisos no começo da página.</strong> As permissões', '<strong>Before you book, read the warnings at the top of this page.</strong> Permits', '<strong>Antes de reservar, lee los avisos al principio de la página.</strong> Los permisos', '<strong>Avant de réserver, lisez les avertissements en haut de la page.</strong> Les permis'))],
 'travel-safely-in-tense-times': [fontes_tensao,
  soma(q4('são o básico de qualquer expedição, em qualquer época.', 'are the basics of any expedition, at any time.', 'son lo básico de cualquier expedición, en cualquier época.', 'sont la base de toute expédition, à toute époque.'),
       q4('Antes de levar um aparelho por satélite, confira se o país permite: na Rússia, só ter um telefone desses pode ser ilegal, e na Jordânia ele pode ser retido na chegada.', 'Before you pack a satellite device, check that the country allows it: in Russia, just having a satellite phone may be illegal, and in Jordan it may be held on arrival.', 'Antes de llevar un aparato satelital, confirma que el país lo permite: en Rusia, solo tener un teléfono satelital puede ser ilegal, y en Jordania pueden retenerlo a la llegada.', 'Avant d’emporter un appareil satellite, vérifiez que le pays l’autorise : en Russie, le simple fait d’avoir un téléphone satellite peut être illégal, et en Jordanie il peut être retenu à l’arrivée.'))],
}
# título da busca (SEO) que ensinava a ir, em páginas que agora abrem com "não viaje"
CAMPOS = {
 'murmansk': {'titulo-seo': q4('Murmansk: o porto do Ártico e o aviso de viagem | WAS', 'Murmansk: the Arctic port and the travel advisory | WAS', 'Múrmansk: el puerto del Ártico y el aviso de viaje | WAS', 'Mourmansk : le port de l’Arctique et l’avis de voyage | WAS')},
 'northeast-passage': {'titulo-seo': q4('Passagem Nordeste: rota, história e aviso de viagem | WAS', 'Northeast Passage: route, history and travel advisory | WAS', 'Paso del Noreste: ruta, historia y aviso de viaje | WAS', 'Passage du Nord-Est : route, histoire et avis de voyage | WAS')},
}
