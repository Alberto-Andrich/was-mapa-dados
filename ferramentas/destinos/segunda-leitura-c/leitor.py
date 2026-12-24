"""Lê conta2/segunda-leitura.md e a cópia do CMS (base-cms-c.json.gz, lida em 24/12/2026 só para leitura)."""
import re,json,gzip,os
AQUI=os.path.dirname(os.path.abspath(__file__))
MD=os.path.join(AQUI,'..','conta2','segunda-leitura.md')
LG=['pt','en','es','fr']
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
# terceira rodada, primeira metade (24/12/2026): 36 guias, na ordem de gravidade do arquivo
ORD='''kruger-national-park cape-town ojos-del-salado aconcagua toubkal-national-park villarrica-volcano mount-teide atacama-desert vatnajokull-national-park hekla mount-etna stromboli
fimmvorduhals-eyjafjallajokull boiling-lake yosemite-national-park grand-canyon-national-park la-soufriere-and-tobago-cays kilauea la-soufriere-guadeloupe mount-pico azores mount-vesuvius victoria-falls fernando-de-noronha-marine-national-park
pico-da-neblina-national-park lencois-maranhenses-national-park kakadu-national-park great-barrier-reef-marine-park the-baths grace-bay molinere-and-grand-etang saba sint-eustatius bonaire-marine-park trunk-bay itatiaia-national-park'''.split()
FILA=os.path.join(AQUI,'..','..','cms','fila')
def cms(): return json.load(gzip.open(os.path.join(AQUI,'base-cms-c.json.gz'),'rt',encoding='utf8'))
def outras():
    """mudanças de outras filas à espera (convites, ajustes) nos guias desta rodada: entram aqui para uma fila não apagar a outra"""
    import glob
    C=cms(); ix={(v['id'],v['cmsLocaleId']):k for k,v in C.items()}; J={}
    for p in sorted(glob.glob(os.path.join(FILA,'seg-convites-*.json'))+glob.glob(os.path.join(FILA,'seg-ajustes-*.json'))):
        for i in json.load(open(p,encoding='utf8'))['itens']:
            k=ix.get((i['id'],i['cmsLocaleId']))
            if k: assert k not in J,(k,'em duas filas'); J[k]=(os.path.basename(p),{a:b for a,b in i['fieldData'].items() if a!='atualizado-em'})
    return J
def base():
    C=cms()
    for k,(p,f) in outras().items(): C[k]['fieldData'].update(f)
    return C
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
