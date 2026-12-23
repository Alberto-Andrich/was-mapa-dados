# Bonito (Mato Grosso do Sul, Brasil), conta 2, 23/12/2026. EUA nível 2 no país (31/08/2026, crime e sequestro) e nível 4 a até 160 km das fronteiras com Paraguai e Bolívia: Bonito fica a cerca de 110 km de Bela Vista, na divisa com o Paraguai, portanto dentro da faixa, e não está entre as exceções (Parques Nacionais do Iguaçu e do Pantanal). Reino Unido só desaconselha trechos de rio no Amazonas (17/11/2026). Modelo normal com alerta no resumo. Preços do 1º semestre de 2026; tabela oficial de 2027 não encontrada. Gol sai de Bonito em 30/01/2027.
D = dict(
 data='2026-12-23', slug='bonito', cc='BR', geo=(-21.133, -56.483), key='FlavioAndre_RioSucuri_Bonito_MS__40367785564_-c2b1137b',
 continente='f4da0caf1f775c104b6fbc06bc609dd1',
 photo_author='Flavio André / MTur Destinos', photo_lic='Public domain', photo_page='https://commons.wikimedia.org/wiki/File:FlavioAndre_RioSucuri_Bonito_MS_(40367785564).jpg',
 photo_file='FlavioAndre RioSucuri Bonito MS (40367785564).jpg', icon='mergulho', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Bonito,_Mato_Grosso_do_Sul'],
 alt_names=['Bonito', 'Bonito MS', 'Bonito, Mato Grosso do Sul', 'Rio Sucuri', 'Rio da Prata', 'Gruta do Lago Azul', 'Blue Lake Cave', 'Abismo Anhumas', 'Anhumas Abyss', 'Lagoa Misteriosa', 'Boca da Onça', 'Nascente Azul', 'Buraco das Araras', 'Serra da Bodoquena', 'Jardim', 'Bodoquena', 'Rio Formoso'],
 mm={'k': 'D', 'c': [-56.483, -21.133, 'Bonito'], 'bb': [-57.00, -55.80, -21.85, -20.85],
     'pts': [[-56.5915, -21.1447, 'Gruta do Lago Azul', 'poi'], [-56.4525, -21.2472, 'BYO', 'poi'], [-56.2351, -21.6451, 'Jardim', 'poi']]},
 months=['lo', 'lo', 'mid', 'hi', 'hi', 'hi', 'mid', 'hi', 'hi', 'mid', 'lo', 'lo'],
 legend={'pt': ('Menos chuva e água mais clara, abr. a jun., ago. e set.', 'Férias cheias e caras em jul., chuva média em mar. e out.', 'Mais chuva e cachoeiras cheias, nov. a fev.'),
         'en': ('Less rain and clearer water, Apr to Jun, Aug and Sep', 'Busy, pricey holidays in Jul, some rain in Mar and Oct', 'More rain and full waterfalls, Nov to Feb'),
         'es': ('Menos lluvia y agua más clara, abr. a jun., ago. y sept.', 'Vacaciones llenas y caras en jul., lluvia media en mar. y oct.', 'Más lluvia y cascadas llenas, nov. a feb.'),
         'fr': ('Moins de pluie et eau plus claire, avr. à juin, août et sept.', 'Vacances chargées et chères en juil., pluie moyenne en mars et oct.', 'Plus de pluie et cascades pleines, nov. à fév.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/brazil.html', _s(
  'Departamento de Estado dos EUA: aviso do Brasil, nível 2, com nível 4 junto das fronteiras (31/08/2026), consultado em 23/12/2026',
  'U.S. Department of State: Brazil advisory, level 2, with level 4 near land borders (31/08/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Brasil, nivel 2, con nivel 4 junto a las fronteras (31/08/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour le Brésil, niveau 2, avec niveau 4 près des frontières (31/08/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/brazil', _s(
  'Governo do Reino Unido: conselhos de viagem para o Brasil (17/11/2026), consultado em 23/12/2026',
  'UK Government: travel advice for Brazil (17/11/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos de viaje para Brasil (17/11/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : conseils aux voyageurs pour le Brésil (17/11/2026), consulté le 23/12/2026')),
 ('https://gov.uk/foreign-travel-advice/brazil/regional-risks', _s(
  'Governo do Reino Unido: riscos por região no Brasil', 'UK Government: regional risks in Brazil',
  'Gobierno del Reino Unido: riesgos por región en Brasil', 'Gouvernement du Royaume-Uni : risques par région au Brésil')),
 ('https://gov.uk/foreign-travel-advice/brazil/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada no Brasil', 'UK Government: entry requirements for Brazil',
  'Gobierno del Reino Unido: requisitos de entrada en Brasil', 'Gouvernement du Royaume-Uni : conditions d’entrée au Brésil')),
 ('https://www.peninsulavisa.com/newsroom/brazil-evisa-us-citizens-cost-processing-time-validity', _s(
  'Peninsula Visa: visto eletrônico do Brasil para americanos (05/09/2026)', 'Peninsula Visa: Brazil e-visa for US citizens (05/09/2026)',
  'Peninsula Visa: visado electrónico de Brasil para estadounidenses (05/09/2026)', 'Peninsula Visa : e-visa du Brésil pour les Américains (05/09/2026)')),
 ('https://en.wikipedia.org/wiki/Visa_policy_of_Brazil', _s(
  'Wikipédia: política de vistos do Brasil', 'Wikipedia: visa policy of Brazil', 'Wikipedia: política de visados de Brasil', 'Wikipédia : politique de visas du Brésil')),
 ('https://www.diplomatie.gouv.fr/files/files/pdf/cav/Br%C3%A9sil%20-%20Minist%C3%A8re%20de%20l%27Europe%20et%20des%20Affaires%20%C3%A9trang%C3%A8res.pdf', _s(
  'Diplomacia francesa: Brasil, entrada e estadia (15/09/2026)', 'French foreign ministry: Brazil, entry and stay (15/09/2026)',
  'Diplomacia francesa: Brasil, entrada y estancia (15/09/2026)', 'France Diplomatie : Brésil, entrée et séjour (15/09/2026)')),
 ('https://www.exteriores.gob.es/es/ServiciosAlCiudadano/Paginas/Detalle-Recomendaciones-de-viaje.aspx?trc=Brasil', _s(
  'Ministério espanhol das Relações Exteriores: Brasil (17/12/2026)', 'Spanish foreign ministry: Brazil (17/12/2026)',
  'Ministerio español de Asuntos Exteriores: Brasil (17/12/2026)', 'Ministère espagnol des Affaires étrangères : Brésil (17/12/2026)')),
 ('https://apply.joinsherpa.com/visa/brazil/portuguese-citizens?language=pt-PT', _s(
  'Sherpa: entrada de portugueses no Brasil', 'Sherpa: Portuguese citizens entering Brazil', 'Sherpa: entrada de portugueses en Brasil', 'Sherpa : entrée des Portugais au Brésil')),
 ('https://travelhealthpro.org.uk/country/34/brazil', _s(
  'TravelHealthPro: vacinas e saúde no Brasil, consultado em 23/12/2026', 'TravelHealthPro: vaccines and health in Brazil, checked on 23/12/2026',
  'TravelHealthPro: vacunas y salud en Brasil, consultado el 23/12/2026', 'TravelHealthPro : vaccins et santé au Brésil, consulté le 23/12/2026')),
 ('https://acritica.net/saude/chikungunya-10-mil-casos-ms/', _s(
  'A Crítica: mais de 10 mil casos de chikungunya no estado em 2026', 'A Crítica: more than 10,000 chikungunya cases in the state in 2026',
  'A Crítica: más de 10.000 casos de chikunguña en el estado en 2026', 'A Crítica : plus de 10 000 cas de chikungunya dans l’État en 2026')),
 ('https://www.viagensecaminhos.com/passeios-em-bonito-ms/', _s(
  'Viagens e Caminhos: preços dos passeios em 2026 (16/03/2026)', 'Viagens e Caminhos: tour prices in 2026 (16/03/2026)',
  'Viagens e Caminhos: precios de los paseos en 2026 (16/03/2026)', 'Viagens e Caminhos : prix des sorties en 2026 (16/03/2026)')),
 ('https://www.viagensecaminhos.com/o-que-faze-em-bonito-ms/', _s(
  'Viagens e Caminhos: temporadas, chuva e protetor solar', 'Viagens e Caminhos: seasons, rain and sunscreen',
  'Viagens e Caminhos: temporadas, lluvia y protector solar', 'Viagens e Caminhos : saisons, pluie et crème solaire')),
 ('https://www.viagensecaminhos.com/flutuacao-rio-sucuri-bonito-ms/', _s(
  'Viagens e Caminhos: flutuação no Rio Sucuri', 'Viagens e Caminhos: floating on the Rio Sucuri', 'Viagens e Caminhos: flotación en el río Sucuri', 'Viagens e Caminhos : flottaison sur le Rio Sucuri')),
 ('https://www.viagensecaminhos.com/flutuacao-rio-da-prata-bonito-ms/', _s(
  'Viagens e Caminhos: flutuação no Rio da Prata', 'Viagens e Caminhos: floating on the Rio da Prata', 'Viagens e Caminhos: flotación en el Rio da Prata', 'Viagens e Caminhos : flottaison sur le Rio da Prata')),
 ('https://www.melhoresdestinos.com.br/bonito-ms.html', _s(
  'Melhores Destinos: voucher único e preço tabelado', 'Melhores Destinos: single voucher and fixed prices', 'Melhores Destinos: voucher único y precio fijo', 'Melhores Destinos : voucher unique et prix fixes')),
 ('https://www.maladeaventuras.com/agencias-de-turismo-em-bonito/', _s(
  'Mala de Aventuras: agências e antecedência da reserva (15/01/2026)', 'Mala de Aventuras: agencies and how early to book (15/01/2026)',
  'Mala de Aventuras: agencias y antelación de la reserva (15/01/2026)', 'Mala de Aventuras : agences et délai de réservation (15/01/2026)')),
 ('https://catracalivre.com.br/viagem-livre/venda-direta-de-passeios-ameaca-mudar-o-equilibrio-do-turismo-em-bonito-ms/', _s(
  'Catraca Livre: o debate sobre a venda direta (26/09/2026)', 'Catraca Livre: the direct sales debate (26/09/2026)',
  'Catraca Livre: el debate sobre la venta directa (26/09/2026)', 'Catraca Livre : le débat sur la vente directe (26/09/2026)')),
 ('https://correiodoestado.com.br/cidades/viajar-para-bonito-vai-ficar-mais-caro-taxa-de-r-15-por-dia-comeca/457889/', _s(
  'Correio do Estado: taxa ambiental de R$ 15, pagamento e isenções', 'Correio do Estado: R$15 environmental fee, payment and exemptions',
  'Correio do Estado: tasa ambiental de R$ 15, pago y exenciones', 'Correio do Estado : taxe environnementale de 15 R$, paiement et exemptions')),
 ('https://correiodoestado.com.br/cidades/2026/07/27/tce-investiga-cobranca-da-taxa-de-turismo-em-bonito.html', _s(
  'Correio do Estado: Tribunal de Contas investiga a taxa (27/07/2026)', 'Correio do Estado: audit court looks into the fee (27/07/2026)',
  'Correio do Estado: el Tribunal de Cuentas investiga la tasa (27/07/2026)', 'Correio do Estado : la Cour des comptes enquête sur la taxe (27/07/2026)')),
 ('https://www.bonito.ms.gov.br/wp-content/uploads/2021/09/PORTARIA-IMASUL-MS-N.-952-DE-02-DE-SETEMBRO-DE-2021.pdf', _s(
  'Imasul: regras de visita da Gruta do Lago Azul (02/09/2021)', 'Imasul: visiting rules for Gruta do Lago Azul (02/09/2021)',
  'Imasul: reglas de visita de la Gruta do Lago Azul (02/09/2021)', 'Imasul : règles de visite de la Gruta do Lago Azul (02/09/2021)')),
 ('https://www.imasul.ms.gov.br/?p=92869', _s(
  'Imasul: grupos de até 15 pessoas na gruta (15/12/2021)', 'Imasul: groups of up to 15 in the cave (15/12/2021)', 'Imasul: grupos de hasta 15 personas en la gruta (15/12/2021)', 'Imasul : groupes de 15 personnes au plus dans la grotte (15/12/2021)')),
 ('https://www.grupodicas.com/visita-a-gruta-do-lago-azul', _s(
  'Grupo Dicas: luz do sol na Gruta do Lago Azul', 'Grupo Dicas: sunlight in Gruta do Lago Azul', 'Grupo Dicas: la luz del sol en la Gruta do Lago Azul', 'Grupo Dicas : la lumière du soleil dans la Gruta do Lago Azul')),
 ('https://en.wikipedia.org/wiki/Gruta_do_Lago_Azul_Natural_Monument', _s(
  'Wikipédia: Gruta do Lago Azul', 'Wikipedia: Gruta do Lago Azul', 'Wikipedia: Gruta do Lago Azul', 'Wikipédia : Gruta do Lago Azul')),
 ('https://correiodoestado.com.br/extra/2026/11/22/a-caverna-brasileira-que-esconde-um-lago-azul-de-aguas-profundas-e-guarda-fosseis-pre-historicos.html', _s(
  'Correio do Estado: os fósseis da gruta (22/11/2026)', 'Correio do Estado: the fossils of the cave (22/11/2026)', 'Correio do Estado: los fósiles de la gruta (22/11/2026)', 'Correio do Estado : les fossiles de la grotte (22/11/2026)')),
 ('https://guia.melhoresdestinos.com.br/abismo-anhumas-bonito-100-1795-l.html', _s(
  'Melhores Destinos: Abismo Anhumas, idades e luz', 'Melhores Destinos: Abismo Anhumas, ages and light', 'Melhores Destinos: Abismo Anhumas, edades y luz', 'Melhores Destinos : Abismo Anhumas, âges et lumière')),
 ('https://guia.melhoresdestinos.com.br/transportes-bonito-100-958-p.html', _s(
  'Melhores Destinos: carro, táxi e van compartilhada (preços de 2023)', 'Melhores Destinos: car, taxi and shared van (2023 prices)', 'Melhores Destinos: coche, taxi y furgoneta compartida (precios de 2023)', 'Melhores Destinos : voiture, taxi et van partagé (prix de 2023)')),
 ('https://correiodoestado.com.br/cidades/desembarques-no-aeroporto-de-bonito-crescem-50-em-um-ano/473054/', _s(
  'Correio do Estado: aeroporto de Bonito e companhias (21/09/2026)', 'Correio do Estado: Bonito airport and airlines (21/09/2026)', 'Correio do Estado: aeropuerto de Bonito y aerolíneas (21/09/2026)', 'Correio do Estado : aéroport de Bonito et compagnies (21/09/2026)')),
 ('https://midiamax.com.br/cotidiano/2026/bonito-tera-mais-voo-direto-sao-paulo/', _s(
  'Midiamax: três voos da Latam por semana', 'Midiamax: three LATAM flights a week', 'Midiamax: tres vuelos de Latam por semana', 'Midiamax : trois vols Latam par semaine')),
 ('https://www.melhoresdestinos.com.br/gol-rotas-canceladas.html', _s(
  'Melhores Destinos: rotas que a Gol vai encerrar (15/10/2026)', 'Melhores Destinos: routes Gol will end (15/10/2026)', 'Melhores Destinos: rutas que Gol va a cerrar (15/10/2026)', 'Melhores Destinos : lignes que Gol va fermer (15/10/2026)')),
 ('https://blog.blablacar.com.br/dicas/como-chegar-em-bonito', _s(
  'BlaBlaCar: de Campo Grande a Bonito (14/06/2026)', 'BlaBlaCar: from Campo Grande to Bonito (14/06/2026)', 'BlaBlaCar: de Campo Grande a Bonito (14/06/2026)', 'BlaBlaCar : de Campo Grande à Bonito (14/06/2026)')),
 ('https://www.umviajante.com.br/roteiro-bonito-e-pantanal-8-9-e-10-dias-de-viagem', _s(
  'Um Viajante: roteiro de Bonito e Pantanal', 'Um Viajante: Bonito and Pantanal itinerary', 'Um Viajante: ruta de Bonito y Pantanal', 'Um Viajante : itinéraire Bonito et Pantanal')),
 ('https://weatherspark.com/y/29306/Average-Weather-in-Bonito-Mato-Grosso-do-Sul-Brazil-Year-Round', _s(
  'WeatherSpark: clima de Bonito', 'WeatherSpark: climate of Bonito', 'WeatherSpark: clima de Bonito', 'WeatherSpark : climat de Bonito')),
 ('https://www.bonito.ms.gov.br/wp-content/uploads/2026/03/OTEB-Anuario-Estatistico_Bonito-2025.pdf', _s(
  'Observatório do Turismo de Bonito: anuário de 2025', 'Bonito Tourism Observatory: 2025 yearbook', 'Observatorio del Turismo de Bonito: anuario de 2025', 'Observatoire du tourisme de Bonito : annuaire 2025')),
 ('https://www.semadesc.ms.gov.br/governador-sanciona-lei-que-visa-a-protecao-ambiental-dos-rios-da-prata-e-formoso', _s(
  'Governo de Mato Grosso do Sul: lei dos rios da Prata e Formoso (15/12/2021)', 'Mato Grosso do Sul government: law on the Prata and Formoso rivers (15/12/2021)', 'Gobierno de Mato Grosso do Sul: ley de los ríos da Prata y Formoso (15/12/2021)', 'Gouvernement du Mato Grosso do Sul : loi sur les rivières da Prata et Formoso (15/12/2021)')),
 ('https://www.semadesc.ms.gov.br/acoes-de-conservacao-do-solo-e-das-aguas-na-regiao-de-bonito-entram-em-nova-fase', _s(
  'Governo de Mato Grosso do Sul: solo, estradas e rios (28/11/2019)', 'Mato Grosso do Sul government: soil, roads and rivers (28/11/2019)', 'Gobierno de Mato Grosso do Sul: suelo, caminos y ríos (28/11/2019)', 'Gouvernement du Mato Grosso do Sul : sols, routes et rivières (28/11/2019)')),
 ('https://midiamax.com.br/cotidiano/2026/especial-rios-bonito-bodoquena-preservar-aguas-movem-turismo-regiao/', _s(
  'Midiamax: as ameaças aos rios de Bonito (2026)', 'Midiamax: threats to Bonito’s rivers (2026)', 'Midiamax: las amenazas a los ríos de Bonito (2026)', 'Midiamax : les menaces sur les rivières de Bonito (2026)')),
 ('https://www.correiodoestado.com.br/cidades/apos-chuva-rio-da-prata-amanhece-turvo-e-espanta-turistas-que/341188/', _s(
  'Correio do Estado: Rio da Prata turvo depois da chuva (18/11/2018)', 'Correio do Estado: Rio da Prata muddy after rain (18/11/2018)', 'Correio do Estado: el Rio da Prata, turbio tras la lluvia (18/11/2018)', 'Correio do Estado : le Rio da Prata trouble après la pluie (18/11/2018)')),
 ('https://olhardigital.com.br/2025/04/04/ciencia-e-espaco/ponto-turistico-brasileiro-sofre-com-ataque-de-peixes/', _s(
  'Olhar Digital: mordidas de tambaqui na Praia da Figueira (04/04/2025)', 'Olhar Digital: tambaqui bites at Praia da Figueira (04/04/2025)', 'Olhar Digital: mordeduras de tambaquí en Praia da Figueira (04/04/2025)', 'Olhar Digital : morsures de tambaqui à Praia da Figueira (04/04/2025)')),
 ('https://www.gov.br/icmbio/pt-br/centrais-de-conteudo/publicacoes/editais-diversos/editais-diversos-2026/SEI_023363944_Edital_Credenciamento_Conducao_de_Visitantes.pdf', _s(
  'ICMBio: condutores do Parque Nacional da Serra da Bodoquena (04/05/2026)', 'ICMBio: guides for Serra da Bodoquena National Park (04/05/2026)', 'ICMBio: guías del Parque Nacional da Serra da Bodoquena (04/05/2026)', 'ICMBio : guides du parc national da Serra da Bodoquena (04/05/2026)')),
 ('https://www.correiobraziliense.com.br/cbradar/a-maior-area-continua-de-mata-atlantica-de-mato-grosso-do-sul-fica-na-serra-que-da-nome-a-bodoquena-terra-de-rios-cristalinos-e-cachoeiras/', _s(
  'Correio Braziliense: a Serra da Bodoquena e o parque', 'Correio Braziliense: Serra da Bodoquena and its park', 'Correio Braziliense: la Serra da Bodoquena y el parque', 'Correio Braziliense : la Serra da Bodoquena et son parc')),
 ('https://www.correiobraziliense.com.br/cbradar/uma-cachoeira-de-156-metros-e-a-maior-plataforma-de-rapel-do-brasil-virou-a-segunda-melhor-atracao-turistica-do-pais/', _s(
  'Correio Braziliense: cachoeira Boca da Onça', 'Correio Braziliense: Boca da Onça waterfall', 'Correio Braziliense: cascada Boca da Onça', 'Correio Braziliense : cascade Boca da Onça')),
 ('https://www.jornalopcao.com.br/ultimas-noticias/buraco-das-araras-em-mato-grosso-do-sul-dolina-milenar-abriga-120-araras-vermelhas-e-mais-de-150-especies-de-animais-712410/', _s(
  'Jornal Opção: Buraco das Araras', 'Jornal Opção: Buraco das Araras', 'Jornal Opção: Buraco das Araras', 'Jornal Opção : Buraco das Araras')),
 ('https://www.bonito.ms.gov.br/wp-content/uploads/2026/01/Relatorio-Tecnico-11-ETAPA-2-LEITURAS-HISTORICO-DE-BONITO-R00.pdf', _s(
  'Prefeitura de Bonito: relatório histórico do município', 'Bonito town hall: historical report on the municipality', 'Ayuntamiento de Bonito: informe histórico del municipio', 'Mairie de Bonito : rapport historique de la commune')),
 ('https://en.wikipedia.org/wiki/Retreat_from_Laguna', _s(
  'Wikipédia: Retirada da Laguna', 'Wikipedia: Retreat from Laguna', 'Wikipedia: Retirada da Laguna', 'Wikipédia : retraite de Laguna')),
 ('https://www.ifch.unicamp.br/ihb/Textos/GioSilva.pdf', _s(
  'Unicamp: os Kadiwéu e a Guerra do Paraguai', 'Unicamp: the Kadiwéu and the Paraguayan War', 'Unicamp: los kadiwéu y la Guerra del Paraguay', 'Unicamp : les Kadiwéu et la guerre du Paraguay')),
 ('https://en.wikipedia.org/wiki/Bonito_Airport', _s(
  'Wikipédia: aeroporto de Bonito', 'Wikipedia: Bonito Airport', 'Wikipedia: aeropuerto de Bonito', 'Wikipédia : aéroport de Bonito')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Bonito — rios transparentes e cavernas na Serra da Bodoquena',
 headline='Bonito, em Mato Grosso do Sul: flutuar em água transparente, com hora marcada',
 kick='Rios e cavernas · Brasil',
 resumo='Em Bonito você boia rio abaixo, de máscara, e vê o fundo inteiro. Quase todo passeio precisa de reserva por agência local, com preço tabelado e vagas limitadas. A água fica mais clara de abril a setembro. Atenção: Bonito está na faixa de fronteira que os Estados Unidos põem no nível 4, “não viaje”. O Reino Unido não desaconselha a região.',
 seo_t='Bonito (MS): preços, reserva e melhor época | WAS',
 seo_d='Guia de Bonito, MS: como funciona o voucher único, preços de 2026, taxa de R$ 15 por dia, melhor época, Gruta do Lago Azul, voos, Pantanal e segurança.',
 cats='Rios, Cavernas, Cachoeiras',
 lead='Você deita na água com o rosto para baixo e para de bater as pernas. A corrente faz o resto. Embaixo passam troncos caídos, plantas que balançam e peixes que não se assustam. A roupa de neoprene segura o frio. Ninguém fala, porque todo mundo está com o tubo na boca.',
 alt='Nascente do Rio Sucuri, com água transparente em azul e turquesa, troncos no fundo, folhas boiando e mata em volta',
 cap='A nascente do Rio Sucuri, em Bonito.',
 intro=['Precisa reservar? Sim. Quase todos os passeios são em terras particulares, com guia e número limitado de pessoas por dia. A venda passa pelas agências da cidade, que emitem o “voucher único”, criado em 1995. O preço é tabelado, então não adianta correr de loja em loja: escolha pelo atendimento. O voucher marca o dia e a hora, e o sistema para de vender quando a cota acaba.',
        'Reserve um mês antes na baixa temporada e três meses antes na alta. Para Carnaval e fim de ano, uma agência de viagens fala em até seis meses. Três dias inteiros são o mínimo. Cinco dão para fazer duas flutuações, uma gruta, uma cachoeira e um balneário sem pressa.'],
 facts=[('Onde', 'Bonito, sudoeste de Mato Grosso do Sul, Brasil'), ('Reserva', 'obrigatória, por agência local'), ('Temporada', 'abril a setembro, com julho cheio'),
        ('Tempo', '3 a 5 dias'), ('Flutuação', 'R$ 349 a R$ 570 (2026)'), ('Taxa ambiental', 'R$ 15 por pessoa, por dia')],
 stats=[('1.800 m', 'de flutuação no Rio Sucuri'), ('156 m', 'na cachoeira Boca da Onça'), ('72 m', 'de descida no Abismo Anhumas'), ('293.712', 'turistas em 2025')],
 todo_p='Monte o roteiro com a agência por região: há passeios para o lado de Jardim e outros para o lado de Bodoquena. O preço não inclui o transporte.',
 todo=[('Flutuação', 'Rio Sucuri e Rio da Prata', 'O Sucuri fica a 19 km da cidade. O Rio da Prata fica em Jardim, a 50 km, e tem um percurso de mais de 2 km na água. Neoprene, máscara e guia estão no pacote. No Rio da Prata a idade mínima é de 5 anos.'),
       ('Caverna', 'Gruta do Lago Azul', 'São cerca de 300 degraus até a beira de um lago de quase 90 metros de profundidade. O banho é proibido. Entra quem tem 6 anos ou mais, com capacete e calçado fechado, em grupos de até 15 a cada 20 minutos. Em 2021 o limite era de 210 pessoas por dia. Vá cedo: o azul perde força depois do meio-dia.'),
       ('Aventura', 'Abismo Anhumas', 'Um cabo desce você por 72 metros até um lago subterrâneo. A visita simples vale a partir de 5 anos; a flutuação, a partir de 8. Você passa antes no escritório da cidade para assinar os termos.'),
       ('Cachoeira', 'Boca da Onça', 'Fica em Bodoquena, a 60 km, e ocupa o dia todo, com almoço. A trilha passa por oito cachoeiras e termina com 886 degraus de subida.'),
       ('Aves', 'Buraco das Araras', 'Uma cratera de cerca de 100 metros de fundura, em Jardim, onde vivem mais de 120 araras-vermelhas. O passeio é uma caminhada leve pela borda.')],
 map_p='O mapa mostra a cidade de Bonito, a Gruta do Lago Azul, o aeroporto (BYO) e a cidade de Jardim. Posições aproximadas.',
 map_alt='Mapa da região de Bonito com a cidade, a Gruta do Lago Azul, o aeroporto BYO e Jardim',
 when=['De abril a setembro chove menos e a água fica mais transparente. Julho tem só uns 28 mm de chuva, mas é mês de férias: cheio e mais caro. Junho e julho têm noites de 14 a 15 °C, e entrar na água dá frio. De novembro a fevereiro chove mais, entre 130 e 160 mm por mês. As cachoeiras enchem, mas os rios podem turvar depois de dias de chuva.',
       'A alta temporada de preços vai de 20 de dezembro a 30 de janeiro, de 10 a 31 de julho e nos feriados longos. Na Gruta do Lago Azul, a luz é melhor de setembro a fevereiro. Entre o fim de novembro e janeiro, com céu limpo, o sol pode bater direto no lago por volta das 8 h. A Lagoa Misteriosa só abre de abril a setembro.'],
 get_p='Você pode voar até Bonito ou até Campo Grande, que tem mais voos e fica a cerca de 300 km.',
 get=[('Avião até Bonito', 'O aeroporto (BYO) fica a 13 km do centro. Em dezembro de 2026 a Latam voa de Guarulhos às quartas, sextas e domingos. A Azul voa de Campinas, e a Gol, de Congonhas. A Gol faz o último voo em 30 de janeiro de 2027.'),
      ('Por Campo Grande', 'De carro ou van são cerca de 4 horas. A van compartilhada custava de R$ 140 a R$ 160 em junho de 2026 e deixa no hotel. O ônibus da Cruzeiro do Sul saía por R$ 101 e leva de 4 h a 6 h 30.'),
      ('Até os passeios', 'Dá para ir por conta própria, de carro alugado, mas sempre com o voucher na mão. Muitos acessos são de terra, e o celular quase não pega fora da cidade. Sem carro, há van compartilhada, com hora fixa. Em 2023 custava de R$ 50 a R$ 90 por pessoa, ida e volta. Uber não funciona.')],
 cost=['Preços por adulto no primeiro semestre de 2026, em baixa e alta temporada: Rio da Prata, R$ 470 e R$ 570. Rio Sucuri, R$ 349 e R$ 438. Nascente Azul, R$ 374 e R$ 462. Lagoa Misteriosa, R$ 270 e R$ 298. Gruta do Lago Azul, R$ 120 e R$ 180. Boca da Onça, R$ 555 e R$ 665. Buraco das Araras, R$ 185 o ano todo. Balneário Municipal, R$ 70 e R$ 98. Abismo Anhumas, R$ 997 só para descer e R$ 1.598 com flutuação. Não achamos a tabela oficial de 2027: peça à agência. Some a taxa ambiental de R$ 15 por pessoa, por dia, paga em turistapornatureza.com.br. Não pagam crianças de até 7 anos, moradores e quem trabalha na cidade. O Tribunal de Contas do estado investiga a cobrança desde julho de 2026, mas em dezembro ela continuava.',
       'Brasileiros viajam com documento de identidade. Americanos precisam de visto desde 10 de abril de 2025. O eletrônico custa 80,90 dólares, vale 10 anos e é pedido em brazil.vfsevisa.com. Britânicos, franceses, espanhóis e portugueses não precisam de visto para turismo de até 90 dias. Leve passaporte com 6 meses de validade e passagem de volta. A Espanha avisa que podem pedir reserva de hotel e prova de dinheiro. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem o Brasil no nível 2, cautela maior, por crime e sequestro (31 de agosto de 2026). Mas a faixa de até 160 km das fronteiras com o Paraguai e a Bolívia está no nível 4, “não viaje”. Bonito fica a cerca de 110 km, em linha reta, de Bela Vista, na divisa com o Paraguai, e não está entre as exceções. O aviso não cita Bonito pelo nome. O Reino Unido só desaconselha viagens não essenciais a trechos de rio no Amazonas, muito longe daqui, por causa de piratas e traficantes armados (página de 17 de novembro de 2026). Pergunte ao seguro se ele cobre a região.',
       'Protetor solar, repelente e cremes são proibidos antes das flutuações, porque vão para a água. Use camiseta de manga longa e chapéu até a hora de entrar. Não pise no fundo e não encoste nas plantas.',
       'Há jacarés e sucuris nos rios, e às vezes eles aparecem. No Rio Sucuri não há registro de ataque a visitantes, e o nome vem das curvas do rio. Fique com o guia e não chegue perto. Os acidentes conhecidos foram com peixes: em 2025, mordidas de tambaqui fecharam a lagoa da Praia da Figueira. Não dê comida aos peixes.',
       'A vacina da febre amarela é recomendada em Mato Grosso do Sul, pelo menos 10 dias antes. Há dengue, e o estado passou de 10 mil casos de chikungunya em 2026. Fora da água, use repelente. Emergência: polícia 190, ambulância 192, bombeiros 193.'],
 nature=['A água clara é frágil. Chuva forte leva terra das lavouras e das estradas rurais para os rios. Em 2018 o Rio da Prata amanheceu turvo, e a previsão era de uma semana para limpar. Desde 2019 um decreto pede projeto de solo antes de novas lavouras. Em 2021 uma lei protegeu 13.659 hectares de banhados nas nascentes dos rios da Prata e Formoso. Mesmo assim, drenos abertos em fazendas foram ligados a falhas na vazão do Rio da Prata em 2024, 2025 e 2026.',
         'O Parque Nacional da Serra da Bodoquena tem 76.481 hectares em Bonito, Jardim e Bodoquena, e os rios Perdido e Salobra. Quase não há estrutura, e a visita se faz com condutor autorizado. Pergunte antes ao ICMBio o que está aberto. Para somar o Pantanal, siga até Aquidauana, a cerca de duas horas e meia de carro. Conte três noites numa pousada e pelo menos oito dias para a viagem toda.'],
 hist=['Estas terras eram dos povos guaicuru, como os Kadiwéu, e também dos Terena. Na Guerra do Paraguai, os Kadiwéu lutaram ao lado do Brasil, e hoje têm uma reserva de cerca de 538 mil hectares em Porto Murtinho. Em 1867, uma coluna brasileira entrou no Paraguai por Bela Vista e teve de recuar, doente de cólera. É a Retirada da Laguna.',
       'Em 1869 o capitão Luiz da Costa Leite Falcão comprou a fazenda Rincão Bonito, que deu nome à cidade. O turismo cresceu a partir dos anos 1980. Na Gruta do Lago Azul, em 1992, foram achados ossos de preguiça-gigante e de tigre-dentes-de-sabre, com mais de 12 mil anos. Em 2026 a cidade discute se os passeios poderão ser vendidos direto, sem agência. A associação dos atrativos diz que 17 dos seus 26 membros já vendem assim. A regra da agência ainda valia em setembro.'],
 tl=[('1867', 'A Retirada da Laguna cruza a fronteira ao sul de Bonito.'), ('1948', 'Bonito vira município, em 2 de outubro.'),
     ('1978', 'A Gruta do Lago Azul é tombada pelo patrimônio nacional.'), ('1995', 'Nasce o voucher único, que controla as vagas de cada passeio.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Bonito — clear rivers and caves in the Serra da Bodoquena',
 headline='Bonito, Mato Grosso do Sul: floating in see-through water, by appointment',
 kick='Rivers and caves · Brazil',
 resumo='In Bonito you drift down a river in a mask and see the whole bed. Almost every tour has to be booked through a local agency, at fixed prices and with limited places. The water is clearest from April to September. Note: Bonito lies in the border strip that the United States places at level 4, “do not travel”. The United Kingdom does not advise against the area.',
 seo_t='Bonito, Brazil: prices, booking and best season | WAS',
 seo_d='Guide to Bonito, Brazil: how the single voucher works, 2026 prices, the R$15 daily fee, best season, Gruta do Lago Azul, flights, the Pantanal and safety.',
 cats='Rivers, Caves, Waterfalls',
 lead='You lie on the water face down and stop kicking. The current does the rest. Below you pass fallen trunks, swaying plants and fish that take no fright. The wetsuit keeps out the cold. Nobody talks, because everyone has a snorkel in their mouth.',
 alt='Spring of the Rio Sucuri, with see-through water in blue and turquoise, trunks on the bottom, floating leaves and forest all around',
 cap='The spring of the Rio Sucuri, in Bonito.',
 intro=['Do you need to book? Yes. Almost all tours are on private land, with a guide and a limited number of people a day. Sales go through the town’s agencies, which issue the “voucher único”, a single voucher created in 1995. Prices are fixed, so there is no point in going from shop to shop: choose by the service. The voucher sets the day and time, and the system stops selling when the quota is gone.',
        'Book one month ahead in low season and three months ahead in high season. For Carnival and the end of the year, one travel site says up to six months. Three full days are the minimum. Five let you do two river floats, a cave, a waterfall and a bathing spot without rushing.'],
 facts=[('Where', 'Bonito, south-west Mato Grosso do Sul, Brazil'), ('Booking', 'compulsory, through a local agency'), ('Season', 'April to September, with a busy July'),
        ('Time', '3 to 5 days'), ('River float', 'R$349 to R$570 (2026)'), ('Environmental fee', 'R$15 per person, per day')],
 stats=[('1,800 m', 'of floating on the Rio Sucuri'), ('156 m', 'at Boca da Onça waterfall'), ('72 m', 'down into Abismo Anhumas'), ('293,712', 'tourists in 2025')],
 todo_p='Plan the route with your agency by area: some tours lie towards Jardim and others towards Bodoquena. Prices do not include transport.',
 todo=[('River float', 'Rio Sucuri and Rio da Prata', 'The Sucuri is 19 km from town. The Rio da Prata is in Jardim, 50 km away, with a course of more than 2 km in the water. Wetsuit, mask and guide are included. On the Rio da Prata the minimum age is 5.'),
       ('Cave', 'Gruta do Lago Azul', 'About 300 steps lead to the edge of a lake almost 90 metres deep. Swimming is banned. You must be 6 or older and wear a helmet and closed shoes. Groups of up to 15 go in every 20 minutes. In 2021 the limit was 210 people a day. Go early: the blue fades after midday.'),
       ('Adventure', 'Abismo Anhumas', 'A cable lowers you 72 metres to an underground lake. The simple visit is open from age 5; the float, from age 8. You first call at the office in town to sign the forms.'),
       ('Waterfall', 'Boca da Onça', 'It is in Bodoquena, 60 km away, and takes the whole day, with lunch. The trail passes eight waterfalls and ends with 886 steps uphill.'),
       ('Birds', 'Buraco das Araras', 'A sinkhole about 100 metres deep, in Jardim, home to more than 120 red-and-green macaws. The tour is an easy walk along the rim.')],
 map_p='The map shows the town of Bonito, Gruta do Lago Azul, the airport (BYO) and the town of Jardim. Positions are approximate.',
 map_alt='Map of the Bonito area with the town, Gruta do Lago Azul, BYO airport and Jardim',
 when=['From April to September it rains less and the water is clearer. July gets only about 28 mm of rain, but it is a holiday month: full and more expensive. June and July have nights of 14 to 15 °C, and getting into the water feels cold. From November to February it rains more, between 130 and 160 mm a month. The waterfalls fill up, but rivers can turn cloudy after days of rain.',
       'High-season prices run from 20 December to 30 January, from 10 to 31 July and on long weekends. In Gruta do Lago Azul the light is best from September to February. Between late November and January, under a clear sky, the sun can fall straight on the lake at around 8 am. Lagoa Misteriosa opens only from April to September.'],
 get_p='You can fly to Bonito or to Campo Grande, which has more flights and is about 300 km away.',
 get=[('Flying to Bonito', 'The airport (BYO) is 13 km from the centre. In December 2026 LATAM flies from Guarulhos on Wednesdays, Fridays and Sundays. Azul flies from Campinas, and Gol from Congonhas. Gol’s last flight is on 30 January 2027.'),
      ('Via Campo Grande', 'By car or van it takes about 4 hours. The shared van cost R$140 to R$160 in June 2026 and drops you at your hotel. The Cruzeiro do Sul bus cost R$101 and takes from 4 h to 6 h 30.'),
      ('To the tours', 'You can go on your own in a rental car, but always with the voucher in hand. Many access roads are dirt, and phones hardly work outside town. Without a car there is a shared van, at fixed times. In 2023 it cost R$50 to R$90 per person, return. Uber does not operate.')],
 cost=['Adult prices in the first half of 2026, low and high season: Rio da Prata, R$470 and R$570. Rio Sucuri, R$349 and R$438. Nascente Azul, R$374 and R$462. Lagoa Misteriosa, R$270 and R$298. Gruta do Lago Azul, R$120 and R$180. Boca da Onça, R$555 and R$665. Buraco das Araras, R$185 all year. Balneário Municipal, R$70 and R$98. Abismo Anhumas, R$997 for the descent alone and R$1,598 with the float. We did not find the official 2027 price list: ask your agency. Add the environmental fee of R$15 per person, per day, paid at turistapornatureza.com.br. Children up to 7, residents and people who work in the town do not pay. The state audit court has been looking into the fee since July 2026, but in December it was still being charged.',
       'British, French, Spanish and Portuguese visitors need no visa for tourism of up to 90 days. Americans have needed a visa since 10 April 2025. The electronic one costs 80.90 US dollars, lasts 10 years and is requested at brazil.vfsevisa.com. Brazilians travel with an identity card. Bring a passport with 6 months left on it and a return ticket. Spain warns that you may be asked for a hotel booking and proof of funds. Confirm with immigration before you buy a ticket.'],
 safe=['The United States places Brazil at level 2, increased caution, because of crime and kidnapping (31 August 2026). But the strip within 160 km of the borders with Paraguay and Bolivia is at level 4, “do not travel”. Bonito is about 110 km in a straight line from Bela Vista, on the Paraguayan border, and is not among the exceptions. The advisory does not mention Bonito by name. The United Kingdom only advises against non-essential travel to stretches of river in Amazonas, very far from here, because of pirates and armed drug traffickers (page of 17 November 2026). Ask your insurer whether it covers the area.',
       'Sunscreen, repellent and creams are banned before river floats, because they end up in the water. Wear a long-sleeved top and a hat until you get in. Do not stand on the bottom or touch the plants.',
       'There are caimans and anacondas in the rivers, and now and then they show up. On the Rio Sucuri there is no record of an attack on visitors, and the name comes from the river’s bends. Stay with the guide and keep your distance. The known accidents involved fish: in 2025, bites from tambaqui closed the lagoon at Praia da Figueira. Do not feed the fish.',
       'The yellow fever vaccine is recommended for Mato Grosso do Sul, at least 10 days before you go. There is dengue, and the state passed 10,000 chikungunya cases in 2026. Out of the water, use repellent. Emergencies: police 190, ambulance 192, fire brigade 193.'],
 nature=['The clear water is fragile. Heavy rain carries soil from fields and rural roads into the rivers. In 2018 the Rio da Prata woke up muddy, and it was expected to need a week to clear. Since 2019 a decree has required a soil plan before new crops. In 2021 a law protected 13,659 hectares of wetland at the springs of the Prata and Formoso rivers. Even so, drains dug on farms have been linked to breaks in the flow of the Rio da Prata in 2024, 2025 and 2026.',
         'Serra da Bodoquena National Park covers 76,481 hectares in Bonito, Jardim and Bodoquena, with the Perdido and Salobra rivers. There are few facilities, and visits are made with an authorised guide. Ask ICMBio, the park agency, what is open first. To add the Pantanal, drive on to Aquidauana, about two and a half hours away. Allow three nights at a lodge and at least eight days for the whole trip.'],
 hist=['This was the land of the Guaicuru peoples, such as the Kadiwéu, and also of the Terena. In the Paraguayan War the Kadiwéu fought on Brazil’s side, and today they have a reserve of about 538,000 hectares in Porto Murtinho. In 1867 a Brazilian column entered Paraguay through Bela Vista and had to fall back, sick with cholera. This is the Retreat from Laguna.',
       'In 1869 Captain Luiz da Costa Leite Falcão bought the Rincão Bonito farm, which gave the town its name. Tourism grew from the 1980s. In Gruta do Lago Azul, in 1992, bones of giant sloth and sabre-toothed tiger were found, more than 12,000 years old. In 2026 the town is debating whether tours may be sold directly, without an agency. The attractions’ association says 17 of its 26 members already do. The agency rule still stood in September.'],
 tl=[('1867', 'The Retreat from Laguna crosses the border south of Bonito.'), ('1948', 'Bonito becomes a municipality, on 2 October.'),
     ('1978', 'Gruta do Lago Azul is listed as national heritage.'), ('1995', 'The single voucher is born, controlling the places on each tour.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Bonito — ríos transparentes y cuevas en la Serra da Bodoquena',
 headline='Bonito, en Mato Grosso do Sul: flotar en agua transparente, con hora reservada',
 kick='Ríos y cuevas · Brasil',
 resumo='En Bonito bajas flotando por el río, con máscara, y ves todo el fondo. Casi todos los paseos se reservan con una agencia local, a precio fijo y con plazas limitadas. El agua está más clara de abril a septiembre. Atención: Bonito está en la franja de frontera que Estados Unidos sitúa en el nivel 4, «no viajar». El Reino Unido no desaconseja la zona.',
 seo_t='Bonito (Brasil): precios, reserva y mejor época | WAS',
 seo_d='Guía de Bonito, Brasil: cómo funciona el voucher único, precios de 2026, tasa de R$ 15 al día, mejor época, Gruta do Lago Azul, vuelos, Pantanal y seguridad.',
 cats='Ríos, Cuevas, Cascadas',
 lead='Te tumbas en el agua boca abajo y dejas de mover las piernas. La corriente hace el resto. Debajo pasan troncos caídos, plantas que se mecen y peces que no se asustan. El neopreno frena el frío. Nadie habla, porque todos llevan el tubo en la boca.',
 alt='Nacimiento del río Sucuri, con agua transparente azul y turquesa, troncos en el fondo, hojas flotando y bosque alrededor',
 cap='El nacimiento del río Sucuri, en Bonito.',
 intro=['¿Hay que reservar? Sí. Casi todos los paseos están en tierras privadas, con guía y un número limitado de personas al día. La venta pasa por las agencias de la ciudad, que emiten el «voucher único», creado en 1995. El precio es fijo, así que no sirve de nada ir de tienda en tienda: elige por la atención. El voucher marca el día y la hora, y el sistema deja de vender cuando se acaba el cupo.',
        'Reserva un mes antes en temporada baja y tres meses antes en la alta. Para Carnaval y fin de año, una web de viajes habla de hasta seis meses. Tres días completos son el mínimo. Con cinco haces dos flotaciones, una gruta, una cascada y un balneario sin prisa.'],
 facts=[('Dónde', 'Bonito, suroeste de Mato Grosso do Sul, Brasil'), ('Reserva', 'obligatoria, con agencia local'), ('Temporada', 'abril a septiembre, con julio lleno'),
        ('Tiempo', '3 a 5 días'), ('Flotación', 'R$ 349 a R$ 570 (2026)'), ('Tasa ambiental', 'R$ 15 por persona y día')],
 stats=[('1800 m', 'de flotación en el río Sucuri'), ('156 m', 'en la cascada Boca da Onça'), ('72 m', 'de descenso en el Abismo Anhumas'), ('293.712', 'turistas en 2025')],
 todo_p='Arma la ruta con la agencia por zonas: unos paseos quedan hacia Jardim y otros hacia Bodoquena. El precio no incluye el transporte.',
 todo=[('Flotación', 'Río Sucuri y Rio da Prata', 'El Sucuri está a 19 km de la ciudad. El Rio da Prata está en Jardim, a 50 km, y tiene un recorrido de más de 2 km en el agua. Neopreno, máscara y guía van incluidos. En el Rio da Prata la edad mínima es de 5 años.'),
       ('Cueva', 'Gruta do Lago Azul', 'Unos 300 escalones bajan hasta la orilla de un lago de casi 90 metros de profundidad. Está prohibido bañarse. Se entra desde los 6 años, con casco y calzado cerrado, en grupos de hasta 15 cada 20 minutos. En 2021 el límite era de 210 personas al día. Ve temprano: el azul pierde fuerza después del mediodía.'),
       ('Aventura', 'Abismo Anhumas', 'Un cable te baja 72 metros hasta un lago subterráneo. La visita simple es desde los 5 años; la flotación, desde los 8. Antes pasas por la oficina de la ciudad para firmar los papeles.'),
       ('Cascada', 'Boca da Onça', 'Está en Bodoquena, a 60 km, y ocupa todo el día, con almuerzo. El sendero pasa por ocho cascadas y termina con 886 escalones de subida.'),
       ('Aves', 'Buraco das Araras', 'Una sima de unos 100 metros de hondo, en Jardim, donde viven más de 120 guacamayos rojos. El paseo es una caminata suave por el borde.')],
 map_p='El mapa muestra la ciudad de Bonito, la Gruta do Lago Azul, el aeropuerto (BYO) y la ciudad de Jardim. Posiciones aproximadas.',
 map_alt='Mapa de la zona de Bonito con la ciudad, la Gruta do Lago Azul, el aeropuerto BYO y Jardim',
 when=['De abril a septiembre llueve menos y el agua está más transparente. Julio tiene solo unos 28 mm de lluvia, pero es mes de vacaciones: lleno y más caro. Junio y julio tienen noches de 14 a 15 °C, y entrar al agua da frío. De noviembre a febrero llueve más, entre 130 y 160 mm al mes. Las cascadas se llenan, pero los ríos pueden enturbiarse tras días de lluvia.',
       'La temporada alta de precios va del 20 de diciembre al 30 de enero, del 10 al 31 de julio y en los puentes. En la Gruta do Lago Azul la luz es mejor de septiembre a febrero. Entre finales de noviembre y enero, con cielo limpio, el sol puede dar directo en el lago hacia las 8 h. La Lagoa Misteriosa solo abre de abril a septiembre.'],
 get_p='Puedes volar a Bonito o a Campo Grande, que tiene más vuelos y está a unos 300 km.',
 get=[('Avión a Bonito', 'El aeropuerto (BYO) está a 13 km del centro. En diciembre de 2026 Latam vuela desde Guarulhos los miércoles, viernes y domingos. Azul vuela desde Campinas, y Gol, desde Congonhas. Gol hace su último vuelo el 30 de enero de 2027.'),
      ('Por Campo Grande', 'En coche o furgoneta son unas 4 horas. La furgoneta compartida costaba de R$ 140 a R$ 160 en junio de 2026 y te deja en el hotel. El autobús de Cruzeiro do Sul salía por R$ 101 y tarda de 4 h a 6 h 30.'),
      ('Hasta los paseos', 'Puedes ir por tu cuenta, en coche de alquiler, pero siempre con el voucher en la mano. Muchos accesos son de tierra, y el móvil casi no funciona fuera de la ciudad. Sin coche hay furgoneta compartida, con hora fija. En 2023 costaba de R$ 50 a R$ 90 por persona, ida y vuelta. Uber no funciona.')],
 cost=['Precios por adulto en el primer semestre de 2026, en temporada baja y alta: Rio da Prata, R$ 470 y R$ 570. Río Sucuri, R$ 349 y R$ 438. Nascente Azul, R$ 374 y R$ 462. Lagoa Misteriosa, R$ 270 y R$ 298. Gruta do Lago Azul, R$ 120 y R$ 180. Boca da Onça, R$ 555 y R$ 665. Buraco das Araras, R$ 185 todo el año. Balneário Municipal, R$ 70 y R$ 98. Abismo Anhumas, R$ 997 solo por bajar y R$ 1598 con flotación. No encontramos la tabla oficial de 2027: pídela a la agencia. Suma la tasa ambiental de R$ 15 por persona y día, que se paga en turistapornatureza.com.br. No pagan los niños de hasta 7 años, los residentes ni quienes trabajan en la ciudad. El Tribunal de Cuentas del estado investiga el cobro desde julio de 2026, pero en diciembre seguía vigente.',
       'Españoles, franceses, portugueses y británicos no necesitan visado para turismo de hasta 90 días. Los estadounidenses necesitan visado desde el 10 de abril de 2025. El electrónico cuesta 80,90 dólares, vale 10 años y se pide en brazil.vfsevisa.com. Los brasileños viajan con su documento de identidad. Lleva pasaporte con 6 meses de validez, porque el DNI español no sirve, y billete de vuelta. España avisa de que pueden pedir reserva de hotel y prueba de dinero. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos sitúa a Brasil en el nivel 2, mayor precaución, por delincuencia y secuestros (31 de agosto de 2026). Pero la franja de hasta 160 km de las fronteras con Paraguay y Bolivia está en el nivel 4, «no viajar». Bonito queda a unos 110 km, en línea recta, de Bela Vista, en el límite con Paraguay, y no está entre las excepciones. El aviso no cita a Bonito por su nombre. El Reino Unido solo desaconseja los viajes no esenciales a tramos de río en Amazonas, muy lejos de aquí, por piratas y narcotraficantes armados (página del 17 de noviembre de 2026). Pregunta a tu seguro si cubre la zona.',
       'El protector solar, el repelente y las cremas están prohibidos antes de las flotaciones, porque acaban en el agua. Usa camiseta de manga larga y sombrero hasta el momento de entrar. No pises el fondo ni toques las plantas.',
       'Hay caimanes y anacondas en los ríos, y a veces aparecen. En el río Sucuri no hay registro de ataques a visitantes, y el nombre viene de las curvas del río. Quédate con el guía y no te acerques. Los accidentes conocidos fueron con peces: en 2025, mordeduras de tambaquí cerraron la laguna de Praia da Figueira. No des comida a los peces.',
       'La vacuna de la fiebre amarilla se recomienda en Mato Grosso do Sul, al menos 10 días antes. Hay dengue, y el estado superó los 10.000 casos de chikunguña en 2026. Fuera del agua, usa repelente. Emergencias: policía 190, ambulancia 192, bomberos 193.'],
 nature=['El agua clara es frágil. La lluvia fuerte lleva tierra de los cultivos y de los caminos rurales a los ríos. En 2018 el Rio da Prata amaneció turbio, y se calculaba una semana para que se aclarara. Desde 2019 un decreto pide un proyecto de suelo antes de nuevos cultivos. En 2021 una ley protegió 13.659 hectáreas de humedales en los nacimientos de los ríos da Prata y Formoso. Aun así, los drenajes abiertos en fincas se han relacionado con cortes de caudal del Rio da Prata en 2024, 2025 y 2026.',
         'El Parque Nacional da Serra da Bodoquena tiene 76.481 hectáreas en Bonito, Jardim y Bodoquena, y los ríos Perdido y Salobra. Casi no hay servicios, y la visita se hace con guía autorizado. Pregunta antes al ICMBio, el organismo del parque, qué está abierto. Para sumar el Pantanal, sigue hasta Aquidauana, a unas dos horas y media en coche. Cuenta tres noches en una posada y al menos ocho días para todo el viaje.'],
 hist=['Estas tierras eran de los pueblos guaicurúes, como los kadiwéu, y también de los terena. En la Guerra del Paraguay los kadiwéu lucharon junto a Brasil, y hoy tienen una reserva de unas 538.000 hectáreas en Porto Murtinho. En 1867 una columna brasileña entró en Paraguay por Bela Vista y tuvo que retroceder, enferma de cólera. Es la Retirada da Laguna.',
       'En 1869 el capitán Luiz da Costa Leite Falcão compró la hacienda Rincão Bonito, que dio nombre a la ciudad. El turismo creció desde los años 1980. En la Gruta do Lago Azul, en 1992, se hallaron huesos de perezoso gigante y de tigre dientes de sable, de más de 12.000 años. En 2026 la ciudad debate si los paseos podrán venderse directamente, sin agencia. La asociación de los atractivos dice que 17 de sus 26 miembros ya venden así. La regla de la agencia seguía vigente en septiembre.'],
 tl=[('1867', 'La Retirada da Laguna cruza la frontera al sur de Bonito.'), ('1948', 'Bonito pasa a ser municipio, el 2 de octubre.'),
     ('1978', 'La Gruta do Lago Azul queda protegida como patrimonio nacional.'), ('1995', 'Nace el voucher único, que controla las plazas de cada paseo.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Bonito — rivières transparentes et grottes dans la Serra da Bodoquena',
 headline='Bonito, au Mato Grosso do Sul : flotter dans une eau transparente, sur rendez-vous',
 kick='Rivières et grottes · Brésil',
 resumo='À Bonito, vous descendez la rivière en flottant, masque sur le visage, et vous voyez tout le fond. Presque chaque sortie se réserve auprès d’une agence locale, à prix fixe et avec des places limitées. L’eau est plus claire d’avril à septembre. Attention : Bonito se trouve dans la bande frontalière que les États-Unis placent au niveau 4, « ne pas voyager ». Le Royaume-Uni ne déconseille pas la région.',
 seo_t='Bonito (Brésil) : prix, réservation et saison | WAS',
 seo_d='Guide de Bonito, au Brésil : le voucher unique, les prix de 2026, la taxe de 15 R$ par jour, la bonne saison, la Gruta do Lago Azul, les vols et la sécurité.',
 cats='Rivières, Grottes, Cascades',
 lead='Vous vous allongez sur l’eau, le visage vers le bas, et vous cessez de battre des jambes. Le courant fait le reste. En dessous passent des troncs tombés, des plantes qui ondulent et des poissons qui n’ont pas peur. La combinaison retient le froid. Personne ne parle, car tout le monde a le tuba en bouche.',
 alt='Source du Rio Sucuri, avec une eau transparente bleue et turquoise, des troncs au fond, des feuilles qui flottent et la forêt autour',
 cap='La source du Rio Sucuri, à Bonito.',
 intro=['Faut-il réserver ? Oui. Presque toutes les sorties se font sur des terres privées, avec un guide et un nombre limité de personnes par jour. La vente passe par les agences de la ville, qui émettent le « voucher único », un bon unique créé en 1995. Le prix est fixe, donc inutile de courir d’une boutique à l’autre : choisissez selon l’accueil. Le bon fixe le jour et l’heure, et le système cesse de vendre quand le quota est atteint.',
        'Réservez un mois à l’avance en basse saison et trois mois en haute saison. Pour le Carnaval et la fin de l’année, un site de voyage parle de six mois. Trois jours pleins sont le minimum. Cinq permettent deux flottaisons, une grotte, une cascade et une baignade sans vous presser.'],
 facts=[('Où', 'Bonito, sud-ouest du Mato Grosso do Sul, Brésil'), ('Réservation', 'obligatoire, par une agence locale'), ('Saison', 'avril à septembre, juillet chargé'),
        ('Durée', '3 à 5 jours'), ('Flottaison', '349 à 570 R$ (2026)'), ('Taxe environnementale', '15 R$ par personne et par jour')],
 stats=[('1 800 m', 'de flottaison sur le Rio Sucuri'), ('156 m', 'à la cascade Boca da Onça'), ('72 m', 'de descente dans l’Abismo Anhumas'), ('293 712', 'touristes en 2025')],
 todo_p='Composez l’itinéraire avec l’agence par secteur : certaines sorties sont du côté de Jardim, d’autres du côté de Bodoquena. Le prix ne comprend pas le transport.',
 todo=[('Flottaison', 'Rio Sucuri et Rio da Prata', 'Le Sucuri est à 19 km de la ville. Le Rio da Prata est à Jardim, à 50 km, avec un parcours de plus de 2 km dans l’eau. Combinaison, masque et guide sont compris. Sur le Rio da Prata, l’âge minimum est de 5 ans.'),
       ('Grotte', 'Gruta do Lago Azul', 'Environ 300 marches descendent au bord d’un lac de près de 90 mètres de profondeur. La baignade est interdite. Il faut avoir au moins 6 ans, un casque et des chaussures fermées. Des groupes de 15 au plus entrent toutes les 20 minutes. En 2021, la limite était de 210 personnes par jour. Venez tôt : le bleu faiblit après midi.'),
       ('Aventure', 'Abismo Anhumas', 'Un câble vous descend de 72 mètres jusqu’à un lac souterrain. La visite simple est possible dès 5 ans ; la flottaison, dès 8 ans. Vous passez d’abord au bureau en ville pour signer les papiers.'),
       ('Cascade', 'Boca da Onça', 'Elle est à Bodoquena, à 60 km, et prend toute la journée, déjeuner compris. Le sentier passe par huit cascades et finit par 886 marches à monter.'),
       ('Oiseaux', 'Buraco das Araras', 'Un gouffre d’environ 100 mètres de profondeur, à Jardim, où vivent plus de 120 aras chloroptères. La sortie est une marche facile le long du bord.')],
 map_p='La carte montre la ville de Bonito, la Gruta do Lago Azul, l’aéroport (BYO) et la ville de Jardim. Positions approximatives.',
 map_alt='Carte de la région de Bonito avec la ville, la Gruta do Lago Azul, l’aéroport BYO et Jardim',
 when=['D’avril à septembre, il pleut moins et l’eau est plus transparente. Juillet ne reçoit qu’environ 28 mm de pluie, mais c’est un mois de vacances : plein et plus cher. Juin et juillet ont des nuits de 14 à 15 °C, et l’entrée dans l’eau est fraîche. De novembre à février, il pleut davantage, entre 130 et 160 mm par mois. Les cascades se remplissent, mais les rivières peuvent se troubler après des jours de pluie.',
       'Les prix de haute saison courent du 20 décembre au 30 janvier, du 10 au 31 juillet et pendant les longs week-ends. Dans la Gruta do Lago Azul, la lumière est meilleure de septembre à février. Entre fin novembre et janvier, par ciel clair, le soleil peut tomber droit sur le lac vers 8 h. La Lagoa Misteriosa n’ouvre que d’avril à septembre.'],
 get_p='Vous pouvez voler jusqu’à Bonito ou jusqu’à Campo Grande, qui a plus de vols et se trouve à environ 300 km.',
 get=[('En avion à Bonito', 'L’aéroport (BYO) est à 13 km du centre. En décembre 2026, Latam vole depuis Guarulhos les mercredis, vendredis et dimanches. Azul vole depuis Campinas, et Gol depuis Congonhas. Le dernier vol de Gol est le 30 janvier 2027.'),
      ('Par Campo Grande', 'En voiture ou en van, comptez environ 4 heures. Le van partagé coûtait de 140 à 160 R$ en juin 2026 et vous dépose à l’hôtel. Le bus Cruzeiro do Sul coûtait 101 R$ et met de 4 h à 6 h 30.'),
      ('Jusqu’aux sorties', 'Vous pouvez y aller seul, en voiture de location, mais toujours avec le bon en main. Beaucoup d’accès sont en terre, et le téléphone passe à peine hors de la ville. Sans voiture, il y a un van partagé, à heure fixe. En 2023, il coûtait de 50 à 90 R$ par personne, aller-retour. Uber ne fonctionne pas.')],
 cost=['Prix par adulte au premier semestre 2026, en basse et haute saison : Rio da Prata, 470 et 570 R$. Rio Sucuri, 349 et 438 R$. Nascente Azul, 374 et 462 R$. Lagoa Misteriosa, 270 et 298 R$. Gruta do Lago Azul, 120 et 180 R$. Boca da Onça, 555 et 665 R$. Buraco das Araras, 185 R$ toute l’année. Balneário Municipal, 70 et 98 R$. Abismo Anhumas, 997 R$ pour la descente seule et 1 598 R$ avec flottaison. Nous n’avons pas trouvé la grille officielle de 2027 : demandez-la à l’agence. Ajoutez la taxe environnementale de 15 R$ par personne et par jour, payée sur turistapornatureza.com.br. Les enfants jusqu’à 7 ans, les habitants et ceux qui travaillent en ville ne paient pas. La Cour des comptes de l’État enquête sur cette taxe depuis juillet 2026, mais elle était toujours perçue en décembre.',
       'Français, Espagnols, Portugais et Britanniques n’ont pas besoin de visa pour un séjour touristique de 90 jours au plus. Les Américains ont besoin d’un visa depuis le 10 avril 2025. L’e-visa coûte 80,90 dollars, vaut 10 ans et se demande sur brazil.vfsevisa.com. Les Brésiliens voyagent avec leur carte d’identité. Prenez un passeport valable encore 6 mois et un billet de retour. L’Espagne prévient qu’on peut vous demander une réservation d’hôtel et une preuve de ressources. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent le Brésil au niveau 2, prudence accrue, à cause de la criminalité et des enlèvements (31 août 2026). Mais la bande de 160 km le long des frontières avec le Paraguay et la Bolivie est au niveau 4, « ne pas voyager ». Bonito est à environ 110 km, à vol d’oiseau, de Bela Vista, à la frontière du Paraguay, et ne figure pas parmi les exceptions. L’avis ne cite pas Bonito par son nom. Le Royaume-Uni ne déconseille que les voyages non essentiels sur des tronçons de rivière en Amazonas, très loin d’ici, à cause de pirates et de trafiquants armés (page du 17 novembre 2026). Demandez à votre assurance si elle couvre la région.',
       'Crème solaire, répulsif et autres crèmes sont interdits avant les flottaisons, car ils finissent dans l’eau. Portez un haut à manches longues et un chapeau jusqu’au moment d’entrer. Ne posez pas les pieds au fond et ne touchez pas les plantes.',
       'Il y a des caïmans et des anacondas dans les rivières, et ils se montrent parfois. Sur le Rio Sucuri, aucune attaque de visiteur n’est connue, et le nom vient des courbes de la rivière. Restez avec le guide et gardez vos distances. Les accidents connus concernent des poissons : en 2025, des morsures de tambaqui ont fait fermer la lagune de Praia da Figueira. Ne nourrissez pas les poissons.',
       'Le vaccin contre la fièvre jaune est recommandé au Mato Grosso do Sul, au moins 10 jours avant. La dengue est présente, et l’État a dépassé 10 000 cas de chikungunya en 2026. Hors de l’eau, utilisez un répulsif. Urgences : police 190, ambulance 192, pompiers 193.'],
 nature=['L’eau claire est fragile. Une forte pluie entraîne la terre des champs et des routes rurales vers les rivières. En 2018, le Rio da Prata s’est réveillé trouble, et il fallait compter une semaine pour qu’il s’éclaircisse. Depuis 2019, un décret demande un projet de gestion du sol avant toute nouvelle culture. En 2021, une loi a protégé 13 659 hectares de zones humides aux sources des rivières da Prata et Formoso. Malgré cela, des drains creusés dans des fermes sont liés à des coupures de débit du Rio da Prata en 2024, 2025 et 2026.',
         'Le parc national da Serra da Bodoquena couvre 76 481 hectares à Bonito, Jardim et Bodoquena, avec les rivières Perdido et Salobra. Il y a très peu d’équipements, et la visite se fait avec un guide autorisé. Demandez d’abord à l’ICMBio, l’organisme du parc, ce qui est ouvert. Pour ajouter le Pantanal, continuez jusqu’à Aquidauana, à environ deux heures et demie de voiture. Comptez trois nuits dans une auberge et au moins huit jours pour tout le voyage.'],
 hist=['Ces terres étaient celles des peuples guaicuru, comme les Kadiwéu, et aussi des Terena. Pendant la guerre du Paraguay, les Kadiwéu ont combattu aux côtés du Brésil, et ils ont aujourd’hui une réserve d’environ 538 000 hectares à Porto Murtinho. En 1867, une colonne brésilienne entra au Paraguay par Bela Vista et dut reculer, malade du choléra. C’est la retraite de Laguna.',
       'En 1869, le capitaine Luiz da Costa Leite Falcão acheta la ferme Rincão Bonito, qui donna son nom à la ville. Le tourisme a grandi à partir des années 1980. Dans la Gruta do Lago Azul, en 1992, on a trouvé des os de paresseux géant et de tigre à dents de sabre, vieux de plus de 12 000 ans. En 2026, la ville débat de la vente directe des sorties, sans agence. L’association des sites dit que 17 de ses 26 membres vendent déjà ainsi. La règle de l’agence tenait encore en septembre.'],
 tl=[('1867', 'La retraite de Laguna traverse la frontière au sud de Bonito.'), ('1948', 'Bonito devient une commune, le 2 octobre.'),
     ('1978', 'La Gruta do Lago Azul est classée au patrimoine national.'), ('1995', 'Naissance du bon unique, qui contrôle les places de chaque sortie.')],
 src=_src('fr'),
)
