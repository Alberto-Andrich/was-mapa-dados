"""Acrescenta à lista de fontes de cada guia as páginas abertas na segunda e na terceira leitura (24/12/2026). JÁ APLICADO; rodar de novo não repete."""
import os
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../conta2')
CA = ('Governo do Canadá', 'Government of Canada', 'Gobierno de Canadá', 'Gouvernement du Canada'); AU = ('Governo da Austrália', 'Australian Government', 'Gobierno de Australia', 'Gouvernement australien')
UK = ('Governo do Reino Unido', 'UK Government', 'Gobierno del Reino Unido', 'Gouvernement du Royaume-Uni'); O = lambda s: (s,) * 4
AV = lambda pt, en, es, fr: (f'aviso de viagem: {pt}', f'travel advice: {en}', f'aviso de viaje: {es}', f'conseils aux voyageurs : {fr}')
CALOR = ('calor e insolação', 'heat exhaustion and heatstroke', 'agotamiento por calor e insolación', 'épuisement par la chaleur et coup de chaleur'); FRIO = ('hipotermia', 'hypothermia', 'hipotermia', 'hypothermie')
F = {
 288: [('https://travel.gc.ca/destinations/peru', CA, AV('Peru', 'Peru', 'Perú', 'Pérou')), ('https://www.smartraveller.gov.au/destinations/americas/peru', AU, AV('Peru', 'Peru', 'Perú', 'Pérou')),
       ('https://wwwnc.cdc.gov/travel/yellowbook/2024/preparing/yellow-fever-vaccine-malaria-prevention-by-country/peru', O('CDC'), ('febre amarela no Peru', 'yellow fever in Peru', 'fiebre amarilla en Perú', 'fièvre jaune au Pérou'))],
 289: [('https://travel.gc.ca/destinations/bolivia', CA, AV('Bolívia', 'Bolivia', 'Bolivia', 'Bolivie')), ('https://www.smartraveller.gov.au/destinations/americas/bolivia', AU, AV('Bolívia', 'Bolivia', 'Bolivia', 'Bolivie')),
       ('https://correodelsur.com/ecos/20220605/laguna-del-inca.html', O('Correo del Sur'), ('mortes na Laguna de Tarapaya (2022)', 'deaths at Laguna de Tarapaya (2022)', 'muertes en la Laguna de Tarapaya (2022)', 'morts à la Laguna de Tarapaya (2022)'))],
 290: [('https://travel.gc.ca/destinations/uruguay', CA, AV('Uruguai', 'Uruguay', 'Uruguay', 'Uruguay')), ('https://www.smartraveller.gov.au/destinations/americas/uruguay', AU, AV('Uruguai', 'Uruguay', 'Uruguay', 'Uruguay'))],
 292: [('https://www.nps.gov/seki/learn/news/upload/Trip_Planner_2025-2026_Winter_2025-12-09_for_web.pdf', O('National Park Service'), ('inverno, estradas e correntes', 'winter, roads and chains', 'invierno, carreteras y cadenas', 'hiver, routes et chaînes')),
       ('https://home.nps.gov/seki/planyourvisit/road-conditions.htm', O('National Park Service'), ('estado das estradas', 'road conditions', 'estado de las carreteras', 'état des routes'))],
 294: [('https://www.nps.gov/moja/planyourvisit/safety.htm', O('National Park Service'), ('segurança no Mojave', 'safety in the Mojave', 'seguridad en el Mojave', 'sécurité dans le Mojave')), ('https://www.weather.gov/wrn/tornado-sm', O('National Weather Service'), ('o que fazer num tornado', 'what to do in a tornado', 'qué hacer en un tornado', 'que faire en cas de tornade'))],
 296: [('https://www.nhs.uk/conditions/hypothermia/', O('NHS'), FRIO)],
 297: [('https://www.cumberland.gov.uk/parks-culture-and-leisure/countryside-access/current-temporary-closures-public-right-way', O('Cumberland Council'), ('caminhos fechados', 'closed paths', 'caminos cerrados', 'chemins fermés'))],
 298: [('https://www.sais.gov.uk/glencoe/', O('Scottish Avalanche Information Service'), ('boletim de avalanche de Glencoe', 'Glencoe avalanche forecast', 'boletín de avalanchas de Glencoe', 'bulletin d’avalanche de Glencoe')), ('https://www.nhs.uk/conditions/hypothermia/', O('NHS'), FRIO)],
 300: [('https://www.nhs.uk/conditions/heat-exhaustion-and-heatstroke/', O('NHS'), CALOR)],
 301: [('https://agerpres.ro/2026/01/09/sibiu-mountain-rescuers-warn-tourists-about-several-avalanches-of-considerable-size-occurred-at-bale--1517541', O('Agerpres'), ('avalanches no lago Bâlea (09/01/2026)', 'avalanches at Bâlea Lake (09/01/2026)', 'avalanchas en el lago Bâlea (09/01/2026)', 'avalanches au lac Bâlea (09/01/2026)'))],
 302: [('https://travel.gc.ca/destinations/zimbabwe', CA, AV('Zimbábue', 'Zimbabwe', 'Zimbabue', 'Zimbabwe')), ('https://www.smartraveller.gov.au/destinations/africa/zimbabwe', AU, AV('Zimbábue', 'Zimbabwe', 'Zimbabue', 'Zimbabwe')), ('https://www.gov.uk/foreign-travel-advice/zimbabwe/getting-help', UK, ('telefones de emergência', 'emergency numbers', 'teléfonos de emergencia', 'numéros d’urgence'))],
 305: [('https://travel.gc.ca/destinations/thailand', CA, AV('Tailândia', 'Thailand', 'Tailandia', 'Thaïlande')), ('https://www.smartraveller.gov.au/destinations/asia/thailand', AU, AV('Tailândia', 'Thailand', 'Tailandia', 'Thaïlande')), ('https://www.nhs.uk/conditions/heat-exhaustion-and-heatstroke/', O('NHS'), CALOR)]}
for n, fs in F.items():
    f = f'{P}/e{n}.py'; s = open(f, encoding='utf8').read()
    if '# fontes da 2a e da 3a leitura' in s: print(n, 'já tinha'); continue
    g = {}; exec(compile(s, f, 'exec'), g); D = g['D']; tem = {u for u, _ in D['pt']['src']}
    nov = {l: [(u, f"{o[i]}{' :' if l == 'fr' else ':'} {t[i]}") for u, o, t in fs if u not in tem] for i, l in enumerate(('pt', 'en', 'es', 'fr'))}
    if not nov['pt']: print(n, 'nada novo'); continue
    s = s.rstrip('\n') + "\n# fontes da 2a e da 3a leitura (24/12/2026)\nfor _l, _f in {\n" + ''.join(f' {l!r}: {v!r},\n' for l, v in nov.items()) + "}.items(): D[_l]['src'] = list(D[_l]['src']) + _f\n"
    g = {}; exec(compile(s, f, 'exec'), g); assert len({len(g['D'][l]['src']) for l in ('pt', 'en', 'es', 'fr')}) == 1
    open(f, 'w', encoding='utf8').write(s); print(n, '+', len(nov['pt']))
