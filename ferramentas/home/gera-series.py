"""Dados das séries e dos filmes para a home: v1/home/series-home-<versão>-<língua>.json (um arquivo por língua).
Uso: python3 -B ferramentas/home/gera-series.py 1.0.0
Fonte: as filas do CMS (o que foi gravado no Webflow). Caso novo: pôr o arquivo da fila em FILAS, gerar com VERSÃO NOVA e trocar D no serie-home (também versão nova).
Resumo ou título diferente do original (ferramentas/series, ferramentas/tribunal) aparece como AVISO: vale o da última fila."""
import glob,json,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
V=sys.argv[1]; F='ferramentas/cms/fila/'
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
COL={'6b2d948b7ca861adf8e627fd':'tribunal','6b2c800d7b43ded2a36bdc8b':'sobreviventes','6b2c800ee0488ff0c5f956ec':'misterios'}
BAL=[('todos',r'quase todos'),('empate',r'empate'),('criterio',r'depende'),('pende',r'pende')]
SELO=[('quase',r'quase'),('disputa',r'em disputa'),('aberto',r'em aberto')]
FILAS=sorted(glob.glob(F+'serie-*.json'))+[F+x for x in('sobreviventes-lote1.json','misterios-lote1-1.json','misterios-lote1-2.json','misterios-lote2.json','sobreviventes-correcoes1.json','tribunal-1.json')]
D={}
for a in FILAS:
    j=json.load(open(a)); c=COL[j['colecao']]
    for it in j['itens']:
        f=it['fieldData']; l=LOC[it['cmsLocaleId']]; k=(c,f['slug'],l)
        if k in D and D[k].get('resumo')!=f.get('resumo',D[k].get('resumo')): print('AVISO resumo mudou',a,k)
        D.setdefault(k,{}).update(f)
def chave(t,L): return next(k for k,r in L if re.search('^'+r,t,re.I))
def item(c,s,l):
    f=D[c,s,l]; b=f['corpo']; im=re.search(r'<img [^>]+>',b).group(0); at=lambda n:(re.search(n+r'="([^"]*)"',im) or [0,''])[1]
    u=at('src').rsplit('/',1)[1].replace('-1600.webp','')
    p='v1/leves-h/'+u+'-800.webp'; assert os.path.exists(p),p
    leg=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',b,re.S).group(1).replace(' class="dw-link"','').strip()
    o={'s':s,'n':f['name'],'q':f['quando'],'o':f['onde'],'r':f['resumo'],'f':u,'alt':at('alt'),'leg':leg}
    m=re.search(r'object-position:\s*([\d.]+% [\d.]+%)',im)
    if m: o['p']=m.group(1)
    if s in POS: o['p']=POS[s]
    if c=='tribunal': o['fr']=f['frase-do-card'];o['t']=f['balanca'];o['k']=chave(D[c,s,'pt']['balanca'],BAL)
    if c=='misterios': o['t']=f['selo'];o['k']=chave(D[c,s,'pt']['selo'],SELO)
    return o
# filmes: texto da busca do site, crédito do filmes-capa, foto do Worker
IDX={i['p']:i for i in json.load(open('v1/busca/indice.json'))['itens'] if i['p'].startswith('/films/')}
FC=open('v1/filmes/filmes-capa-1.0.1.js').read()
def filmes(l):
    n='pt en es fr'.split().index(l); o=[]
    for p,i in IDX.items():
        s=p.split('/')[-1]; assert os.path.exists(f'v1/filmes/capas/{s}-480.webp'),s
        t=i['l'][l]; m=re.search(r'"'+re.escape(s)+r'":(\{"a":\[.*?\],"c":\[.*?\],"f":"[^"]*"\})',FC); c=json.loads(m.group(1))
        ano=re.search(r'\((\d{4})',c['c'][0]) or re.search(r'\b(19\d\d)\b',c['c'][0])
        o.append({'s':s,'n':t[2],'r':t[1],'a':ano.group(1) if ano else '','alt':c['a'][n]})
        if not ano: print('AVISO filme sem ano',s,c['c'][0])
    return o
POS={'harrison-okene':'50% 100%'} # enquadramento só da home
ORD={'tribunal':['who-reached-brazil-first','first-flight-santos-dumont-wright-brothers','where-was-columbus-born','peary-cook-north-pole','everest-first-summit-1924-or-1953','did-marco-polo-reach-china']}
for l in LOC.values():
    o={'v':V}
    for c in COL.values():
        S=sorted({k[1] for k in D if k[0]==c}); S=sorted(S,key=lambda s:(ORD.get(c,[]).index(s) if s in ORD.get(c,[]) else 99,s))
        o[c]=[item(c,s,l) for s in S]
    o['filmes']=filmes(l)
    a=f'v1/home/series-home-{V}-{l}.json'; json.dump(o,open(a,'w'),ensure_ascii=False,separators=(',',':'))
    print(a,os.path.getsize(a),{k:len(v) for k,v in o.items() if k!='v'})
