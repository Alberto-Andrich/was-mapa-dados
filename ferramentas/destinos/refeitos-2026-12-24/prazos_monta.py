"""Tarefa 1: monta ../../cms/fila/seg-prazos-1.json (19 guias, 4 línguas). Só troca a frase do prazo. Não grava no Webflow."""
import json,gzip,re,os,sys
sys.dont_write_bytecode=True
from motor import troca,nz,mapa
from segs import segs
from prazos_ver import B,RX,LG
IN={'pt':'só nas 72 horas antes de chegar','en':'only within the 72 hours before you arrive','es':'solo en las 72 horas previas a la llegada','fr':"seulement dans les 72 heures avant l'arrivée"}
T={
'taj-mahal-agra':[(
 ('O cartão de chegada é pela internet, até 72 horas antes.','O cartão de chegada é obrigatório, grátis e pela internet: o envio só vale nas 72 horas antes de chegar.'),
 ('The arrival card is online, up to 72 hours before.','The arrival card is compulsory, free and online: submit it only within the 72 hours before you arrive.'),
 ('La tarjeta de llegada es por internet, hasta 72 horas antes.','La tarjeta de llegada es obligatoria, gratis y por internet: envíala solo en las 72 horas previas a la llegada.'),
 ("La carte d'arrivée se fait en ligne, jusqu'à 72 heures avant.","La carte d'arrivée est obligatoire, gratuite et en ligne : envoyez-la seulement dans les 72 heures avant l'arrivée."))],
'varanasi':[(
 ('Preencha o cartão de chegada pela internet até 72 horas antes.','O cartão de chegada é obrigatório, grátis e pela internet: preencha só nas 72 horas antes de chegar.'),
 ('Fill in the arrival card online up to 72 hours before.','The arrival card is compulsory, free and online: fill it in only within the 72 hours before you arrive.'),
 ('Rellena la tarjeta de llegada por internet hasta 72 horas antes.','La tarjeta de llegada es obligatoria, gratis y por internet: rellénala solo en las 72 horas previas a la llegada.'),
 ("Remplissez la carte d'arrivée en ligne jusqu'à 72 heures avant.","La carte d'arrivée est obligatoire, gratuite et en ligne : remplissez-la seulement dans les 72 heures avant l'arrivée."))],
'ladakh':[(
 ('Preencha também o cartão de chegada pela internet, até 72 horas antes.','O cartão de chegada também é obrigatório, grátis e pela internet: preencha só nas 72 horas antes de chegar à Índia.'),
 ('Fill in the online arrival card too, up to 72 hours before landing.','The online arrival card is compulsory too, and free: fill it in only within the 72 hours before you land in India.'),
 ('Rellena también la tarjeta de llegada por internet, hasta 72 horas antes.','La tarjeta de llegada por internet también es obligatoria, y gratis: rellénala solo en las 72 horas previas a la llegada a la India.'),
 ("Remplissez aussi la carte d'arrivée en ligne, jusqu'à 72 heures avant.","La carte d'arrivée en ligne est aussi obligatoire, et gratuite : remplissez-la seulement dans les 72 heures avant l'arrivée en Inde."))],
'taroko-gorge':[(
 ('Desde outubro de 2025, o visitante também preenche um cartão de chegada pela internet, até três dias antes.','Desde outubro de 2025, o visitante também preenche um cartão de chegada pela internet, só nos três dias antes de chegar.'),
 ('Since October 2025 visitors also fill in an online arrival card, up to three days before travel.','Since October 2025 visitors also fill in an online arrival card, only within the three days before arrival.'),
 ('Desde octubre de 2025, el visitante rellena además una tarjeta de llegada por internet, hasta tres días antes.','Desde octubre de 2025, el visitante rellena además una tarjeta de llegada por internet, solo en los tres días previos a la llegada.'),
 ("Depuis octobre 2025, le visiteur remplit aussi une carte d'arrivée en ligne, jusqu'à trois jours avant.","Depuis octobre 2025, le visiteur remplit aussi une carte d'arrivée en ligne, seulement dans les trois jours avant l'arrivée."))],
'phnom-kulen':[(
 ('Há também um formulário de chegada, o e-Arrival, enviado até sete dias antes.','Quem chega de avião também envia um formulário grátis, o e-Arrival, só nos sete dias antes de chegar, em arrival.gov.kh.'),
 ('There is also an arrival form, the e-Arrival, sent up to seven days ahead.','If you arrive by air you also send a free form, the e-Arrival, only within the seven days before you arrive, at arrival.gov.kh.'),
 ('También hay un formulario de llegada, el e-Arrival, que se envía hasta siete días antes.','Si llegas en avión, envía también un formulario gratis, el e-Arrival, solo en los siete días previos a la llegada, en arrival.gov.kh.'),
 ("Il existe aussi un formulaire d'arrivée, l'e-Arrival, à envoyer dans les sept jours qui précèdent.","Si vous arrivez en avion, envoyez aussi un formulaire gratuit, l'e-Arrival, seulement dans les sept jours avant l'arrivée, sur arrival.gov.kh."))],
'jaco-island':[(
 ('Preencha a declaração eletrônica até cinco dias antes.','Preencha a declaração eletrônica da alfândega, grátis, antes de embarcar: no aeroporto também dá, com mais fila. Confirme em customs.gov.tl a partir de que dia ela pode ser enviada.'),
 ('Fill in the electronic declaration up to five days before.','Fill in the free electronic customs declaration before you board: you can also do it at the airport, with longer queues. Check at customs.gov.tl from which day it can be sent.'),
 ('Rellena la declaración electrónica hasta cinco días antes.','Rellena la declaración electrónica de aduanas, gratis, antes de embarcar: en el aeropuerto también se puede, con más cola. Confirma en customs.gov.tl desde qué día se puede enviar.'),
 ("Remplissez la déclaration électronique jusqu'à cinq jours avant.","Remplissez la déclaration électronique de la douane, gratuite, avant d'embarquer : c'est aussi possible à l'aéroport, avec plus d'attente. Vérifiez sur customs.gov.tl à partir de quel jour elle peut être envoyée."))],
'kathmandu-valley':[(
 ('Preencha o formulário no site da imigração até 15 dias antes, e leve dólares, mesmo que haja cartão.','Preencha o formulário no site da imigração só nos 15 dias antes de chegar, porque o recibo vence em 15 dias, e leve dólares, mesmo que haja cartão.'),
 ('Fill in the form on the immigration website up to 15 days ahead, and bring dollars, even if cards are accepted.','Fill in the form on the immigration website only within the 15 days before you arrive, because the receipt expires after 15 days, and bring dollars, even if cards are accepted.'),
 ('Rellena el formulario en la web de inmigración hasta 15 días antes, y lleva dólares, aunque acepten tarjeta.','Rellena el formulario en la web de inmigración solo en los 15 días previos a la llegada, porque el recibo caduca a los 15 días, y lleva dólares, aunque acepten tarjeta.'),
 ("Remplissez le formulaire sur le site de l'immigration jusqu'à 15 jours avant, et prenez des dollars, même si la carte est acceptée.","Remplissez le formulaire sur le site de l'immigration seulement dans les 15 jours avant l'arrivée, car le reçu expire au bout de 15 jours, et prenez des dollars, même si la carte est acceptée."))],
'baa-atoll-hanifaru-bay':[(
 ('a declaração IMUGA, gratuita, enviada até 96 horas antes.','a declaração IMUGA, gratuita, enviada só nas 96 horas antes de chegar; na saída, há outra, nas 96 horas antes de partir.'),
 ('the free IMUGA declaration, sent within the 96 hours before arrival.','the free IMUGA declaration, sent only within the 96 hours before you arrive; there is another when you leave, within the 96 hours before departure.'),
 ('la declaración IMUGA, gratuita, enviada en las 96 horas previas a la llegada.','la declaración IMUGA, gratuita, enviada solo en las 96 horas previas a la llegada; a la salida hay otra, en las 96 horas previas a la partida.'),
 ("la déclaration IMUGA, gratuite, envoyée dans les 96 heures avant l'arrivée.","la déclaration IMUGA, gratuite, envoyée seulement dans les 96 heures avant l'arrivée ; il y en a une autre au départ, dans les 96 heures qui le précèdent."))],
'bryce-canyon-national-park':[(
 ('com reserva até 6 meses antes no North Campground.','e a reserva do North Campground abre 6 meses antes da data.'),
 ('with bookings up to 6 months ahead at North Campground.','and bookings at North Campground open 6 months before the date.'),
 ('con reserva hasta 6 meses antes en North Campground.','y la reserva de North Campground se abre 6 meses antes de la fecha.'),
 ("avec réservation jusqu'à 6 mois à l'avance à North Campground.","et la réservation de North Campground ouvre 6 mois avant la date."))],
'fish-river-canyon':[(
 ('aconselha reservar até 12 meses antes.','aconselha reservar com cerca de um ano de antecedência.'),
 ('advises booking up to 12 months ahead.','advises booking about a year ahead.'),
 ('aconseja reservar hasta 12 meses antes.','aconseja reservar con cerca de un año de antelación.'),
 ("conseille de réserver jusqu'à 12 mois avant.","conseille de réserver environ un an à l'avance.")),
 (('atestado médico de até 40 dias antes.','atestado médico feito no máximo 40 dias antes da trilha.'),
 ('a medical certificate issued no more than 40 days before.','a medical certificate issued no more than 40 days before the hike.'),
 ('certificado médico de hasta 40 días antes.','certificado médico hecho como máximo 40 días antes de la ruta.'),
 ('certificat médical datant de 40 jours au plus.','certificat médical datant de 40 jours au plus le jour du départ.'))],
'grand-teton-national-park':[(
 ('O camping é reservado no Recreation.gov até 6 meses antes;','A reserva do camping abre no Recreation.gov 6 meses antes da data;'),
 ('Campsites are booked on Recreation.gov up to 6 months ahead;','Campsite bookings open on Recreation.gov 6 months before the date;'),
 ('El camping se reserva en Recreation.gov hasta 6 meses antes;','La reserva del camping se abre en Recreation.gov 6 meses antes de la fecha;'),
 ("Le camping se réserve sur Recreation.gov jusqu'à 6 mois avant ;","La réservation du camping ouvre sur Recreation.gov 6 mois avant la date ;"))],
'great-wall-of-china-beijing':[(
 ('Em Mutianyu a venda abre até 15 dias antes.','Em Mutianyu a venda abre 30 dias antes, diz o site oficial em dezembro de 2026.'),
 ('Mutianyu sells up to 15 days ahead.','At Mutianyu sales open 30 days before, says the official site in December 2026.'),
 ('En Mutianyu la venta abre hasta 15 días antes.','En Mutianyu la venta abre 30 días antes, según la web oficial en diciembre de 2026.'),
 ("À Mutianyu, la vente ouvre jusqu'à 15 jours avant.","À Mutianyu, la vente ouvre 30 jours avant, selon le site officiel en décembre 2026."))],
'kawah-ijen':[(
 ('obrigatório, emitido até 3 dias antes da visita','obrigatório, emitido no máximo 3 dias antes da visita'),
 None,
 ('obligatorio, emitido hasta 3 días antes de la visita','obligatorio, emitido como máximo 3 días antes de la visita'),
 None)],
'klondike-chilkoot-trail':[(
 ('em Whitehorse para o lado canadense, até dois dias antes de sair.','em Whitehorse para o lado canadense. No lado canadense, é nela que você recebe a permissão: faça antes de partir e confirme com a Parks Canada quantos dias antes ela vale.'),
 ('in Whitehorse for the Canadian side, up to two days before you set out.','in Whitehorse for the Canadian side. On the Canadian side, that is where you receive your permit: attend before you set out, and check with Parks Canada how many days before it counts.'),
 ('en Whitehorse para el lado canadiense, hasta dos días antes de salir.','en Whitehorse para el lado canadiense. En el lado canadiense, allí te dan el permiso: hazla antes de salir y confirma con Parks Canada cuántos días antes es válida.'),
 ('à Whitehorse pour le côté canadien, au plus deux jours avant le départ.',"à Whitehorse pour le côté canadien. Côté canadien, c'est là que vous recevez le permis : suivez-la avant de partir et vérifiez auprès de Parcs Canada combien de jours avant elle est valable.")),
 (('Devolvem a permissão inteira até 21 dias antes, e metade depois;','Devolvem a permissão inteira a quem cancela pelo menos 21 dias antes, e metade a quem cancela depois;'),
 ('You get the whole permit fee back up to 21 days before, and half after that;','You get the whole permit fee back if you cancel at least 21 days before, and half if you cancel later;'),
 ('Devuelven el permiso entero hasta 21 días antes, y la mitad después;','Devuelven el permiso entero si cancelas al menos 21 días antes, y la mitad si cancelas después;'),
 ("Le permis est remboursé en entier jusqu'à 21 jours avant, et à moitié ensuite ;","Le permis est remboursé en entier si vous annulez au moins 21 jours avant, et à moitié ensuite ;"))],
'machu-picchu':[(
 ('A partir de 1º de janeiro, dá para comprar até 365 dias antes.','A partir de 1º de janeiro, a venda de cada data abre 365 dias antes.'),
 ('From 1 January you can buy up to 365 days ahead.','From 1 January, sales for each date open 365 days before.'),
 ('Desde el 1 de enero puedes comprar hasta 365 días antes.','Desde el 1 de enero, la venta de cada fecha se abre 365 días antes.'),
 ("À partir du 1er janvier, vous pouvez acheter jusqu'à 365 jours à l'avance.","À partir du 1er janvier, la vente de chaque date ouvre 365 jours avant."))],
'mount-teide':[(
 ('As vagas abrem até 56 dias antes, às segundas-feiras, às 7h de Tenerife,','Toda segunda-feira, às 7h de Tenerife, abrem as vagas de mais uma semana, no máximo 56 dias antes da subida,'),
 ('Slots open up to 56 days ahead, on Mondays at 7 a.m. Tenerife time,','Every Monday at 7 a.m. Tenerife time, one more week of slots opens, at most 56 days before the climb,'),
 ('Las plazas se abren hasta 56 días antes, los lunes a las 7:00, hora de Tenerife,','Cada lunes a las 7:00, hora de Tenerife, se abren las plazas de una semana más, como máximo 56 días antes de la subida,'),
 ("Les places ouvrent jusqu'à 56 jours à l'avance, le lundi à 7 h, heure de Tenerife,","Chaque lundi à 7 h, heure de Tenerife, les places d'une semaine de plus ouvrent, au plus 56 jours avant la montée,"))],
'acropolis-of-athens':[(
 ('e a troca de horário vai até 2 horas antes.','e a troca de horário só é aceita pelo menos 2 horas antes da entrada.'),
 ('and you can change the slot up to 2 hours before.','and you can change the slot only at least 2 hours before entry.'),
 ('y el cambio de hora se admite hasta 2 horas antes.','y el cambio de hora solo se admite al menos 2 horas antes de la entrada.'),
 ("et l'heure se change jusqu'à 2 heures avant.","et l'heure ne se change qu'au moins 2 heures avant l'entrée."))],
'colosseum-ancient-rome':[(
 ('O nome só pode ser trocado uma vez, até sete dias antes.','O nome só pode ser trocado uma vez, pelo menos sete dias antes, e só em alguns casos, como erro de digitação ou impedimento com prova.'),
 ('The name can be changed only once, up to seven days before.','The name can be changed only once, at least seven days before, and only in some cases, such as a typing error or a documented reason.'),
 ('El nombre solo se puede cambiar una vez, hasta siete días antes.','El nombre solo se puede cambiar una vez, al menos siete días antes, y solo en algunos casos, como un error al escribirlo o un impedimento con prueba.'),
 ("Le nom ne peut être changé qu'une fois, jusqu'à sept jours avant.","Le nom ne peut être changé qu'une fois, au moins sept jours avant, et seulement dans certains cas, comme une faute de frappe ou un empêchement justifié."))],
'hegra-alula':[(
 ('Dá para cancelar com reembolso até três dias antes.','O reembolso só vale para quem cancela mais de três dias antes do passeio.'),
 ('You can cancel with a refund up to three days before.','You get a refund only if you cancel more than three days before the tour.'),
 ('Se puede cancelar con reembolso hasta tres días antes.','Solo hay reembolso si cancelas más de tres días antes de la visita.'),
 ("L'annulation est remboursée jusqu'à trois jours avant.","L'annulation n'est remboursée que plus de trois jours avant la visite."))],
}
if __name__=='__main__':
    I=[];err=0
    for s,L in T.items():
        for li,lg in enumerate(LG):
            v=B[s+'|'+lg]; h=v['fieldData']['corpo']; n0=len(segs(h))
            for par in L:
                if par[li]:
                    try: h=troca(h,par[li][0],par[li][1],lg)
                    except Exception as e: print('EXCEÇÃO',s,lg,e); err=1; continue
                    if nz(par[li][1]) not in nz(mapa(h)[0]): print('NÃO ENTROU',s,lg); err=1
            if h==v['fieldData']['corpo']: continue
            if lg=='es':   # a frase final ainda estava em usted: passa para tú
                for u,w in(('confírmelos en','confírmalos en'),('Si encuentra algo desactualizado, escriba a la WAS','Si encuentras algo desactualizado, escribe a la WAS')):
                    if u in h: assert h.count(u)==1; h=h.replace(u,w)
            assert len(segs(h))==n0; assert re.findall(r'<[a-zA-Z/][^>]*>',h)==re.findall(r'<[a-zA-Z/][^>]*>',v['fieldData']['corpo'])
            for x in re.split(r'(?<=[.!?]) ',nz(mapa(h)[0])):
                if re.search(RX[lg],x,re.I): print('AINDA',s,lg,x[-200:])
            I.append({'id':v['id'],'cmsLocaleId':v['cmsLocaleId'],'fieldData':{'corpo':h,'atualizado-em':'2026-12-24T18:00:00.000Z'}})
    print(len(I),'itens',len(T),'guias')
    if err: sys.exit('fila não gerada')
    json.dump({'colecao':'6b0837c81c01a8c7356ac72e','itens':I},open('../../cms/fila/seg-prazos-1.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
