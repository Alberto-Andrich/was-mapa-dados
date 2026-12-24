"""Espanhol: passa a página INTEIRA de "usted" para "tú". Regras escritas a partir da lista completa de frases em usted (revista frase a frase); auditoria no fim."""
import re
from segs import segs
from es_formas import RU
# frases inteiras ou pedaços, antes das palavras soltas
F=[("Si encuentra algo desactualizado, escriba a la WAS","Si encuentras algo desactualizado, escribe a la WAS"),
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
("avise en el albergue adónde va","avisa en el albergue adónde vas")]
W={'llegue':'llega','duerma':'duerme','lleve':'lleva','consulte':'consulta','proteja':'protege','quédese':'quédate','mire':'mira','siga':'sigue','cambie':'cambia','participe':'participa','respete':'respeta',
'haga':'haz','toque':'toca','explore':'explora','confirme':'confirma','suba':'sube','salga':'sal','fije':'fija','maneje':'maneja','añada':'añade','reserve':'reserva','haga ':'haz ','contrate':'contrata','deje':'deja','camine':'camina','avise':'avisa',
'use':'usa','evite':'evita','incluya':'incluye','vaya':'ve','conozca':'conoce','revise':'revisa','pase':'pasa','compare':'compara','beba':'bebe','vea':'mira','entrene':'entrena','acuerde':'acuerda','cambie':'cambia','baje':'baja','cruce':'cruza',
'mantenga':'mantén','hable':'habla','pague':'paga','bucee':'bucea','pida':'pide','confírmelo':'confírmalo','confírmelos':'confírmalos','confírmelas':'confírmalas','confírmelo':'confírmalo','confírmelas':'confírmalas','consúltelo':'consúltalo','verifíquelo':'verifícalo',
'pídalos':'pídelos','crúcelos':'crúzalos','consígalo':'consíguelo','infórmese':'infórmate','registre':'registra','tenga':'ten'}
# palavras que também são substantivo ou subjuntivo: só trocam em começo de oração
AMB={'use','cruce','pase','llegue','siga','salga','baje','suba','haga','vaya','deje','cambie','cobre','lleve','toque','respete','incluya','tenga','bebe','mire','fije','camine','hable','proteja','mantenga','confirme','revise','evite','explore'}
INI=r'(?:(?<=^)|(?<=[.;:¡(] )|(?<=[.;:¡(]\xa0)|(?<=, )|(?<=\by )|(?<=\be )|(?<=\bo )|(?<=\bpero )|(?<=\bantes de viajar, ))'
def passa(t):
    for a,b in F: t=t.replace(a,b)
    def f(m):
        w=m[0]; n=W[w.lower()]; return n[0].upper()+n[1:] if w[0].isupper() else n
    pal='|'.join(sorted(map(re.escape,{k.strip() for k in W}),key=len,reverse=True))
    t=re.sub(r'\b(?:'+'|'.join(k for k in W if re.search(r'[áéíóú]\w*(?:l[oa]s?|se)$',k))+r')\b',f,t,flags=re.I)
    return re.sub(INI+r'(?:'+pal+r')\b',f,t,flags=re.I)
def html_tu(h):
    partes=re.split(r'(<script\b.*?</script>|<[^>]*>)',h,flags=re.S)
    for i in range(0,len(partes),2): partes[i]=passa(partes[i])
    return ''.join(partes)
def converte(N,C,ORD,X):
    for s in ORD:
        k=s+'|es'; h0=C[k]['fieldData']['corpo']
        if 'escriba a la WAS' not in h0: continue
        h=N[k]['corpo']
        N[k]['corpo']=html_tu(h)
