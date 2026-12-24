"""Lê conta2/segunda-leitura.md e a cópia do CMS (base-cms-b.json.gz, lida em 24/12/2026 só para leitura)."""
import re,json,gzip,os
AQUI=os.path.dirname(os.path.abspath(__file__))
MD=os.path.join(AQUI,'..','conta2','segunda-leitura.md')
LG=['pt','en','es','fr']
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
# segunda rodada (24/12/2026): os 29 guias que entraram às 9h40; os mais graves primeiro
ORD='''raja-ampat mariposa-monarca barranca-del-cobre komodo-national-park galapagos-national-park bali sri-lanka manu-national-park tsingy-de-bemaraha-national-park lake-malawi-national-park
pico-cao-grande maletsunyane-falls masai-mara-national-reserve cherrapunji ichkeul-national-park gunung-mulu-national-park kaziranga-national-park loango-national-park outamba-kilimi-national-park djoudj-national-bird-sanctuary
abuko-nature-reserve zona-colonial-santo-domingo pitch-lake-caroni laguna-san-ignacio hang-son-doong port-royal sac-actun sotano-de-las-golondrinas mlilwane-wildlife-sanctuary'''.split()
def base(): return json.load(gzip.open(os.path.join(AQUI,'base-cms-b.json.gz'),'rt',encoding='utf8'))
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
    return S
