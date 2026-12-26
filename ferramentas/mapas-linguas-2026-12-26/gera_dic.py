"""Monta o dicionário único do mini mapa (dicionario.json): termos.txt (à mão) + regras + o que o site já traduz. Também separa os nomes próprios."""
import json,re,sys,collections
from tm import acha
from candidatos import hit
LG=('en','es','fr'); U=json.load(open('/tmp/iguais.json'))
MAN={}
for i,l in enumerate(open('termos.txt',encoding='utf8'),1):
    c=l.rstrip('\n').split('|')
    if len(c)!=4: sys.exit(f'linha {i}: {l}')
    if c[0] in MAN: print('repetido',c[0])
    MAN[c[0]]=c[1:]
# exônimos do site aceitos; os outros (Manaos, Játanga, Farallones...) ficam como no texto do guia
SITE_OK={'Argentina','Chile','Guiné','Cairo','Colina Sagrada','Corte Culebra','Glaciar Martial','Laguna Izembek','Laguna San Ignacio','Kilimanjaro'}
for l in open('cavernas-fr.txt',encoding='utf8'): # camada Cavernas: nunca teve francês (mapa-cavernas-v4 só traz en e es)
    a,b=l.rstrip('\n').split('|')
    if a in MAN: MAN[a][2]=b
    else: MAN[a]=['=','=',b]
def num(t,l):
    if l=='en': return re.sub(r'(?<![\d.,])(\d{1,3})\.(\d{3})(?![\d])',r'\1,\2',re.sub(r'(\d),(\d)(?!\d\d)',r'\1.\2',t))
    if l=='fr': return re.sub(r'(?<![\d.,])(\d{1,3})\.(\d{3})(?![\d])','\\1\u202f\\2',t)
    return t
R=[(r'^(Rio|rio|RIO) (?!DE JANEIRO)([^≈–(].*)$',lambda a,x:{'en':x+' '+{'Rio':'River','rio':'River','RIO':'RIVER'}[a],'es':{'Rio':'Río','rio':'río','RIO':'RÍO'}[a]+' '+x,'fr':{'Rio':'Rivière','rio':'rivière','RIO':'RIVIÈRE'}[a]+' '+x}),
   (r'^(Lago|LAGO) (?!de |del |do )(.+)$',lambda a,x:{'en':('Lake ' if a=='Lago' else 'LAKE ')+x,'es':a+' '+x,'fr':('Lac ' if a=='Lago' else 'LAC ')+x}),
   (r'^(Monte) (.+)$',lambda a,x:{'en':'Mount '+x,'es':'Monte '+x,'fr':'Mont '+x}),
   (r'^(Portão) (.+)$',lambda a,x:{'en':x+' Gate','es':'Puerta '+x,'fr':'Porte '+x})]
def trad(t):
    r={}; o=''
    if t in MAN:
        for l,v in zip(LG,MAN[t]): r[l]=t if v=='=' else (v or acha(t,l)[0] or t)
        return r,'mão'
    for p,f in R:
        m=re.match(p,t)
        if m: return f(*m.groups()),'regra'
    a={l:acha(t,l)[0] for l in LG}
    if not hit(t) and t not in SITE_OK: return None,None
    if any(a.values()): return {l:a[l] or t for l in LG},'site'
    return None,None
if __name__=='__main__':
    D={};orig=collections.Counter();prop=[];sofr=[]
    for t in sorted(set(U)|set(MAN)):
        r,o=trad(t)
        if not r:
            r={l:t for l in LG}; o='número'
            if hit(t): prop.append(t)
        r={l:num(v,l) if v==t or o=='regra' else (v.replace('\u00a0','\u00a0')) for l,v in r.items()}
        # francês: espaço fino nos milhares escritos à mão
        r['fr']=re.sub(r'(?<!\d)(\d{1,3})[ \u00a0](\d{3})(?!\d)','\\1\u202f\\2',r['fr'])
        r['fr']=re.sub(r' ([:;»])','\u00a0\\1',r['fr']).replace('« ','«\u00a0')
        if any(r[l]!=t for l in LG): D[t]=[r[l] if r[l]!=t else 0 for l in LG]; orig[o]+=1
        if o=='site': sofr.append((t,r))
    json.dump(D,open('dicionario.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump(prop,open('nomes-proprios.json','w'),ensure_ascii=False,indent=0)
    print(len(D),orig,len(json.dumps(D,ensure_ascii=False,separators=(',',':')).encode()))
    print('SITE:');[print(t,'=>',' | '.join(r[l] for l in LG)) for t,r in sofr]
    print('PROPRIOS:',' · '.join(prop))
    print('NUM:',[ (k,v) for k,v in D.items() if not hit(k) and k not in MAN][:60])
