"""Respostas do Alberto de 26/12/2026, 18h01 a 18h08: monta as filas. Uso: python3 -B monta.py (confere tudo e reescreve as filas)."""
from comum import *
AVISO = 'SÓ COM SEGUNDA LEITURA.'
# ---------- 1. Exploradores WAS ----------
VEL = {'pt': 'Aventureiros WAS', 'en': 'WAS Adventurers', 'es': 'Aventureros WAS', 'fr': 'Aventuriers WAS'}
NOV = {'pt': 'Exploradores WAS', 'en': 'WAS Explorers', 'es': 'Exploradores WAS', 'fr': 'Explorateurs WAS'}
VEL1 = {'pt': 'Aventureiro WAS', 'en': 'WAS Adventurer', 'es': 'Aventurero WAS', 'fr': 'Aventurier WAS'}
NOV1 = {'pt': 'Explorador WAS', 'en': 'WAS Explorer', 'es': 'Explorador WAS', 'fr': 'Explorateur WAS'}
FRLONGO = 'Aventuriers de la WAS'
def cartao(c, l, nome):
    m = re.findall(r"ds-meta'>([^<]*)</div><h3 class='dw-card-h'>" + re.escape(nome), c); assert len(m) == 1, (l, nome, m)
    novo = {VEL[l]: NOV[l], VEL1[l]: NOV1[l], FRLONGO: NOV['fr']}[m[0]]
    f = "ds-meta'>%s</div><h3 class='dw-card-h'>" + nome; return (f % m[0], f % novo)
def rotulo(c, l):
    v = FRLONGO if f"dw-kicker'>{FRLONGO} ·" in c else VEL[l]; return (f"dw-kicker'>{v} ·", f"dw-kicker'>{NOV[l]} ·")
FRASES = {
 'ale-dupont': {'pt': ('Ale Dupont é aventureiro da WAS.', 'Ale Dupont é explorador da WAS.'), 'en': ('Ale Dupont is a WAS adventurer.', 'Ale Dupont is a WAS explorer.'), 'es': ('Ale Dupont es aventurero de la WAS.', 'Ale Dupont es explorador de la WAS.'), 'fr': ('Ale Dupont est un aventurier de la WAS.', 'Ale Dupont est un explorateur de la WAS.')},
 'cristian-dimitrius': {'pt': ('é um dos aventureiros da WAS.', 'é um dos exploradores da WAS.'), 'en': ('is one of the WAS adventurers.', 'is one of the WAS explorers.'), 'es': ('es uno de los aventureros de la WAS.', 'es uno de los exploradores de la WAS.'), 'fr': ('est l’un des aventuriers de la WAS.', 'est l’un des explorateurs de la WAS.')}}
VALTER = {'pt': ('Outro aventureiro da WAS que', 'Outro explorador da WAS que'), 'en': ('Another WAS adventurer who', 'Another WAS explorer who'), 'es': ('Otro aventurero de la WAS que', 'Otro explorador de la WAS que'), 'fr': ('Un autre aventurier de la WAS qui', 'Un autre explorateur de la WAS qui')}
f1 = Fila('exploradores-rotulo-2026-12-26', AV, AVISO + ' DEPOIS de respostas-1754-reservada.json (a soma do Marco Brotto conta com ela).')
for l in LS:
    c = lambda s: ATUAL[s, AV, l][1]['corpo']
    f1.corpo('marco-brotto', l, [rotulo(c('marco-brotto'), l)])
    f1.corpo('ale-dupont', l, [rotulo(c('ale-dupont'), l), FRASES['ale-dupont'][l], cartao(c('ale-dupont'), l, 'Alexandre Socci')])
    f1.corpo('coronel-leite', l, [rotulo(c('coronel-leite'), l), cartao(c('coronel-leite'), l, 'Marco Brotto')])
    f1.corpo('cristian-dimitrius', l, [rotulo(c('cristian-dimitrius'), l), FRASES['cristian-dimitrius'][l], cartao(c('cristian-dimitrius'), l, 'Valter Patrial'), VALTER[l]])
    for s in ('alvanir-jornada-oliveira', 'ruver-bandeira'): f1.corpo(s, l, [cartao(c(s), l, 'Ale Dupont')])
f1.salva()
f1b = Fila('exploradores-cartoes-2026-12-26', AV, 'OPCIONAL: cartões que levam a exploradores já certos. ' + AVISO + ' DEPOIS de nomes-de-filhos-2026-12-26.json e respostas-1754-reservada.json.')
SOCCI = {'pt': ('outro aventureiro que conhece', 'outro explorador que conhece'), 'en': ('another adventurer who knows', 'another explorer who knows'), 'es': ('otro aventurero que conoce', 'otro explorador que conoce'), 'fr': ('un autre aventurier qui connaît', 'un autre explorateur qui connaît')}
for l in LS:
    c = lambda s: ATUAL[s, AV, l][1]['corpo']
    f1b.corpo('max-fercondini', l, [cartao(c('max-fercondini'), l, 'Alberto Andrich')])
    f1b.corpo('carolina-schrappe', l, [cartao(c('carolina-schrappe'), l, 'Guilherme Kodja')])
    f1b.corpo('celso-cavallini', l, [cartao(c('celso-cavallini'), l, 'Alexandre Socci'), SOCCI[l]])
    f1b.corpo('karina-oliani', l, [cartao(c('karina-oliani'), l, 'Alexandre Socci')])
f1b.salva()
# ---------- 2. Aviso nas galerias de risco ----------
UK = 'https://www.gov.uk/foreign-travel-advice/'
FROST = 'https://www.canada.ca/en/services/environment/weather/severeweather/wind-chill-index.html'
ANH = 'https://www.abismoanhumas.com.br/o-abismo/'
ROT = {'pt': 'Aviso da WAS:', 'en': 'WAS safety notice:', 'es': 'Aviso de la WAS:', 'fr': f'Avertissement de la WAS{N}:'}
FONTE = {'pt': ('Fonte: ', 'Fontes: '), 'en': ('Source: ', 'Sources: '), 'es': ('Fuente: ', 'Fuentes: '), 'fr': (f'Source{N}: ', f'Sources{N}: ')}
AVISOS = {
'roy-rudnick-e-michelle-weiss-afeganistao': {
 'pt': ('esta galeria é o registro de uma viagem de 2016, não um convite para ir. O governo do Reino Unido desaconselha qualquer viagem ao Afeganistão, e isso inclui o Corredor Wakhan. Há risco alto de prisão, sequestro e atentados, e a estrada é muito perigosa.', [(UK + 'afghanistan', 'gov.uk, 30 de julho de 2026')]),
 'en': ('this gallery is a record of a trip made in 2016, not an invitation to go. The UK government advises against all travel to Afghanistan, and that includes the Wakhan Corridor. The risk of detention, kidnapping and terrorist attacks is high, and road travel is very dangerous.', [(UK + 'afghanistan', 'gov.uk, July 30, 2026')]),
 'es': ('esta galería es el registro de un viaje de 2016, no una invitación a ir. El gobierno del Reino Unido desaconseja cualquier viaje a Afganistán, y eso incluye el Corredor de Wakhan. Hay un riesgo alto de detención, secuestro y atentados, y viajar por carretera es muy peligroso.', [(UK + 'afghanistan', 'gov.uk, 30 de julio de 2026')]),
 'fr': ('cette galerie est le souvenir d’un voyage de 2016, pas une invitation à partir. Le gouvernement du Royaume-Uni déconseille tout voyage en Afghanistan, ce qui inclut le corridor du Wakhan. Le risque de détention, d’enlèvement et d’attentat est élevé, et la route est très dangereuse.', [(UK + 'afghanistan', 'gov.uk, 30 juillet 2026')])},
'roy-rudnick-e-michelle-weiss-russia': {
 'pt': ('esta galeria é o registro de uma viagem de 2016. O governo do Reino Unido desaconselha hoje qualquer viagem à Rússia, por causa da guerra na Ucrânia e do risco de prisão e de atentados. O frio também mata: com sensação térmica de -55 °C ou menos, a pele descoberta pode congelar em menos de 2 minutos.', [(UK + 'russia', 'gov.uk, 1º de dezembro de 2026'), (FROST, 'governo do Canadá, 16 de dezembro de 2025')]),
 'en': ('this gallery is a record of a trip made in 2016. The UK government now advises against all travel to Russia, because of the war in Ukraine and the risk of detention and terrorist attacks. The cold can kill too: at a wind chill of -55 °C (-67 °F) or below, exposed skin can freeze in less than 2 minutes.', [(UK + 'russia', 'gov.uk, December 1, 2026'), (FROST, 'Government of Canada, December 16, 2025')]),
 'es': ('esta galería es el registro de un viaje de 2016. El gobierno del Reino Unido desaconseja hoy cualquier viaje a Rusia, por la guerra en Ucrania y por el riesgo de detención y de atentados. El frío también mata: con una sensación térmica de -55 °C o menos, la piel descubierta puede congelarse en menos de 2 minutos.', [(UK + 'russia', 'gov.uk, 1 de diciembre de 2026'), (FROST, 'gobierno de Canadá, 16 de diciembre de 2025')]),
 'fr': (f'cette galerie est le souvenir d’un voyage de 2016. Le gouvernement du Royaume-Uni déconseille aujourd’hui tout voyage en Russie, à cause de la guerre en Ukraine et du risque de détention et d’attentat. Le froid tue aussi{N}: avec un refroidissement éolien de -55{N}°C ou moins, la peau nue peut geler en moins de 2{N}minutes.', [(UK + 'russia', 'gov.uk, 1er décembre 2026'), (FROST, 'gouvernement du Canada, 16 décembre 2025')])},
'arthur-simoes-pedal-pelo-mundo': {
 'pt': ('estas fotos são de uma viagem feita há quase vinte anos, e algumas mostram países onde hoje o risco é muito alto. O governo do Reino Unido desaconselha qualquer viagem ao Iêmen e ao Irã. No Paquistão, desaconselha ir a várias regiões, como toda a província do Baluchistão e a faixa de 16 km junto à fronteira com o Afeganistão.', [(UK + 'yemen', 'gov.uk, Iêmen, 10 de dezembro de 2026'), (UK + 'iran', 'Irã, 18 de novembro de 2026'), (UK + 'pakistan', 'Paquistão, 23 de dezembro de 2026')]),
 'en': ('these photos come from a trip made almost twenty years ago, and some show countries where the risk is now very high. The UK government advises against all travel to Yemen and Iran. In Pakistan, it advises against travel to several regions, such as the whole of Balochistan province and the area within 10 miles (16 km) of the border with Afghanistan.', [(UK + 'yemen', 'gov.uk, Yemen, December 10, 2026'), (UK + 'iran', 'Iran, November 18, 2026'), (UK + 'pakistan', 'Pakistan, December 23, 2026')]),
 'es': ('estas fotos son de un viaje hecho hace casi veinte años, y algunas muestran países donde hoy el riesgo es muy alto. El gobierno del Reino Unido desaconseja cualquier viaje a Yemen e Irán. En Pakistán, desaconseja ir a varias regiones, como toda la provincia de Baluchistán y la franja de 16 km junto a la frontera con Afganistán.', [(UK + 'yemen', 'gov.uk, Yemen, 10 de diciembre de 2026'), (UK + 'iran', 'Irán, 18 de noviembre de 2026'), (UK + 'pakistan', 'Pakistán, 23 de diciembre de 2026')]),
 'fr': (f'ces photos viennent d’un voyage fait il y a près de vingt ans, et certaines montrent des pays où le risque est aujourd’hui très élevé. Le gouvernement du Royaume-Uni déconseille tout voyage au Yémen et en Iran. Au Pakistan, il déconseille plusieurs régions, comme toute la province du Baloutchistan et la bande de 16{N}km le long de la frontière afghane.', [(UK + 'yemen', 'gov.uk, Yémen, 10 décembre 2026'), (UK + 'iran', 'Iran, 18 novembre 2026'), (UK + 'pakistan', 'Pakistan, 23 décembre 2026')])},
'ruver-bandeira-abismo-anhumas': {
 'pt': ('descer 72 metros por uma corda e mergulhar dentro de uma caverna são atividades de risco. Só vá com a equipe do Abismo Anhumas e com o equipamento dela; o de fora não é aceito. Sem certificado de mergulho, o limite é 8 metros. Até 18 metros, só com certificado. Confirme as regras antes de reservar.', [(ANH, 'Abismo Anhumas, site oficial, consultado em 26 de dezembro de 2026')]),
 'en': ('going down 72 meters on a rope and diving inside a cave are risky activities. Go only with the Abismo Anhumas team and with their equipment; outside gear is not accepted. Without a diving certificate, the limit is 8 meters. Up to 18 meters, only with a certificate. Check the rules before you book.', [(ANH, 'Abismo Anhumas, official website, accessed December 26, 2026')]),
 'es': ('bajar 72 metros por una cuerda y bucear dentro de una cueva son actividades de riesgo. Ve solo con el equipo de guías del Abismo Anhumas y con su material; no se acepta el de fuera. Sin certificado de buceo, el límite es de 8 metros. Hasta 18 metros, solo con certificado. Confirma las reglas antes de reservar.', [(ANH, 'Abismo Anhumas, sitio oficial, consultado el 26 de diciembre de 2026')]),
 'fr': (f'descendre 72{N}mètres sur une corde et plonger dans une grotte sont des activités à risque. N’y allez qu’avec l’équipe de l’Abismo Anhumas et avec son matériel{N}; celui de l’extérieur n’est pas accepté. Sans certificat de plongée, la limite est de 8{N}mètres. Jusqu’à 18{N}mètres, seulement avec un certificat. Vérifiez les règles avant de réserver.', [(ANH, 'Abismo Anhumas, site officiel, consulté le 26 décembre 2026')])}}
f2 = Fila('galerias-aviso-2026-12-26', GAL, AVISO + ' Alertas de viagem mudam: conferir as datas do gov.uk no dia de publicar.')
for s, ls in AVISOS.items():
    for l in LS:
        txt, fs = ls[l]; fd = ATUAL[s, GAL, l][1]; rot = FONTE[l][len(fs) > 1]; sep = '; ' if l != 'fr' else f'{N}; '
        p = f'<p><strong>{ROT[l]}</strong> {txt} {rot}' + sep.join(f'<a href="{u}">{t}</a>' for u, t in fs) + '.</p>'
        assert fd['descricao-rte'].endswith('</p>') and ROT[l] not in fd['descricao-rte'] and not re.search('[—–]', p)
        f2.campos(s, l, {'descricao-rte': fd['descricao-rte'] + p, 'descricao-html': fd['descricao-html'].rstrip() + ' ' + f'{ROT[l]} {txt} {rot}' + sep.join(t for _, t in fs) + '.'})
f2.salva()
# ---------- 3, 6 e 9. Textos das galerias ----------
ACO = {'pt': ('Talvez eu seja o único fotógrafo no mundo a ter essas fotos do Aconcágua, tiradas de frente para o cume, enquanto estava na porta aberta de um helicóptero.', 'Tirei essas fotos do Aconcágua de frente para o cume, na porta aberta de um helicóptero. Segundo o piloto, Horacio Freschi, fui a única pessoa que ele levou até lá para fotografar. Não soube de ninguém que tenha feito isso antes, nem de ninguém que tenha feito depois. Talvez eu seja o único.'),
 'en': ('I may be the only photographer in the world with these photos of Aconcagua, taken facing the summit from the open door of a helicopter.', 'I took these photos of Aconcagua facing the summit, from the open door of a helicopter. According to the pilot, Horacio Freschi, I was the only person he ever took there to take photographs. I have not heard of anyone who did it before, or of anyone who has done it since. I may be the only one.'),
 'es': ('Quizá sea el único fotógrafo del mundo con estas fotos del Aconcagua, hechas de frente a la cumbre desde la puerta abierta de un helicóptero.', 'Hice estas fotos del Aconcagua de frente a la cumbre, desde la puerta abierta de un helicóptero. Según el piloto, Horacio Freschi, fui la única persona que él llevó hasta allí para fotografiar. No supe de nadie que lo hubiera hecho antes ni de nadie que lo haya hecho después. Quizá sea el único.'),
 'fr': ('Je suis peut-être le seul photographe au monde à avoir ces photos de l’Aconcagua, prises face au sommet, depuis la porte ouverte d’un hélicoptère.', 'J’ai pris ces photos de l’Aconcagua face au sommet, depuis la porte ouverte d’un hélicoptère. Selon le pilote, Horacio Freschi, je suis la seule personne qu’il ait emmenée jusque-là pour photographier. Je n’ai entendu parler de personne qui l’ait fait avant, ni de personne qui l’ait fait après. Je suis peut-être le seul.')}
# segunda leitura, 26/12: o cume tem 6.961 m e não há prova da altura do voo; sai o número, fica o resto
ALT = {'pt': ('nos levou a incríveis 7 mil metros de altitude, proporcionando', 'nos levou a uma grande altitude, proporcionando'), 'en': ('took us to an incredible 7,000 meters of altitude, giving', 'took us to a great altitude, giving'),
 'es': ('nos llevó a unos increíbles 7.000 metros de altitud, con', 'nos llevó a gran altitud, con'), 'fr': ('nous a emmenés à 7 000 mètres d’altitude, avec', 'nous a emmenés à très haute altitude, avec')}
SAN = {'pt': ('testemunha séculos de navegação', 'testemunha mais de um século de navegação'), 'en': ('bears witness to centuries of navigation', 'bears witness to more than a century of navigation'), 'es': ('es testigo de siglos de navegación', 'es testigo de más de un siglo de navegación'), 'fr': ('témoigne de siècles de navigation', 'témoigne de plus d’un siècle de navigation')}
ART = {
 'pt': [('em um livro intitulado "Fotografia Extrema - Ártico", que será editado e publicado pela World Adventure Society. Esse livro será um convite para explorar os limites da natureza e da própria existência humana, apresentando', 'em um livro intitulado "Fotografia Extrema - Ártico", que a World Adventure Society pretende publicar. A ideia é que ele seja um convite para explorar os limites da natureza e da própria existência humana, com'),
        ('"Fotografia Extrema - Ártico" não apenas encantará os leitores com suas fotografias impressionantes, mas também promoverá reflexões sobre a relação entre o homem e o meio ambiente. Socci destacará a importância de proteger essas paisagens incríveis para as gerações futuras, criando uma conexão profunda entre os leitores e a beleza selvagem dessa região única.', 'O projeto também propõe reflexões sobre a relação entre o homem e o meio ambiente. Socci quer mostrar a importância de proteger essas paisagens incríveis para as gerações futuras e aproximar os leitores da beleza selvagem dessa região única.')],
 'en': [(', to be edited and published by the World Adventure Society. The book will be an invitation', ', which the World Adventure Society plans to publish. The idea is for it to be an invitation'),
        (' will not only delight readers with its striking photographs but also encourage reflection on the relationship between people and the environment. Socci will highlight the importance of protecting these incredible landscapes for future generations, creating a deep connection between readers and the wild beauty of this unique region.', ' is a project that, beyond the photographs, invites reflection on the relationship between people and the environment. Socci wants to show the importance of protecting these incredible landscapes for future generations and to bring readers closer to the wild beauty of this unique region.')],
 'es': [(', que editará y publicará la World Adventure Society. Será una invitación', ', que la World Adventure Society planea publicar. La idea es que sea una invitación'),
        (' no solo encantará a los lectores con sus fotografías impresionantes, sino que también invitará a reflexionar sobre la relación entre el ser humano y el medio ambiente. Socci destacará la importancia de proteger estos paisajes increíbles para las futuras generaciones, creando una conexión profunda entre los lectores y la belleza salvaje de esta región única.', ' es un proyecto que, además de las fotografías, invita a reflexionar sobre la relación entre el ser humano y el medio ambiente. Socci quiere mostrar la importancia de proteger estos paisajes increíbles para las futuras generaciones y acercar a los lectores a la belleza salvaje de esta región única.')],
 'fr': [(', qui sera édité et publié par la World Adventure Society. Ce livre invitera à explorer', ', que la World Adventure Society prévoit de publier. L’idée est d’inviter à explorer'),
        (f' ne se contentera pas de séduire les lecteurs par ses photographies impressionnantes{N}: il invitera aussi à réfléchir à la relation entre l’homme et l’environnement. Socci y soulignera l’importance de protéger ces paysages extraordinaires pour les générations futures, en créant un lien profond entre les lecteurs et la beauté sauvage de cette région unique.', ' est un projet qui, au-delà des photographies, invite à réfléchir à la relation entre l’homme et l’environnement. Socci veut montrer l’importance de protéger ces paysages extraordinaires pour les générations futures et rapprocher les lecteurs de la beauté sauvage de cette région unique.')]}
def nbsp_ok(v, a):  # aceita espaço comum ou fixo no texto do CMS
    m = re.findall('[ \u00a0\u202f]'.join(re.escape(p) for p in re.split('[ \u00a0\u202f]', a)), v); assert len(m) == 1, (len(m), a[:80]); return m[0]
f3 = Fila('galerias-textos-2026-12-26', GAL, AVISO)
for s, d in {'monte-aconcagua-aereo': {l: [v, ALT[l]] for l, v in ACO.items()}, 'alberto-andrich-santorini': {l: [v] for l, v in SAN.items()}, 'alexandre-socci-caiaques-no-artico': ART}.items():
    for l in LS:
        fd = ATUAL[s, GAL, l][1]; f3.campos(s, l, {c: troca(fd[c], [(nbsp_ok(fd[c], a), b) for a, b in d[l]], (s, l, c)) for c in ('descricao-rte', 'descricao-html')})
f3.salva()
# ---------- 4. Livro do Arthur Simões ----------
TR = {'pt': ('Não repita: deitar ou andar em trilhos mata.', 'numa das fotos, Arthur está deitado nos trilhos de um trem. Não repita: deitar ou andar em trilhos mata.'),
 'en': ('Do not copy this: lying or walking on train tracks kills.', 'in one of the photos, Arthur is lying on train tracks. Do not copy this: lying or walking on train tracks kills.'),
 'es': ('No lo repitas: acostarse o caminar sobre las vías del tren mata.', 'en una de las fotos, Arthur está acostado sobre las vías del tren. No lo repitas: acostarse o caminar sobre las vías del tren mata.'),
 'fr': (f'Ne l’imitez pas{N}: s’allonger ou marcher sur les rails tue.', f'sur l’une des photos, Arthur est allongé sur des rails. Ne l’imitez pas{N}: s’allonger ou marcher sur les rails tue.')}
f4 = Fila('livros-trilhos-2026-12-26', LIV, AVISO)
for l in LS:
    fd = ATUAL['o-mundo-ao-lado', LIV, l][1]; assert fd['analise'].endswith('</p>')
    f4.campos('o-mundo-ao-lado', l, {'credito-da-foto-do-card': fd['credito-da-foto-do-card'] + ' ' + TR[l][0], 'analise': fd['analise'] + f'<p><strong>{ROT[l]}</strong> {TR[l][1]}</p>'})
f4.salva()
# ---------- 5. Beto Pandiani (coleção Exploradores) ----------
BETO = {'pt': 'Beto Pandiani cruzou a Passagem de Drake, o Pacífico e o Atlântico e navegou pela Passagem Noroeste até Arctic Bay em catamarãs abertos, sem cabine.',
 'en': 'Beto Pandiani crossed the Drake Passage, the Pacific and the Atlantic and sailed the Northwest Passage to Arctic Bay in open catamarans with no cabin.',
 'es': 'Beto Pandiani cruzó el Pasaje de Drake, el Pacífico y el Atlántico y navegó por el Paso del Noroeste hasta Arctic Bay en catamaranes abiertos, sin cabina.',
 'fr': 'Beto Pandiani a franchi le Drake, le Pacifique et l’Atlantique et navigué par le passage du Nord-Ouest jusqu’à Arctic Bay, en catamarans sans cabine.'}
f5 = Fila('beto-pandiani-seo-2026-12-26', EXP, AVISO)
for l in LS: assert len(BETO[l]) <= 160, (l, len(BETO[l])); f5.corpo('beto-pandiani', l, [(ATUAL['beto-pandiani', EXP, l][1]['descricao-seo'], BETO[l])], {'descricao-seo': BETO[l]})
f5.salva()
# ---------- 7 e 8. Histórico: Luzes do Norte e jubartes ----------
LUZ = 'cacada-as-luzes-do-norte-a-jornada-de-marco-brotto-e-al-andrich-pelo-artico-inexplorado'; JUB = 'was-inicia-filmagens-de-documentario-sobre-baleias-jubarte'
FILME = 'Aurora Boreal - O Amor em Forma de Luzes e Cores'
LTX = {'pt': f'As imagens foram gravadas em 2017 na Lapônia (Finlândia, Suécia e Noruega), para um documentário que não foi lançado. No IMDb, Alberto Andrich também aparece com imagens adicionais no filme "{FILME}" (2025), de Júlio Mauro.',
 'en': f'The footage was shot in 2017 in Lapland (Finland, Sweden and Norway), for a documentary that was not released. On IMDb, Alberto Andrich is also credited with additional cinematography on the film "{FILME}" (2025), by Júlio Mauro.',
 'es': f'Las imágenes se grabaron en 2017 en Laponia (Finlandia, Suecia y Noruega), para un documental que no se estrenó. En IMDb, Alberto Andrich también figura con imágenes adicionales en la película "{FILME}" (2025), de Júlio Mauro.',
 'fr': f'Les images ont été tournées en 2017 en Laponie (Finlande, Suède et Norvège), pour un documentaire qui n’est pas sorti. Sur IMDb, Alberto Andrich est aussi crédité pour des images additionnelles dans le film «{N}{FILME}{N}» (2025), de Júlio Mauro.'}
JTX = {'pt': ('Alberto Andrich, presidente da WAS, projetando todo o trabalho que ainda há pela frente, espera que o filme seja lançado até 2025.', 'O documentário ainda não foi lançado, e há trabalho pela frente.'),
 'en': ('Looking ahead to all the work still to be done, WAS president Alberto Andrich hopes the film will be released by 2025.', 'There is still work to be done, and the documentary has not been released yet.'),
 'es': ('Alberto Andrich, presidente de la WAS, mirando todo el trabajo que aún queda por delante, espera que la película se estrene a más tardar en 2025.', 'Aún queda trabajo por delante, y el documental todavía no se ha estrenado.'),
 'fr': ('Alberto Andrich, président de la WAS, en mesurant tout le travail qui reste à faire, espère que le film sortira d’ici 2025.', 'Il reste du travail à faire, et le documentaire n’est pas encore sorti.')}
f6 = Fila('historico-filmes-2026-12-26', HIS, AVISO)
for l in LS:
    fd = ATUAL[LUZ, HIS, l][1]; v, t = fd['texto-principal'], fd['texto-html']; assert v.endswith('</p>')
    novo = {'texto-principal': v + f'<p>{LTX[l]}</p>', 'texto-html': t.rstrip() + ' ' + LTX[l]}
    if l == 'pt': novo.update({c: troca(fd[c], [('Ártico inexplorado', 'Ártico selvagem')], c) for c in ('name', 'subtitulo')})
    f6.campos(LUZ, l, novo)
    fd = ATUAL[JUB, HIS, l][1]; f6.campos(JUB, l, {c: troca(fd[c], [(nbsp_ok(fd[c], JTX[l][0]), JTX[l][1])], (JUB, l, c)) for c in ('texto-principal', 'texto-html')})
f6.salva()
# ---------- 10. Brejões Connection: direção dos dois ----------
B = '<em>Brejões Connection</em>'
AL = {'pt': ('dirigiu o filme sobre a conexão submersa', 'dirigiu com Alexandre Socci o filme sobre a conexão submersa'), 'en': ('directed the film about the underwater connection of', 'co-directed with Alexandre Socci the film about the underwater connection of'), 'es': ('dirigió la película sobre la conexión sumergida', 'dirigió con Alexandre Socci la película sobre la conexión sumergida'), 'fr': ('a coréalisé le film sur la jonction immergée', 'a coréalisé avec Alexandre Socci le film sur la jonction immergée')}
SEO = {'pt': ('dirigiu Brejões Connection', 'codirigiu Brejões Connection'), 'en': ('directed Brejões Connection', 'co-directed Brejões Connection'), 'es': ('dirigió Brejões Connection', 'codirigió Brejões Connection'), 'fr': ('réalisé Brejões Connection', 'coréalisé Brejões Connection')}
SO = {
 'pt': [('e dirigiu o filme ' + B, 'e dirigiu com Alberto Andrich o filme ' + B), ('diretor de ' + B, 'codiretor de ' + B), ('filme de 62 minutos dirigido por ele e lançado', 'filme de 62 minutos dirigido por ele e por Alberto Andrich e lançado'), (', dirigiu ' + B + ' e trabalhou', ', codirigiu ' + B + ' e trabalhou'), ('O filme da conexão submersa, dirigido por Socci.', 'O filme da conexão submersa, dirigido por Socci e Alberto Andrich.'), (B + ', dirigido por ele, que recebe', B + ', dirigido por ele e por Alberto Andrich, que recebe')],
 'en': [('and directed the film ' + B, 'and co-directed with Alberto Andrich the film ' + B), ('director of ' + B, 'co-director of ' + B), ('a 62-minute film he directed, released', 'a 62-minute film he directed with Alberto Andrich, released'), (', directed ' + B + ' and worked', ', co-directed ' + B + ' and worked'), ('The film of the underwater connection, directed by Socci.', 'The film of the underwater connection, directed by Socci and Alberto Andrich.'), (B + ', which he directed and which wins', B + ', which he directed with Alberto Andrich and which wins')],
 'es': [('y dirigió la película ' + B, 'y dirigió con Alberto Andrich la película ' + B), ('director de ' + B, 'codirector de ' + B), ('película de 62 minutos dirigida por él y estrenada', 'película de 62 minutos dirigida por él y por Alberto Andrich y estrenada'), (', dirigió ' + B + ' y trabajó', ', codirigió ' + B + ' y trabajó'), ('dirigida por Socci.', 'dirigida por Socci y Alberto Andrich.'), (B + ', dirigida por él, que recibe', B + ', dirigida por él y por Alberto Andrich, que recibe')],
 'fr': [('et a réalisé le film ' + B, 'et a coréalisé avec Alberto Andrich le film ' + B), ('réalisateur de ' + B, 'coréalisateur de ' + B), ('film de 62 minutes qu’il a réalisé et que', 'film de 62 minutes qu’il a réalisé avec Alberto Andrich et que'), (', réalisé ' + B + ' et travaillé', ', coréalisé ' + B + ' et travaillé'), ('réalisé par Socci.', 'réalisé par Socci et Alberto Andrich.'), (B + ', qu’il a réalisé et qui reçoit', B + ', qu’il a réalisé avec Alberto Andrich et qui reçoit')]}
f7 = Fila('brejoes-direcao-2026-12-26', AV, AVISO + ' DEPOIS de respostas-1754-aventureiros.json (mexe nos mesmos dois perfis).')
for l in LS:
    for s, pares in (('al-andrich', [AL[l]]), ('alexandre-socci', SO[l])):
        fd = ATUAL[s, AV, l][1]; pares = [(nbsp_ok(fd['corpo'], a), d) for a, d in pares]; campos = {}
        if not (s == 'al-andrich' and l == 'fr'):
            pares.append(SEO[l]); campos = {'descricao-seo': troca(fd['descricao-seo'], [SEO[l]], (s, l, 'seo'))}; print('   seo', s, l, len(campos['descricao-seo']))
        f7.corpo(s, l, pares, campos)
f7.salva()
