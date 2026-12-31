"""31/12/2026: links do CMS para /world/<parque> (página antiga, apagada) passam a /destinations/<parque>. Só itens no ar. Lê as cópias particulares; escreve as filas."""
import json,gzip,re,hashlib,collections
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
P=sorted(set(json.load(open('backup-webflow/paginas-parques-antigas-2026-12-15/de-para.json')).values()),key=len,reverse=True)
R=re.compile(r'/world/('+'|'.join(map(re.escape,P))+r')(?![\w-])')
h=lambda v:hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
B='/home/claude/backup-particular/'
no_ar=set()
for x in json.load(gzip.open(B+'destinos-itens-4-linguas-2026-12-31.json.gz','rt')):
    if not x['isDraft'] and not x['isArchived']: no_ar.add(x['fieldData']['slug'])
print('parques sem guia no ar:',[p for p in P if p not in no_ar])
for nome,arq,col in [('destinos','destinos-itens-4-linguas-2026-12-31','6b0837c81c01a8c7356ac72e'),('exploradores','explorers-itens-4-linguas','6b0837c0a87db1ef502abe95'),('aventureiros','aventureiros-itens-4-linguas','64deae254b5dc28b3180428d')]:
    itens=[];fora=[];n=0
    for x in json.load(gzip.open(B+arq+'.json.gz','rt')):
        c=x['fieldData'].get('corpo') or ''
        ms=[m for m in R.finditer(c) if m.group(1) in no_ar]
        if not ms: continue
        if x.get('isDraft') or x.get('isArchived'): fora.append(x['fieldData']['slug']);continue
        t=[];novo=c
        for m in ms:
            a,b=m.start(),m.end()
            while c.count(c[a:b])>1:
                if b<len(c) and (b-m.end())<=(m.start()-a): b+=1
                else: a=max(0,a-1)
                assert b-a<4000
            an=c[a:b]; t.append({'antes':an,'depois':an[:m.start()-a]+'/destinations/'+m.group(1)+an[m.end()-a:]})
        for y in t:
            assert novo.count(y['antes'])==1,(x['fieldData']['slug'],y['antes'][:80]); novo=novo.replace(y['antes'],y['depois'])
        assert novo==R.sub(lambda m:'/destinations/'+m.group(1) if m.group(1) in no_ar else m.group(0),c)
        n+=len(t); itens.append({'id':x['id'],'cmsLocaleId':x['cmsLocaleId'],'slug':x['fieldData']['slug'],'lingua':L[x['cmsLocaleId']],'antes_sha256':{'corpo':h(c)},'fieldData':{},'trocas':t})
    json.dump({'colecao':col,'aviso':'31/12/2026: links dos parques, de /world/ (apagada) para /destinations/. Guia: ferramentas/links-parques-2026-12-31/LEIA.md','itens':itens},open(f'ferramentas/cms/fila/links-parques-{nome}-1.json','w'),ensure_ascii=False,indent=0)
    print(nome,'itens',len(itens),'links',n,'slugs',len({i['slug'] for i in itens}),'fora do ar, não mexidos',sorted(set(fora)))
