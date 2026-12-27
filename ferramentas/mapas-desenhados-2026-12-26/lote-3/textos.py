"""Textos do lote 3 nas 4 línguas (pt, en, es, fr). T('pt','en','es','fr')."""
def T(*a): assert len(a) == 4; return dict(zip(('pt', 'en', 'es', 'fr'), a))
AVISO = T('Traçado aproximado, não serve para navegação.', 'Approximate route, not for navigation.', 'Trazado aproximado, no sirve para la navegación.', 'Tracé approximatif, à ne pas utiliser pour la navigation.')
NEPAL = T('No Nepal, os Estados Unidos dizem que estrangeiro sem grupo precisa contratar guia local licenciado nos parques e áreas protegidas: confirme a regra e as licenças antes de ir.',
 'In Nepal, the United States says foreigners trekking without a group must hire a licensed local guide in parks and protected areas: check the rule and the permits before you go.',
 'En Nepal, Estados Unidos dice que el extranjero sin grupo debe contratar un guía local con licencia en los parques y áreas protegidas: confirma la regla y los permisos antes de ir.',
 'Au Népal, les États-Unis indiquent que l’étranger sans groupe doit engager un guide local agréé dans les parcs et zones protégées : vérifiez la règle et les permis avant de partir.')
PAQ = T('Antes de pensar em ir, leia os avisos oficiais: o Canadá diz para não ir por estrada a Gilgit-Baltistan, e o Reino Unido e o Canadá desaconselham qualquer viagem pela estrada do Caracórum entre Mansehra e Chilas.',
 'Before you think of going, read the official advice: Canada says not to travel by road to Gilgit-Baltistan, and the United Kingdom and Canada advise against all travel on the Karakoram Highway between Mansehra and Chilas.',
 'Antes de pensar en ir, lee los avisos oficiales: Canadá pide no ir por carretera a Gilgit-Baltistán, y el Reino Unido y Canadá desaconsejan todo viaje por la carretera del Karakórum entre Mansehra y Chilas.',
 'Avant d’envisager d’y aller, lisez les avis officiels : le Canada demande de ne pas se rendre par la route au Gilgit-Baltistan, et le Royaume-Uni et le Canada déconseillent tout voyage sur la route du Karakoram entre Mansehra et Chilas.')
FRONT = T('Perto da fronteira com a China, o Canadá desaconselha qualquer viagem a menos de 10 km, e o Reino Unido diz que estrangeiros não podem ir a menos de 16 km fora das passagens oficiais. A trilha exige licença.',
 'Near the border with China, Canada advises against all travel within 10 km, and the United Kingdom says foreigners may not go within 10 miles except at official crossings. The trek requires a permit.',
 'Cerca de la frontera con China, Canadá desaconseja todo viaje a menos de 10 km, y el Reino Unido dice que los extranjeros no pueden acercarse a menos de 16 km fuera de los pasos oficiales. La ruta exige permiso.',
 'Près de la frontière chinoise, le Canada déconseille tout voyage à moins de 10 km, et le Royaume-Uni indique que les étrangers ne peuvent pas s’approcher à moins de 16 km hors des postes officiels. Le trek exige un permis.')
CAMP = T('Área de alta montanha: exige aclimatação, e a escalada, licença e experiência.', 'High mountain area: it requires acclimatisation, and climbing requires a permit and experience.', 'Zona de alta montaña: exige aclimatación, y la escalada, permiso y experiencia.', 'Zone de haute montagne : elle exige une acclimatation, et l’ascension un permis et de l’expérience.')
def junta(*p): return {l: ' '.join(x[l] for x in p) for l in ('pt', 'en', 'es', 'fr')}
