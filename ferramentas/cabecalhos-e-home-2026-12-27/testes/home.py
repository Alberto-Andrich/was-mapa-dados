"""Compara a home com 1.4.0 (3 páginas do Webflow) e 1.5.0 (uma lista do Worker), em páginas simuladas a partir das filas do CMS, e testa as falhas.
Uso: python3 -B .../testes/home.py PASTA_DAS_TELAS"""
import json,os,sys,html,gzip,time
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'; O=sys.argv[1]
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'; F=R+'ferramentas/cms/fila/'; e=html.escape
LOC={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
# ordem de gravação escrita à mão, de propósito: não usa o git nem o gerador, para o teste não repetir um erro dele
ORD={'court-of-history':['tribunal-1','tribunal-lote1','tribunal-lote2','tribunal-lote3'],
'survivors':['sobreviventes-lote1','sobreviventes-correcoes1','serie-ata','series-ordem-home-sobreviventes','sobreviventes-lote2'],
'unsolved-mysteries':['misterios-lote1-1','misterios-lote1-2','misterios-lote2','serie-cortereal','series-ordem-home-misterios']}
IND={i['p']:i for i in json.load(open(R+'v1/busca/indice.json'))['itens']}
CARDS=sorted(x[:-9] for x in os.listdir(R+'v1/series/cards') if x.endswith('-800.webp'))
def estado(p):
    C={}
    for a in ORD[p]:
        for it in json.load(open(F+a+'.json'))['itens']: C.setdefault((LOC[it['cmsLocaleId']],it['id']),{}).update({k:v for k,v in it['fieldData'].items() if k!='corpo'})
    return C
E={p:estado(p) for p in ORD}
def entrada(p,l):
    L=[d for (q,_),d in E[p].items() if q==l and f"/{p}/{d['slug']}" in IND]; L.sort(key=lambda d:d['name']); L.sort(key=lambda d:d['atualizado-em'],reverse=True)
    pre='' if l=='pt' else '/'+l
    def um(d):
        s=d.get('balanca') or d.get('selo')
        return f'''<div role="listitem" class="w-dyn-item"><a data-slug="{d['slug']}" data-foto="{d['foto-de-compartilhamento-worker']}" href="{pre}/{p}/{d['slug']}" class="ds-card w-inline-block"><div class="ds-card-body"><div class="ds-meta">{e(d['quando'])}</div>{f'<div data-selo="1" class="ds-meta">{e(s)}</div>' if s else ''}<h3 class="dw-card-h">{e(d['name'])}</h3>{f'<p data-frase="1" class="dw-p">{e(d["frase-do-card"])}</p>' if 'frase-do-card' in d else ''}<p class="dw-card-p">{e(d['resumo'])}</p></div></a></div>'''
    h=''.join(map(um,L))
    if p=='survivors': h+='</div></div><div class="w-dyn-list"><div role="list" class="dw-cards w-dyn-items">'+''.join(f'''<div role="listitem" class="w-dyn-item"><a data-slug="{s}" href="{pre}/mishaps/{s}" class="ds-card w-inline-block"><div class="ds-card-body"><h3 class="dw-card-h">{e(IND['/mishaps/'+s]['l'][l][2])}</h3><p class="dw-card-p">{e(IND['/mishaps/'+s]['l'][l][1])}</p></div></a></div>''' for s in CARDS)
    return f'<!doctype html><html><head><meta charset=utf-8></head><body><section id="casos"><div class="w-dyn-list"><div role="list" class="dw-cards w-dyn-items">{h}</div></div></section></body></html>'
FX=['tribunal','misterios','sobreviventes']
def home(l,v): return f'''<!doctype html><html lang="{l}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><link rel=stylesheet href="{W}site/site-head-1.0.0.css"><link rel=stylesheet href="{W}site/home-head-1.0.0.css"><style>body{{margin:0;font-family:Lato,Arial}}#materias-home>div{{background:#11161d}}html[data-tema=claro] #materias-home>div{{background:#e9e4d8}}#materias-home>div:not(:is(#faixa-tribunal,#faixa-misterios,#faixa-sobreviventes)){{display:none}}</style><script src="{W}tema/tema-1.1.45.js"></script></head><body><div id="materias-home">{''.join(f'<div id="faixa-{x}"></div>' for x in FX)}</div><script src="{W}home/serie-home-{v}.js"></script></body></html>'''
def abre(b,l,v,w=1440,tema='escuro',modo='ok'):
    c=b.new_context(viewport={'width':w,'height':1400},color_scheme='light' if tema=='claro' else 'dark'); p=c.new_page(); p.wf=[]; p.lista=[]; p.err=[]; p.aviso=[]
    p.on('pageerror',lambda x:p.err.append(str(x)[:150])); p.on('console',lambda m:p.aviso.append(m.text) if 'serie-home' in m.text else None)
    def rota(r):
        u=r.request.url.split('?')[0]; H={'access-control-allow-origin':'*'}
        if u.startswith(W):
            q=u[len(W):]
            if q=='series/listas-home-1.json':
                p.lista.append(q)
                if modo in('json500','tudo500'): return r.fulfill(status=500,body='',headers=H)
                if modo=='jsonpendura': return
                if modo=='jsonruim': return r.fulfill(body='{"v":1,"c":{"tribunal":{"n":[1],"o":[[0]],"L":[]}}}',content_type='application/json',headers=H)
            return r.fulfill(path=R+'v1/'+q,headers=H) if os.path.isfile(R+'v1/'+q) else r.fulfill(status=404,body='',headers=H)
        k=u.split('/')[-1]
        if k in ORD:
            p.wf.append(k)
            return r.fulfill(status=500,body='x') if modo=='tudo500' else r.fulfill(body=entrada(k,l),content_type='text/html; charset=utf-8')
        if u.startswith('http://was.test/'): return r.fulfill(body=home(l,v),content_type='text/html; charset=utf-8')
        r.abort()
    p.route('**/*',rota); p.goto('http://was.test/'+('' if l=='pt' else l)); p.wait_for_timeout(400)
    fim=time.time()+16
    while time.time()<fim:
        for y in range(0,9000,700): p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(15)
        if p.evaluate("['tribunal','misterios','sobreviventes'].every(x=>document.querySelector('#faixa-'+x+' .wsh-btn'))"): break
    p.wait_for_timeout(500); return p
LE="""()=>Object.fromEntries(['tribunal','misterios','sobreviventes'].map(x=>{const f=document.getElementById('faixa-'+x);return[x,f?[...f.querySelectorAll('.wsh-t3 a,.wsh-t6 a,.wsh-btn')].map(a=>[a.getAttribute('href'),a.innerText.replace(/\\s+/g,' ').trim(),(a.querySelector('img')||{}).src||'',(a.querySelector('.wsh-tag')||{}).className||'',(a.querySelector('img')||{style:{}}).style.objectPosition||'']):null]}))"""
mal=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    for l in('pt','en','es','fr'):
        A,B=abre(b,l,'1.4.0'),abre(b,l,'1.5.0'); a,c=A.evaluate(LE),B.evaluate(LE); ig=a==c; qt=[len(c[x]) for x in FX]
        ok=ig and qt==[10,10,10] and not B.wf and len(B.lista)==1 and not B.err; mal+=not ok
        print('ok  ' if ok else 'RUIM',l,'igual' if ig else 'DIFERENTE','3+6+botão',qt,'| Webflow antes',len(A.wf),'depois',len(B.wf),'| lista',len(B.lista),[c[x][-1][1] for x in FX],B.err)
        if not ig:
            for x in FX:
                for i,j in zip(a[x],c[x]):
                    if i!=j: print('   ',i,'\n   ',j)
        A.close();B.close()
    base=abre(b,'pt','1.4.0').evaluate(LE); base500=abre(b,'pt','1.4.0',modo='tudo500').evaluate(LE)
    for m in('json500','jsonruim','jsonpendura','tudo500'):
        p=abre(b,'pt','1.5.0',modo=m); x=p.evaluate(LE); ok=(x==base and len(p.wf)==3) if m!='tudo500' else x==base500 and all(x.values()); ok=ok and not p.err; mal+=not ok
        print('ok  ' if ok else 'RUIM',m,'Webflow',len(p.wf),'avisos',len(p.aviso),'igual à 1.4.0' if x==base else 'reserva, igual à 1.4.0' if x==base500 else 'DIFERENTE'); p.close()
    for w,t in((1440,'escuro'),(820,'claro'),(390,'claro')):
        T=[]
        for v in('1.4.0','1.5.0'):
            p=abre(b,'pt',v,w,t); p.evaluate('scrollTo(0,0)'); p.wait_for_timeout(800); p.locator('#materias-home').screenshot(path=f'{O}/home-{v}-{w}-{t}.png'); T.append(open(f'{O}/home-{v}-{w}-{t}.png','rb').read()); p.close()
        ok=T[0]==T[1]; mal+=not ok; print('ok  ' if ok else 'VER ','imagem',w,t,'idêntica' if ok else 'difere')
    b.close()
for l in('pt','fr'): print('peso só dos cartões, gzip,',l,{p:len(gzip.compress(entrada(p,l).encode(),6)) for p in ORD})
print('peso da lista, 4 línguas, gzip',len(gzip.compress(open(R+'v1/series/listas-home-1.json','rb').read(),6)),'| falhas',mal)
