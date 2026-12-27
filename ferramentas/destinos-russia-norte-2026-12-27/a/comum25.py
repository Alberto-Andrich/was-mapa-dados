"""Partes iguais nos guias de 27/12/2026 (Terra de Francisco José e Manpupuner): fontes e avisos de viagem para a Rússia."""
LG = ('pt', 'en', 'es', 'fr')
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    """Fonte: endereço, instituição (texto ou 4 línguas), assunto em 4 línguas, data da página."""
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
UK = ('Governo do Reino Unido', 'UK Government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni')
US = ('Departamento de Estado dos EUA', 'U.S. Department of State', 'Departamento de Estado de EE. UU.', 'Département d’État des États-Unis')
CA = ('Governo do Canadá', 'Government of Canada', 'Gobierno de Canadá', 'Gouvernement du Canada')
WK = ('Wikipédia', 'Wikipedia', 'Wikipedia', 'Wikipédia')
# avisos abertos em 27/12/2026 (cópias de 26/12, 25/12 e sem data): EUA nível 4 (29/12/2025), Reino Unido (01/12/2026), Canadá (19/11/2026)
AV = [
 f('https://travel.state.gov/en/international-travel/travel-advisories/russia.html', US, 'aviso para a Rússia, nível 4, consultado em 27/12/2026', 'Russia advisory, level 4, checked on 27/12/2026', 'aviso para Rusia, nivel 4, consultado el 27/12/2026', 'avis pour la Russie, niveau 4, consulté le 27/12/2026', '29/12/2025'),
 f('https://www.gov.uk/foreign-travel-advice/russia', UK, 'conselhos de viagem para a Rússia, consultado em 27/12/2026', 'Russia travel advice, checked on 27/12/2026', 'consejos de viaje para Rusia, consultado el 27/12/2026', 'conseils aux voyageurs pour la Russie, consulté le 27/12/2026', '01/12/2026'),
 f('https://travel.gc.ca/destinations/russia', CA, 'aviso para a Rússia, consultado em 27/12/2026', 'Russia travel advice, checked on 27/12/2026', 'aviso para Rusia, consultado el 27/12/2026', 'conseils pour la Russie, consulté le 27/12/2026', '19/11/2026'),
]
NOTE = s4(
 '<strong>Estados Unidos, Reino Unido e Canadá pedem para não viajar à Rússia.</strong> Em 27 de dezembro de 2026, os Estados Unidos mantinham o nível 4, “não viajar”, o mais alto, em aviso de 29 de dezembro de 2025. O Reino Unido desaconselha qualquer viagem ao país (1º de dezembro de 2026). O Canadá pede para evitar qualquer viagem (19 de novembro de 2026). Eles citam os efeitos da guerra com a Ucrânia, com ataques de drones, o risco de detenção, o terrorismo e a ajuda consular limitada.',
 '<strong>The United States, the United Kingdom and Canada say not to travel to Russia.</strong> On 27 December 2026 the United States kept level 4, “do not travel”, its highest, in an advisory dated 29 December 2025. The United Kingdom advises against all travel to the country (1 December 2026). Canada says to avoid all travel (19 November 2026). They cite the effects of the war with Ukraine, including drone attacks, the risk of detention, terrorism and limited consular help.',
 '<strong>Estados Unidos, el Reino Unido y Canadá piden no viajar a Rusia.</strong> El 27 de diciembre de 2026, Estados Unidos mantenía el nivel 4, “no viajar”, el más alto, en un aviso del 29 de diciembre de 2025. El Reino Unido desaconseja cualquier viaje al país (1 de diciembre de 2026). Canadá pide evitar cualquier viaje (19 de noviembre de 2026). Citan los efectos de la guerra con Ucrania, con ataques de drones, el riesgo de detención, el terrorismo y la ayuda consular limitada.',
 '<strong>Les États-Unis, le Royaume-Uni et le Canada demandent de ne pas voyager en Russie.</strong> Le 27 décembre 2026, les États-Unis maintenaient le niveau 4, « ne pas voyager », le plus élevé, dans un avis du 29 décembre 2025. Le Royaume-Uni déconseille tout voyage dans le pays (1er décembre 2026). Le Canada demande d’éviter tout voyage (19 novembre 2026). Ils citent les effets de la guerre avec l’Ukraine, dont des attaques de drones, le risque de détention, le terrorisme et une aide consulaire limitée.')
AP = s4(
 ['Há também problemas práticos no país inteiro. Os avisos dizem que cartões emitidos no exterior não funcionam. O celular e a internet podem ser cortados a qualquer momento, segundo o Canadá. Os Estados Unidos dizem para supor que aparelhos e conversas são vigiados. Quem tem também a nacionalidade russa é tratado só como russo, e pode ser chamado para o serviço militar.',
  'Cada governo avisa os seus cidadãos, e os avisos mudam. Leia o do seu país. Se você é brasileiro, consulte o Portal Consular do Itamaraty. A WAS informa e não julga ninguém.'],
 ['Some practical problems apply across the whole country. The advisories say that cards issued abroad do not work. Phone and internet service can be cut at any time, according to Canada. The United States says to assume that devices and conversations are monitored. Anyone who also holds Russian nationality is treated only as Russian, and may be called up for military service.',
  'Each government advises its own citizens, and the advice changes. Read your own country’s. WAS informs and judges no one.'],
 ['También hay problemas prácticos en todo el país. Los avisos dicen que las tarjetas emitidas en el extranjero no funcionan. El móvil e internet pueden cortarse en cualquier momento, según Canadá. Estados Unidos dice que hay que suponer que los aparatos y las conversaciones están vigilados. Quien tiene además la nacionalidad rusa es tratado solo como ruso, y puede ser llamado al servicio militar.',
  'Cada gobierno avisa a sus ciudadanos, y los avisos cambian. Lee el de tu país. La WAS informa y no juzga a nadie.'],
 ['Certains problèmes pratiques touchent tout le pays. Selon les avis, les cartes émises à l’étranger ne fonctionnent pas. Le téléphone et internet peuvent être coupés à tout moment, selon le Canada. Les États-Unis conseillent de supposer que les appareils et les conversations sont surveillés. Une personne qui a aussi la nationalité russe est traitée uniquement comme russe, et peut être appelée au service militaire.',
  'Chaque gouvernement conseille ses propres citoyens, et les avis changent. Lisez celui de votre pays. La WAS informe et ne juge personne.'])
AF = s4(
 [('EUA', 'nível 4, não viajar (29/12/2025)'), ('Reino Unido', 'desaconselha qualquer viagem (01/12/2026)'), ('Canadá', 'evitar qualquer viagem (19/11/2026)')],
 [('US', 'level 4, do not travel (29/12/2025)'), ('UK', 'advises against all travel (01/12/2026)'), ('Canada', 'avoid all travel (19/11/2026)')],
 [('EE. UU.', 'nivel 4, no viajar (29/12/2025)'), ('Reino Unido', 'desaconseja cualquier viaje (01/12/2026)'), ('Canadá', 'evitar cualquier viaje (19/11/2026)')],
 [('États-Unis', 'niveau 4, ne pas voyager (29/12/2025)'), ('Royaume-Uni', 'déconseille tout voyage (01/12/2026)'), ('Canada', 'éviter tout voyage (19/11/2026)')])
def junta(D, SRC, LOCAL, FATOS):
    """Põe em cada língua o aviso, os parágrafos do lugar (LOCAL) seguidos dos gerais, as linhas do quadro e as fontes."""
    for l in LG: D[l].update(note=NOTE[l], aviso_p=LOCAL[l] + AP[l], aviso_f=AF[l] + FATOS[l], src=[(u, t[l]) for u, t in AV + SRC])
