"""Correções no texto novo da outra conta, feitas depois de reabrir as fontes em 24/12/2026.
Cada item: (guias, [(antigo, novo) em pt, en, es, fr], motivo). Só mexe no texto "novo" das trocas."""
def q(s,pt,en,es,fr,por): return (s.split(),dict(pt=pt,en=en,es=es,fr=fr),por)
VISTO=(('Brasileiros não precisam de visto para visita curta.','Pelas listas de viagem, brasileiros não precisam de visto para visita curta; confirme no consulado.'),
 ('Brazilians do not need a visa for a short visit.','According to travel listings, Brazilians do not need a visa for a short visit; check with the consulate.'),
 ('Los brasileños no necesitan visado para una visita corta.','Según las listas de viaje, los brasileños no necesitan visado para una visita corta; confírmalo en el consulado.'),
 ('Les Brésiliens n’ont pas besoin de visa pour un court séjour.','Selon les listes de voyage, les Brésiliens n’ont pas besoin de visa pour un court séjour ; vérifiez auprès du consulat.'))
COR=[
q('pitons-saint-lucia corcovado-national-park tortuguero-national-park panama-canal central-suriname-nature-reserve',*VISTO,'isenção de visto só achada em fonte não oficial'),
q('marquesas-islands tahiti',
 ('um site comercial (Sherpa) diz que brasileiros entram sem visto por até 90 dias; confirme no France-Visas, porque o território tem regra própria','o governo francês informou em 2014 que brasileiros não precisam de visto para menos de 3 meses nos territórios franceses de fora da Europa, menos a Guiana Francesa; confirme no France-Visas'),
 ('a commercial site (Sherpa) says Brazilians enter without a visa for up to 90 days; check on France-Visas, because the territory has its own rule','the French government stated in 2014 that Brazilians need no visa for stays under 3 months in France’s territories outside Europe, except French Guiana; check on France-Visas'),
 ('un sitio comercial (Sherpa) dice que los brasileños entran sin visado hasta 90 días; confírmalo en France-Visas, porque el territorio tiene su propia regla','el gobierno francés informó en 2014 de que los brasileños no necesitan visado para menos de 3 meses en los territorios franceses de fuera de Europa, salvo la Guayana Francesa; confírmalo en France-Visas'),
 ('un site commercial (Sherpa) indique que les Brésiliens entrent sans visa jusqu’à 90 jours ; vérifiez sur France-Visas, car le territoire a sa propre règle','le gouvernement français a indiqué en 2014 que les Brésiliens sont dispensés de visa pour moins de 3 mois dans les territoires français hors d’Europe, sauf en Guyane ; vérifiez sur France-Visas'),'resposta do governo à Assembleia Nacional, 11/03/2014'),
q('marquesas-islands tahiti',
 ('e de socorro limitado fora do Taiti','e de ambulância pouco confiável fora do Taiti, de Moorea e de Bora Bora'),
 ('and limited emergency response outside Tahiti','and unreliable ambulances outside Tahiti, Moorea and Bora Bora'),
 ('y de socorro limitado fuera de Tahití','y de ambulancias poco fiables fuera de Tahití, Moorea y Bora Bora'),
 ('et des secours limités hors de Tahiti','et des ambulances peu fiables hors de Tahiti, Moorea et Bora Bora'),'travel.state.gov cita as três ilhas'),
q('pitons-saint-lucia',
 ('Preencha o formulário eletrônico de entrada até 3 dias antes de chegar.','Preencha o formulário eletrônico de entrada nos 3 dias antes de chegar.'),
 ('Fill in the electronic entry form up to 3 days before you arrive.','Fill in the electronic entry form in the 3 days before you arrive.'),
 ('Rellena el formulario electrónico de entrada hasta 3 días antes de llegar.','Rellena el formulario electrónico de entrada en los 3 días antes de llegar.'),
 ('Remplissez le formulaire électronique d’entrée jusqu’à 3 jours avant l’arrivée.','Remplissez le formulaire électronique d’entrée dans les 3 jours avant l’arrivée.'),'é janela, não prazo: "no more than 3 days before arrival" (gov.uk)'),
q('central-suriname-nature-reserve',
 ('em icf.sr, até 3 dias antes de chegar e outra vez antes de sair','em icf.sr, nos 3 dias antes de chegar e outra vez nos 3 dias antes de sair'),
 ('at icf.sr, up to 3 days before you arrive and again before you leave','at icf.sr, in the 3 days before you arrive and again in the 3 days before you leave'),
 ('en icf.sr, hasta 3 días antes de llegar y otra vez antes de salir','en icf.sr, en los 3 días antes de llegar y otra vez en los 3 días antes de salir'),
 ('sur icf.sr, jusqu’à 3 jours avant l’arrivée, puis de nouveau avant le départ','sur icf.sr, dans les 3 jours avant l’arrivée, puis de nouveau dans les 3 jours avant le départ'),'é janela, não prazo (gov.uk)'),
q('vallee-de-mai-nature-reserve',
 ('seychelles.govtas.com, até 30 dias antes da chegada','seychelles.govtas.com, nos 30 dias antes da chegada'),
 None,None,None,'é janela, não prazo (gov.uk); só o português estava ambíguo'),
q('pitons-saint-lucia',
 ('Não faça snorkel sozinho: em fevereiro de 2025, um turista de 83 anos se afogou em Anse Chastanet.','Não faça snorkel sozinho. Em fevereiro de 2025, um turista de 83 anos morreu depois de fazer snorkel em Anse Chastanet, e a polícia investigava afogamento.'),
 ('Do not snorkel alone: in February 2025, an 83-year-old tourist drowned at Anse Chastanet.','Do not snorkel alone. In February 2025, an 83-year-old tourist died after snorkelling at Anse Chastanet, and police were investigating a drowning.'),
 ('No hagas esnórquel solo: en febrero de 2025, un turista de 83 años se ahogó en Anse Chastanet.','No hagas esnórquel solo. En febrero de 2025, un turista de 83 años murió después de hacer esnórquel en Anse Chastanet, y la policía investigaba un ahogamiento.'),
 ('Ne faites pas de snorkeling seul : en février 2025, un touriste de 83 ans s’est noyé à Anse Chastanet.','Ne faites pas de snorkeling seul. En février 2025, un touriste de 83 ans est mort après avoir fait du snorkeling à Anse Chastanet, et la police enquêtait sur une noyade.'),'a fonte fala em afogamento suspeito, em investigação'),
q('christoffelpark arikok pitons-saint-lucia defensores-del-chaco-national-park',
 ('Pele quente e seca','Pele muito quente, seca ou suada'),('Hot, dry skin','Very hot skin, dry or sweaty'),('La piel caliente y seca','La piel muy caliente, seca o sudada'),('Une peau chaude et sèche','Une peau très chaude, sèche ou en sueur'),'CDC: na insolação a pele pode estar seca ou suada'),
q('uluru-kata-tjuta-national-park',
 ('coma algo salgado ou use soro','alterne com soro de reidratação'),('eat something salty or use rehydration salts','alternate with an oral rehydration drink'),('come algo salado o usa suero','alterna con suero de rehidratación'),('mangez salé ou prenez une solution de réhydratation','alternez avec une solution de réhydratation'),'a ficha do parque manda alternar com eletrólitos; não fala em sal'),
q('fiordland-national-park milford-track waitomo-caves',
 ('e lembram que chuva forte, enchente, deslizamento e terremoto podem fechar estradas sem aviso','e lembram que a chuva forte pode causar enxurrada, deslizamento e bloqueio de estrada a qualquer hora'),
 ('and notes that heavy rain, floods, landslides and earthquakes can close roads without warning','and notes that heavy rain can cause flash floods, landslides and road blockages at any time'),
 ('y recuerda que la lluvia fuerte, las inundaciones, los deslizamientos y los terremotos pueden cerrar carreteras sin aviso','y recuerda que la lluvia fuerte puede causar crecidas, deslizamientos y cortes de carretera en cualquier momento'),
 ('et rappellent que fortes pluies, inondations, glissements de terrain et séismes peuvent fermer des routes sans prévenir','et rappellent que de fortes pluies peuvent provoquer à tout moment crues, glissements de terrain et routes coupées'),'texto do travel.state.gov'),
q('le-morne-brabant',
 ('Um estudante alemão de 20 anos morreu ao cair','Em 12 de agosto de 2025, um estudante alemão de 20 anos morreu ao cair'),
 ('A 20-year-old German student died after falling','On 12 August 2025, a 20-year-old German student died after falling'),
 ('Un estudiante alemán de 20 años murió al caer','El 12 de agosto de 2025, un estudiante alemán de 20 años murió al caer'),
 ('Un étudiant allemand de 20 ans est mort après','Le 12 août 2025, un étudiant allemand de 20 ans est mort après'),'data achada na imprensa de Maurício (allAfrica, 17/08/2025)'),
q('torres-del-paine-national-park',
 ('em página de 3 de dezembro de 2026','em página de dezembro de 2026'),('on a page dated 3 December 2026','on a page dated December 2026'),('en una página del 3 de diciembre de 2026','en una página de diciembre de 2026'),('sur une page du 3 décembre 2026','sur une page de décembre 2026'),'a página de segurança traz 15 de dezembro'),
q('defensores-del-chaco-national-park',
 ('Na entrada, confira se carimbaram o passaporte ou registraram a sua chegada.','Na entrada, confira se carimbaram o passaporte: quem sai sem o registro de entrada paga multa.'),
 ('At the border, make sure your passport is stamped or your arrival is registered.','At the border, make sure your passport is stamped: anyone leaving with no entry record is fined.'),
 ('Al entrar, comprueba que sellaron el pasaporte o registraron tu llegada.','Al entrar, comprueba que sellaron el pasaporte: quien sale sin registro de entrada paga una multa.'),
 ('À l’entrée, vérifiez que votre passeport est tamponné ou votre arrivée enregistrée.','À l’entrée, vérifiez que votre passeport est tamponné : sans trace d’entrée, vous payez une amende à la sortie.'),'gov.uk, 17/12/2026'),
q('kaieteur-national-park',
 ('Ambulância: 913. Esses números podem não funcionar: anote','Ambulância: 913, segundo o Reino Unido; os EUA indicam o 912. Se um não atender, tente o outro. Anote'),
 ('Ambulance: 913. These numbers may not work: write down','Ambulance: 913, according to the UK; the US gives 912. If one does not answer, try the other. Write down'),
 ('Ambulancia: 913. Estos números pueden no funcionar: anota','Ambulancia: 913, según el Reino Unido; Estados Unidos indica el 912. Si uno no responde, prueba el otro. Anota'),
 ('Ambulance : 913. Ces numéros peuvent ne pas marcher : notez','Ambulance : 913, selon le Royaume-Uni ; les États-Unis indiquent le 912. Si l’un ne répond pas, essayez l’autre. Notez'),'nenhuma fonte diz que os números falham; as duas divergem na ambulância'),
q('denali-national-park-and-preserve',
 ('e houve sete resgates por mal de altitude grave e cinco por congelamento grave. Acima de 3.000 m, não ganhe mais de 300 m por dia.','e em só 15 dias o parque retirou sete pessoas com mal de altitude grave e cinco com congelamento grave. Acima de 3.000 m, não suba mais de 500 m por dia na altitude de dormir e pare um dia a mais a cada 1.000 m (CDC).'),
 ('and there were seven rescues for severe altitude illness and five for severe frostbite. Above 3,000 m, do not gain more than 300 m a day.','and in just 15 days the park evacuated seven people with severe altitude illness and five with severe frostbite. Above 3,000 m, do not raise your sleeping altitude by more than 500 m a day, and take an extra day for every 1,000 m (CDC).'),
 ('y hubo siete rescates por mal de altura grave y cinco por congelación grave. Por encima de 3.000 m, no ganes más de 300 m al día.','y en solo 15 días el parque evacuó a siete personas con mal de altura grave y a cinco con congelación grave. Por encima de 3.000 m, no subas más de 500 m al día en la altitud de dormir y para un día más cada 1.000 m (CDC).'),
 ('et il y a eu sept secours pour mal des montagnes grave et cinq pour gelures graves. Au-dessus de 3 000 m, ne gagnez pas plus de 300 m par jour.','et en 15 jours seulement le parc a évacué sept personnes pour mal des montagnes grave et cinq pour gelures graves. Au-dessus de 3 000 m, ne montez pas de plus de 500 m par jour pour dormir, et ajoutez un jour de repos tous les 1 000 m (CDC).'),'balanço do NPS (os números são de 15 dias) e CDC Yellow Book 2026'),
q('alaska',
 ('o nível era 1, parada ou em movimento lento','o nível era 1, sem sinal de deslizamento grande em curso'),('it was at level 1, stable or moving slowly','it was at level 1, with no sign of large-scale movement'),('el nivel era 1, estable o en movimiento lento','el nivel era 1, sin señales de un gran deslizamiento en curso'),('il était au niveau 1, stable ou en mouvement lent','il était au niveau 1, sans signe de grand mouvement en cours'),'texto do serviço geológico do Alasca'),
q('alaska',
 ('e em agosto de 2026 houve pedido para deixar casas','e em agosto de 2026 a cidade mandou moradores se prepararem para sair de casa'),('and in August 2026 residents were asked to leave their homes','and in August 2026 the city told residents to get ready to leave their homes'),('y en agosto de 2026 se pidió a vecinos que dejaran sus casas','y en agosto de 2026 la ciudad pidió a vecinos que se prepararan para dejar sus casas'),('et en août 2026 on a demandé à des habitants de quitter leur maison','et en août 2026 la ville a demandé à des habitants de se préparer à quitter leur maison'),'prefeitura de Juneau, 11/08/2026: aviso de preparação'),
q('los-glaciares-national-park ushuaia',
 ('até 45 dias depois','até oito semanas depois'),('within 45 days','within eight weeks'),('hasta 45 días después','hasta ocho semanas después'),('dans les 45 jours','dans les huit semaines'),'OMS: de 1 a 8 semanas'),
q('antarctic-peninsula',
 ('até o resgate. Em abril de 2026','até o resgate. Saúde a bordo // Em abril de 2026'),('until you are rescued. In April 2026','until you are rescued. Health on board // In April 2026'),('hasta el rescate. En abril de 2026','hasta el rescate. Salud a bordo // En abril de 2026'),('jusqu’aux secours. En avril 2026','jusqu’aux secours. Santé à bord // En avril 2026'),'item separado, como em drake-passage'),
]
def aplica(S):
    for g,T,por in COR:
        for s in g:
            for lg,p in T.items():
                if p is None: continue
                n=0
                for t in S[s]:
                    for par in t['pares']:
                        if p[0] in par[2].get(lg,''): assert par[2][lg].count(p[0])==1; par[2][lg]=par[2][lg].replace(*p); n+=1
                assert n==1,(s,lg,n,p[0])
    return S
