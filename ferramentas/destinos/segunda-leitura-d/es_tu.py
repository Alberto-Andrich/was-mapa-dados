"""Espanhol: passa a página INTEIRA de "usted" para "tú". Regras escritas a partir da lista completa de frases em usted (revista frase a frase); auditoria no fim."""
import re
from segs import segs
from es_formas import RU
# frases inteiras ou pedaços, antes das palavras soltas
F=[('Cuente con','Cuenta con'),
('cuente con barro','cuenta con barro'),
('Planifique','Planifica'),
('Calcule el','Calcula el'),
('si solo va a pasar','si solo vas a pasar'),
('Nunca bloquee el paso de un elefante y retroceda','Nunca bloquees el paso de un elefante y retrocede'),
('no deje nada a la vista y cierre','no dejes nada a la vista y cierra'),
('no deje nada en los refugios','no dejes nada en los refugios'),
('alguien que conozca su itinerario','alguien que conozca tu itinerario'),
('Viaje con un vehículo','Viaja con un vehículo'),
('Lleve el suyo','Lleva el tuyo'),
('si quiere, una mula','si quieres, una mula'),
('acéptelo','acéptalo'),
('Vuele a','Vuela a'),
('Nunca suba al glaciar','Nunca subas al glaciar'),
('registre su itinerario','registra tu itinerario'),
('abra la puerta','abre la puerta'),
('No se suba a los bloques de hielo de la playa ni dé la espalda','No te subas a los bloques de hielo de la playa ni des la espalda'),
('En caso de duda, no cruce','En caso de duda, no cruces'),
('o con su hotel','o con tu hotel'),
('pise solo donde pise el guía','pisa solo donde pise el guía'),
('No empiece después','No empieces después'),
('ni baje hasta el agua','ni bajes hasta el agua'),
('No baje al','No bajes al'),
('No se refugie','No te refugies'),
('Nunca pase las barreras','Nunca pases las barreras'),
('Nade solo si se siente seguro','Nada solo si te sientes seguro'),
('Nade solo','Nada solo'),
('en cuanto tenga la entrada','en cuanto tengas la entrada'),
('Para aventureros: haga','Para aventureros: haz'),
('siéntese junto','siéntate junto'),
('sume pasaje','suma pasaje'),
('no quede aislado','no te quedes aislado'),
('No toque, no persiga ni alimente tortugas','No toques, no persigas ni alimentes tortugas'),
('nunca pise los corales','nunca pises los corales'),
('Entre al agua solo','Entra al agua solo'),
('Mírelo solo','Míralo solo'),
('Pídalo con','Pídelo con'),
('alquile un coche o únase','alquila un coche o únete'),
('No cruce zonas','No cruces zonas'),
('no toque ni pise los corales','no toques ni pises los corales'),
('si no nada bien','si no nadas bien'),
('No suba a las rocas','No subas a las rocas'),
('No pise ni toque los corales','No pises ni toques los corales'),
('no alimente ni toque a las iguanas','no alimentes ni toques a las iguanas'),
('Si maneja,','Si manejas,'),
('No toque, no mueva ni alimente a','No toques, no muevas ni alimentes a'),
('No saque nada','No saques nada'),
('Pise solo la arena','Pisa solo la arena'),
('Vuele al','Vuela al'),
('Pase anual','§Pase anual'),
('pase anual','§pase anual'),
('pase del parque','§pase del parque'),
('Pase del parque','§Pase del parque'),
("Si encuentra algo desactualizado, escriba a la WAS","Si encuentras algo desactualizado, escribe a la WAS"),
("No se asome y tenga cuidado","No te asomes y ten cuidado"),("Vístase con respeto y no interfiera","Vístete con respeto y no interfieras"),
("No intente subir por su cuenta","No intentes subir por tu cuenta"),("no lo intente con mal tiempo","no lo intentes con mal tiempo"),
("baje si tiene dolor","baja si tienes dolor"),("Vaya con guía si no tiene experiencia","Ve con guía si no tienes experiencia"),("baje enseguida si tiene dolor","baja enseguida si tienes dolor"),
("avisos oficiales de viaje de su país","avisos oficiales de viaje de tu país"),("los avisos oficiales de su país","los avisos oficiales de tu país"),("las recomendaciones de su país","las recomendaciones de tu país"),
("No camine solo","No camines solo"),("No beba agua","No bebas agua"),("no deje basura; llévese","no dejes basura; llévate"),("toda la basura vuelve con usted","toda la basura vuelve contigo"),
("Avise a alguien de su plan y registre el ascenso con su operador","Avisa a alguien de tu plan y registra el ascenso con tu operador"),
("reglas para su pasaporte","reglas para tu pasaporte"),("no los mire fijamente ni intente tocarlos","no los mires fijamente ni intentes tocarlos"),("No vaya a la visita si está resfriado","No vayas a la visita si estás resfriado"),
("suba a su ritmo","sube a tu ritmo"),("No visite a los chimpancés si está enfermo","No visites a los chimpancés si estás enfermo"),("Use mascarilla si se la piden","Usa mascarilla si te la piden"),
("registre su ruta","registra tu ruta"),("No entre en las pistas","No entres en las pistas"),("No pise ni toque los corales; no persiga","No pises ni toques los corales; no persigas"),
("Lleve agua","Lleva agua"),("vaya con calma","ve con calma"),("vaya solo al amanecer","ve solo al amanecer"),("lleve todo lo necesario","lleva todo lo necesario"),
("póngase de espaldas al viento cuando llegue el humo y regrese si se siente mal","ponte de espaldas al viento cuando llegue el humo y regresa si te sientes mal"),("No toque el agua","No toques el agua"),
("Ceda el paso a quien carga azufre y no trate","Cede el paso a quien carga azufre y no trates"),("no corra ni balancee las cuerdas","no corras ni balancees las cuerdas"),("No vaya si tiene mucho miedo","No vayas si tienes mucho miedo"),
("avise en el albergue adónde va","avisa en el albergue adónde vas"),
("No baje del","No bajes del"),("Programe más","Programa más"),("Vaya en coche","Ve en coche"),("bucee dentro de su nivel","bucea dentro de tu nivel"),("Avise al guardaparques si está menstruando o tiene","Avisa al guardaparques si estás menstruando o tienes"),("Nunca dé comida","Nunca des comida"),
("No alimente a","No alimentes a"),("no alimente a","no alimentes a"),("no alimente ni moleste a","no alimentes ni molestes a"),("no vaya si tiene mucho miedo","no vayas si tienes mucho miedo"),("enganche siempre","engancha siempre"),
("hágase el examen después del viaje si se lo indican","hazte el examen después del viaje si te lo indican"),("No compre ni se lleve peces","No compres ni te lleves peces"),("No intente escalar","No intentes escalar"),
("no salte ni se balancee en ellos","no saltes ni te balancees en ellos"),("No se acerque a","No te acerques a"),("no se acerque a","no te acerques a"),("no pida al conductor","no pidas al conductor"),("Consulte a su médico","Consulta a tu médico"),
("No tire nada","No tires nada"),("avise a alguien de su itinerario","avisa a alguien de tu itinerario"),("No dé de comer","No des de comer"),("aunque salga del calor","aunque salgas del calor"),("no haga fuego","no hagas fuego"),
("cerrado que pueda ensuciar","cerrado que puedas ensuciar"),("por zonas que no conoce","por zonas que no conoces"),("tenga un día de más, si puede","ten un día de más, si puedes"),("Nunca persiga, rodee ni alimente","Nunca persigas, rodees ni alimentes"),
("haga lo que diga el guía y no se asome","haz lo que diga el guía y no te asomes"),("cargue combustible","carga combustible"),("con su certificación de buceo","con tu certificación de buceo"),("No toque las","No toques las"),("No se lleve nada","No te lleves nada"),
("Si ve algo, déjelo en su lugar y avise","Si ves algo, déjalo en su lugar y avisa"),("entre usted y ellas","entre tú y ellas"),("avisos oficiales de viaje de su país","avisos oficiales de viaje de tu país"),("No lleve drones","No lleves drones")]
BOTOES=[('Explore el Mapa','Explora el Mapa'),('Conozca a','Conoce a'),('Conozca grandes','Conoce grandes'),('Conozca el destino','Conoce el destino'),('Vea este','Mira este'),('Toque el mapa','Toca el mapa'),('Toque una ruta','Toca una ruta')]
W={'llegue':'llega','desista':'desiste','duerma':'duerme','lleve':'lleva','consulte':'consulta','proteja':'protege','quédese':'quédate','mire':'mira','siga':'sigue','cambie':'cambia','participe':'participa','respete':'respeta',
'haga':'haz','toque':'toca','explore':'explora','confirme':'confirma','suba':'sube','salga':'sal','fije':'fija','maneje':'maneja','añada':'añade','reserve':'reserva','haga ':'haz ','contrate':'contrata','deje':'deja','camine':'camina','avise':'avisa',
'use':'usa','evite':'evita','incluya':'incluye','vaya':'ve','conozca':'conoce','revise':'revisa','pase':'pasa','compare':'compara','beba':'bebe','vea':'mira','entrene':'entrena','acuerde':'acuerda','cambie':'cambia','baje':'baja','cruce':'cruza',
'mantenga':'mantén','hable':'habla','pague':'paga','bucee':'bucea','pida':'pide','confírmelo':'confírmalo','confírmelos':'confírmalos','confírmelas':'confírmalas','confírmelo':'confírmalo','confírmelas':'confírmalas','consúltelo':'consúltalo','verifíquelo':'verifícalo',
'pídalos':'pídelos','crúcelos':'crúzalos','consígalo':'consíguelo','infórmese':'infórmate','registre':'registra','tenga':'ten','elija':'elige','hágase':'hazte','aléjese':'aléjate','recorra':'recorre','empiece':'empieza','tome':'toma','prefiera':'prefiere','combine':'combina','confírmela':'confírmala','pregunte':'pregunta','descanse':'descansa','desconfíe':'desconfía','guarde':'guarda','acepte':'acepta'}
# palavras que também são substantivo ou subjuntivo: só trocam em começo de oração
AMB={'use','cruce','pase','llegue','siga','salga','baje','suba','haga','vaya','deje','cambie','cobre','lleve','toque','respete','incluya','tenga','bebe','mire','fije','camine','hable','proteja','mantenga','confirme','revise','evite','explore'}
INI=r'(?:(?<=^)|(?<=[.;:¡(] )|(?<=[.;:¡(]\xa0)|(?<=, )|(?<=\by )|(?<=\be )|(?<=\bo )|(?<=\bpero )|(?<=\bantes de viajar, ))'
def passa(t):
    if t.strip()=='No alimente': return t.replace('alimente','alimentes')
    t=t.replace('altitud y tenga','altitud y §tenga')   # subjuntivo do centro de mergulho, não ordem ao leitor
    for a,b in F: t=t.replace(a,b)
    def f(m):
        w=m[0]; n=W[w.lower()]; return n[0].upper()+n[1:] if w[0].isupper() else n
    pal='|'.join(sorted(map(re.escape,{k.strip() for k in W}),key=len,reverse=True))
    t=re.sub(r'\b(?:'+'|'.join(k for k in W if re.search(r'[áéíóú]\w*(?:l[oa]s?|se)$',k))+r')\b',f,t,flags=re.I)
    return re.sub(INI+r'(?:'+pal+r')\b',f,t,flags=re.I).replace('§','')
def html_tu(h):
    partes=re.split(r'(<script\b.*?</script>|<[^>]*>)',h,flags=re.S)
    for i in range(0,len(partes),2): partes[i]=passa(partes[i])
    return ''.join(partes)
# quarta rodada: ordens em usted que sobraram em páginas já escritas em tú (frase a frase)
RESTO=[('no se lleve piedras','no te lleves piedras'),('(confirme)','(confirma)'),('Nunca cruce un río crecido; espere a','Nunca cruces un río crecido; espera a'),('Pare en los miradores','Para en los miradores'),('Escuche las instrucciones','Escucha las instrucciones'),('agáchese en la canasta, sujétese de las asas y flexione','agáchate en la canasta, sujétate de las asas y flexiona'),
('y termine antes de las 11','y termina antes de las 11'),('Cargue combustible','Carga combustible'),('alguien sobre su recorrido','alguien sobre tu recorrido'),('alguien de su plan','alguien de tu plan'),('alguien de su ruta','alguien de tu ruta'),('alguien de su recorrido','alguien de tu recorrido'),
('sume la entrada','suma la entrada'),('Verifique al reservar','Verifica al reservar'),('Agáchese, aléjate de los bordes y espere','Agáchate, aléjate de los bordes y espera'),('nunca suba solo','nunca subas solo'),('ni pise el hielo','ni pises el hielo'),('No salga del sendero, no lleve mascotas y no vuele','No salgas del sendero, no lleves mascotas y no vueles'),('no subestime','no subestimes'),
('no vaya a las rocas de la playa y preste','no vayas a las rocas de la playa y presta'),('Nunca baje del buggy','Nunca bajes del buggy'),('no saque los brazos','no saques los brazos'),('No persiga a los grupos','No persigas a los grupos'),('Llame a la alerta','Llama a la alerta'),('Escuche a los guías','Escucha a los guías'),
('no salga de las pasarelas','no salgas de las pasarelas'),('no pise ni toque los corales','no pises ni toques los corales'),('No retire ni dañe','No retires ni dañes'),('No haga fuego en la playa ni deje basura','No hagas fuego en la playa ni dejes basura'),('No haga fuego fuera','No hagas fuego fuera'),('No deje basura','No dejes basura'),('No moleste a las aves','No molestes a las aves'),('No recoja animales','No recojas animales'),
('El Paso, entre en Whites City','El Paso, entra en Whites City'),('No entre en ríos ni pozas','No entres en ríos ni pozas'),('no entre en áreas cerradas','no entres en áreas cerradas'),('No nade en rápidos','No nades en rápidos'),('No nade cerca','No nades cerca'),('No nade en los ríos','No nades en los ríos'),('No nade dentro','No nades dentro'),('nade con tiburones','nada con tiburones'),
('lleva, si puede,','lleva, si puedes,'),('Viaje en las horas más frescas','Viaja en las horas más frescas'),('no intente cruzar','no intentes cruzar'),('Compre con antelación','Compra con antelación'),('Compre la entrada','Compra la entrada'),('compre la entrada','compra la entrada'),
('No toque los corales y no se lleve','No toques los corales y no te lleves'),('sujétese a la barandilla y no baje corriendo','sujétate a la barandilla y no bajes corriendo'),('Calcule al menos','Calcula al menos'),('no fume y no use linterna','no fumes y no uses linterna'),('y con su guía antes de ir','y con tu guía antes de ir'),
('No salga de los senderos ni se lleve','No salgas de los senderos ni te lleves'),('No salga de los senderos, llévese la basura','No salgas de los senderos, llévate la basura'),('Entre temprano y evita','Entra temprano y evita'),('Anote el nombre','Anota el nombre'),('Compruebe que','Comprueba que'),('no insista','no insistas'),('Túmbese de verdad','Túmbate de verdad'),
('Obsérvelos de lejos','Obsérvalos de lejos'),('Informe a la Armada','Informa a la Armada'),('Sujétese de la baranda','Sujétate de la baranda'),('apóyese en el pasamanos','apóyate en el pasamanos'),('cierre las puertas con cuidado','cierra las puertas con cuidado'),('No reserve vuelos','No reserves vuelos'),('Tómelo antes','Tómalo antes'),('autorización de su país según','autorización de tu país según'),
('no salga del camino y no toque','no salgas del camino y no toques'),('casi para usted solo','casi para ti solo'),('dónde está usted si','dónde estás si'),('regrese desde el campamento','regresa desde el campamento'),('no vuele drones','no vueles drones'),('Lleva sus medicamentos de uso continuo e informe a','Lleva tus medicamentos de uso continuo e informa a'),('Fotografíe, pero no toque ni se lleve','Fotografía, pero no toques ni te lleves'),
('Vuelva a dormir en Aktse o acampe cerca','Vuelve a dormir en Aktse o acampa cerca'),('comparta su plan de ruta','comparte tu plan de ruta'),('deja su itinerario a','deja tu itinerario a'),('y sepa usar los tres','y aprende a usar los tres'),('y llévese todo de vuelta','y llévate todo de vuelta'),('Solo entre en ellos','Entra en ellos solo'),
('confirme con el operador antes','confirma con el operador antes'),('no alimente a zorros ni aves y llévese','no alimentes a zorros ni aves y llévate'),('Vista capas','Vístete por capas'),('Vístete por capas, guantes y ropa','Ponte capas, guantes y ropa'),('Viaje con un seguro','Viaja con un seguro'),('Salga temprano, siga la señalización y vuelva antes','Sal temprano, sigue la señalización y vuelve antes'),('Si va a la Antártida, lleve','Si vas a la Antártida, lleva'),('más aún si sigue hacia','más aún si sigues hacia'),
('Use el chaleco y siga a','Usa el chaleco y sigue a'),('Use gafas de sol','Usa gafas de sol'),('Use protector solar','Usa protector solar'),('Lleve medicamento para el mareo y siga','Lleva medicamento para el mareo y sigue'),('Lleve ropa impermeable','Lleva ropa impermeable'),('Maneje despacio','Maneja despacio'),('cada temporada: confirme antes','cada temporada: confirma antes'),('avise a alguien','avisa a alguien')]
def resto(h):
    P=re.split(r'(<script\b.*?</script>|<[^>]*>)',h,flags=re.S)
    for i in range(0,len(P),2):
        for a,b in RESTO: P[i]=re.sub(re.escape(a)+r'(?!\w)',lambda m:b,P[i])
    return ''.join(P)
def converte(N,C,ORD,X):
    for s in ORD:
        k=s+'|es'; h0=C[k]['fieldData']['corpo']
        h=N[k]['corpo']
        if 'escriba a la WAS' not in h0:   # página já em tú: só os botões do rodapé estavam em usted
            for a,b in BOTOES: h=h.replace(a,b)
            N[k]['corpo']=resto(h); continue
        N[k]['corpo']=resto(html_tu(h))
