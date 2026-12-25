"""Segunda leitura do Radar (25/12/2026): aplica as correções sobre trocas.json, monta a fila do gravar.py e prova tudo por script.
Uso: python3 ferramentas/radar-2026-12-25/montar-fila.py   (não acessa a rede, não grava no CMS)
Gera: trocas-final.json, radar-dados-novo.json e ferramentas/cms/fila/radar-releitura-1.json e -2.json"""
import copy, gzip, html, json, os, re
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = R + '/ferramentas/radar-2026-12-25/'
COL = '6b0980a99af63138cccd2430'
LG = ['pt', 'en', 'es', 'fr']
DATA, REV = '2026-12-25T12:00:00.000Z', '2027-01-24T12:00:00.000Z'
ORD = ['travel-safely-in-tense-times', 'everest-costlier-crowded', 'coast-to-coast-national-trail', 'humpback-whales-few-calves-2026', 'chiricahua-new-national-park',
       'antarctic-expedition-season-2026-27', 'high-seas-treaty-in-force', 'new-protected-areas-brazil-2026', 'brazil-national-trails-system']
T, E, C, H, X, A, S, N, B = ORD
t = json.load(open(P + 'trocas.json', encoding='utf-8'))
G = {(s, l): [copy.deepcopy(x) for x in t if x['slug'] == s and x['lingua'] == l] for s in ORD for l in LG}
MUD = []
def nb(s): return re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', re.sub(r'(?<=\S) (?=[:;?!%»])', '\u00a0', s))  # francês: espaço que não quebra antes de : ; e nos milhares
def li(s): return '<li class="ds-li">' + s + '</li>'
def fonte(url, rot): return f'<p class="dw-small"><a href="{url}" class="dw-link" target="_blank" rel="noopener">{rot}</a></p>'
def poe(slug, i, textos):
    """troca o "depois" inteiro da troca i nas quatro línguas"""
    for l, d in zip(LG, textos):
        if l == 'fr': d = nb(d)
        x = G[slug, l][i]; MUD.append((slug, l, x['depois'], d)); x['depois'] = d
def ajusta(slug, i, pares):
    """acerta um pedaço do "depois" da troca i; par None = língua sem mudança"""
    for l, p in zip(LG, pares):
        if not p: continue
        x = G[slug, l][i]
        if l == 'fr': p = (p[0] if p[0] in x['depois'] else nb(p[0]), nb(p[1]))
        assert x['depois'].count(p[0]) == 1, (slug, i, l, p[0], x['depois'].count(p[0]))
        d = x['depois'].replace(*p); MUD.append((slug, l, x['depois'], d)); x['depois'] = d
def nova(slug, pares):
    for l, (a, d) in zip(LG, pares):
        if l == 'fr': d = nb(d)
        b = G[slug, l][0]; G[slug, l].append({**{k: b[k] for k in ('slug', 'id', 'lingua', 'cmsLocaleId')}, 'campo': 'corpo', 'antes': a, 'depois': d}); MUD.append((slug, l, '(troca nova) ' + a, d))
def mais_fonte(slug, i, url, rots):
    for l, r in zip(LG, rots):
        if l == 'fr': r = nb(r)
        x = G[slug, l][i]; assert url not in x['depois']; d = x['depois'] + fonte(url, r); MUD.append((slug, l, '(fonte a mais)', r + ' | ' + url)); x['depois'] = d
def troca_fonte(slug, i, velha, url, rots):
    for l, r in zip(LG, rots):
        x = G[slug, l][i]; m = re.findall(r'<p class="dw-small"><a href="' + re.escape(velha) + r'".*?</p>', x['depois']); assert len(m) == 1, (slug, i, l, len(m))
        MUD.append((slug, l, '(fonte) ' + velha, (r + ' | ' + url) if url else '(fonte retirada)')); x['depois'] = x['depois'].replace(m[0], fonte(url, r) if url else '')

# 1. Viajar em tempos de tensão
poe(T, 4, [
 'Na atualização de julho, o Itamaraty informou que, naquele momento, não havia restrições às conexões aéreas em Jordânia, Catar, Kuwait, Emirados, Bahrein e Arábia Saudita. Isso não garante o voo de hoje: na semana do Natal de 2026, segundo a imprensa, Emirates, Etihad e outras companhias mantinham suspensos voos para Riade e Dammam, na Arábia Saudita, e havia rotas cortadas em outros países do Golfo. Confirme com a companhia antes de comprar e de novo antes de sair de casa. Até 25 de dezembro não achamos alerta mais novo do Itamaraty, mas não conseguimos abrir a página oficial: confira lá a versão atual.',
 'In the July update, Itamaraty said there were, at that time, no restrictions on air connections in Jordan, Qatar, Kuwait, the UAE, Bahrain and Saudi Arabia. That does not guarantee today’s flight: in Christmas week 2026, according to press reports, Emirates, Etihad and other airlines still had flights to Riyadh and Dammam, in Saudi Arabia, suspended, and routes had been cut in other Gulf countries. Check with the airline before you buy and again before you leave home. As of 25 December we had found no newer alert from Itamaraty, but we could not open its official page: check the current version there.',
 'En la actualización de julio, Itamaraty informó que en ese momento no había restricciones a las conexiones aéreas en Jordania, Catar, Kuwait, Emiratos, Baréin y Arabia Saudita. Eso no garantiza el vuelo de hoy: en la semana de Navidad de 2026, según la prensa, Emirates, Etihad y otras aerolíneas mantenían suspendidos vuelos a Riad y Dammam, en Arabia Saudita, y había rutas recortadas en otros países del Golfo. Confirma con la aerolínea antes de comprar y otra vez antes de salir de casa. Hasta el 25 de diciembre no encontramos una alerta más nueva de Itamaraty, pero no pudimos abrir la página oficial: consulta allí la versión actual.',
 'Dans la mise à jour de juillet, l’Itamaraty indiquait qu’il n’y avait, à ce moment-là, aucune restriction aux correspondances aériennes en Jordanie, au Qatar, au Koweït, aux Émirats, à Bahreïn et en Arabie saoudite. Cela ne garantit pas le vol d’aujourd’hui : pendant la semaine de Noël 2026, selon la presse, Emirates, Etihad et d’autres compagnies maintenaient la suspension de vols vers Riyad et Dammam, en Arabie saoudite, et des liaisons étaient supprimées dans d’autres pays du Golfe. Vérifiez auprès de la compagnie avant d’acheter, puis de nouveau avant de partir de chez vous. Au 25 décembre, nous n’avions pas trouvé d’alerte plus récente de l’Itamaraty, mais nous n’avons pas pu ouvrir sa page officielle : consultez-y la version actuelle.'])
ajusta(T, 5, [
 ('contra alvos do governo americano. Avisaram', 'contra alvos do governo americano. O alerta cita ataques do Irã que afetaram bens americanos no Bahrein e no Kuwait e ataques dos houthis a estruturas civis na Arábia Saudita. Avisaram'),
 ('against US government targets. It warned', 'against US government targets. The alert cites Iranian attacks that affected US assets in Bahrain and Kuwait, and Houthi strikes on civilian infrastructure in Saudi Arabia. It warned'),
 ('contra objetivos del gobierno estadounidense. Avisó', 'contra objetivos del gobierno estadounidense. La alerta cita ataques de Irán que afectaron bienes estadounidenses en Baréin y Kuwait y ataques de los hutíes a infraestructura civil en Arabia Saudita. Avisó'),
 ('contre des cibles du gouvernement américain. Ils prévenaient', 'contre des cibles du gouvernement américain. L’alerte cite des attaques iraniennes qui ont touché des biens américains à Bahreïn et au Koweït, ainsi que des frappes des Houthis contre des infrastructures civiles en Arabie saoudite. Ils prévenaient')])
ajusta(T, 6, [
 ('falavam em 60 a 90 minutos de espera em grandes aeroportos e em mais de três horas em alguns', 'disseram que a espera passa com frequência de 60 a 90 minutos em muitos grandes aeroportos e chega a mais de três horas em alguns'),
 ('reported waits of 60 to 90 minutes at major airports and more than three hours at some', 'said waits often exceed 60 to 90 minutes at many large airports and reach more than three hours at some'),
 ('hablaban de 60 a 90 minutos de espera en grandes aeropuertos y de más de tres horas en algunos', 'dijeron que la espera supera a menudo los 60 a 90 minutos en muchos grandes aeropuertos y pasa de tres horas en algunos'),
 ('évoquaient 60 à 90 minutes d’attente dans de grands aéroports et plus de trois heures dans certains', 'indiquaient que l’attente dépasse souvent 60 à 90 minutes dans de nombreux grands aéroports et plus de trois heures dans certains')])
mais_fonte(T, 8, 'https://www.khaleejtimes.com/world/mena/uae-saudi-flights-some-airlines-resume-services-as-cancellations-continue',
 ['Khaleej Times, 12/12/2026: voos entre os Emirados e a Arábia Saudita', 'Khaleej Times, 12 Dec 2026: flights between the UAE and Saudi Arabia', 'Khaleej Times, 12/12/2026: vuelos entre Emiratos y Arabia Saudita', 'Khaleej Times, 12/12/2026 : vols entre les Émirats et l’Arabie saoudite'])
mais_fonte(T, 8, 'https://www.geo.tv/latest/696196-us-issues-fresh-security-alert-for-middle-east-warns-of-possible-attacks-flight-cancellations',
 ['Geo News, 12/2026: o que cita o alerta americano de 22/12', 'Geo News, Dec 2026: what the US alert of 22 December cites', 'Geo News, 12/2026: qué cita la alerta estadounidense del 22/12', 'Geo News, 12/2026 : ce que cite l’alerte américaine du 22/12'])

# 2. Everest
poe(E, 6, [
 'mediante um cartão próprio. Desde julho de 2024 ele custa 3 mil rupias, ou 2 mil para cidadãos da China e dos países da SAARC, no sul da Ásia. Alguns guias ainda citam 2 mil para todos: conte com o valor maior. Já o Nepal Tourism Board incluiu trilhas da região na lista das que exigem guia, e não achamos decisão que resolva o conflito entre os dois. Confirme com ambos antes de viajar. Ir com guia licenciado é a escolha mais segura.',
 'with its own trek card. Since July 2024 it has cost 3,000 rupees, or 2,000 for citizens of China and the SAARC countries in South Asia. Some guidebooks and websites still quote 2,000 for everyone: budget for the higher amount. The Nepal Tourism Board, however, put trails in the region on its list of those requiring a guide, and we found no ruling that settles the conflict between the two. Check with both before you travel. Going with a licensed guide is the safer choice.',
 'con una tarjeta propia. Desde julio de 2024 cuesta 3.000 rupias, o 2.000 para ciudadanos de China y de los países de la SAARC, en el sur de Asia. Algunas guías todavía citan 2.000 para todos: cuenta con el valor más alto. En cambio, el Nepal Tourism Board incluyó senderos de la región en la lista de los que exigen guía, y no encontramos ninguna decisión que resuelva el conflicto entre ambos. Confirma con los dos antes de viajar. Ir con un guía con licencia es la opción más segura.',
 'moyennant une carte spécifique. Depuis juillet 2024, elle coûte 3 000 roupies, ou 2 000 pour les citoyens de Chine et des pays de la SAARC, en Asie du Sud. Certains guides indiquent encore 2 000 pour tous : prévoyez le montant le plus élevé. De son côté, le Nepal Tourism Board a inscrit des sentiers de la région sur la liste de ceux qui exigent un guide, et nous n’avons trouvé aucune décision qui tranche le conflit entre les deux. Vérifiez auprès des deux avant de partir. Partir avec un guide agréé est le choix le plus sûr.'])
mais_fonte(E, 8, 'https://kathmandupost.com/money/2023/04/03/everest-region-nepal-tourism-board-dispute-over-solo-trek-ban-heats-up',
 ['Kathmandu Post, 3/4/2023: a disputa sobre o guia na região do Everest', 'Kathmandu Post, 3 Apr 2023: the dispute over guides in the Everest region', 'Kathmandu Post, 3/4/2023: la disputa sobre el guía en la región del Everest', 'Kathmandu Post, 3/4/2023 : le différend sur le guide dans la région de l’Everest'])

# 3. Coast to Coast
UL = '<ul class="ds-list">'
fim = [x['antes'].split('<li class="ds-li">')[1] for x in (G[C, l][2] for l in LG)]
def c2c(a, b, c, d, f): return UL + li(a) + li(b) + li(c) + li(d) + '<li class="ds-li">' + f
poe(C, 2, [
 c2c('<strong>Desvio logo no começo:</strong> cerca de 3 km do caminho da falésia, entre St Bees South Head e Fleswick Bay, estão fechados desde dezembro de 2025 por desabamento, e a ordem de fechamento vale até 29 de janeiro de 2028. Não entre no trecho fechado: siga o desvio oficial, que aparece no mapa do site nationaltrail.co.uk.',
     '<strong>Obra em Ennerdale Water:</strong> a trilha da margem sul, em Anglers’ Crag, deve fechar por cerca de seis semanas, em algum período entre meados de novembro de 2026 e o fim de março de 2027. A sinalização no local avisa se ela está aberta. Se estiver fechada, vá pela margem norte.',
     '<strong>Rodovia A19:</strong> a rota oficial não atravessa a pista a pé perto de Ingleby Arncliffe. Use o desvio sinalizado pela ponte Black Swan.',
     'Antes de sair, veja os avisos em nationaltrail.co.uk.', fim[0]),
 c2c('<strong>Diversion right at the start:</strong> about 3 km of the cliff path between St Bees South Head and Fleswick Bay has been closed since December 2025 after a cliff fall, and the closure order runs until 29 January 2028. Stay out of the closed section: follow the official diversion, shown on the map at nationaltrail.co.uk.',
     '<strong>Works at Ennerdale Water:</strong> the south shore path at Anglers’ Crag is due to close for about six weeks at some point between mid-November 2026 and the end of March 2027. Signs on site show whether it is open. If it is closed, take the north shore.',
     '<strong>A19 dual carriageway:</strong> the official route does not cross the road on foot near Ingleby Arncliffe. Use the signed diversion over the Black Swan Bridge.',
     'Before setting out, check the notices on nationaltrail.co.uk.', fim[1]),
 c2c('<strong>Desvío justo al principio:</strong> unos 3 km del camino del acantilado, entre St Bees South Head y Fleswick Bay, están cerrados desde diciembre de 2025 por un derrumbe, y la orden de cierre vale hasta el 29 de enero de 2028. No entres en el tramo cerrado: sigue el desvío oficial, que aparece en el mapa de nationaltrail.co.uk.',
     '<strong>Obras en Ennerdale Water:</strong> está previsto cerrar el sendero de la orilla sur, en Anglers’ Crag, durante unas seis semanas, en algún momento entre mediados de noviembre de 2026 y finales de marzo de 2027. La señalización del lugar indica si está abierto. Si está cerrado, ve por la orilla norte.',
     '<strong>Autovía A19:</strong> la ruta oficial no cruza la calzada a pie cerca de Ingleby Arncliffe. Usa el desvío señalizado por el puente Black Swan.',
     'Antes de salir, revisa los avisos en nationaltrail.co.uk.', fim[2]),
 c2c('<strong>Déviation dès le départ :</strong> environ 3 km du sentier de falaise, entre St Bees South Head et Fleswick Bay, sont fermés depuis décembre 2025 à cause d’un éboulement, et l’arrêté de fermeture court jusqu’au 29 janvier 2028. N’entrez pas dans la partie fermée : suivez la déviation officielle, indiquée sur la carte du site nationaltrail.co.uk.',
     '<strong>Travaux à Ennerdale Water :</strong> le sentier de la rive sud, à Anglers’ Crag, doit fermer environ six semaines, entre la mi-novembre 2026 et la fin mars 2027. Des panneaux sur place indiquent s’il est ouvert. S’il est fermé, passez par la rive nord.',
     '<strong>Voie rapide A19 :</strong> l’itinéraire officiel ne traverse pas la route à pied près d’Ingleby Arncliffe. Prenez la déviation balisée par le pont Black Swan.',
     'Avant de partir, consultez les avis sur nationaltrail.co.uk.', fim[3])])

# 4. Jubartes
poe(H, 5, ['de 7 de agosto de 2026, alterada depois pela Portaria Conjunta nº 6/2026, atualizou', 'dated 7 August 2026 and later amended by Joint Ordinance No. 6/2026, updated',
           'del 7 de agosto de 2026, modificada después por la Resolución Conjunta n.º 6/2026, actualizó', 'daté du 7 août 2026, puis modifié par l’arrêté conjoint nº 6/2026, a mis'])
ajusta(H, 6, [None, ('from right whales.', 'from southern right whales.'),
 ('Barco con el motor engranado: al menos 100 metros de las jorobadas y 160 metros de las ballenas francas.</li><li class="ds-li">Kayak, tabla, nado y buceo: al menos 100 metros.</li><li class="ds-li">Moto de agua y barco a chorro:', 'Barcos con la marcha engranada: al menos 100 metros de las jorobadas y 160 metros de las ballenas francas.</li><li class="ds-li">Kayak, tabla, natación y buceo: al menos 100 metros.</li><li class="ds-li">Motos de agua y embarcaciones con hidrojet:'),
 ('Kayak, planche, nage et plongée : au moins 100 mètres.</li><li class="ds-li">Scooter des mers et bateau à hydrojet :', 'Kayak, planche, baignade et plongée : au moins 100 mètres.</li><li class="ds-li">Jet-ski et bateau à hydrojet :')])
poe(H, 7, ['No máximo 2 embarcações ao mesmo tempo perto do mesmo grupo. Se já houver duas, espere de longe até uma delas sair.',
           'No more than 2 vessels at a time near the same group. If two are already there, wait well away until one leaves.',
           'Como máximo 2 embarcaciones a la vez cerca del mismo grupo. Si ya hay dos, espera lejos hasta que una se vaya.',
           '2 embarcations au maximum en même temps près du même groupe. S’il y en a déjà deux, attendez à bonne distance que l’une d’elles parte.'])
nova(H, [('até ela se afastar.</li>', 'até ela se afastar.</li>' + li('Estas regras vêm de reportagens sobre a portaria: não conseguimos abrir o texto oficial. Parques como o de Abrolhos podem ter regras próprias. Confirme com o ICMBio ou com o operador antes de sair.')),
         ('until it moves away.</li>', 'until it moves away.</li>' + li('These rules come from news reports about the ordinance: we could not open the official text. Parks such as Abrolhos may have their own rules. Check with ICMBio or your operator before you go out.')),
         ('hasta que se aleje.</li>', 'hasta que se aleje.</li>' + li('Estas reglas vienen de reportajes sobre la resolución: no pudimos abrir el texto oficial. Parques como el de Abrolhos pueden tener reglas propias. Confirma con el ICMBio o con el operador antes de salir.')),
         ('jusqu’à ce qu’elle s’éloigne.</li>', 'jusqu’à ce qu’elle s’éloigne.</li>' + li('Ces règles proviennent d’articles de presse sur l’arrêté : nous n’avons pas pu ouvrir le texte officiel. Des parcs comme celui des Abrolhos peuvent avoir leurs propres règles. Vérifiez auprès de l’ICMBio ou de votre opérateur avant de sortir.'))])
mais_fonte(H, 8, 'https://atlaspublico.com.br/noticias/ibama-e-icmbio-editam-nova-regra-para-observacao-de-78988',
 ['Atlas Público: as distâncias e os tempos da Portaria Conjunta nº 4/2026', 'Atlas Público: distances and time limits in Joint Ordinance No. 4/2026', 'Atlas Público: las distancias y los tiempos de la Resolución Conjunta n.º 4/2026', 'Atlas Público : les distances et les durées de l’arrêté conjoint nº 4/2026'])

# 5. Chiricahua
ajusta(X, 2, [('O novo nome já atrai muito mais gente: novembro', 'O movimento já cresceu muito: novembro'), ('The new name is already drawing far more people: November', 'Visits have already jumped: November'),
              ('El nuevo nombre ya atrae a mucha más gente: noviembre', 'Las visitas ya crecieron mucho: noviembre'), ('Le nouveau nom attire déjà bien plus de monde : novembre', 'La fréquentation a déjà fortement augmenté : novembre')])
poe(X, 5, ['Vá em dia de semana e chegue cedo: segundo o parque, é difícil estacionar em fins de semana e feriados de outubro a abril.',
           'Go on a weekday and arrive early: the park says parking is difficult on weekends and holidays from October to April.',
           'Ve entre semana y llega temprano: según el parque, es difícil aparcar los fines de semana y festivos de octubre a abril.',
           'Venez en semaine et arrivez tôt : selon le parc, il est difficile de se garer les week-ends et jours fériés d’octobre à avril.'])
troca_fonte(X, 6, 'https://www.axios.com/local/boulder/2026/12/11/arizona-chiricahua-national-park-tourism-funding', '', [''] * 4)

# 6. Antártica
ajusta(A, 8, [('Na mesma rota, em grupo de três:</strong> Meghan Buchanan.', 'Na mesma rota, em grupo de três:</strong> Meghan Buchanan, segundo o anúncio da própria expedição.'),
              ('Same route, in a team of three:</strong> Meghan Buchanan.', 'Same route, in a team of three:</strong> Meghan Buchanan, according to her expedition’s own announcement.'),
              ('En la misma ruta, en un grupo de tres:</strong> Meghan Buchanan.', 'En la misma ruta, en un grupo de tres:</strong> Meghan Buchanan, según el anuncio de la propia expedición.'),
              ('Sur la même route, en équipe de trois :</strong> Meghan Buchanan.', 'Sur le même itinéraire, en équipe de trois :</strong> Meghan Buchanan, selon l’annonce de l’expédition elle-même.')])
ajusta(A, 4, [None, None, None, ('sur la route de Hercules Inlet', 'sur l’itinéraire de Hercules Inlet')])
ajusta(A, 11, [('desembarcaram e 27.217 só viram o continente do navio.', 'desembarcaram, 27.217 só viram o continente do navio e os demais foram ao interior.'),
               ('landed and 27,217 only saw the continent from their ship.', 'landed, 27,217 only saw the continent from their ship and the rest went to the interior.'),
               ('desembarcaron y 27.217 solo vieron el continente desde el barco.', 'desembarcaron, 27.217 solo vieron el continente desde el barco y los demás fueron al interior.'),
               ('ont débarqué et 27 217 n’ont vu le continent que depuis leur navire.', 'ont débarqué, 27 217 n’ont vu le continent que depuis leur navire et les autres sont allés à l’intérieur des terres.')])

# 7. Alto-mar
mais_fonte(S, 6, 'https://enb.iisd.org/marine-biodiversity-beyond-national-jurisdiction-bbnj-cop1',
 ['Earth Negotiations Bulletin (IISD): a primeira conferência e as 137 partes', 'Earth Negotiations Bulletin (IISD): the first conference and the 137 parties', 'Earth Negotiations Bulletin (IISD): la primera conferencia y las 137 partes', 'Earth Negotiations Bulletin (IISD) : la première conférence et les 137 parties'])

# 8. Áreas protegidas
ajusta(N, 2, [None, ('Four more reserves in Amazonas followed', 'Four more reserves in the state of Amazonas followed'), ('cuatro reservas más en Amazonas', 'cuatro reservas más en el estado de Amazonas'), ('quatre réserves de plus ont suivi en Amazonas', 'quatre réserves de plus ont été créées dans l’État d’Amazonas')])
ajusta(N, 5, [('ICMBio: principais dúvidas sobre o Albardão', 'ICMBio, atualizado em 26/10/2026: principais dúvidas sobre o Albardão'), ('ICMBio: main questions about Albardão', 'ICMBio, updated 26 Oct 2026: main questions about Albardão'),
              ('ICMBio: principales dudas sobre el Albardão', 'ICMBio, actualizado el 26/10/2026: principales dudas sobre el Albardão'), ('ICMBio : principales questions sur l’Albardão', 'ICMBio, mis à jour le 26/10/2026 : principales questions sur l’Albardão')])
ajusta(N, 5, [None, None, None, ('quatre réserves en Amazonas', 'quatre réserves dans l’État d’Amazonas')])

# 9. Trilhas
ajusta(B, 3, [
 ('Em julho de 2026, o Ministério do Meio Ambiente informou que a sinalização já soma cerca de mil quilômetros, de Belém ao Parque Nacional dos Lençóis Maranhenses.', 'Em julho de 2026, uma nota do Ministério do Meio Ambiente falava em cerca de mil quilômetros sinalizados, de Belém ao Parque Nacional dos Lençóis Maranhenses. Em setembro, porém, o Ministério do Turismo ainda divulgava só os 468 km do Pará: confirme no eTrilhas antes de seguir pelo Maranhão.'),
 ('In July 2026, the Environment Ministry said the waymarking now covers about 1,000 km, from Belém to Lençóis Maranhenses National Park.', 'In July 2026, an Environment Ministry statement spoke of about 1,000 km waymarked, from Belém to Lençóis Maranhenses National Park. In September, however, the Tourism Ministry was still promoting only the 468 km in Pará: check eTrilhas before continuing into Maranhão.'),
 ('En julio de 2026, el Ministerio de Medio Ambiente informó que la señalización ya suma unos 1.000 km, de Belém al Parque Nacional de los Lençóis Maranhenses.', 'En julio de 2026, una nota del Ministerio de Medio Ambiente hablaba de unos 1.000 km señalizados, de Belém al Parque Nacional de los Lençóis Maranhenses. En septiembre, sin embargo, el Ministerio de Turismo todavía difundía solo los 468 km de Pará: confirma en eTrilhas antes de seguir por Maranhão.'),
 ('En juillet 2026, le ministère de l’Environnement a annoncé que le balisage couvrait désormais environ 1 000 km, de Belém au parc national des Lençóis Maranhenses.', 'En juillet 2026, un communiqué du ministère de l’Environnement évoquait environ 1 000 km balisés, de Belém au parc national des Lençóis Maranhenses. En septembre, pourtant, le ministère du Tourisme ne présentait encore que les 468 km du Pará : vérifiez sur eTrilhas avant de continuer dans le Maranhão.')])
mais_fonte(B, 4, 'https://agenciagov.ebc.com.br/noticias/202609/trilha-amazonia-atlantica-impulsiona-ecoturismo-no-para-em-corredor-que-liga-belem-a-serra-do-piria',
 ['Agência Gov, 22/9/2026: os 468 km da Trilha Amazônia Atlântica no Pará', 'Agência Gov, 22 Sep 2026: the 468 km of the Amazon Atlantic Trail in Pará', 'Agência Gov, 22/9/2026: los 468 km de la Trilha Amazônia Atlântica en Pará', 'Agência Gov, 22/9/2026 : les 468 km de la Trilha Amazônia Atlântica au Pará'])

# ---------- provas ----------
corpos = {(x['id'], x['loc']): x['valor'] for x in json.load(gzip.open(R + '/backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/' + COL + '.json.gz')) if x['campo'] == 'corpo'}
VAZIAS = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'path', 'circle', 'line', 'rect', 'polyline'}
class Eq(HTMLParser):
    def __init__(s): super().__init__(); s.p = []; s.ruim = []
    def handle_starttag(s, g, a):
        if g not in VAZIAS: s.p.append(g)
    def handle_endtag(s, g):
        if s.p and s.p[-1] == g: s.p.pop()
        else: s.ruim.append(g)
def equilibrio(h): e = Eq(); e.feed(h); return (e.p, e.ruim)
itens, final, tot = [], [], 0
for s in ORD:
    nt = {len(G[s, l]) for l in LG}; assert len(nt) == 1, (s, nt)
    for l in LG:
        g = G[s, l]; i0 = g[0]; c = velho = corpos[i0['id'], i0['cmsLocaleId']]; tr = []; ponta = []
        for x in g:
            assert x['id'] == i0['id'] and x['cmsLocaleId'] == i0['cmsLocaleId']; final.append(x)
            if x['campo'] != 'corpo': continue
            assert velho.count(x['antes']) == 1, ('antes no original', s, l, x['antes'][:60]); assert c.count(x['antes']) == 1, ('antes na sequência', s, l, x['antes'][:60])  # a mesma trava do gravar.py
            assert '—' not in x['depois'] and '–' not in x['depois'].replace('2026–27', '').replace('2025–26', ''), (s, l, x['depois'][:80])
            c = c.replace(x['antes'], x['depois']); tr.append({'antes': x['antes'], 'depois': x['depois']}); ponta.append((velho.index(x['antes']), x['antes'], x['depois'])); tot += 1
        # nada além muda: reconstrói o novo só com os pedaços intocados do original + os "depois"
        ponta.sort(); k = 0; r = ''
        for p, a, d in ponta: assert p >= k, ('trocas sobrepostas', s, l); r += velho[k:p] + d; k = p + len(a)
        assert r + velho[k:] == c, ('mudou algo fora das trocas', s, l)
        assert equilibrio(velho) == equilibrio(c), ('etiquetas', s, l, equilibrio(c))
        assert re.findall(r'<img[^>]*>', velho) == re.findall(r'<img[^>]*>', c)
        assert not re.search(r'27 de novembro|27 November|27 de noviembre|27 novembre', c), (s, l)
        fd = {'atualizado-em': DATA, 'revisar-ate': REV}
        for x in g:
            if x['campo'] == 'descricao-seo': fd['descricao-seo'] = x['depois']
        itens.append({'id': i0['id'], 'cmsLocaleId': i0['cmsLocaleId'], 'slug': s, 'lingua': l, 'fieldData': fd, 'trocas': tr})
assert len(itens) == 36 and len({(x['id'], x['cmsLocaleId']) for x in itens}) == 36
json.dump(final, open(P + 'trocas-final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for n, a, b in ((1, 0, 20), (2, 20, 36)):
    json.dump({'colecao': COL, 'itens': itens[a:b]}, open(f'{R}/ferramentas/cms/fila/radar-releitura-{n}.json', 'w', encoding='utf-8'), ensure_ascii=False)
rd = json.load(open(R + '/v1/radar/radar-dados.json', encoding='utf-8')); novo = copy.deepcopy(rd); novo['versao'] = '2026-12-25'; q = 0
for x in novo['ativos']:
    if x['slug'] in ORD: assert x['atu'] == '2026-11-27'; x['atu'] = '2026-12-25'; q += 1
assert q == 9
vt = copy.deepcopy(novo); vt['versao'] = rd['versao']
for x in vt['ativos']:
    if x['slug'] in ORD: x['atu'] = '2026-11-27'
assert vt == rd
json.dump(novo, open(P + 'radar-dados-novo.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(MUD, open('/tmp/w/mudancas.json', 'w'), ensure_ascii=False) if os.path.isdir('/tmp/w') else None
print('ok: itens', len(itens), '| trocas no corpo', tot, '| linhas em trocas-final', len(final), '| correções desta leitura', len(MUD), '| radar-dados: 9 datas + versao')
