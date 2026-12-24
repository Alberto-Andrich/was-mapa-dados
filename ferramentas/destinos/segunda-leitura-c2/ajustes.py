"""Ajustes depois das trocas: (1) correções de dossies/conferencia-seguranca/VULCOES-E-AVISOS-2026-12-24.md;
(2) frases da mesma página que contradiziam a correção. Cada item: (op, começo do elemento em português, textos nas 4 línguas).
app = acrescenta no fim do elemento; sub = (antigo, novo) dentro do elemento; set = troca o elemento; fld = campo do CMS; topo = alerta no começo."""
import re,os
from leitor import AQUI,LG
V_MD=os.path.join(AQUI,'..','..','..','dossies','conferencia-seguranca','VULCOES-E-AVISOS-2026-12-24.md')
def V(sec,n):
    t=open(V_MD,encoding='utf8').read(); b=re.search(r'^## '+str(sec)+r'\. .*?\n(.*?)(?=^## |\Z)',t,re.M|re.S)[1]
    L=re.findall(r'^\s*- (pt|en|es|fr): (.*)$',b,re.M); g=L[4*n:4*n+4]; assert [x[0] for x in g]==LG,(sec,n,g); return {k:v.strip() for k,v in g}
def d(pt,en,es,fr): return dict(pt=pt,en=en,es=es,fr=fr)
def par(o,n): return {l:(o[l],n[l]) for l in LG}
def junta(a,b): return {l:(a[l]+' '+b[l]).strip() for l in LG}
E={}
E['santorini-volcano']=[
 ('app','Tarde: teleférico ou escadaria',d('O teleférico está fechado até 15 de abril de 2027: até lá, só a escadaria.','The cable car is closed until April 15, 2027: until then, only the stairway.','El teleférico está cerrado hasta el 15 de abril de 2027: hasta entonces, solo la escalinata.','Le téléphérique est fermé jusqu’au 15 avril 2027 : d’ici là, seulement l’escalier.')),
 ('sub','Os degraus são escorregadios',d(('prefira caminhar ou o teleférico.','prefira caminhar, ou o teleférico quando ele reabrir (fechado até 15 de abril de 2027).'),('walk or take the cable car instead.','walk instead, or take the cable car once it reopens (closed until April 15, 2027).'),('mejor camina o usa el teleférico.','mejor camina, o usa el teleférico cuando reabra (cerrado hasta el 15 de abril de 2027).'),('préférez la marche ou le téléphérique.','préférez la marche, ou le téléphérique quand il rouvrira (fermé jusqu’au 15 avril 2027).'))),
 ('sub','O Porto Velho de Fira fica',d(('teleférico ou uma escadaria de centenas de degraus.','teleférico (fechado até 15 de abril de 2027) ou uma escadaria de quase 600 degraus.'),('take the cable car or a stairway of hundreds of steps.','take the cable car (closed until April 15, 2027) or a stairway of almost 600 steps.'),('teleférico o una escalinata de cientos de escalones.','teleférico (cerrado hasta el 15 de abril de 2027) o una escalinata de casi 600 escalones.'),('téléphérique ou escalier de plusieurs centaines de marches.','téléphérique (fermé jusqu’au 15 avril 2027) ou escalier de près de 600 marches.'))),
]
E['jalapao-state-park']=[
 ('app','Para aventureiros: fazer o Jalapão',d('Mesmo no seu carro, as dunas e a Serra do Espírito Santo pedem condutor credenciado e agendamento.','Even in your own car, the dunes and the Serra do Espírito Santo require an accredited guide and a booking.','Aunque vayas en tu coche, las dunas y la Serra do Espírito Santo exigen guía acreditado y reserva.','Même avec votre voiture, les dunes et la Serra do Espírito Santo exigent un guide agréé et une réservation.')),
]
E['marajo-island']=[
 ('sub','O leste da ilha tem campos',d(('ligada a Belém por balsa,','ligada a Belém por lancha,'),('linked to Belém by ferry,','linked to Belém by passenger boat,'),('unida a Belém por ferry,','unida a Belém por lancha,'),('reliée à Belém par bac,','reliée à Belém par vedette,'))),
]
E['chapada-dos-veadeiros-national-park']=[
 ('app','Dias 1 e 2: as duas trilhas',d('Com chuva na região, deixe o Vale da Lua de fora.','If there is rain in the area, leave out the Vale da Lua.','Con lluvia en la región, deja fuera el Vale da Lua.','S’il pleut dans la région, laissez de côté le Vale da Lua.')),
]
E['san-salvador-island']=[
 ('app','No sul da ilha, recifes rasos',d('Antes de entrar na água, leia sobre tubarões na parte de Segurança.','Before you go in the water, read about sharks in the Safety section.','Antes de entrar al agua, lee sobre los tiburones en la parte de Seguridad.','Avant d’entrer dans l’eau, lisez ce qui concerne les requins dans la partie Sécurité.')),
]
E['emas-national-park']=[
 ('sub','O parque ocupa o alto do chapadão',d(('Os acessos partem de Mineiros, Chapadão do Céu e Serranópolis.','As entradas oficiais ficam do lado de Mineiros e do lado de Chapadão do Céu.'),('Access is from Mineiros, Chapadão do Céu and Serranópolis.','The official entrances are on the Mineiros side and on the Chapadão do Céu side.'),('Los accesos salen de Mineiros, Chapadão do Céu y Serranópolis.','Las entradas oficiales están del lado de Mineiros y del lado de Chapadão do Céu.'),("On y accède depuis Mineiros, Chapadão do Céu et Serranópolis.","Les entrées officielles se trouvent du côté de Mineiros et du côté de Chapadão do Céu."))),
]
E['moremi-game-reserve']=[
 ('app','Dia 2: pista até Xakanaxa',d('Só com a pista seca e liberada: confirme com o DWNP no dia.','Only if the track is dry and open: check with the DWNP on the day.','Solo con la pista seca y abierta: confirma con el DWNP ese mismo día.','Seulement si la piste est sèche et ouverte : vérifiez auprès du DWNP le jour même.')),
]
CONF=d('Avisos e regras de segurança conferidos em 24 de dezembro de 2026.','Safety advice and rules checked on 24 December 2026.','Avisos y reglas de seguridad verificados el 24 de diciembre de 2026.','Avis et règles de sécurité vérifiés le 24 décembre 2026.')
