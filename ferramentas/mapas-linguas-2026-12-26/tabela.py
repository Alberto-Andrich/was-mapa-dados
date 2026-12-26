"""tabela.csv: um guia por linha; em cada língua, quantos textos traduzíveis saem em português (hoje, v86 | com a v87) e se o mapa estático .svg em português aparece."""
import json,csv,re,collections
from levanta import F,cfgs,textos
DX=json.load(open('dicionario.json')); LG=('en','es','fr')
def dx(t,l,s): r=DX.get(s+'#'+t.strip()) or DX.get(t.strip()); return (r and r[LG.index(l)]) or t
num=re.compile(r'\d\.\d{3}'); tot=collections.Counter(); T=collections.Counter(); W=collections.defaultdict(set); rows=[]
sem=lambda t:re.sub(r'\d[\d.,\s\u202f\u00a0]*','',t)
for s in sorted(F['pt']):
    f=F['pt'][s]['figs']; svg=any(re.search(r"<img[^>]*(src|data-orig)=.[^\"']+\.svg",x) for x in f)
    row=[s,'sim' if svg else '']; ex=[]
    for l in LG:
        g=F[l].get(s)
        if g is None: row+=['sem cópia','']; continue
        P={t for o,c in cfgs('pt',s) for _,t in textos(c,'pt',o)}
        a=[]
        for o,c in cfgs(l,s):
            for k,t in textos(c,l,o):
                if t in P and dx(t,l,s)!=t and sem(dx(t,l,s))!=sem(t): a.append((k,t)); T[(l,k)]+=1; W[l].add(t)
        a=list(dict.fromkeys(a)); row.append(len(a) or ''); 
        if a: tot[l]+=1; ex+=[t for _,t in a]
    if svg: tot['svg']+=1
    if svg or ex: tot['algum']+=1
    if ex: tot['nome']+=1
    rows.append((row[0],row[1],*row[2:],' ; '.join(list(dict.fromkeys(ex))[:6])))
with open('tabela.csv','w',newline='',encoding='utf8') as h:
    w=csv.writer(h);w.writerow(['guia','mapa estático .svg em pt','en: textos em pt','es: textos em pt','fr: textos em pt','exemplos']);
    w.writerows([r if len(r)==6 else (r[0],r[1],0,0,0,'sem cópia nas outras línguas') for r in rows])
print(dict(tot)); print({l:len(W[l]) for l in LG}); print(sorted(T.items(),key=lambda x:-x[1]))
top=sorted(rows,key=lambda r:-sum(x for x in r[2:5] if isinstance(x,int)))[:25];print([(r[0],*r[2:5]) for r in top])
print({l:[r[0] for r in rows if len(r)==6 and r[2+i] and not r[2 if i else 3]][:60] for i,l in enumerate(LG) if l=='fr'})
