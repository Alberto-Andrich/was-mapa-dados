"""Lê conta2/segunda-leitura.md e a cópia do CMS (base-cms-d.json.gz, lida em 24/12/2026 só para leitura)."""
import re,json,gzip,os
AQUI=os.path.dirname(os.path.abspath(__file__))
MD=os.path.join(AQUI,'..','conta2','segunda-leitura.md')
LG=['pt','en','es','fr']
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
# quarta rodada (24/12/2026): 58 guias; uma linha por fila; as quatro primeiras têm erro grave, as duas últimas só leves
LOTES=[x.split() for x in '''le-morne-brabant fiordland-national-park cappadocia-hot-air-balloons marquesas-islands uluru-kata-tjuta-national-park tahiti banff-national-park plitvice-lakes-national-park death-valley torres-del-paine-national-park
churchill-manitoba utqiagvik svalbard christoffelpark arikok pitons-saint-lucia el-yunque shoal-bay-anguilla bering-strait brimstone-hill-fortress
carlsbad-caverns central-suriname-nature-reserve corcovado-national-park cumberland-gap-national-historical-park defensores-del-chaco-national-park harrisons-cave kaieteur-national-park mammoth-cave nelsons-dockyard
northwest-passage panama-canal saint-barthelemy saint-helena-island tintamarre tortuguero-national-park vallee-de-mai-nature-reserve waitomo-caves zhangjiajie-national-forest-park
alaska antarctic-peninsula blue-grotto-capri cabo-polonio cape-horn caves-of-drach denali-national-park-and-preserve denman-glacier drake-passage eisriesenwelt
frasassi-caves los-glaciares-national-park milford-track northeast-greenland-national-park port-lockroy postojna-cave sarek-national-park skocjan-caves ushuaia vernadsky-station'''.split('\n')]
ORD=[s for L in LOTES for s in L]
FILA=os.path.join(AQUI,'..','..','cms','fila')
def cms(): return json.load(gzip.open(os.path.join(AQUI,'base-cms-d.json.gz'),'rt',encoding='utf8'))
def base():
    """a base foi lida às 11h30 de 24/12, depois das filas seg-convites-*: já traz as mudanças delas"""
    return cms()
def trocas():
    """{slug:[{n,titulo,onde,pares:[(depois?,{lg:antigo},{lg:novo})]}]}"""
    t=open(MD,encoding='utf8').read(); S={}
    for m in re.finditer(r'^## ([a-z0-9-]+) \(.*?\)\n(.*?)(?=^## |\Z)',t,re.M|re.S):
        L=[]
        for x in re.finditer(r'^### Troca (\d+) \((.*?)\): (.*?)\n(.*?)(?=^### |^\*\*Conferido|^---|\Z)',m[2],re.M|re.S):
            P=[];cur=None;cont={}
            for y in re.finditer(r'^- (pt|en|es|fr), (antigo|novo): (.*)$',x[4],re.M):
                lg,k,v=y[1],y[2],y[3].strip()
                if k=='antigo':
                    j=cont.get(lg,0); cont[lg]=j+1   # o n-ésimo par de cada língua é a mesma troca
                    if j==len(P): P.append([False,{},{}])
                    cur=P[j]
                    d=v.startswith('(acrescentar depois de)'); cur[0]=cur[0] or d
                    cur[1][lg]=v.replace('(acrescentar depois de)','',1).strip() if d else v
                else: cur[2][lg]=v
            for p in P:
                for lg in LG:
                    if p[2].get(lg,'').startswith('(sem mudan'): p[2][lg]=''if p[0] else p[1][lg]
            on=re.search(r'^- Onde: (.*)$',x[4],re.M)
            L.append(dict(n=int(x[1]),grave=x[2],titulo=x[3],onde=on[1] if on else '',pares=P))
        S[m[1]]=L
    import corrige
    return corrige.aplica({s:S[s] for s in ORD})
