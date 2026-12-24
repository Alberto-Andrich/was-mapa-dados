#!/usr/bin/env python3
"""Gera as versões novas de Saúde e Emergência a partir das publicadas (conferência de 24/12/2026).
Lê: v1/emergencia/paises-2.json, emergencia-1.0.2.js, v1/saude/guias.json, saude-1.0.5.js, v1/plano/telefones-1.json, plano.src.js
Grava só arquivos novos: paises-3.json, emergencia-1.0.3.js, guias-2.json, saude-1.0.6.js, telefones-2.json. O plano 1.0.2 sai de monta.py.
Depois de publicado, NÃO rodar de novo por cima: fazer versão nova."""
import json, os, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/v1/'
HOJE = '2026-12-24'; LG = ['pt', 'en', 'es', 'fr']
def le(p): return open(R + p, encoding='utf-8').read()
def grava(p, s): open(R + p, 'w', encoding='utf-8').write(s); print(p, len(s.encode()))
def compacta(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def q4(pt, en, es, fr): return dict(zip(LG, (pt, en, es, fr)))
def fixo(s): return re.sub(r'(?<=«) | (?=[:;?!»%])', '\u00a0', s)
def frances(o):
    """espaço fixo antes de : ; ? ! » em todo texto francês"""
    if isinstance(o, dict): return {k: fixo(v) if k == 'fr' and isinstance(v, str) else frances(v) for k, v in o.items()}
    return [frances(x) for x in o] if isinstance(o, list) else o
def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a); return s.replace(a, b)

# ---------------- emergência
D = json.loads(le('emergencia/paises-2.json')); P = D['paises']
ROT = [q4('Nova Escócia, Novo Brunswick e Ilha do Príncipe Eduardo', 'Nova Scotia, New Brunswick and Prince Edward Island', 'Nueva Escocia, Nuevo Brunswick e Isla del Príncipe Eduardo', 'Nouvelle-Écosse, Nouveau-Brunswick et Île-du-Prince-Édouard'),
       q4('Terra Nova e Labrador', 'Newfoundland and Labrador', 'Terranova y Labrador', 'Terre-Neuve-et-Labrador'),
       q4('Quebec', 'Quebec', 'Quebec', 'Québec'),
       q4('Ontário (Grandes Lagos), Manitoba, Saskatchewan, Alberta, Territórios do Noroeste e Nunavut', 'Ontario (Great Lakes), Manitoba, Saskatchewan, Alberta, Northwest Territories and Nunavut', 'Ontario (Grandes Lagos), Manitoba, Saskatchewan, Alberta, Territorios del Noroeste y Nunavut', 'Ontario (Grands Lacs), Manitoba, Saskatchewan, Alberta, Territoires du Nord-Ouest et Nunavut'),
       q4('Colúmbia Britânica e Yukon', 'British Columbia and Yukon', 'Columbia Británica y Yukón', 'Colombie-Britannique et Yukon')]
# em Nunavut não há 911 (rcmp.ca, 24/12/2026)
NUN = q4('exceto em Nunavut: +1 867 979 1111', 'except in Nunavut: +1 867 979 1111', 'excepto en Nunavut: +1 867 979 1111', 'sauf au Nunavut : +1 867 979 1111')
P['ca']['fontes'].append({'nome': 'rcmp.ca (Nunavut)', 'url': 'https://rcmp.ca/en/nunavut/corporate-information/contact-nunavut-rcmp'})
P['ca'].update(resgate_mar=['1 800 565 1582', '1 800 563 2444', '1 800 463 4393', '1 800 267 7270', '1 800 567 5111'], rotulos={**{c: [NUN] for c in ('geral', 'policia', 'ambulancia', 'bombeiros')}, 'resgate_mar': ROT}, conferido=HOJE, obs=q4(
    'No mar, o número muda com a região: veja o nome embaixo de cada telefone. Se não souber qual usar, ligue 911. Em Nunavut não existe 911: ligue para a polícia (RCMP), +1 867 979 1111. Pelo rádio, use o canal 16 de VHF.',
    'At sea the number changes with the region: see the name under each phone number. If you do not know which one to use, call 911. Nunavut has no 911: call the police (RCMP) on +1 867 979 1111. By radio, use VHF channel 16.',
    'En el mar, el número cambia según la región: mira el nombre debajo de cada teléfono. Si no sabes cuál usar, llama al 911. En Nunavut no existe el 911: llama a la policía (RCMP), +1 867 979 1111. Por radio, usa el canal 16 de VHF.',
    'En mer, le numéro change selon la région : voyez le nom sous chaque téléphone. Si vous ne savez pas lequel choisir, appelez le 911. Le Nunavut n’a pas de 911 : appelez la police (GRC) au +1 867 979 1111. Par radio, utilisez le canal 16 en VHF.'))
P['ye'].update(ambulancia=['191', '199'], conferido=HOJE, obs=q4(
    'As fontes oficiais divergem sobre a ambulância: Reino Unido e Austrália indicam o 191; EUA e Canadá, o 199. Tente os dois. Com o conflito, o socorro pode não vir, e os atendentes podem não falar inglês.',
    'Official sources differ on the ambulance: the UK and Australia list 191; the US and Canada, 199. Try both. Because of the conflict, help may not come, and operators may not speak English.',
    'Las fuentes oficiales difieren sobre la ambulancia: el Reino Unido y Australia indican el 191; EE. UU. y Canadá, el 199. Prueba los dos. Por el conflicto, la ayuda puede no llegar, y los operadores pueden no hablar inglés.',
    'Les sources officielles divergent sur l’ambulance : le Royaume-Uni et l’Australie indiquent le 191 ; les États-Unis et le Canada, le 199. Essayez les deux. À cause du conflit, les secours peuvent ne pas venir, et les opérateurs peuvent ne pas parler anglais.'))
P['tr'].update(resgate_mar='112', conferido=HOJE)
P['es'].update(resgate_mar=['112', '900 202 202'], conferido=HOJE, obs=q4(
    'Na dúvida, ligue 112. O 062 é o da Guarda Civil, que faz resgate em montanha. No mar, o 900 202 202 é o do Salvamento Marítimo.',
    'If in doubt, call 112. 062 is the Civil Guard, which carries out mountain rescue. At sea, 900 202 202 is Salvamento Marítimo.',
    'En caso de duda, llama al 112. El 062 es el de la Guardia Civil, que hace rescate en montaña. En el mar, el 900 202 202 es el de Salvamento Marítimo.',
    'En cas de doute, appelez le 112. Le 062 est celui de la Garde civile, qui assure le secours en montagne. En mer, le 900 202 202 est celui de Salvamento Marítimo.'))
P['es']['fontes'].append({'nome': 'salvamentomaritimo.es', 'url': 'https://www.salvamentomaritimo.es/'})
P['es']['fontes'].append({'nome': 'mapa.gob.es', 'url': 'https://www.mapa.gob.es/ministerio/pags/biblioteca/revistas/pdf_PI/PI_2002_23_35_40.pdf'})
P['pt'].update(resgate_mar=['112', '+351 214 401 919'], conferido=HOJE, obs=q4(
    'No mar, ligue 112 ou o centro de busca e salvamento MRCC de Lisboa, no +351 214 401 919.',
    'At sea, call 112 or the MRCC search and rescue centre in Lisbon on +351 214 401 919.',
    'En el mar, llama al 112 o al centro de búsqueda y salvamento MRCC de Lisboa, en el +351 214 401 919.',
    'En mer, appelez le 112 ou le centre de recherche et de sauvetage MRCC de Lisbonne, au +351 214 401 919.'))
P['pt']['fontes'].append({'nome': 'Autoridade Marítima Nacional (madeira.gov.pt)', 'url': 'https://www.madeira.gov.pt//Portals/15/documentos/1_DRE/PaginaPrincipal/oficios_circulares/2017_OF_005_Anexo.pdf'})
P['it'].update(resgate_montanha=['112', '118'], conferido=HOJE, obs=q4(
    'Na montanha, ligue 112 e peça o socorro alpino; onde o 112 único ainda não funciona, use o 118. O 1530, da guarda costeira, é gratuito e atende 24 horas.',
    'In the mountains, call 112 and ask for alpine rescue; where the single 112 service is not yet running, use 118. 1530, the coast guard, is free and open 24 hours.',
    'En la montaña, llama al 112 y pide el socorro alpino; donde el 112 único aún no funciona, usa el 118. El 1530, de la guardia costera, es gratuito y atiende 24 horas.',
    'En montagne, appelez le 112 et demandez le secours alpin ; là où le 112 unique ne fonctionne pas encore, utilisez le 118. Le 1530, des garde-côtes, est gratuit et répond 24 heures.'))
P['it']['fontes'].append({'nome': 'montagna.tv (CNSAS)', 'url': 'https://www.montagna.tv/204427/chiamata-demergenza-cosa-dire-al-112-o-al-118-per-salvare-una-vita/'})
D.update(v=3, gerado=HOJE); grava('emergencia/paises-3.json', compacta(frances(D)))

s = le('emergencia/emergencia-1.0.2.js')
s = '/* emergencia-1.0.3 (24/12/2026, conferência de segurança): = 1.0.2 + paises-3.json (Canadá, Iêmen, Turquia, Espanha, Portugal, Itália) e nome da região embaixo do número.\n   A 1.0.2 dizia usar paises-2.json, mas ainda pedia paises.json: aqui o endereço está certo. Desfazer: 1.0.2. */\n' + s
s = troca(s, "jget('paises').then", "jget('paises-3').then")
s = troca(s, 'v1/emergencia/paises-2.json (feito por junta.py)', 'v1/emergencia/paises-3.json')
s = troca(s, "var ns = tel(c[campo]), t = esc(T(X[campo]));", "var ns = tel(c[campo]), t = esc(T(X[campo])), ro = (c.rotulos || {})[campo] || [];")
s = troca(s, "ns.map(function (n) {\n", "ns.map(function (n, i) {\n")
s = troca(s, "' + esc(T(X.liga)) + ' ' + esc(n) + '\">", "' + esc(T(X.liga)) + ' ' + esc(n) + (ro[i] ? ', ' + esc(tx(ro[i])) : '') + '\">")
s = troca(s, "esc(n.replace(/ /g, '\\u00a0')) + '</span></a>';", "esc(n.replace(/ /g, '\\u00a0')) + '</span></a>' + (ro[i] ? '<p class=\"er-rg\">' + esc(tx(ro[i])) + '</p>' : '');")
s = troca(s, "r(' .er-gs', 'max-width:980px;margin-top:16px') +", "r(' .er-rg', 'margin:4px 0 14px;font-size:16px;line-height:1.4') +\n      r(' .er-gs', 'max-width:980px;margin-top:16px') +")
# ficha do Canadá guardada no aparelho pela versão antiga tem a região errada: não reaproveitar
s = troca(s, "return g && iso(g.k) && g.c && g.em ? g : null;", "return g && iso(g.k) && g.c && g.em && !(g.k === 'ca' && !g.c.rotulos) ? g : null;")
grava('emergencia/emergencia-1.0.3.js', s)

# ---------------- telefones do plano "Se eu não voltar"
t = json.loads(le('plano/telefones-1.json')); CAMPOS = ['geral', 'policia', 'resgate_montanha', 'resgate_mar', 'ambulancia', 'bombeiros']
for k in t['p']: t['p'][k] = t['p'][k][:4] + [P[k][c] for c in CAMPOS]
t['p']['ca'].append({**{i: [[NUN[g] for g in LG]] for i in '4589'}, '7': [[r[g] for g in LG] for r in ROT]})  # [10] = nome da região de cada número, por posição
t.update(v=2, conferido=HOJE); grava('plano/telefones-2.json', compacta(t))

# ---------------- guias de saúde
G = json.loads(le('saude/guias.json')); g = {x['id']: x for x in G['guias']}
def soma(alvo, *t):
    for k, x in zip(LG, t): alvo[k] += ' ' + x
def mais(alvo, a, b):
    """troca um trecho em cada língua"""
    for k in LG: assert alvo[k].count(a[k]) == 1, (k, a[k]); alvo[k] = alvo[k].replace(a[k], b[k])
def lida(guia, *pedacos):
    for f in g[guia]['fontes']:
        if any(p in f['url'] for p in pedacos): f['conferido'] = HOJE
    g[guia]['conferido'] = min(f['conferido'] for f in g[guia]['fontes'])
def fonte(guia, nome, url): g[guia]['fontes'].append({'nome': nome, 'url': url, 'conferido': HOJE})

# altitude
mais(g['altitude']['itens'][4], q4('se piorarem com descanso, desça', 'if they get worse with rest, go down', 'si empeoran con el descanso, baja', 's’ils s’aggravent au repos, redescendez'),
     q4('se piorarem, ou se não passarem em um ou dois dias de descanso, desça', 'if they get worse, or have not gone after a day or two of rest, go down', 'si empeoran, o si no se van tras uno o dos días de descanso, baja', 's’ils s’aggravent, ou s’ils persistent après un ou deux jours de repos, redescendez'))
g['altitude']['itens'].append(q4(
    'Grávidas devem evitar altitude nos três primeiros meses e não dormir acima de 3.000 m. Criança pequena não sabe dizer que está mal: se ficar irritada, sem fome ou sonolenta, não suba.',
    'Pregnant women should avoid high altitude in the first three months and not sleep above 3,000 m. A small child cannot say they feel ill: if they are irritable, not eating or drowsy, do not go higher.',
    'Las embarazadas deben evitar la altitud en los tres primeros meses y no dormir por encima de 3.000 m. Un niño pequeño no sabe decir que está mal: si está irritable, sin hambre o somnoliento, no subas.',
    'Les femmes enceintes devraient éviter l’altitude les trois premiers mois et ne pas dormir au-dessus de 3 000 m. Un jeune enfant ne sait pas dire qu’il va mal : s’il est irritable, sans appétit ou somnolent, ne montez pas.'))
lida('altitude', 'cdc.gov', 'travelhealthpro')
# malária
soma(g['malaria-mosquitos']['itens'][1], 'Grávidas devem evitar áreas com malária sempre que puderem, e crianças pequenas correm mais risco.', 'Pregnant women should avoid malaria areas whenever they can, and small children are at higher risk.', 'Las embarazadas deben evitar las zonas con malaria siempre que puedan, y los niños pequeños corren más riesgo.', 'Les femmes enceintes devraient éviter les zones de paludisme autant que possible, et les jeunes enfants courent plus de risques.')
soma(g['malaria-mosquitos']['alerta'][0], 'Não espere: sem tratamento, a forma mais grave pode matar em 24 horas.', 'Do not wait: without treatment, the most serious form can kill within 24 hours.', 'No esperes: sin tratamiento, la forma más grave puede matar en 24 horas.', 'N’attendez pas : sans traitement, la forme la plus grave peut tuer en 24 heures.')
lida('malaria-mosquitos', 'who.int', 'travelhealthpro')
# água e diarreia
soma(g['agua-comida']['itens'][3], 'Ferver ou tratar não tira produtos químicos nem toxinas: não use água de perto de mina, indústria ou lavoura.', 'Boiling or treating does not remove chemicals or toxins: do not use water from near mines, factories or farmland.', 'Hervir o tratar no elimina productos químicos ni toxinas: no uses agua de cerca de minas, industrias o cultivos.', 'Faire bouillir ou traiter n’élimine ni les produits chimiques ni les toxines : n’utilisez pas l’eau proche d’une mine, d’une usine ou de cultures.')
g['agua-comida']['alerta'][2] = q4('A diarreia passa de 3 dias. Em bebê ou criança pequena, procure o médico logo: eles desidratam mais depressa.', 'The diarrhoea lasts more than 3 days. For a baby or small child, see a doctor early: they dehydrate faster.', 'La diarrea dura más de 3 días. Si es un bebé o un niño pequeño, ve pronto al médico: se deshidratan más rápido.', 'La diarrhée dure plus de 3 jours. Pour un bébé ou un jeune enfant, consultez vite : ils se déshydratent plus rapidement.')
g['agua-comida']['alerta'].append(q4('Urina pouco, boca seca ou tontura ao ficar de pé: são sinais de desidratação. Grávida com febre também deve ir logo ao médico.', 'Little urine, a dry mouth or dizziness on standing up: these are signs of dehydration. A pregnant woman with a fever should also see a doctor quickly.', 'Orina escasa, boca seca o mareo al ponerte de pie: son señales de deshidratación. Una embarazada con fiebre también debe ir pronto al médico.', 'Urine rare, bouche sèche ou vertige en se levant : ce sont des signes de déshydratation. Une femme enceinte qui a de la fièvre doit aussi consulter vite.'))
fonte('agua-comida', 'CDC: Food Poisoning, When to See a Doctor', 'https://www.cdc.gov/food-safety/signs-symptoms/index.html')
lida('agua-comida', 'water-treatment-hiking', 'travelers-diarrhea')
# frio
g['frio']['itens'][2] = q4(
    'Tremor forte, mãos desajeitadas, fala enrolada ou confusão: qualquer um desses sinais pode ser hipotermia. Chame socorro. Abrigue a pessoa, troque a roupa molhada por seca e cubra com cobertores, também a cabeça. Não esfregue a pele, não dê álcool e não use banho quente.',
    'Strong shivering, clumsy hands, slurred speech or confusion: any one of these can be hypothermia. Call for help. Get the person to shelter, swap wet clothes for dry ones and cover them with blankets, head included. Do not rub the skin, give alcohol or use a hot bath.',
    'Temblor fuerte, manos torpes, habla pastosa o confusión: cualquiera de estas señales puede ser hipotermia. Pide ayuda. Lleva a la persona a un refugio, cámbiale la ropa mojada por seca y cúbrela con mantas, también la cabeza. No le frotes la piel, no le des alcohol y no uses un baño caliente.',
    'Forts frissons, gestes maladroits, élocution difficile ou confusion : un seul de ces signes peut indiquer une hypothermie. Appelez les secours. Mettez la personne à l’abri, remplacez les vêtements mouillés par des secs et couvrez-la, tête comprise. Ne frottez pas la peau, ne donnez pas d’alcool et n’utilisez pas de bain chaud.')
soma(g['frio']['itens'][3], 'Descongele em água morna, de 37 a 39 °C, nunca em fogo ou aquecedor, e não esfregue. Procure um médico na hora: alguns tratamentos só funcionam nos primeiros dois dias.', 'Thaw it in warm water at 37 to 39 °C, never with a fire or heater, and do not rub it. See a doctor right away: some treatments only work in the first two days.', 'Descongela en agua tibia, de 37 a 39 °C, nunca con fuego ni calefactor, y no frotes. Ve al médico de inmediato: algunos tratamientos solo funcionan en los dos primeros días.', 'Réchauffez-la dans de l’eau tiède, de 37 à 39 °C, jamais avec un feu ou un radiateur, et ne frottez pas. Consultez aussitôt : certains traitements n’agissent que dans les deux premiers jours.')
soma(g['frio']['alerta'][0], 'Se o tremor parar e a pessoa ficar sonolenta, o caso piorou.', 'If shivering stops and the person gets drowsy, it is getting worse.', 'Si deja de temblar y se queda somnolienta, está empeorando.', 'Si les frissons cessent et que la personne somnole, son état s’aggrave.')
g['frio']['alerta'][1] = q4('Pele dura, dormente, inchada, arroxeada ou com bolhas: pode ser congelamento. Procure socorro sem esperar melhorar.', 'Skin that is hard, numb, swollen, bluish or blistered: it may be frostbite. Get help without waiting for it to improve.', 'Piel dura, entumecida, hinchada, amoratada o con ampollas: puede ser congelación. Busca ayuda sin esperar a que mejore.', 'Peau dure, engourdie, gonflée, bleuie ou avec des cloques : ce peut être une gelure. Cherchez du secours sans attendre une amélioration.')
fonte('frio', 'NHS: Hypothermia', 'https://www.nhs.uk/conditions/hypothermia'); fonte('frio', 'NHS: Frostbite', 'https://www.nhs.uk/conditions/frostbite/'); fonte('frio', 'nidirect: Hypothermia', 'https://nidirect.gov.uk/node/11474')
lida('frio', 'heat-and-cold')
# calor
soma(g['calor']['itens'][1], 'No calor forte, não caminhe das 10h às 16h.', 'In strong heat, do not walk between 10 am and 4 pm.', 'Con mucho calor, no camines de 10 a 16 h.', 'Par forte chaleur, ne marchez pas entre 10 h et 16 h.')
soma(g['calor']['itens'][4], 'Se não melhorar em 30 minutos, chame socorro.', 'If there is no improvement in 30 minutes, call for help.', 'Si no mejora en 30 minutos, pide ayuda.', 'Sans amélioration en 30 minutes, appelez les secours.')
g['calor']['itens'].append(q4('Crianças pequenas, grávidas, quem tem mais de 65 anos e quem tem doença do coração, do pulmão ou dos rins passam mal mais depressa: escolha passeio curto e à sombra.', 'Small children, pregnant women, people over 65 and people with heart, lung or kidney disease fall ill faster: choose a short, shaded outing.', 'Los niños pequeños, las embarazadas, los mayores de 65 años y quienes tienen una enfermedad del corazón, del pulmón o de los riñones enferman más rápido: elige una salida corta y a la sombra.', 'Les jeunes enfants, les femmes enceintes, les plus de 65 ans et les personnes ayant une maladie du cœur, des poumons ou des reins tombent malades plus vite : choisissez une sortie courte et à l’ombre.'))
soma(g['calor']['alerta'][1], 'Se houver como, ponha a pessoa em água fria, sempre segurando e com a cabeça fora da água: é o que esfria mais rápido. Não dê bebida a quem está confuso ou desmaiado.', 'If you can, put the person in cold water, always holding them with the head above water: nothing cools faster. Do not give drinks to someone who is confused or has passed out.', 'Si es posible, mete a la persona en agua fría, sujetándola siempre y con la cabeza fuera: es lo que enfría más rápido. No des de beber a quien está confuso o desmayado.', 'Si possible, plongez la personne dans l’eau froide en la tenant toujours, la tête hors de l’eau : c’est ce qui refroidit le plus vite. Ne donnez pas à boire à une personne confuse ou évanouie.')
fonte('calor', 'NHS: Heat exhaustion and heatstroke', 'https://www.nhs.uk/conditions/heat-exhaustion-and-heatstroke/'); fonte('calor', 'National Park Service: Hike Smart', 'https://home.nps.gov/grca/planyourvisit/hike-smart.htm'); fonte('calor', 'CDC: Heat and Pregnancy', 'https://www.cdc.gov/heat-health/risk-factors/heat-and-pregnancy.html')
lida('calor', 'heat-and-cold', 'climate-change-heat')
# mergulho
soma(g['mergulho']['itens'][3], 'Na gravidez, a recomendação é não mergulhar.', 'During pregnancy, the advice is not to dive.', 'Durante el embarazo, la recomendación es no bucear.', 'Pendant la grossesse, il est conseillé de ne pas plonger.')
mais(g['mergulho']['itens'][3], q4('diabetes, gravidez ou cirurgia', 'diabetes, pregnancy or recent surgery', 'diabetes, embarazo o cirugía', 'diabète, grossesse ou opération'), q4('diabetes ou cirurgia', 'diabetes or recent surgery', 'diabetes o cirugía', 'diabète ou opération'))
soma(g['mergulho']['alerta'][2], 'Enquanto espera, dê oxigênio a 100% se o barco tiver. A DAN atende em português no +55 11 3042 1157.', 'While you wait, give 100% oxygen if the boat carries it.', 'Mientras esperas, da oxígeno al 100 % si el barco lo lleva. DAN atiende en español en el +52 557 100 0540.', 'En attendant, donnez de l’oxygène à 100 % si le bateau en a.')
fonte('mergulho', 'DAN World: Contact', 'https://world.dan.org/about-dan/contact/'); fonte('mergulho', 'DAN: Pregnancy and Diving', 'https://dan.org/wp-content/uploads/2020/07/Pregnancy_and_Diving.pdf')
lida('mergulho', 'flying-after-diving', 'scuba-diving')
# guia novo: raiva
raiva = {'id': 'mordida-raiva', 'titulo': q4('Mordida de animal e raiva', 'Animal bites and rabies', 'Mordeduras de animales y rabia', 'Morsures d’animaux et rage'),
 'resumo': q4('Lave na hora com água e sabão por 15 minutos e vá ao médico no mesmo dia, mesmo que a ferida seja pequena.', 'Wash at once with soap and water for 15 minutes and see a doctor the same day, even if the wound is small.', 'Lava enseguida con agua y jabón durante 15 minutos y ve al médico el mismo día, aunque la herida sea pequeña.', 'Lavez aussitôt à l’eau et au savon pendant 15 minutes et consultez un médecin le jour même, même si la plaie est petite.'),
 'itens': [
  q4('Mordida, arranhão ou saliva na ferida, de cachorro, gato, macaco, morcego ou outro mamífero: lave na hora com água e sabão, por pelo menos 15 minutos. Se a saliva caiu nos olhos, no nariz ou na boca, enxágue bem com água limpa.', 'A bite, a scratch or saliva on a wound, from a dog, cat, monkey, bat or other mammal: wash at once with soap and water for at least 15 minutes. If saliva got into the eyes, nose or mouth, rinse well with clean water.', 'Mordedura, arañazo o saliva en una herida, de perro, gato, mono, murciélago u otro mamífero: lava enseguida con agua y jabón durante al menos 15 minutos. Si la saliva cayó en los ojos, la nariz o la boca, enjuaga bien con agua limpia.', 'Morsure, griffure ou salive sur une plaie, par un chien, un chat, un singe, une chauve-souris ou un autre mammifère : lavez aussitôt à l’eau et au savon pendant au moins 15 minutes. Si la salive a touché les yeux, le nez ou la bouche, rincez bien à l’eau propre.'),
  q4('Vá ao médico no mesmo dia. Não espere sintomas nem a volta para casa: o tratamento feito logo evita a doença, mas depois que a raiva aparece ela quase sempre mata. Já passaram dias? Vá assim mesmo: o tratamento ainda pode funcionar.', 'See a doctor the same day. Do not wait for symptoms or for your return home: treatment given quickly prevents the disease, but once rabies appears it almost always kills. Have days gone by already? Go anyway: treatment can still work.', 'Ve al médico el mismo día. No esperes a tener síntomas ni a volver a casa: el tratamiento hecho pronto evita la enfermedad, pero cuando la rabia aparece casi siempre mata. ¿Ya pasaron días? Ve igualmente: el tratamiento todavía puede funcionar.', 'Consultez un médecin le jour même. N’attendez ni les symptômes ni le retour : le traitement donné vite évite la maladie, mais une fois déclarée, la rage est presque toujours mortelle. Des jours ont déjà passé ? Allez-y quand même : le traitement peut encore agir.'),
  q4('Quem já tomou a vacina antes da viagem também precisa de novas doses.', 'If you were vaccinated before the trip, you still need more doses.', 'Si te vacunaste antes del viaje, también necesitas nuevas dosis.', 'Si vous avez été vacciné avant le voyage, il vous faut quand même de nouvelles doses.'),
  q4('Contato com morcego na pele pede médico mesmo sem marca visível: a mordida pode passar sem ser notada.', 'Contact with a bat on your skin needs a doctor even if you see no mark: the bite can go unnoticed.', 'El contacto de un murciélago con la piel exige ir al médico aunque no veas marca: la mordedura puede pasar inadvertida.', 'Le contact d’une chauve-souris avec la peau impose de consulter, même sans marque visible : la morsure peut passer inaperçue.'),
  q4('Se o hospital não tiver vacina ou soro, pergunte onde há e avise o seguro: pode ser preciso ir a outra cidade ou país.', 'If the hospital has no vaccine or immunoglobulin, ask where to find them and call your insurer: you may have to go to another city or country.', 'Si el hospital no tiene vacuna o inmunoglobulina, pregunta dónde hay y avisa a tu seguro: quizá tengas que ir a otra ciudad o país.', 'Si l’hôpital n’a ni vaccin ni immunoglobulines, demandez où en trouver et prévenez votre assurance : il faudra peut-être aller dans une autre ville ou un autre pays.'),
  q4('Para evitar: não toque nem alimente animais, mesmo mansos ou filhotes. Antes da viagem, pergunte ao médico se a vacina contra a raiva vale para o seu roteiro.', 'To avoid it: do not touch or feed animals, even tame ones or young ones. Before the trip, ask a doctor whether the rabies vaccine makes sense for your route.', 'Para evitarla: no toques ni alimentes animales, aunque sean mansos o crías. Antes del viaje, pregunta al médico si la vacuna contra la rabia conviene para tu ruta.', 'Pour l’éviter : ne touchez pas et ne nourrissez pas les animaux, même dociles ou petits. Avant le voyage, demandez à un médecin si le vaccin contre la rage est utile pour votre itinéraire.')],
 'alerta': [
  q4('Qualquer mordida, arranhão ou contato com morcego: médico no mesmo dia, mesmo que você se sinta bem.', 'Any bite, scratch or contact with a bat: see a doctor the same day, even if you feel well.', 'Cualquier mordedura, arañazo o contacto con un murciélago: médico el mismo día, aunque te sientas bien.', 'Toute morsure, griffure ou contact avec une chauve-souris : médecin le jour même, même si vous vous sentez bien.'),
  q4('Ferida funda ou sangramento que não para: chame a emergência do país.', 'A deep wound or bleeding that does not stop: call the country’s emergency number.', 'Herida profunda o sangrado que no para: llama a emergencias del país.', 'Plaie profonde ou saignement qui ne s’arrête pas : appelez les urgences du pays.')],
 'fontes': [{'nome': n, 'url': u, 'conferido': HOJE} for n, u in (('OMS / WHO: Rabies', 'https://www.who.int/news-room/fact-sheets/detail/rabies'), ('CDC Yellow Book: Rabies', 'https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/rabies.html'), ('NaTHNaC / TravelHealthPro: Rabies', 'https://travelhealthpro.org.uk/disease-details.php?dis=148'), ('HSE Ireland / HPSC: Rabies exposure', 'https://www.hpsc.ie/a-z/zoonotic/rabies/factsheet/rabiesexposure-whattodo/'))], 'conferido': HOJE}
i = [x['id'] for x in G['guias']].index('malaria-mosquitos') + 1; G['guias'].insert(i, raiva)
G.update(versao='2.0.0', conferido=min(x['conferido'] for x in G['guias'])); grava('saude/guias-2.json', compacta(frances(G)))

s = le('saude/saude-1.0.5.js')
s = '/* saude-1.0.6 (24/12/2026, conferência de segurança): = 1.0.5 + guias-2.json (guia novo de mordida e raiva; frio, calor, altitude, água, malária e mergulho corrigidos)\n   e, em cada guia, a ligação para os telefones de emergência. Desfazer: 1.0.5. */\n' + s
s = troca(s, "jget('guias').then", "jget('guias-2').then")
for a, b in (('e sete guias curtos para altitude, frio, calor, mergulho e outros riscos', 'e oito guias curtos para altitude, frio, calor, mergulho, mordida de animal e outros riscos'), ('plus seven short guides to altitude, cold, heat, diving and other', 'plus eight short guides to altitude, cold, heat, diving, animal bites and other'), ('y siete guías cortas sobre altitud, frío, calor, buceo y otros', 'y ocho guías cortas sobre altitud, frío, calor, buceo, mordeduras y otros'), ('et sept guides courts sur l’altitude, le froid, la chaleur, la plongée et d’autres', 'et huit guides courts sur l’altitude, le froid, la chaleur, la plongée, les morsures et d’autres')): s = troca(s, a, b)
s = troca(s, "    ini: ['Início', 'Home', 'Inicio', 'Accueil']", """    soc: ['Este guia não substitui o médico. Procure atendimento e, em emergência, ligue para o número do país onde você está.', 'This guide does not replace a doctor. Get medical care and, in an emergency, call the number of the country you are in.', 'Esta guía no sustituye al médico. Busca atención y, en una emergencia, llama al número del país donde estás.', 'Ce guide ne remplace pas un médecin. Faites-vous soigner et, en cas d’urgence, appelez le numéro du pays où vous êtes.'],
    socB: ['Ver telefones de emergência', 'See emergency numbers', 'Ver teléfonos de emergencia', 'Voir les numéros d’urgence'],
    ini: ['Início', 'Home', 'Inicio', 'Accueil']""")
s = troca(s, "join('') + '</ul></div>' + fontes(g.fontes, g.conferido)", "join('') + '</ul></div><p class=\"sv-soc\">' + esc(T(X.soc)) + '</p><p><a class=\"sv-bt\" href=\"' + PRE + '/emergency-numbers\">' + esc(T(X.socB)) + '</a></p>' + fontes(g.fontes, g.conferido)")
grava('saude/saude-1.0.6.js', s)
