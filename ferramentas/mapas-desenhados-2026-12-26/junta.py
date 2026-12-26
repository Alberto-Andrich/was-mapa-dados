"""Junta o texto mais novo de cada item do CMS (todas as coleções, 4 línguas) pelas cópias do repositório. Só leitura.
Regra (a mesma de ferramentas/releitura-guias/corpos.py): vale o texto que nenhuma fila do CMS substituiu depois.
Saída: /tmp/w/itens.json  {colecao:{id:{slug, L:{lingua:{campo:html}}, fonte}}}"""
import json,gzip,glob,os,re,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
CO={'6b0837c81c01a8c7356ac72e':'destinos','6b0837c0a87db1ef502abe95':'exploradores','64deae254b5dc28b3180428d':'aventureiros','64deae254b5dc28b318043cb':'livros','64deae254b5dc28b318043cd':'galerias','6b0980a99af63138cccd2430':'radar','6b0a4414927d38441aee179b':'perrengues','6b0aca1b35836e83e4c4dfc8':'descobertas','6b11bc15e113e6af2fe53f4d':'filmes','6b1914422cd4eee437582df2':'expedicoes-historicas','6b1a5d8df97222441280ace6':'categorias-guias','6b2c800ee0488ff0c5f956ec':'misterios','6b2c800d7b43ded2a36bdc8b':'sobreviventes','6b2d948b7ca861adf8e627fd':'tribunal','6b0864edea876988e92d6130':'fotos'}
HT=re.compile(r'<(figure|img|div|p|section)\b')
# ordem das cópias: (ordem, id, loc, campo, texto)
V=collections.defaultdict(list); SL=collections.defaultdict(collections.Counter); COLDE={}; bk={}
def add(i,l,c,o,t,src):
    if isinstance(t,str) and HT.search(t): V[(i,l,c)].append((o,src,t))
for n,p in enumerate(['2026-12-20','2026-12-20-1230','2026-12-20-1234','2026-12-20-1239','2026-12-20-1243','2026-12-20-1247','otimiza-2026-12-22-0140','otimiza-2026-12-22-0144','otimiza-2026-12-22']):
    for f in glob.glob(f'backup-webflow/trafego-corpos-{p}/*.gz'):
        col=os.path.basename(f)[:-8]
        for x in json.load(gzip.open(f)): COLDE[x['id']]=col; add(x['id'],LOC.get(x['loc']),x['campo'],n,x['valor'],'trafego-'+p)
def itens(o):
    if isinstance(o,dict):
        if isinstance(o.get('fieldData'),dict) and o.get('id'): yield o
        else:
            for v in o.values(): yield from itens(v)
    elif isinstance(o,list):
        for v in o: yield from itens(v)
# pastas antigas de cópia (JSON com itens inteiros): ordem baixa
for f in glob.glob('backup-webflow/*/*.json')+glob.glob('ferramentas/**/base*.json.gz',recursive=True)+glob.glob('backup-webflow/*/*.json.gz'):
    if 'cms-gravar' in f or 'trafego-corpos' in f: continue
    try: d=json.load(gzip.open(f) if f.endswith('gz') else open(f))
    except Exception: continue
    m=re.search(r'2026-(\d\d)-(\d\d)',f); o=-1 if not m else (int(m[1])*100+int(m[2])-1220)/10-1
    for x in itens(d):
        l=LOC.get(x.get('cmsLocaleId'))
        if not l: continue
        fd=x['fieldData']
        if fd.get('slug'): SL[x['id']][fd['slug']]+=1
        for c,t in fd.items(): add(x['id'],l,c,o,t,os.path.relpath(f,'backup-webflow'))
for f in glob.glob('backup-webflow/cms-gravar/*.gz'):
    n=os.path.basename(f)[:-8]
    for x in json.load(gzip.open(f)):
        l=LOC.get(x.get('cmsLocaleId')); fd=x.get('fieldData')
        if not l or not fd: continue
        if fd.get('slug'): SL[x['id']][fd['slug']]+=1
        for c,t in fd.items(): add(x['id'],l,c,100,t,n); bk[(x['id'],l,n[:-5],c)]=t
venc=collections.defaultdict(set)
for f in glob.glob('ferramentas/cms/fila/*.json'):
    d=json.load(open(f)); n=os.path.basename(f)[:-5]
    if not isinstance(d,dict) or not d.get('colecao'): continue
    for x in d['itens']:
        l=LOC.get(x.get('cmsLocaleId')); COLDE[x['id']]=d['colecao']; fd=dict(x.get('fieldData') or {})
        if not l: continue
        if fd.get('slug') or x.get('slug'): SL[x['id']][fd.get('slug') or x['slug']]+=1
        if x.get('trocas') and not fd.get('corpo'):
            b=bk.get((x['id'],l,n,'corpo'))
            if b:
                for t in x['trocas']: b=b.replace(t['antes'],t['depois'])
                fd['corpo']=b
        for c,t in fd.items():
            if not isinstance(t,str): continue
            a=bk.get((x['id'],l,n,c)); add(x['id'],l,c,101,t,'fila:'+n)
            if a and a!=t: venc[(x['id'],l,c)].add(a)
R=collections.defaultdict(dict)
for (i,l,c),v in V.items():
    viv=[x for x in v if x[2] not in venc[(i,l,c)]] or v
    o,src,t=max(viv,key=lambda x:x[0])
    col=CO.get(COLDE.get(i),COLDE.get(i) or '?')
    e=R[col].setdefault(i,{'slug':(SL[i].most_common(1) or [('?',0)])[0][0],'L':{},'fonte':{}})
    e['L'].setdefault(l,{})[c]=t; e['fonte'].setdefault(l,{})[c]=src
os.makedirs('/tmp/w',exist_ok=True); json.dump(R,open('/tmp/w/itens.json','w'),ensure_ascii=False)
for c,v in R.items(): print(c,len(v),'sem slug',sum(e['slug']=='?' for e in v.values()),{l:sum(l in e['L'] for e in v.values()) for l in('pt','en','es','fr')})
