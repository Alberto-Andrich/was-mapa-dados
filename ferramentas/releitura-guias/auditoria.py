"""Procura, por palavra-chave, os avisos esperados (riscos.txt) na Segurança e no resto de cada guia. É triagem: quem decide é a leitura (faltas.txt).
Uso: python3 auditoria.py. FALTA = não achou; FORA = achou só fora da Segurança. Erra para os dois lados."""
import json,re,html,collections,os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import corpos
C=corpos.carrega()
def txt(h):
  h=re.sub(r'<(script|style)\b.*?</\1>',' ',h or '',flags=re.S)
  h=re.sub(r'<(br|/p|/li|/div|/h\d|/td|/tr|/summary|/section|/figcaption)[^>]*>',' \n',h)
  t=html.unescape(re.sub(r'<[^>]+>','',h)).replace('\xa0',' ')
  t=re.sub(r'[ \t]+',' ',t); return re.sub(r'\s*\n\s*','\n',t).strip()
def secs(h):
  p=re.split(r'<h2[^>]*>(.*?)</h2>',h,flags=re.S); o=[('topo',txt(p[0]))]
  for i in range(1,len(p),2): o.append((txt(p[i]),txt(p[i+1])))
  return o
RX=dict(
AL=r'mal d[ae] (altitude|montanha)|altitude|aclimat|ar rarefeito|soroche',
AV=r'avalanch|fendas?\b|crevass?e|geleiras?.{0,60}(fenda|guia|perig|risco)|(cramp|piolet)|seracs?|neve (dura|instável)',
MA=r'corrente(s|za)?\b|ressaca|ondas?\b|mar (agitado|forte|bravo|grosso|revolto|aberto|fechado)|maré|afog|salva-vidas|enjoo|bandeira',
ME=r'descompress|hiperb|DAN\b|voar (depois|logo|após)|(horas?|avião).{0,40}(mergulh)|mergulh.{0,120}(horas|voar|voo|avião)|certifica|limite.{0,30}metros',
GA=r'gases|gás\b|dióxido|enxofre|sulf|máscara|mercúrio|poeira|sílica|metano|monóxido',
ER=r'erup|vulcão (ativo|está ativo)|nível de alerta|alerta vulc|evacua|lahar|cinzas?|observatório|INGV|monitorad|interdit|explos|zona de exclusão|raio de',
CA=r'calor|insola|desidrat|leve (muita |bastante )?água|água (e|suficiente|de sobra|potável|em quantidade)|litros|protetor|sol (forte|é forte)|chapéu|sombra|hidrat',
FR=r'frio|hipoterm|congel|vento|agasalh|neblina|nevoeiro|névoa|neve|temperatura|impermeável|roupa|tempo (muda|vira)|clima muda',
AN=r'urso|leõ|leão|elefant|hipop|crocod|jacar|serpent|cobra|escorpi|tubar|água-viva|águas-vivas|medusa|dingo|caravela|carrap|macaco|babuín|búfal|bisão|bisões|alce|animais|leopard|onça|tigre|vespa|abelha|arraia|raias|morsa|foca|peixe-pedra|peixe-leão|aranha|gorila|javali|vaca|cães|raiva|lobos|rinocer|sanguessug|ouriç|guepard',
ML=r'malária|paludismo|antimalár',
DO=r'febre amarela|dengue|vacina|mosquito|repelente|ebola|esquistossom|chikungunya|carrapat|encefalite|lyme|leptospir|cólera|histoplasm|raiva|zika|raio?va|doença|hantav|bilhárzia|gripe',
QU=r'qued|caiu|cair|cai |despenh|beira|borda|penhasc|escorreg|parapeito|precip|vertig|exposta|expost[oa]s?|grade|corrimão|tropeç|íngrem|calçado|capacete|abismo|desníve|cabo de aço|ferrata',
EN=r'enchente|tromba|cabeça d|inunda|enxurrad|chuvas? forte|cheia|água sobe|nível da água|temporal|transbord|rio sobe|monç|riachos? .{0,30}sob',
MI=r'minas?\b (terrestre|antipess)|minas\b|minad|explosivo|não detonad|munição|munições|bomba',
CO=r'conflito|guerra|terror|ataque|sequestr|desaconselh|não viaje|nível [1-4]|Departamento de Estado|aviso (oficial|de viagem|dos EUA)|Itamaraty|FCDO|avisos? de viagem|combate|fronteira|armad|recomend.{0,40}não ir|não recomenda|manifesta|atentad',
CR=r'crime|criminal|assalt|furto|roub|violência|sequestr|golpe|batedor|bandid|garimp|pertences|de noite|à noite não|valor(es)?\b.{0,20}(vista|carro)|celular|inseguran',
RA=r'queda de pedra|pedras? (solta|que ca|caem)|deslizament|desprend|desab|desmoron|capacete|caem pedras|rochas? ca|blocos',
AG=r'(rio|riacho|água|córrego|travessia).{0,60}(gelad|fort|corrent|perig|sob|cuidad|atravess|frio|fria|fund)|vau|afog|corrente(za|s)|colete|nad(ar|e)\b|(não|nunca) (entre|se aproxime)',
CV=r'capacete|lanterna|guia.{0,50}(caverna|gruta)|perd(er|ido)|claustrof|escur|enchente|cheia|sem guia|com guia|guia (é )?obrig|escorreg|fio|linha',
VE=r'4x4|estrada|dirig|direção|combust|pneu|velocidade|volante|rípio|atol|helicóp|scooter|moto|tráfego|trânsito',
IS=r'hospital|resgate|socorro|satélite|isolad|remot|médic|evacua|longe de|sem sinal|celular|seguro',
PR=r'pris|detid|detenç|lei|proibid|autoriza|permiss|vigi|polícia|fotograf',
GE=r'gelo',
FO=r'incêndio|fogo',
TE=r'furac|tufão|tufões|ciclone|terremot|tsunami|tempestade|raio(s)?\b|sismo',
BA=r'balão|balões|avião|aviões|operador|piloto|jato|decol',
BU=r'queim|escald|ferv|água quente|fumarol|olhos|terreno frágil|passarela|crosta',
RD=r'radia|césio|radioat|coco',
PI=r'pirat',
AF=r'afog|nad(ar|e|ando)|banh|colete|salva-vidas|corrente|correntez|fund|água fria|mergulh',
)
R={k:re.compile(v,re.I) for k,v in RX.items()}
# siglas em maiúsculas não podem ser casadas sem diferenciar
def carrega(p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'riscos.txt')):
  o={}
  for l in open(p):
    if l.startswith('#') or not l.strip(): continue
    x=l.split(); o[x[0]]=(int(x[1]),x[2],x[3:])
  return o
def analisa(s):
  S=F='' ; se=secs(C[s]['html'])
  topo=se[0][1]
  for n,t in se:
    if re.search(r'História|Fontes|Natureza|Lugares parecidos|Galeria|Mapa|Alternativ|Por perto|perto$|continuar',n): continue
    if re.search(r'egurança|Situação|Custos e regras',n) and not re.match('Custos',n): S+='\n'+t
    else: F+='\n'+t
  av=[l for l in topo.split('\n') if re.search(r'não vá|não viaje|não recomenda|desaconselh|Atenção|avis',l,re.I)]
  S+='\n'+'\n'.join(av)
  return S,F,se
if __name__=='__main__':
  T=carrega(); m=collections.Counter(); out=[]
  curto=[]
  for s,(n,tp,cs) in T.items():
    S,F,se=analisa(s)
    if len(S)<250: curto.append((s,len(S)))
    f=[];w=[]
    for c in cs:
      if R[c].search(S): continue
      (w if R[c].search(F) else f).append(c)
    if f or w: out.append((s,n,f,w,len(S))); m.update(f); m.update(c+'~' for c in w)
  print('curtos',curto); print(m); print(len(out))
  for o in out: print(o[0],o[1],'FALTA',' '.join(o[2]),'| FORA',' '.join(o[3]),o[4])
