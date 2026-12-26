"""Memória de tradução: pontos já traduzidos em outra língua (mesma coordenada) e dicionários do Mapa da aventura."""
import json,sys,collections
from levanta import F,cfgs,TPT

from candidatos import hit
U=json.load(open('/tmp/iguais.json'))
TM={l:collections.defaultdict(collections.Counter) for l in('en','es','fr')}
S=lambda v,l:(v.get(l) or v.get('pt') if isinstance(v,dict) else v)
for s in F['pt']:
    P=[c for _,c in cfgs('pt',s)]
    for l in TM:
        for a,(_,b) in zip(P,cfgs(l,s)):
            for k,ix in(('pts',2),('tx',2)):
                m={tuple(q[:2]):S(q[ix],l) for q in b.get(k,[]) if len(q)>ix}
                for q in a.get(k,[]):
                    if len(q)>ix:
                        x=S(q[ix],'pt');y=m.get(tuple(q[:2]))
                        if x and y and x!=y: TM[l][x][y]+=1
            for x,y in zip(a.get('lin',[]),b.get('lin',[])):
                x,y=S(x.get('n'),'pt'),S(y.get('n'),l)
                if x and y and x!=y: TM[l][x][y]+=1
dic={l:json.load(open(f'../../v1/i18n/dados-v4-{l}.json')) for l in TM}
i18=json.load(open('../../v1/mapa-aventura/mapa-cavernas-v4.json'))['i18n']
def acha(t,l):
    if t in TM[l]: return TM[l][t].most_common(1)[0][0],'site'
    x=dic[l].get(t) or i18.get(l,{}).get(t) or TPT.get(t,{}).get(l)
    if x and x!=t: return x,'dic'
    return None,None
if __name__=='__main__':
    c=sorted(t for t in U if hit(t)); n=collections.Counter(); falta=[];ok=[]
    for t in c:
        r={l:acha(t,l)[0] for l in TM}; 
        (ok if all(r.values()) else falta).append((t,r))
    print(len(ok),len(falta))
    for t,r in ok: print(t,'=>',r['en'],'|',r['es'],'|',r['fr'])
    print('--parcial')
    for t,r in falta:
        if any(r.values()): print(t,'=>',r['en'],'|',r['es'],'|',r['fr'])
