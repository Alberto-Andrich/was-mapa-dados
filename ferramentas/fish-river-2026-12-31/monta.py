"""31/12/2026: revisão do guia Fish River Canyon nas 4 línguas. Lê a cópia particular (fora do repositório), escreve a fila, a volta e o grupo-b.json.
Uso: python3 ferramentas/fish-river-2026-12-31/monta.py
Depois de ver a fonte: python3 ferramentas/fish-river-2026-12-31/monta.py 4,5  (escreve fish-river-revisao-2.json nesta pasta com os itens confirmados; gravar só depois da fila 1)"""
import json,gzip,hashlib,sys
from html.parser import HTMLParser
P='ferramentas/fish-river-2026-12-31/'; COL='6b0837c81c01a8c7356ac72e'; ID='6b2c2d71c8e43fc49456282b'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
A=lambda u,t:f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a>'
S=lambda u,t:f'<p class="dw-small">{A(u,t)}</p>'
SAUDE='https://www.gov.uk/foreign-travel-advice/namibia/health'
VISTO='https://visitnamibia.com.na/plan/before-you-go/visa-information/'
LODGE='https://fishriverlodge.wa.profitroom.com/hotel/quick-facts'
T={
'pt':[
 ('ficha: taxa','280 dólares namibianos por dia, adulto estrangeiro (desde abr. 2026)','280 dólares namibianos por dia, adulto de fora da SADC; 180, da SADC (desde abr. 2026)'),
 ('rio','Cruza-se o rio mais de 20 vezes.','Cruza-se o rio cerca de 20 vezes, conforme o nível da água.'),
 ('fogueira e lodge','tratamento para a água. Quem prefere guia pode ir com o Fish River Lodge: 2 noites por 12.190 dólares namibianos em 2026, a partir de 16 anos.','tratamento para a água. Fogueira é proibida. Quem prefere guia tem outro roteiro, com outro acesso. O Fish River Lodge fica na margem oeste do cânion. A trilha clássica sai de Hobas, na margem leste, e vai até Ai-Ais. No lodge, a caminhada de 2 noites custava 12.190 dólares namibianos em 2026, a partir de 16 anos.'),
 ('taxas','280 dólares namibianos por adulto estrangeiro, uns 16 dólares americanos, e 180 por criança de 9 a 15 anos. Até 8 anos não paga.','280 dólares namibianos por adulto de fora da SADC, o bloco de países do sul da África. São uns 16 dólares americanos. A criança de 9 a 15 anos paga 180. Estrangeiros de países da SADC pagam 180, e as crianças, 100. Até 8 anos não paga.'),
 ('visto','pela internet ou na chegada. De 6 a 11','pela internet ou na chegada. Na chegada, só em postos autorizados, como o aeroporto internacional de Windhoek e a fronteira de Noordoewer. Veja a '+A(VISTO,'lista do turismo oficial')+' antes de viajar. De 6 a 11'),
 ('atestado','atestado médico feito no máximo 40 dias antes da trilha.','atestado médico recente, exigido pela NWR; confirme a validade ao reservar.'),
 ('telefone','A emergência é 112 no celular, a polícia é 10111 e a ambulância, 10177. No cânion não há sinal.','Em emergência, ligue 10111 e peça uma ambulância. Em Windhoek, ligue 211111. A orientação é do governo britânico, consultada em 31 de dezembro de 2026. A polícia também atende no 10111, e o 112 funciona no celular. No cânion não há sinal. Leve telefone por satélite e faça um seguro que cubra resgate.'),
 ('nome','quer dizer quente como fogo.','quer dizer água ardente, segundo o Ministério do Ambiente da Namíbia.'),
 ('data','Perigos naturais e de saúde conferidos em 26 de dezembro de 2026.','Perigos naturais e de saúde conferidos em 26 de dezembro de 2026. Emergência, taxas do parque e postos de visto conferidos em 31 de dezembro de 2026.'),
 ('fonte: saúde','segurança na Namíbia (10/12/2025), consultado em 23/12/2026</a></p>','segurança na Namíbia (10/12/2025), consultado em 23/12/2026</a></p>'+S(SAUDE,'Governo do Reino Unido: saúde e ambulância na Namíbia (10/12/2025), consultado em 31/12/2026')),
 ('fonte: visto','quem paga visto e quem é isento (28/05/2025)</a></p>','quem paga visto, quem é isento e postos de entrada (28/05/2025)</a></p>'+S(VISTO,'Turismo oficial da Namíbia: postos com visto na chegada (16/11/2026), consultado em 31/12/2026')),
 ('fonte: lodge','caminhada com guia do Fish River Lodge, preço de 2026</a></p>','caminhada com guia do Fish River Lodge, preço de 2026</a></p>'+S(LODGE,'Fish River Lodge: margem oeste e acesso por estrada, consultado em 31/12/2026')),
 ('fonte: nome','Ministério do Ambiente da Namíbia: o parque Ai-Ais</a>','Ministério do Ambiente da Namíbia: o parque Ai-Ais e o nome</a>'),
 ('fonte: fogueira','ficha da trilha, com o calor do verão</a>','ficha da trilha, com o calor do verão e a proibição de fogueira</a>')],
'en':[
 ('ficha: taxa','280 Namibian dollars a day, foreign adult (since Apr 2026)','280 Namibian dollars a day, adult from outside SADC; 180 from SADC (since Apr 2026)'),
 ('rio','You cross the river more than 20 times.','You cross the river about 20 times, depending on the water level.'),
 ('fogueira e lodge','something to treat water. If you prefer a guide, Fish River Lodge runs walks: 2 nights for 12,190 Namibian dollars in 2026, from age 16.','something to treat water. Campfires are not allowed. If you prefer a guide, there is a different route, with different access. Fish River Lodge is on the western rim of the canyon. The classic trail starts at Hobas, on the eastern side, and ends at Ai-Ais. At the lodge, the 2-night walk cost 12,190 Namibian dollars in 2026, from age 16.'),
 ('taxas','280 Namibian dollars for a foreign adult, about 16 US dollars, and 180 for a child aged 9 to 15. Children up to 8 go free.','280 Namibian dollars for an adult from outside SADC, the bloc of southern African countries. That is about 16 US dollars. A child aged 9 to 15 pays 180. Foreigners from SADC countries pay 180, and their children 100. Children up to 8 go free.'),
 ('visto','online or on arrival. Ages 6 to 11','online or on arrival. On arrival, only at authorised entry points, such as Windhoek’s international airport and the Noordoewer border post. See the '+A(VISTO,'official tourism list')+' before you travel. Ages 6 to 11'),
 ('atestado','a medical certificate issued no more than 40 days before the hike.','a recent medical certificate, required by NWR; confirm how long it is valid when you book.'),
 ('telefone','The emergency number is 112 from a mobile, police are on 10111 and ambulances on 10177. There is no signal in the canyon.','In an emergency, call 10111 and ask for an ambulance. In Windhoek, call 211111. This is UK Government advice, checked on 31 December 2026. Police also answer on 10111, and 112 works from a mobile. There is no signal in the canyon. Carry a satellite phone and take out insurance that covers rescue.'),
 ('nome','means hot as fire.','means burning water, according to Namibia’s Ministry of Environment.'),
 ('data','Natural and health hazards checked on 26 December 2026.','Natural and health hazards checked on 26 December 2026. Emergency numbers, park fees and visa entry points checked on 31 December 2026.'),
 ('fonte: saúde','safety and security in Namibia (10/12/2025), checked on 23/12/2026</a></p>','safety and security in Namibia (10/12/2025), checked on 23/12/2026</a></p>'+S(SAUDE,'UK Government: health and ambulances in Namibia (10/12/2025), checked on 31/12/2026')),
 ('fonte: visto','who pays for a visa and who is exempt (28/05/2025)</a></p>','who pays for a visa, who is exempt and entry points (28/05/2025)</a></p>'+S(VISTO,'Namibia’s official tourism site: entry points with visa on arrival (16/11/2026), checked on 31/12/2026')),
 ('fonte: lodge','guided walk from Fish River Lodge, 2026 price</a></p>','guided walk from Fish River Lodge, 2026 price</a></p>'+S(LODGE,'Fish River Lodge: western rim and road access, checked on 31/12/2026')),
 ('fonte: nome','Namibian Ministry of Environment: Ai-Ais park</a>','Namibian Ministry of Environment: Ai-Ais park and its name</a>'),
 ('fonte: fogueira','trail fact sheet, with summer heat</a>','trail fact sheet, with summer heat and the campfire ban</a>')],
'es':[
 ('ficha: taxa','280 dólares namibios al día, adulto extranjero (desde abr. 2026)','280 dólares namibios al día, adulto de fuera de la SADC; 180, de la SADC (desde abr. 2026)'),
 ('rio','Se cruza el río más de 20 veces.','Se cruza el río cerca de 20 veces, según el nivel del agua.'),
 ('fogueira e lodge','algo para tratar el agua. Si prefieres guía, puedes ir con el Fish River Lodge: 2 noches por 12.190 dólares namibios en 2026, desde los 16 años.','algo para tratar el agua. Las hogueras están prohibidas. Si prefieres guía, hay otro recorrido, con otro acceso. El Fish River Lodge está en el borde oeste del cañón. La ruta clásica sale de Hobas, en el lado este, y llega a Ai-Ais. En el lodge, la caminata de 2 noches costaba 12.190 dólares namibios en 2026, desde los 16 años.'),
 ('taxas','280 dólares namibios por adulto extranjero, unos 16 dólares estadounidenses, y 180 por niño de 9 a 15 años. Hasta los 8 años no se paga.','280 dólares namibios por adulto de fuera de la SADC, el bloque de países del sur de África. Son unos 16 dólares estadounidenses. Los niños de 9 a 15 años pagan 180. Los extranjeros de países de la SADC pagan 180, y sus niños, 100. Hasta los 8 años no se paga.'),
 ('visto','por internet o al llegar. De 6 a 11','por internet o al llegar. Al llegar, solo en puestos autorizados, como el aeropuerto internacional de Windhoek y la frontera de Noordoewer. Mira la '+A(VISTO,'lista del turismo oficial')+' antes de viajar. De 6 a 11'),
 ('atestado','certificado médico hecho como máximo 40 días antes de la ruta.','certificado médico reciente, exigido por la NWR; confirma su validez al reservar.'),
 ('telefone','La emergencia es el 112 desde el móvil, la policía el 10111 y la ambulancia el 10177. En el cañón no hay cobertura.','En una emergencia, llama al 10111 y pide una ambulancia. En Windhoek, llama al 211111. Es la indicación del gobierno británico, consultada el 31 de diciembre de 2026. La policía también atiende en el 10111, y el 112 funciona desde el móvil. En el cañón no hay cobertura. Lleva un teléfono por satélite y contrata un seguro que cubra el rescate.'),
 ('nome','significa caliente como el fuego.','significa agua ardiente, según el Ministerio de Medio Ambiente de Namibia.'),
 ('data','Peligros naturales y de salud verificados el 26 de diciembre de 2026.','Peligros naturales y de salud verificados el 26 de diciembre de 2026. Emergencias, tasas del parque y puestos de visado verificados el 31 de diciembre de 2026.'),
 ('fonte: saúde','seguridad en Namibia (10/12/2025), consultado el 23/12/2026</a></p>','seguridad en Namibia (10/12/2025), consultado el 23/12/2026</a></p>'+S(SAUDE,'Gobierno del Reino Unido: salud y ambulancias en Namibia (10/12/2025), consultado el 31/12/2026')),
 ('fonte: visto','quién paga visado y quién está exento (28/05/2025)</a></p>','quién paga visado, quién está exento y puestos de entrada (28/05/2025)</a></p>'+S(VISTO,'Turismo oficial de Namibia: puestos con visado al llegar (16/11/2026), consultado el 31/12/2026')),
 ('fonte: lodge','caminata con guía del Fish River Lodge, precio de 2026</a></p>','caminata con guía del Fish River Lodge, precio de 2026</a></p>'+S(LODGE,'Fish River Lodge: borde oeste y acceso por carretera, consultado el 31/12/2026')),
 ('fonte: nome','Ministerio de Medio Ambiente de Namibia: el parque Ai-Ais</a>','Ministerio de Medio Ambiente de Namibia: el parque Ai-Ais y su nombre</a>'),
 ('fonte: fogueira','ficha de la ruta, con el calor del verano</a>','ficha de la ruta, con el calor del verano y la prohibición de hogueras</a>')],
'fr':[
 ('ficha: taxa','280 dollars namibiens par jour, adulte étranger (depuis avr. 2026)','280 dollars namibiens par jour, adulte hors SADC ; 180 pour la SADC (depuis avr. 2026)'),
 ('rio','On traverse la rivière plus de 20 fois.','On traverse la rivière environ 20 fois, selon le niveau de l’eau.'),
 ('fogueira e lodge','de quoi traiter l’eau. Si vous préférez un guide, le Fish River Lodge organise des marches : 2 nuits pour 12 190 dollars namibiens en 2026, dès 16 ans.','de quoi traiter l’eau. Les feux de camp sont interdits. Si vous préférez un guide, il existe un autre parcours, avec un autre accès. Le Fish River Lodge se trouve sur le bord ouest du canyon. Le sentier classique part de Hobas, côté est, et va jusqu’à Ai-Ais. Au lodge, la marche de 2 nuits coûtait 12 190 dollars namibiens en 2026, dès 16 ans.'),
 ('taxas','280 dollars namibiens par adulte étranger, environ 16 dollars américains, et 180 par enfant de 9 à 15 ans. Jusqu’à 8 ans, c’est gratuit.','280 dollars namibiens par adulte hors SADC, le bloc des pays d’Afrique australe. Cela fait environ 16 dollars américains. Un enfant de 9 à 15 ans paie 180. Les étrangers des pays de la SADC paient 180, et leurs enfants, 100. Jusqu’à 8 ans, c’est gratuit.'),
 ('visto','en ligne ou à l’arrivée. De 6 à 11','en ligne ou à l’arrivée. À l’arrivée, seulement aux postes autorisés, comme l’aéroport international de Windhoek et la frontière de Noordoewer. Consultez la '+A(VISTO,'liste du tourisme officiel')+' avant de partir. De 6 à 11'),
 ('atestado','certificat médical datant de 40 jours au plus le jour du départ.','certificat médical récent, exigé par la NWR ; confirmez sa durée de validité en réservant.'),
 ('telefone','L’urgence est le 112 depuis un portable, la police le 10111 et l’ambulance le 10177. Dans le canyon, il n’y a pas de réseau.','En cas d’urgence, appelez le 10111 et demandez une ambulance. À Windhoek, appelez le 211111. C’est la consigne du gouvernement britannique, consultée le 31 décembre 2026. La police répond aussi au 10111, et le 112 fonctionne depuis un portable. Dans le canyon, il n’y a pas de réseau. Emportez un téléphone satellite et prenez une assurance qui couvre les secours.'),
 ('nome','veut dire chaud comme le feu.','veut dire eau brûlante, selon le ministère de l’Environnement de Namibie.'),
('data','Dangers naturels et sanitaires vérifiés le 26 décembre 2026.','Dangers naturels et sanitaires vérifiés le 26 décembre 2026. Urgences, droits d’entrée du parc et postes de visa vérifiés le 31 décembre 2026.'),
 ('fonte: saúde','sécurité en Namibie (10/12/2025), consulté le 23/12/2026</a></p>','sécurité en Namibie (10/12/2025), consulté le 23/12/2026</a></p>'+S(SAUDE,'Gouvernement du Royaume-Uni : santé et ambulances en Namibie (10/12/2025), consulté le 31/12/2026')),
('fonte: visto','qui paie le visa et qui en est exempté (28/05/2025)</a></p>','qui paie le visa, qui en est exempté et postes d’entrée (28/05/2025)</a></p>'+S(VISTO,'Tourisme officiel de Namibie : postes avec visa à l’arrivée (16/11/2026), consulté le 31/12/2026')),('fonte: lodge','marche guidée du Fish River Lodge, tarif 2026</a></p>','marche guidée du Fish River Lodge, tarif 2026</a></p>'+S(LODGE,'Fish River Lodge : bord ouest et accès par la route, consulté le 31/12/2026')),
 ('fonte: nome','Ministère de l’Environnement de Namibie : le parc Ai-Ais</a>','Ministère de l’Environnement de Namibie : le parc Ai-Ais et son nom</a>'),
('fonte: fogueira','fiche du sentier, avec la chaleur de l’été</a>','fiche du sentier, avec la chaleur de l’été et l’interdiction des feux</a>')]}

NWR='https://www.nwr.com.na/icheephu/2021/06/Hiking-Precautions.pdf'
B={
'4':{'item':'saídas de emergência','endereco':NWR,'procurar':'A lista de saídas de emergência ("emergency exits"/"escape routes"): contar quantas são e em que quilômetro. Se forem quatro, aplicar. A ficha do Ministério, sem data, na Embaixada na França, fala em só duas (km 14 e km 70, aproximadamente): há conflito, vale a mais nova da NWR.',
 'trocas':{'pt':('só duas saídas de emergência','só quatro saídas de emergência'),'en':('only two emergency exits','only four emergency exits'),'es':('solo dos salidas de emergencia','solo cuatro salidas de emergencia'),'fr':('seulement deux sorties d’urgence','seulement quatre sorties d’urgence')}},
'5':{'item':'idade mínima','endereco':NWR,'procurar':'A linha da idade ("children under ..."). Se disser que menores de 12 não podem, aplicar. A ficha do Ministério, sem data, diz menores de 13.',
 'trocas':{'pt':('mais de 12 anos','idade mínima de 12 anos'),'en':('over 12 years old','a minimum age of 12'),'es':('más de 12 años','edad mínima de 12 años'),'fr':('plus de 12 ans','âge minimum de 12 ans')}}}
CONFIRMAR=[
 {'item':'atestado: validade','endereco':NWR,'procurar':'Se a NWR escreve um prazo do atestado (os 40 dias). O texto novo não depende disso.'},
 {'item':'fogueira','endereco':NWR,'procurar':'A linha que proíbe fogo. Já aplicado na fila 1 pela ficha do Ministério (https://www.embassyofnamibia.fr/perch/resources/pdf/ai-ais-fact-sheet-fishriver-2.pdf).'},
 {'item':'taxas','endereco':'https://www.nwr.com.na/park-entrance-and-conservation-fees-2/','procurar':'O PDF "Namibia Park Entrance Fees April 2026", linha Ai-Ais: 280/180 fora da SADC, 180/100 SADC. Já aplicado na fila 1 pelo diário oficial (https://www.lac.org.na/laws/2026/8877.pdf).'}]
class H(HTMLParser):
    V={'img','br','hr','meta','link','input','source'}
    def __init__(s): super().__init__(); s.p=[]; s.e=[]
    def handle_starttag(s,t,a):
        if t not in s.V: s.p.append(t)
    def handle_endtag(s,t):
        if s.p and s.p[-1]==t: s.p.pop()
        else: s.e.append(t)
def html(c):
    x=H(); x.feed(c); return x.p+x.e
itens=[x for x in json.load(gzip.open('/home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz')) if x['id']==ID]
assert {L[x['cmsLocaleId']] for x in itens}==set(L.values()) and len(itens)==4
assert all([k for k,_,_ in T[l]]==[k for k,_,_ in T['pt']] for l in T)
def aplica(c,ts):
    for a,b in ts:
        assert c.count(a)==1,(c.count(a),a); c=c.replace(a,b)
    return c
fila,volta,fila2,escolha=[],[],[],[k for k in (sys.argv[1].split(',') if len(sys.argv)>1 else [])]
for x in sorted(itens,key=lambda x:list(L).index(x['cmsLocaleId'])):
    l=L[x['cmsLocaleId']]; c=x['fieldData']['corpo']; ts=[(a,b) for _,a,b in T[l]]
    n=aplica(c,ts); inv=[(b,a) for a,b in reversed(ts)]
    assert aplica(n,inv)==c and html(c)==html(n)==[],(l,html(c),html(n))
    assert '10177' not in n and 'utm_source' not in n and '\u2014' not in ''.join(b for _,b in ts)
    base=lambda corpo,data,t:{'id':ID,'cmsLocaleId':x['cmsLocaleId'],'slug':'fish-river-canyon','lingua':l,'antes_sha256':{'corpo':h(corpo)},'fieldData':{'atualizado-em':data},'trocas':[{'antes':a,'depois':b} for a,b in t]}
    fila.append(base(c,'2026-12-31T12:00:00.000Z',ts)); volta.append(base(n,x['fieldData']['atualizado-em'],inv))
    m=aplica(n,[B[k]['trocas'][l] for k in B]); assert html(m)==[]
    if escolha: fila2.append(base(n,'2026-12-31T12:00:00.000Z',[B[k]['trocas'][l] for k in escolha]))
    print(l,'trocas',len(ts),'tamanho',len(c),'->',len(n),'html ok, volta ok, grupo B encaixa')
W=lambda arq,o:json.dump(o,open(arq,'w'),ensure_ascii=False,indent=1)
G='Guia: ferramentas/fish-river-2026-12-31/LEIA.md'
if escolha: W(P+'fish-river-revisao-2.json',{'colecao':COL,'aviso':'Itens do grupo B confirmados na fonte: '+','.join(escolha)+'. Só depois da fila 1. '+G,'itens':fila2})
else:
    W('ferramentas/cms/fila/fish-river-revisao-1.json',{'colecao':COL,'aviso':'PREPARADA em 31/12/2026, nada gravado. Revisão do guia Fish River Canyon, 4 línguas. '+G,'itens':fila})
    W(P+'desfaz-fish-river-revisao-1.json',{'colecao':COL,'aviso':'Volta da fila fish-river-revisao-1. '+G,'itens':volta})
    W(P+'grupo-b.json',{'aviso':'FORA DA FILA. Trocas redigidas sobre o texto da fila 1. Só aplicar com a fonte vista: monta.py 4,5','trocar_se_confirmar':B,'so_confirmar':CONFIRMAR})
