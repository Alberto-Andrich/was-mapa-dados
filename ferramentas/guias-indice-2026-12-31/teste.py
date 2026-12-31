# Uso: python3 teste.py <itens.json.gz fora do repositorio>. Roda no Chrome os 512 guias x 4 linguas, sem rede.
# cms = so o corpo. v1 = com v1/site/wasancoras-1.0.0.js (o arquivo ERRADO do teste antigo). site = com o wasancoras do Webflow, o que a pagina carrega.
# Certo = o n-esimo h2 depois do indice. O gabarito NAO usa a lista de titulos do script, e e conferido com os ids reais (ver "gabarito").
import sys,gzip,json,collections,os
from playwright.sync_api import sync_playwright
AQ=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(AQ,'../../v1/')
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
certo_js=open(AQ+'/wasancoras-do-webflow.js').read(); v1_js=open(V+'site/wasancoras-1.0.0.js').read()
FOTO='''()=>{const nav=document.querySelector('.dw-nav'),H=[...document.querySelectorAll('.w-richtext h2')].filter(h=>nav.compareDocumentPosition(h)&4);
return [...document.querySelectorAll('.w-richtext a[href^="#"]')].map(a=>{const id=decodeURIComponent(a.getAttribute('href').slice(1)),t=document.getElementById(id),n=[...nav.querySelectorAll('a[href^="#"]')].indexOf(a);
const alvo=t?[...document.querySelectorAll('.w-richtext *')].indexOf(t):-1; const h=t&&(H.find(x=>t.contains(x)));
return {id,n,alvo,h:h?H.indexOf(h):-1,tit:h?h.textContent:'',rep:document.querySelectorAll('[id="'+CSS.escape(id)+'"]').length}})}'''
d=[i for i in json.load(gzip.open(sys.argv[1])) if not i['isArchived'] and not i['isDraft']]
C=collections.Counter(); G=collections.defaultdict(dict); ordem={}; ruim=[]
def estado(x,nat):
    if x['alvo']<0: return 'morto'
    if x['n']<0 or nat: return 'certo'
    return 'certo' if x['h']==x['n'] else 'secao errada'
with sync_playwright() as p:
    pg=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']).new_page(java_script_enabled=True)
    GIF=__import__('base64').b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7')
    # imagem falsa: sem ela o onerror das fotos muda o HTML e suja a comparacao
    pg.route('**/*',lambda r:r.fulfill(body=GIF,content_type='image/gif') if r.request.resource_type=='image' else r.abort()); erros=[]; pg.on('pageerror',lambda e:erros.append(str(e)))
    import re
    for i in d:
        l=L[i['cmsLocaleId']]; s=i['fieldData']['slug']; b=re.sub(r'<script.*?</script>','',i['fieldData']['corpo'],flags=re.S)
        r=[]
        for js in (None,v1_js,certo_js):
            pg.set_content("<body><div class='w-richtext'>"+b+"</div></body>",wait_until='domcontentloaded')
            if js: pg.evaluate(js)
            r.append((pg.evaluate(FOTO),pg.evaluate("document.querySelector('.w-richtext').innerHTML.replace(/ id=\"[^\"]*\"/g,'')")))
        C['paginas']+=1
        if len({x[1] for x in r})!=1: ruim.append(('mudou algo alem de id',s,l))
        ordem[(i['id'],l)]=[(x['id'],x['alvo']>=0,x['h'],x['n']) for x in r[0][0]]
        for a,v,w in zip(*[x[0] for x in r]):
            nat=a['alvo']>=0; C['links']+=1; C['cms '+estado(a,nat)]+=1; C['v1 '+estado(v,nat)]+=1; C['site '+estado(w,nat)]+=1
            if estado(w,nat)!='certo' or w['rep']>1 or nat and a['alvo']!=w['alvo']: ruim.append((s,l,a['id'],estado(w,nat),w['rep']))
            if not nat: G[s][l]=G[s].get(l,0)+1
# gabarito: links com id de verdade no CMS estao na mesma ordem dos h2?
ok=nao=0
for v in ordem.values():
    for id,viv,h,n in v:
        if viv and n>=0: ok+=h==n; nao+=h!=n
cr=dif=0
for (iid,l),v in ordem.items():
    if l not in('en','es') or all(x[1] for x in v): continue
    pt=ordem.get((iid,'pt'))
    if pt and all(x[1] for x in pt):
        a=[x[0] for x in v if x[3]>=0]; b=[x[0] for x in sorted((y for y in pt if y[3]>=0),key=lambda y:y[2])]; cr+=a==b; dif+=a!=b
for k,v in C.items(): print(k,v)
print('gabarito: ids reais na ordem dos titulos',ok,'fora de ordem',nao,'| guias en/es com a mesma ordem de ids reais do pt',cr,'diferente',dif)
print('guias sem id no CMS',len(G),'| por linguas',dict(collections.Counter(' '.join(sorted(v)) for v in G.values())))
print('erros de script',len(erros),erros[:3]); print('PROBLEMAS',len(ruim),ruim[:10])
json.dump({k:G[k] for k in sorted(G)},open(AQ+'/guias-sem-id-no-cms.json','w'),ensure_ascii=False,indent=1)
