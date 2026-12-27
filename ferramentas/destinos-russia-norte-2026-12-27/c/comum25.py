"""Partes iguais nos dois guias de 25/12/2026 (K'gari e West Coast Trail)."""
LG = ('pt', 'en', 'es', 'fr')
def s4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def f(u, org, pt, en, es, fr, dt=''):
    """Fonte: endereço, instituição (texto ou 4 línguas), assunto em 4 línguas, data da página."""
    o = org if isinstance(org, tuple) else (org,) * 4; d = f' ({dt})' if dt else ''
    return (u, s4(f'{o[0]}: {pt}{d}', f'{o[1]}: {en}{d}', f'{o[2]}: {es}{d}', f'{o[3]} : {fr}{d}'))
UK = ('Governo do Reino Unido', 'UK Government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni')
US = ('Departamento de Estado dos EUA', 'U.S. Department of State', 'Departamento de Estado de EE. UU.', 'Département d’État des États-Unis')

# ---- Rússia, 27/12/2026: partes iguais em batagaika_crater.py e oymyakon.py. Lidas nas páginas oficiais dos EUA (cópia de 26/12) e do Reino Unido (cópia de 25/12). Ver FONTES.md
AVISO = s4(
 '<strong>Aviso oficial de viagem.</strong> Este guia não é um convite para viajar agora. Os Estados Unidos mantêm a Rússia no nível 4, “não viajar”, no aviso de 29 de dezembro de 2025. O Reino Unido desaconselha qualquer viagem ao país, na página atualizada em 1º de dezembro de 2026. Se você é do Brasil, consulte o Portal Consular do Itamaraty. Se tem outro passaporte, leia o aviso do seu governo. A WAS informa e não toma partido.',
 '<strong>Official travel advice.</strong> This guide is not an invitation to travel now. The United States keeps Russia at Level 4, “do not travel”, in the advisory of 29 December 2025. The United Kingdom advises against all travel to the country, on the page updated on 1 December 2026. If you hold another passport, read your own government’s advice. WAS informs and does not take sides.',
 '<strong>Aviso oficial de viaje.</strong> Esta guía no es una invitación a viajar ahora. Estados Unidos mantiene a Rusia en el nivel 4, “no viajar”, en el aviso del 29 de diciembre de 2025. El Reino Unido desaconseja cualquier viaje al país, en la página actualizada el 1 de diciembre de 2026. Si tienes otro pasaporte, lee el aviso de tu gobierno. La WAS informa y no toma partido.',
 '<strong>Avis officiel aux voyageurs.</strong> Ce guide n’est pas une invitation à partir maintenant. Les États-Unis maintiennent la Russie au niveau 4, « ne pas voyager », dans l’avis du 29 décembre 2025. Le Royaume-Uni déconseille tout voyage dans le pays, sur la page mise à jour le 1er décembre 2026. Si vous avez un autre passeport, lisez l’avis de votre gouvernement. La WAS informe et ne prend pas parti.')
F_AVISO = s4(('Avisos', 'EUA: nível 4, não viajar. Reino Unido: não viajar'), ('Advisories', 'US: Level 4, do not travel. UK: against all travel'), ('Avisos', 'EE. UU.: nivel 4, no viajar. Reino Unido: no viajar'), ('Avis', 'États-Unis : niveau 4, ne pas voyager. Royaume-Uni : tout voyage déconseillé'))
SEG_RU = s4(
 ['Os Estados Unidos citam terrorismo, distúrbios, detenção injusta e outros riscos. O Reino Unido cita ataques de drones, defesa aérea, falta de voos de volta e risco maior de detenção. Viajar contra o conselho do seu governo pode anular o seguro.',
  'A ajuda consular é muito limitada fora de Moscou, e os consulados americanos estão com os serviços suspensos. Quem também tem nacionalidade russa é tratado como cidadão russo. Os Estados Unidos relatam casos de pessoas obrigadas a entrar no serviço militar.',
  'Celulares podem ser examinados, e publicações consideradas ilegais podem dar multa ou prisão. Drones e telefones por satélite têm fortes restrições, e ter um deles pode ser ilegal. Isso pesa em um lugar remoto, onde o satélite costuma ser o jeito de pedir socorro. O número de emergência na Rússia é 112.'],
 ['The United States cites terrorism, unrest, wrongful detention and other risks. The United Kingdom cites drone attacks, air defences, a lack of flights home and a higher risk of detention. Travelling against your government’s advice may cancel your insurance.',
  'Consular help is very limited outside Moscow, and services at the US consulates are suspended. Anyone who also holds Russian nationality is treated as a Russian citizen. The United States reports cases of people forced into military service.',
  'Phones may be searched, and posts considered illegal can lead to a fine or prison. Drones and satellite phones are heavily restricted, and having one may be illegal. That matters in a remote place, where a satellite device is often the way to call for help. The emergency number in Russia is 112.'],
 ['Estados Unidos cita terrorismo, disturbios, detención injusta y otros riesgos. El Reino Unido cita ataques con drones, defensa aérea, falta de vuelos de regreso y mayor riesgo de detención. Viajar contra el consejo de tu gobierno puede anular el seguro.',
  'La ayuda consular es muy limitada fuera de Moscú, y los consulados estadounidenses tienen los servicios suspendidos. Quien también tiene nacionalidad rusa es tratado como ciudadano ruso. Estados Unidos informa de casos de personas obligadas a entrar en el servicio militar.',
  'Pueden revisar los teléfonos, y las publicaciones consideradas ilegales pueden acarrear multa o cárcel. Los drones y los teléfonos satelitales tienen fuertes restricciones, y tener uno puede ser ilegal. Eso pesa en un lugar remoto, donde el satélite suele ser la forma de pedir ayuda. El número de emergencia en Rusia es el 112.'],
 ['Les États-Unis citent le terrorisme, les troubles, la détention injustifiée et d’autres risques. Le Royaume-Uni cite les attaques de drones, la défense aérienne, le manque de vols de retour et un risque accru de détention. Voyager contre l’avis de votre gouvernement peut annuler votre assurance.',
  'L’aide consulaire est très limitée hors de Moscou, et les services des consulats américains sont suspendus. Toute personne qui a aussi la nationalité russe est traitée comme un citoyen russe. Les États-Unis signalent des cas de personnes enrôlées de force dans l’armée.',
  'Les téléphones peuvent être fouillés, et des publications jugées illégales peuvent valoir une amende ou la prison. Les drones et les téléphones satellites sont très restreints, et en posséder un peut être illégal. Cela compte dans un lieu isolé, où le satellite est souvent le moyen d’appeler à l’aide. Le numéro d’urgence en Russie est le 112.'])
PRATICO = s4(
 'Dois pontos práticos vêm do governo dos Estados Unidos. Cartões americanos de crédito e débito não funcionam na Rússia. E o atendimento médico é pago pelo paciente, muitas vezes adiantado e em dinheiro vivo. As regras de visto mudam conforme o passaporte: confirme com o consulado russo.',
 'Two practical points come from the US government. American credit and debit cards do not work in Russia. And medical care is paid for by the patient, often up front and in cash. Visa rules depend on your passport: check with the Russian consulate.',
 'Dos puntos prácticos vienen del gobierno de Estados Unidos. Las tarjetas estadounidenses de crédito y débito no funcionan en Rusia. Y la atención médica se paga, a menudo por adelantado y en efectivo. Las reglas de visado cambian según el pasaporte: confírmalas con el consulado ruso.',
 'Deux points pratiques viennent du gouvernement des États-Unis. Les cartes de crédit et de débit américaines ne fonctionnent pas en Russie. Et les soins médicaux sont payants, souvent d’avance et en espèces. Les règles de visa dépendent du passeport : vérifiez auprès du consulat russe.')
FRIO = s4(
 'O frio fere depressa. Pela tabela do governo do Canadá, com sensação térmica de −48 a −54 °C a pele exposta pode congelar em 2 a 5 minutos. A −55 °C ou menos, em menos de 2. O vento forte encurta esses tempos.',
 'Cold injures quickly. In the Canadian government’s table, at a wind chill of −48 to −54 exposed skin can freeze in 2 to 5 minutes. At −55 or colder, in under 2. Strong wind makes those times shorter.',
 'El frío hiere rápido. Según la tabla del gobierno de Canadá, con una sensación térmica de −48 a −54 °C la piel expuesta puede congelarse en 2 a 5 minutos. A −55 °C o menos, en menos de 2. El viento fuerte acorta esos tiempos.',
 'Le froid blesse vite. D’après le tableau du gouvernement du Canada, avec un refroidissement éolien de −48 à −54, la peau exposée peut geler en 2 à 5 minutes. À −55 ou moins, en moins de 2. Un vent fort raccourcit ces délais.')
SRC_RU = [
 f('https://travel.state.gov/en/international-travel/travel-advisories/russia.html', US, 'aviso da Rússia, nível 4, consultado em 27/12/2026', 'Russia advisory, Level 4, checked on 27/12/2026', 'aviso de Rusia, nivel 4, consultado el 27/12/2026', 'avis pour la Russie, niveau 4, consulté le 27/12/2026', '29/12/2025'),
 f('https://www.gov.uk/foreign-travel-advice/russia', UK, 'conselhos de viagem para a Rússia, consultados em 27/12/2026', 'Russia travel advice, checked on 27/12/2026', 'consejos de viaje para Rusia, consultados el 27/12/2026', 'conseils aux voyageurs pour la Russie, consultés le 27/12/2026', '01/12/2026'),
 f('https://legalacts.ru/doc/prikaz-fsb-rossii-ot-09122020-n-562-o-predelakh/', ('Serviço Federal de Segurança da Rússia (FSB)', 'Federal Security Service of Russia (FSB)', 'Servicio Federal de Seguridad de Rusia (FSB)', 'Service fédéral de sécurité de Russie (FSB)'), 'ordem 562, zona de fronteira na República de Sakha, em russo', 'order 562, border zone in the Sakha Republic, in Russian', 'orden 562, zona de frontera en la República de Sajá, en ruso', 'ordre 562, zone frontalière de la République de Sakha, en russe', '09/12/2020'),
]
CANADA = f('https://www.canada.ca/en/services/environment/weather/severeweather/wind-chill-index.html', ('Governo do Canadá', 'Government of Canada', 'Gobierno de Canadá', 'Gouvernement du Canada'), 'tabela de sensação térmica e congelamento da pele', 'wind chill and frostbite table', 'tabla de sensación térmica y congelación de la piel', 'tableau du refroidissement éolien et des gelures', '16/12/2025')
CDC = f('https://cdc.gov/winter-weather/prevention/preventing-frostbite.html', ('CDC, saúde pública dos EUA', 'CDC, US public health', 'CDC, salud pública de EE. UU.', 'CDC, santé publique des États-Unis'), 'congelamento e hipotermia', 'frostbite and hypothermia', 'congelación e hipotermia', 'gelures et hypothermie', '25/08/2026')
OMM = ('Organização Meteorológica Mundial', 'World Meteorological Organization', 'Organización Meteorológica Mundial', 'Organisation météorologique mondiale')
WIKI = ('Wikipédia', 'Wikipedia', 'Wikipedia', 'Wikipédia')
ASIA = '0a3cdd631394d6dfc8e90c02ad27061a'

# ---- MODO ALERTA (27/12/2026, decisão da conversa principal): o mesmo desenho dos guias russos no ar (build.corpo_guerra), com datas próprias e es em "tú".
CURTO = s4(
 '<strong>Conhecer, sim. Viajar, não agora.</strong> Os Estados Unidos e o Reino Unido desaconselham qualquer viagem à Rússia. Este guia explica a situação sem tomar partido, mostra alternativas em outros países e conta o que há ali.',
 '<strong>Worth knowing, but not a trip for now.</strong> The United States and the United Kingdom advise against all travel to Russia. This guide explains the situation without taking sides, shows alternatives in other countries and describes what is there.',
 '<strong>Conocerlo, sí. Viajar, ahora no.</strong> Estados Unidos y el Reino Unido desaconsejan cualquier viaje a Rusia. Esta guía explica la situación sin tomar partido, muestra alternativas en otros países y cuenta qué hay allí.',
 '<strong>À découvrir, oui. Pour un voyage, pas maintenant.</strong> Les États-Unis et le Royaume-Uni déconseillent tout voyage en Russie. Ce guide explique la situation sans prendre parti, montre des alternatives dans d’autres pays et raconte ce qu’il y a là-bas.')
AVISO_F = s4(
 [('EUA', 'nível 4, não viajar (29/12/2025)'), ('Reino Unido', 'desaconselha qualquer viagem (01/12/2026)'), ('Emergência na Rússia', '112'), ('Onde conferir', 'travel.state.gov, gov.uk/foreign-travel-advice e o governo do seu país')],
 [('US', 'Level 4, do not travel (29/12/2025)'), ('UK', 'advises against all travel (01/12/2026)'), ('Emergency in Russia', '112'), ('Where to check', 'travel.state.gov, gov.uk/foreign-travel-advice and your own government')],
 [('EE. UU.', 'nivel 4, no viajar (29/12/2025)'), ('Reino Unido', 'desaconseja cualquier viaje (01/12/2026)'), ('Emergencias en Rusia', '112'), ('Dónde consultar', 'travel.state.gov, gov.uk/foreign-travel-advice y el gobierno de tu país')],
 [('États-Unis', 'niveau 4, ne pas voyager (29/12/2025)'), ('Royaume-Uni', 'déconseille tout voyage (01/12/2026)'), ('Urgences en Russie', '112'), ('Où vérifier', 'travel.state.gov, gov.uk/foreign-travel-advice et le gouvernement de votre pays')])
def alerta(D, LOCAL, RISCOS):
    """Seção "Situação atual": aviso oficial no quadro; depois acesso e permissão do lugar, os riscos próprios dele e o que vale para o país todo."""
    for l in LG:
        D[l]['note'] = AVISO[l] + ' ' + SEG_RU[l][0]
        D[l]['aviso_p'] = [LOCAL[l]] + RISCOS[l] + SEG_RU[l][1:] + [PRATICO[l]]; D[l]['aviso_f'] = AVISO_F[l]
