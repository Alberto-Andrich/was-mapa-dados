"""Gera v1/menu/menu-3.55.js a partir da 3.54 (24/12/2026, chat 75). Nunca regravar depois de publicado."""
import os,json
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
s=open('v1/menu/menu-3.54.js').read()
def t(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
N=[('Natureza e lugares','Nature and places','Naturaleza y lugares','Nature et lieux'),('Gente, história e ciência','People, history and science','Gente, historia y ciencia','Gens, histoire et science'),
('Costa Rica: entre dois oceanos','Costa Rica: between two oceans','Costa Rica: entre dos océanos','Costa Rica : entre deux océans'),
('Antártica: o continente sem dono','Antarctica: the continent with no owner','Antártida: el continente sin dueño','Antarctique : le continent sans maître'),
('Nordeste da Groenlândia','Northeast Greenland','Noreste de Groenlandia','Nord-est du Groenland'),
('Pantanal: o pulso das águas','Pantanal: the pulse of the waters','Pantanal: el pulso de las aguas','Pantanal : le pouls des eaux'),
('O ano em que o Pantanal queimou','The year the Pantanal burned','El año en que el Pantanal ardió','L’année où le Pantanal a brûlé'),
('Auroras boreal e austral','Northern and southern lights','Auroras boreal y austral','Aurores boréale et australe'),
('Astrofotografia','Astrophotography','Astrofotografía','Astrophotographie'),
('Navios da ciência','Ships of science','Barcos de la ciencia','Navires de la science'),
('Passagem Noroeste','Northwest Passage','Paso del Noroeste','Passage du Nord-Ouest'),
('Cambridge Bay, no Ártico','Cambridge Bay, in the Arctic','Cambridge Bay, en el Ártico','Cambridge Bay, dans l’Arctique'),
('Huni Kuin: a gente verdadeira','Huni Kuin: the true people','Huni Kuin: la gente verdadera','Huni Kuin : le vrai peuple'),
('O tempo manda','The weather decides','El tiempo manda','C’est le temps qui commande'),
('O risco calculado','Calculated risk','El riesgo calculado','Le risque calculé'),
('Fora da sala: aventura e crianças','Outside the classroom: adventure and children','Fuera del aula: aventura y niños','Hors de la classe : l’aventure et les enfants'),
('Cavernas e mundo subterrâneo','Caves and underground','Cuevas y mundo subterráneo','Grottes et monde souterrain'),('Selvas e florestas','Jungles and rainforests','Selvas y bosques','Jungles et forêts'),('Rios e grandes descidas','Rivers and great descents','Ríos y grandes descensos','Rivières et grandes descentes'),('Espaço e estratosfera','Space and stratosphere','Espacio y estratosfera','Espace et stratosphère')]
A={l:{x[0]:x[i] for x in N} for i,l in((1,'en'),(2,'es'),(3,'fr'))}
s='''/* menu-3.55 (24/12/2026, chat 75, pedido do Alberto 19h48): = 3.54 + páginas que estavam fora de todo menu: 16 reportagens em Histórias (duas colunas de reportagens, Séries na 3a coluna e uma sugestão só; Socotra ficou fora de propósito: não é hora de convidar)
   e 4 categorias em Exploradores (cavernas, selvas, rios, espaço). Os cartões Vatnajökull, Kilimanjaro e Igor Bely iam para endereço antigo ou em rascunho: agora vão para a página certa.
   "Burocracia de viagem" vira "Antes de embarcar" e o grupo "Antes de viajar" vira "Viajar com segurança" (Alberto, 20h18).
   Levantamento: dossies/PAGINAS-FORA-DO-MENU-2026-12-24.md. Fonte: ferramentas/home/menu-355.py. Desfazer: menu-3.54.js. */
'''+s
t("function t(s){return (DT[LG]","/* v3.55 */(function(){var A="+json.dumps(A,ensure_ascii=False)+";for(var k in A)for(var x in A[k])DT[k][x]=A[k][x];var s=document.createElement('style');s.textContent='#wn-p-rep.wn-mega .wn-sug{grid-column:4 / span 1;grid-template-columns:minmax(0,1fr)}#wn-p-rep .wn-col li a{padding-top:7px;padding-bottom:7px}';document.head.appendChild(s)})();\nfunction t(s){return (DT[LG]")
i=s.index("rep:{t:'Histórias',cols:["); j=s.index(" {h:'Séries'",i)
rep='''rep:{t:'Histórias',cols:[
 {h:'Natureza e lugares',l:[['As joias vivas da Costa Rica',M+'joias-vivas-da-costa-rica'],['Costa Rica: entre dois oceanos',M+'costa-rica'],['Quantos morcegos tem o mundo?',M+'morcegos'],['Yellowstone',M+'yellowstone'],['Antártica: o continente sem dono',M+'antarctica'],['Nordeste da Groenlândia',M+'northeast-greenland'],['Pantanal: o pulso das águas',M+'pantanal'],['O ano em que o Pantanal queimou',M+'pantanal-fires-2020'],['Auroras boreal e austral',M+'auroras'],['Astrofotografia',M+'astrophotography']]},
 {h:'Gente, história e ciência',l:[['A guerra silenciosa que desenhou o mapa do mundo',M+'continentes'],['Navios da ciência',M+'science-ships',1],['Muralhas: mil anos de castelos',M+'castles'],['Inuit: viver onde o mar congela',M+'inuit'],['Cambridge Bay, no Ártico',M+'cambridge-bay'],['Passagem Noroeste',M+'northwest-passage'],['Huni Kuin: a gente verdadeira',M+'huni-kuin'],['Além do Bojador',M+'portuguese-navigators'],['Aéropostale: o correio tem de passar',M+'aeropostale'],['O tempo manda',M+'weather'],['O risco calculado',M+'calculated-risk'],['Fora da sala: aventura e crianças',M+'adventure-in-education']]},
'''
s=s[:i]+rep+s[j:]
t(""",M+'inuit',C+'6b07932dc387e756c84ecb35_inu-hero.jpg'],
 card2:['Grande reportagem','As joias vivas da Costa Rica','Rãs coloridas e a mata onde elas vivem.',M+'joias-vivas-da-costa-rica',C+'6b0acbde1f6346cca8fd4b7a_jv-frog-d.jpg']},""",",M+'inuit',C+'6b07932dc387e756c84ecb35_inu-hero.jpg']},")
t("['Ciência',GE+'-ciencia']]","['Ciência',GE+'-ciencia'],['Cavernas e mundo subterrâneo',M+'great-explorers-caves-and-underground'],['Selvas e florestas',M+'great-explorers-jungles-and-rainforests'],['Rios e grandes descidas',M+'great-explorers-rivers-and-great-descents'],['Espaço e estratosfera',M+'great-explorers-space-and-stratosphere']]")
t("M+'parque-nacional-vatnajokull'","'/destinations/vatnajokull-national-park'")
t("M+'parque-nacional-do-kilimanjaro'","'/destinations/kilimanjaro-national-park'")
t("/aventureiros-e-exploradores/igor-belly","/aventureiros-e-exploradores/igor-bely")
# "Burocracia de viagem" vira "Antes de embarcar" (Alberto, 24/12/2026, 20h18); o grupo "Antes de viajar" vira "Viajar com segurança", para não repetir
t("{h:'Antes de viajar',l:[['Burocracia de viagem','/travel-requirements',0,'O que você precisa para entrar em cada país']","{h:'Viajar com segurança',l:[['Antes de embarcar','/travel-requirements',0,'Visto, passaporte e regras de entrada']")
for a,b in((("Burocracia de viagem",'Travel paperwork','Burocracia de viaje','Formalités de voyage'),('Antes de embarcar','Before you board','Antes de embarcar','Avant d’embarquer')),
 (('O que você precisa para entrar em cada país','What you need to enter each country','Lo que necesitas para entrar en cada país','Ce qu’il faut pour entrer dans chaque pays'),('Visto, passaporte e regras de entrada','Visa, passport and entry rules','Visado, pasaporte y reglas de entrada','Visa, passeport et règles d’entrée')),
 (('Antes de viajar','Before you travel','Antes de viajar','Avant de partir'),('Viajar com segurança','Travel safely','Viajar con seguridad','Voyager en sécurité'))):
    for i in(1,2,3): t(f"'{a[0]}':'{a[i]}'",f"'{b[0]}':'{b[i]}'")
open('v1/menu/menu-3.55.js','w').write(s); print('ok',os.path.getsize('v1/menu/menu-3.55.js'))
