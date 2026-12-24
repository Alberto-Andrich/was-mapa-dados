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
# declaração aduaneira da África do Sul: a SARS diz "no more than 24 hours before departure" (janela, não prazo); só o português estava ambíguo
def _so_pt(o,n,p): return dict(pt=(o,n),**{l:(p[l],p[l]) for l in('en','es','fr')})
_SARS=_so_pt('pela internet até 24 horas antes de embarcar para a África do Sul','pela internet nas 24 horas antes do último voo para a África do Sul',d('','in the 24 hours before departing for South Africa','en las 24 horas antes de salir hacia Sudáfrica','dans les 24 heures avant le départ pour l’Afrique du Sud'))
E['kruger-national-park']=[
 ('sub','Fique no carro fora das áreas',_SARS),
 ('app','Acima do rio Olifants',d('Antes de ir a Pafuri, leia o alerta na parte de Roteiros.','Before you go to Pafuri, read the warning in the Itineraries section.','Antes de ir a Pafuri, lee la alerta en la parte de Itinerarios.','Avant d’aller à Pafuri, lisez l’alerte dans la partie Itinéraires.')),
]
E['cape-town']=[
 ('sub','O Aeroporto Internacional da',_SARS),
 ('app','O bondinho aéreo, de 1929',d('A pé, vá de dia e em grupo de 4 ou mais: houve assaltos em trilhas da montanha em 2026.','On foot, go by day and in a group of 4 or more: there were muggings on the mountain’s trails in 2026.','A pie, ve de día y en grupo de 4 o más: hubo asaltos en senderos de la montaña en 2026.','À pied, allez-y de jour et à 4 ou plus : il y a eu des agressions sur les sentiers de la montagne en 2026.')),
]
E['ojos-del-salado']=[
 ('app','De 4x4 até o Refúgio Atacama',d('Só depois de dormir algumas noites na região de Laguna Verde sem sintomas.','Only after sleeping a few nights around Laguna Verde with no symptoms.','Solo después de dormir algunas noches en la zona de Laguna Verde sin síntomas.','Seulement après avoir dormi quelques nuits autour de Laguna Verde sans symptômes.')),
 ('app','Fiambalá, em Catamarca, e a Ruta 60',d('Aqui também, durma em etapas no caminho: não suba direto para dormir acima de 4.000 metros.','Here too, sleep in stages along the way: do not go straight up to sleep above 4,000 metres.','Aquí también, duerme por etapas en el camino: no subas directo a dormir por encima de 4.000 metros.','Ici aussi, dormez par étapes en chemin : ne montez pas directement dormir au-dessus de 4 000 mètres.')),
 ('app','Copiapó e o Parque Nacional Nevado',d('Suba em etapas: não vá de Copiapó dormir direto perto de 4.000 metros.','Go up in stages: do not go straight from Copiapó to sleep near 4,000 metres.','Sube por etapas: no vayas de Copiapó a dormir directo cerca de 4.000 metros.','Montez par étapes : n’allez pas directement de Copiapó dormir près de 4 000 mètres.')),
]
E['aconcagua']=[('mes','3','lo'),('mes','11','lo')]
E['villarrica-volcano']=[
 ('fld','resumo',d(('alerta amarelo de 2026','a situação do vulcão em dezembro de 2026'),('the 2026 yellow alert','the volcano’s status in December 2026'),('alerta amarilla de 2026','la situación del volcán en diciembre de 2026'),('alerte jaune 2026','situation du volcan en décembre 2026'))),
 ('fld','descricao-seo',d(('alerta amarelo e raio restrito','situação do vulcão'),('yellow alert and restricted radius','volcano status'),('alerta amarilla y radio restringido','situación del volcán'),('alerte jaune et rayon restreint','situation du volcan'))),
 ('app','Saída de Pucón entre 6h e 8h',d('Só saia se a CONAF confirmar no dia que a subida está aberta.','Only set out if CONAF confirms on the day that the climb is open.','Sal solo si la CONAF confirma ese día que la subida está abierta.','Ne partez que si la CONAF confirme le jour même que la montée est ouverte.')),
]
E['atacama-desert']=[
 ('app','O terceiro maior campo de gêiseres',d('Vá só depois de duas ou três noites em San Pedro.','Go only after two or three nights in San Pedro.','Ve solo después de dos o tres noches en San Pedro.','Allez-y seulement après deux ou trois nuits à San Pedro.')),
 ('app','Lagunas a cerca de 4.140 m',d('Vá só depois de duas ou três noites em San Pedro.','Go only after two or three nights in San Pedro.','Ve solo después de dos o tres noches en San Pedro.','Allez-y seulement après deux ou trois nuits à San Pedro.')),
]
E['hekla']=[
 ('sub1','de aviso antes de erupções',d(('de aviso antes de erupções','de aviso antes de erupções, ou nenhum'),('of warning before eruptions','of warning before eruptions, or none'),('de aviso antes de las erupciones','de aviso antes de las erupciones, o ninguno'),('de préavis avant les éruptions','de préavis avant les éruptions, ou aucun'))),
 ('app','Uma trilha de cerca de 4 horas',d('A descida leva horas, e o aviso de erupção pode ser de minutos ou não vir: leia a parte de segurança antes de decidir.','The descent takes hours, and the warning of an eruption may be minutes or may not come: read the safety section before you decide.','La bajada lleva horas, y el aviso de erupción puede ser de minutos o no llegar: lee la parte de seguridad antes de decidir.','La descente prend des heures, et l’alerte d’éruption peut n’être que de quelques minutes ou ne pas venir : lisez la partie sécurité avant de décider.')),
]
E['mount-etna']=[
 ('fld','resumo',d(('crateras do cume com guia','crateras do cume com guia, quando abertas'),('guided summit craters','guided summit craters when open'),('cráteres de la cumbre con guía','cráteres de la cumbre con guía, cuando están abiertos'),('cratères guidés','cratères guidés s’ils sont ouverts'))),
 ('sub','Dia 1: lado sul',d(('teleférico, 4x4 e crateras.','teleférico, 4x4 e crateras Silvestri; as do cume, só se estiverem abertas.'),('cable car, 4x4 and craters.','cable car, 4x4 and the Silvestri craters; the summit ones only if they are open.'),('teleférico, 4x4 y cráteres.','teleférico, 4x4 y cráteres Silvestri; los de la cumbre, solo si están abiertos.'),('téléphérique, 4x4 et cratères.','téléphérique, 4x4 et cratères Silvestri ; ceux du sommet, seulement s’ils sont ouverts.'))),
]
E['boiling-lake']=[
 ('fld','descricao-seo',d(('cerca de 13 km','9 a 13 km'),('the 13 km trail','the 9 to 13 km trail'),('unos 13 km','9 a 13 km'),('d’environ 13 km','de 9 à 13 km'))),
 ('app','De Titou Gorge, a trilha cruza',d('Confirme antes se ela reabriu: veja o aviso no começo da página.','Check first whether it has reopened: see the notice at the top of the page.','Confirma antes si ha reabierto: mira el aviso al comienzo de la página.','Vérifiez d’abord s’il a rouvert : voyez l’avis en haut de la page.')),
]
E['kilauea']=[
 ('set','Em 23 de dezembro de 2026, a erupção',d('A erupção vem em episódios de lava, com pausas entre um e outro. O episódio 58 acabou em 14 de dezembro de 2026, e em 23 de dezembro o vulcão estava em pausa, no nível de atenção (advisory, amarelo). O nível sobe quando a lava volta. O USGS publica as datas prováveis do próximo episódio: confira na página dele no dia.',
  'The eruption comes in lava episodes, with pauses in between. Episode 58 ended on December 14, 2026, and on December 23 the volcano was paused, at the advisory level (yellow). The level goes up when the lava returns. The USGS publishes the likely dates of the next episode: check its page on the day.',
  'La erupción llega en episodios de lava, con pausas entre uno y otro. El episodio 58 terminó el 14 de diciembre de 2026, y el 23 de diciembre el volcán estaba en pausa, en el nivel de aviso (advisory, amarillo). El nivel sube cuando vuelve la lava. El USGS publica las fechas probables del próximo episodio: consulta su página ese mismo día.',
  'L’éruption se produit par épisodes de lave, séparés par des pauses. L’épisode 58 s’est terminé le 14 décembre 2026, et le 23 décembre le volcan était en pause, au niveau de vigilance (advisory, jaune). Le niveau monte quand la lave revient. L’USGS publie les dates probables du prochain épisode : consultez sa page le jour même.')),
 ('app','Os dois vulcões gigantes da ilha',d('O topo do Mauna Kea passa de 4.200 m: leia os cuidados com a altitude no roteiro de uma semana.','The top of Mauna Kea is above 4,200 m: read the altitude precautions in the one-week itinerary.','La cima del Mauna Kea supera los 4.200 m: lee los cuidados con la altitud en el itinerario de una semana.','Le sommet du Mauna Kea dépasse 4 200 m : lisez les précautions d’altitude dans l’itinéraire d’une semaine.')),
 ('app','O topo, a mais de 4 mil metros',d('Leia antes os cuidados com a altitude, no roteiro de uma semana.','First read the altitude precautions in the one-week itinerary.','Lee antes los cuidados con la altitud, en el itinerario de una semana.','Lisez d’abord les précautions d’altitude, dans l’itinéraire d’une semaine.')),
 ('app','Dias 5 a 7: Kona',d('Se mergulhar com cilindro, espere pelo menos 18 horas antes de voar (DAN).','If you scuba dive, wait at least 18 hours before flying (DAN).','Si buceas con botella, espera al menos 18 horas antes de volar (DAN).','Si vous plongez avec bouteille, attendez au moins 18 heures avant de prendre l’avion (DAN).')),
]
E['pico-da-neblina-national-park']=[
 ('topo','',d('Antes de tudo: os Estados Unidos dizem para não viajar a menos de 160 km das fronteiras do Brasil com a Venezuela e a Colômbia (31/08/2026), e o pico fica nessa faixa. O Reino Unido só aceita viagem essencial pelo rio Negro acima de Barcelos (23/12/2026). Leia a parte de Segurança antes de pagar.',
  'First of all: the United States says not to travel within 160 km of Brazil’s borders with Venezuela and Colombia (31/08/2026), and the peak lies in that strip. The United Kingdom advises against all but essential river travel on the Rio Negro above Barcelos (23/12/2026). Read the Safety section before you pay.',
  'Antes que nada: Estados Unidos dice que no se viaje a menos de 160 km de las fronteras de Brasil con Venezuela y Colombia (31/08/2026), y el pico está en esa franja. El Reino Unido solo acepta viajes esenciales por el río Negro más arriba de Barcelos (23/12/2026). Lee la parte de Seguridad antes de pagar.',
  'Avant tout : les États-Unis demandent de ne pas aller à moins de 160 km des frontières du Brésil avec le Venezuela et la Colombie (31/08/2026), et le pic se trouve dans cette bande. Le Royaume-Uni déconseille tout voyage non essentiel sur le rio Negro en amont de Barcelos (23/12/2026). Lisez la partie Sécurité avant de payer.')),
 ('pre','resumo',d('Os EUA dizem para não viajar a esta faixa de fronteira, e o Reino Unido desaconselha o rio de acesso (dez. 2026).','The US says not to travel to this border strip, and the UK advises against the access river (Dec 2026).','EE. UU. dice que no se viaje a esta franja fronteriza, y el Reino Unido desaconseja el río de acceso (dic. 2026).','Les États-Unis demandent de ne pas aller dans cette bande frontalière, et le Royaume-Uni déconseille le fleuve d’accès (déc. 2026).')),
]
_FE=d('Estava fechado em 24 de dezembro de 2026: veja o boletim de acesso do parque. Não entre na água.','It was closed on December 24, 2026: see the park’s access report. Do not go in the water.','Estaba cerrado el 24 de diciembre de 2026: mira el boletín de acceso del parque. No entres en el agua.','C’était fermé le 24 décembre 2026 : voyez le bulletin d’accès du parc. N’entrez pas dans l’eau.')
_FE2=d('Fechado durante todo o ano de 2026: veja o boletim de acesso do parque.','Closed throughout 2026: see the park’s access report.','Cerrado durante todo 2026: mira el boletín de acceso del parque.','Fermé pendant toute l’année 2026 : voyez le bulletin d’accès du parc.')
E['kakadu-national-park']=[
 ('app','No sul do parque, uma trilha',_FE),('app','Uma caminhada pela mata de monção',_FE),('app','Cachoeira de cerca de 200 m',_FE2),('app','Duas quedas no fundo',_FE2),
 ('app','Passagem de concreto sobre',d('Na estação das chuvas a plataforma também pode fechar.','In the wet season the platform may close too.','En la estación de lluvias la plataforma también puede cerrar.','En saison des pluies, la plateforme peut fermer aussi.')),
 ('sub','Dia 2: Cahills Crossing',d(('Dia 2: Cahills Crossing,','Dia 2: Cahills Crossing, se a plataforma estiver aberta,'),('Day 2: Cahills Crossing,','Day 2: Cahills Crossing, if the platform is open,'),('Día 2: Cahills Crossing,','Día 2: Cahills Crossing, si la plataforma está abierta,'),('Jour 2 : Cahills Crossing,','Jour 2 : Cahills Crossing, si la plateforme est ouverte,'))),
]
E['the-baths']=[
 ('sub','St. Thomas e St. John são',d(('até 72 horas antes.','nas 72 horas antes de chegar.'),('up to 72 hours ahead.','within the 72 hours before you arrive.'),('hasta 72 horas antes.','en las 72 horas antes de llegar.'),("jusqu'à 72 heures avant.","dans les 72 heures avant l'arrivée."))),
 ('sub','O National Parks Trust mantém',d(('Do barco, nada-se até a praia.','Do barco até a praia, vá de bote ou nade com colete, acompanhado e só com mar calmo.'),('From the boat, you swim ashore.','From the boat, go ashore by dinghy or swim with a life jacket, not alone and only in calm seas.'),('Desde el barco se nada hasta la playa.','Del barco a la playa, ve en bote o nada con chaleco, acompañado y solo con mar en calma.'),('Depuis le bateau, on rejoint la plage à la nage.','Du bateau à la plage, allez en annexe ou nagez avec un gilet, accompagné et seulement par mer calme.'))),
 ('app','Praia calma no fim da trilha',d('No inverno o mar pode virar, e já houve mortes aqui: olhe a bandeira antes de entrar.','In winter the sea can turn rough, and people have died here: check the flag before you go in.','En invierno el mar puede embravecerse, y ya hubo muertes aquí: mira la bandera antes de entrar.','En hiver, la mer peut se lever, et il y a déjà eu des morts ici : regardez le drapeau avant d’entrer.')),
 ('app','As poças e o mar raso',d('Com mar agitado, não entre.','In rough seas, stay out.','Con mar agitado, no entres.','Par mer agitée, n’y entrez pas.')),
]
_TUB=d('Leia antes sobre tubarões, na parte de Segurança.','First read about sharks in the Safety section.','Lee antes sobre los tiburones, en la parte de Seguridad.','Lisez d’abord ce qui concerne les requins, dans la partie Sécurité.')
E['grace-bay']=[('app','O ponto de snorkel mais popular',_TUB),('app','Perto de Turtle Cove, cabeças',_TUB)]
E['saba']=[
 ('app','A trilha sai de Windwardside',d('O ponto mais alto estava fechado em novembro de 2026: pare na placa da escada e leia a parte de Segurança.','The highest point was closed in November 2026: stop at the sign on the stairs and read the Safety section.','El punto más alto estaba cerrado en noviembre de 2026: para en el cartel de la escalera y lee la parte de Seguridad.','Le point le plus haut était fermé en novembre 2026 : arrêtez-vous au panneau de l’escalier et lisez la partie Sécurité.')),
]
E['trunk-bay']=[
 ('app','A água calma é boa para nadar',d('No inverno, ondas perigosas podem chegar: olhe a bandeira antes de entrar.','In winter, dangerous surf can arrive: check the flag before you go in.','En invierno pueden llegar olas peligrosas: mira la bandera antes de entrar.','En hiver, des vagues dangereuses peuvent arriver : regardez le drapeau avant d’entrer.')),
]
E['itatiaia-national-park']=[
 ('sub','Dia 2: parte baixa',d(('banho no Lago Azul.','banho no Lago Azul, só se não choveu na serra.'),('a swim at Lago Azul.','a swim at Lago Azul, only if it has not rained in the hills.'),('baño en el Lago Azul.','baño en el Lago Azul, solo si no ha llovido en la sierra.'),('baignade au Lago Azul.','baignade au Lago Azul, seulement s’il n’a pas plu sur la serra.'))),
]
CONF=d('Avisos e regras de segurança conferidos em 24 de dezembro de 2026.','Safety advice and rules checked on 24 December 2026.','Avisos y reglas de seguridad verificados el 24 de diciembre de 2026.','Avis et règles de sécurité vérifiés le 24 décembre 2026.')
