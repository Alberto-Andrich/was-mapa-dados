# Rússia, partes comuns do modo alerta (chat 71, 21/12/2026). Decisão do Alberto (21/12): a Rússia entra, com vários destinos.
# EUA nível 4 (29/12/2025); Reino Unido: não viajar (atualizado 1/12/2026); Canadá: evitar qualquer viagem (conferido 20/12/2026).
AV = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/russia.html', {
  'pt': 'Departamento de Estado dos EUA: aviso de viagem para a Rússia, nível 4 (29/12/2025), consultado em 21/12/2026',
  'en': 'U.S. Department of State: travel advisory for Russia, level 4 (29/12/2025), checked on 21/12/2026',
  'es': 'Departamento de Estado de EE. UU.: aviso de viaje para Rusia, nivel 4 (29/12/2025), consultado el 21/12/2026',
  'fr': 'Département d’État des États-Unis : avis aux voyageurs pour la Russie, niveau 4 (29/12/2025), consulté le 21/12/2026'}),
 ('https://www.gov.uk/foreign-travel-advice/russia', {
  'pt': 'Governo do Reino Unido (FCDO): aviso de viagem para a Rússia (atualizado em 1/12/2026), consultado em 21/12/2026',
  'en': 'UK Government (FCDO): Russia travel advice (updated 1/12/2026), checked on 21/12/2026',
  'es': 'Gobierno del Reino Unido (FCDO): aviso de viaje para Rusia (actualizado el 1/12/2026), consultado el 21/12/2026',
  'fr': 'Gouvernement du Royaume-Uni (FCDO) : conseils aux voyageurs pour la Russie (mis à jour le 1/12/2026), consulté le 21/12/2026'}),
 ('https://travel.gc.ca/en/destinations/russia', {
  'pt': 'Governo do Canadá: aviso de viagem para a Rússia (atualizado em 2/11/2026), consultado em 21/12/2026',
  'en': 'Government of Canada: Russia travel advice (updated 2/11/2026), checked on 21/12/2026',
  'es': 'Gobierno de Canadá: aviso de viaje para Rusia (actualizado el 2/11/2026), consultado el 21/12/2026',
  'fr': 'Gouvernement du Canada : conseils aux voyageurs pour la Russie (mis à jour le 2/11/2026), consulté le 21/12/2026'}),
]
NOTE = {
 'pt': '<strong>Confira os avisos antes de qualquer plano.</strong> Até a conferência da WAS, em 21 de dezembro de 2026, os EUA mantinham o nível 4, “não viajar”, para toda a Rússia, no aviso renovado em 29 de dezembro de 2025; o Reino Unido e o Canadá também desaconselhavam qualquer viagem ao país. Os motivos citados são a guerra com a Ucrânia, com ataques de drones em território russo, o risco de detenção de estrangeiros, o terrorismo e a ajuda consular muito limitada.',
 'en': '<strong>Check the advisories before making any plans.</strong> When WAS checked on 21 December 2026, the United States kept level 4, “do not travel”, for the whole of Russia, in the advisory renewed on 29 December 2025; the United Kingdom and Canada also advised against all travel to the country. The reasons given are the war with Ukraine, including drone attacks on Russian territory, the risk of foreigners being detained, terrorism and very limited consular help.',
 'es': '<strong>Consulte los avisos antes de cualquier plan.</strong> En la verificación de la WAS, el 21 de diciembre de 2026, Estados Unidos mantenía el nivel 4, “no viajar”, para toda Rusia, en el aviso renovado el 29 de diciembre de 2025; el Reino Unido y Canadá también desaconsejaban cualquier viaje al país. Los motivos citados son la guerra con Ucrania, con ataques de drones en territorio ruso, el riesgo de detención de extranjeros, el terrorismo y la ayuda consular muy limitada.',
 'fr': '<strong>Consultez les avis avant tout projet.</strong> Lors de la vérification de la WAS, le 21 décembre 2026, les États-Unis maintenaient le niveau 4, « ne pas voyager », pour toute la Russie, dans l’avis renouvelé le 29 décembre 2025 ; le Royaume-Uni et le Canada déconseillaient aussi tout voyage dans le pays. Les raisons citées sont la guerre avec l’Ukraine, avec des attaques de drones sur le territoire russe, le risque de détention d’étrangers, le terrorisme et une aide consulaire très limitée.'}
# {L} = frase própria do lugar (distância da frente, acesso)
AP = {
 'pt': ['{L}', 'Há problemas práticos em qualquer parte do país: poucas opções de voo, sobretudo a partir da Europa e da América do Norte, cartões internacionais como Visa e Mastercard que não funcionam, e internet móvel que pode ser cortada. As leis locais punem críticas às forças armadas, inclusive em redes sociais, e os avisos lembram que aparelhos eletrônicos podem ser examinados na fronteira.',
        'As regras não são iguais para todos: cada governo avisa os seus cidadãos, e há países que não desaconselham a viagem. Por isso, veja o aviso do seu país, confirme se o seguro cobre a Rússia e quem tem dupla nacionalidade russa deve ter atenção especial, porque é tratado como cidadão russo, inclusive para o serviço militar. A WAS informa, não toma partido.'],
 'en': ['{L}', 'Some practical problems apply anywhere in the country: few flight options, especially from Europe and North America, international cards such as Visa and Mastercard that do not work, and mobile internet that may be cut. Local laws punish criticism of the armed forces, including on social media, and the advisories warn that electronic devices may be examined at the border.',
        'The rules are not the same for everyone: each government advises its own citizens, and some countries do not advise against travel. So read your own country’s advice, confirm that your insurance covers Russia, and take special care if you also hold Russian nationality, because you will be treated as a Russian citizen, including for military service. WAS informs; it does not take sides.'],
 'es': ['{L}', 'Hay problemas prácticos en cualquier parte del país: pocas opciones de vuelo, sobre todo desde Europa y América del Norte, tarjetas internacionales como Visa y Mastercard que no funcionan, e internet móvil que puede cortarse. Las leyes locales castigan las críticas a las fuerzas armadas, incluso en redes sociales, y los avisos recuerdan que los aparatos electrónicos pueden ser revisados en la frontera.',
        'Las reglas no son iguales para todos: cada gobierno avisa a sus ciudadanos, y hay países que no desaconsejan el viaje. Por eso, lea el aviso de su país, confirme si el seguro cubre Rusia y, si tiene también nacionalidad rusa, tenga especial cuidado, porque será tratado como ciudadano ruso, incluso para el servicio militar. La WAS informa, no toma partido.'],
 'fr': ['{L}', 'Certains problèmes pratiques valent partout dans le pays : peu d’options de vol, surtout depuis l’Europe et l’Amérique du Nord, des cartes internationales comme Visa et Mastercard qui ne fonctionnent pas, et un internet mobile qui peut être coupé. Les lois locales punissent la critique des forces armées, y compris sur les réseaux sociaux, et les avis rappellent que les appareils électroniques peuvent être examinés à la frontière.',
        'Les règles ne sont pas les mêmes pour tous : chaque gouvernement conseille ses propres citoyens, et certains pays ne déconseillent pas le voyage. Lisez donc l’avis de votre pays, vérifiez que votre assurance couvre la Russie et, si vous avez aussi la nationalité russe, soyez particulièrement prudent : vous serez traité comme un citoyen russe, y compris pour le service militaire. La WAS informe, elle ne prend pas parti.']}
AF = {
 'pt': [('EUA', 'nível 4, não viajar (29/12/2025)'), ('Reino Unido', 'desaconselha qualquer viagem (1/12/2026)'), ('Canadá', 'evitar qualquer viagem'), ('Onde conferir', 'travel.state.gov, gov.uk/foreign-travel-advice e o governo do seu país')],
 'en': [('US', 'level 4, do not travel (29/12/2025)'), ('UK', 'advises against all travel (1/12/2026)'), ('Canada', 'avoid all travel'), ('Where to check', 'travel.state.gov, gov.uk/foreign-travel-advice and your own government')],
 'es': [('EE. UU.', 'nivel 4, no viajar (29/12/2025)'), ('Reino Unido', 'desaconseja cualquier viaje (1/12/2026)'), ('Canadá', 'evitar cualquier viaje'), ('Dónde consultar', 'travel.state.gov, gov.uk/foreign-travel-advice y el gobierno de su país')],
 'fr': [('États-Unis', 'niveau 4, ne pas voyager (29/12/2025)'), ('Royaume-Uni', 'déconseille tout voyage (1/12/2026)'), ('Canada', 'éviter tout voyage'), ('Où vérifier', 'travel.state.gov, gov.uk/foreign-travel-advice et le gouvernement de votre pays')]}
def junta(D, SRC, LOCAL):
    for lg in ('pt', 'en', 'es', 'fr'):
        D[lg]['note'] = NOTE[lg]; D[lg]['aviso_p'] = [x.replace('{L}', LOCAL[lg]) for x in AP[lg]]; D[lg]['aviso_f'] = AF[lg]
        D[lg]['src'] = [(u, t[lg]) for u, t in AV + SRC]
