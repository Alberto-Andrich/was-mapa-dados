# Copias locais dos perfis (backup-webflow/cms-gravar) e dos livros (v1/busca/indice.json), e a conta da rota livros-perfil do Worker refeita aqui.
import json,gzip,glob,re,unicodedata,collections,os
R='/home/claude/was-mapa-dados/'
def norm(t):
    t=unicodedata.normalize('NFD',str(t or '')); t=re.sub('[\u0300-\u036f]','',t).lower()
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'&[a-z#0-9]+;',' ',t); return re.sub(r'[^a-z0-9]+',' ',t).strip()
idx=json.load(open(R+'v1/busca/indice.json'))
B={i['p'].split('/')[-1]:dict(n=i['l']['pt'][2],pq=i['l']['pt'][1],l=i['l'],img=i.get('i')) for i in idx['itens'] if i['p'].startswith('/indicacoes-de-literatura/')}
AV={i['p'].split('/')[-1] for i in idx['itens'] if i['p'].startswith('/aventureiros-e-exploradores/')}
PT='64deae2f4b5dc28b318084c2'
A={}
fs=sorted(glob.glob(R+'backup-webflow/cms-gravar/*.json.gz'),key=os.path.getmtime)
ES='6b084c5316d65d07bf2c66dd'; EM_ES={}  # perfil sem copia em portugues (Gustavo Ziller): usa a copia em espanhol
for p in fs:
    j=json.loads(gzip.open(p).read()); j=j if isinstance(j,list) else j.get('itens',[j])
    for it in j:
        f=it.get('fieldData') if isinstance(it,dict) else None
        if not f: continue
        s=f.get('slug')
        if it.get('cmsLocaleId')==ES and s in AV: EM_ES.setdefault(s,{}).update(f)
        if it.get('cmsLocaleId') not in (PT,None): continue
        if 'autor-es' in f or 'por-que-ler' in f:
            if s in B: B[s]['a']=f.get('autor-es','')
        elif s in AV:
            if s and s in AV: A.setdefault(s,{}).update(f)
for s in EM_ES: A.setdefault(s,EM_ES[s])
CAT={'polo':'P','artic':'P','antart':'P','gelo':'P','ocean':'O','naveg':'O','vela':'O','mar':'O','mergulh':'O','montanh':'M','escalad':'M','alpin':'M','avia':'A','voo':'A','sert':'S','indigen':'S','amazon':'S','cienc':'C','natur':'C','cavern':'C','desert':'D','travess':'D'}
def ana(s):
    f=A[s]
    txt=norm(' '.join(v for k,v in f.items() if isinstance(v,str) and len(v)<700 and not re.search('slug|url|seo|link|foto|img',k)))
    tem=collections.defaultdict(set)
    for k in CAT:
        if k in txt: tem[CAT[k]].add(k+':'+(re.search(r'\S*'+k+r'\S*',txt).group()))
    pal={w for w in norm(txt+' '+(f.get('corpo') or '')[:60000]).split() if len(w)>=6}
    r=[]
    for b,x in B.items():
        w={w for w in norm((x['n'] or '')+' '+(x['pq'] or '')+' '+(x.get('a') or '')).split() if len(w)>=6}&pal
        r.append((len(w),b,sorted(w)))
    r.sort(reverse=True); return tem,r
if __name__=='__main__':
    print(len(A),len(B),sum('a' in b for b in B.values()))
    for s in sorted(A):
        t,r=ana(s); print('\n##',s,len(A[s].get('corpo') or ''),{k:sorted(v) for k,v in t.items()})
        for n,b,w in r[:9]: print('  ',n,b,w)
