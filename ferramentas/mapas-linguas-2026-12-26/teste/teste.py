"""Teste local do mini-mapa-destinos-v87 (Chromium com WebGL por software; tudo da rede vem do repo, azulejos bloqueados).
Uso: python3 teste.py matriz | semgl"""
import json,os,re,sys,time,mimetypes,urllib.parse as U
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(A);R=os.path.abspath(P+'/../..');ML='/tmp/ml/package/dist/';OUT='/tmp/ml87/'
COR={l:json.load(open(f'/tmp/corpo-{l}.json')) for l in('pt','en','es','fr')}
DX=json.load(open(P+'/dicionario.json'));LG=['en','es','fr']
G=['komodo-national-park','iguazu-national-park','serengeti-national-park','kruger-national-park','torres-del-paine-national-park','galapagos-national-park','postojna-cave','hang-son-doong','nanga-parbat','salvador','utqiagvik','ushuaia','tijuca-national-park','fernando-de-noronha-marine-national-park','camino-de-santiago','cameroon']
SVG='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600"><rect width="900" height="600" fill="#2d6283"/><text x="60" y="120" font-size="44" fill="#fff">Ilha de Komodo</text><text x="60" y="540" font-size="30" fill="#fff">Cidades e vilas</text></svg>'
if len(sys.argv)>2: G=sys.argv[2].split(",")
def pagina(slug,l,v,tema):
    h=COR[l][slug];i=h.find('ds-fig-map');a=h.rfind('<figure',0,i);b=h.find('</figure>',i)+9
    js=(R if v==86 else P)+f'/v1/mini/mini-mapa-destinos-v{v}.js'
    return f'<!doctype html><html lang="{l}" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0;font-family:Arial;background:#12161c;color:#eee}}html[data-tema=claro] body{{background:#f6f2ea;color:#1a1d21}}section{{max-width:1160px;margin:0 auto;padding:24px 20px}}figure{{margin:0;position:relative}}img{{max-width:100%}}</style></head><body><section><h2>Mapa</h2>{h[a:b]}</section><script src="/js/{v}.js"></script></body></html>'
def rota(rt):
    u=rt.request.url;p=U.urlparse(u);q=U.unquote(p.path)
    def f(x,ct=None):
        if not os.path.isfile(x): return rt.fulfill(status=404,body='')
        rt.fulfill(status=200,body=open(x,'rb').read(),content_type=ct or mimetypes.guess_type(x)[0] or 'application/octet-stream',headers={'access-control-allow-origin':'*'})
    if q.startswith('/js/'): v=q[4:6];return f((R if v=='86' else P)+f'/v1/mini/mini-mapa-destinos-v{v}.js','text/javascript')
    if 'maplibre-gl@' in q: return f(ML+q.split('/')[-1])
    m=re.search(r'/was-mapa-dados@[0-9a-f]+/(v1/.*)$',q)
    if m: return f(R+'/'+m[1])
    if 'workers.dev' in p.netloc: return f(R+q)
    if q.endswith('.svg'): return rt.fulfill(status=200,body=SVG,content_type='image/svg+xml')
    if p.netloc=='www.worldadventuresociety.org':
        l=q.split('/')[1] if q.split('/')[1] in LG else 'pt';o=dict(U.parse_qsl(p.query))
        return rt.fulfill(status=200,body=pagina(q.split('/')[-1],l,int(o['v']),o['t']),content_type='text/html; charset=utf-8')
    rt.abort()
COLETA="""()=>{const M=window.__wmm&&__wmm[0];if(!M) return null;const s=M.map.getStyle().sources,o={};for(const k of ['mk','ct','lin','tx','ar']) if(s[k]&&s[k].data&&s[k].data.features) o[k]=s[k].data.features.map(f=>f.properties.n||f.properties.t).filter(Boolean);
 const f=M.fig;o.key=[...f.querySelectorAll('.wmm-key span,.wmm-leg span,.wmm-vs button')].map(e=>e.textContent.trim());o.ficha=(M.f&&!M.f.hidden)?M.f.innerText:'';o.err=window.__wmmErr||[];
 o.larg=document.documentElement.scrollWidth-document.documentElement.clientWidth;const c=f.querySelector('.wmm-key,.wmm-leg');o.cor=c?getComputedStyle(c.querySelector('span')||c).color:'';return o}"""
def abre(pg,l,s,v,t):
    pg.goto('https://www.worldadventuresociety.org'+('' if l=='pt' else '/'+l)+f'/destinations/{s}?v={v}&t={t}')
    pg.wait_for_selector('.wmm.pronto,.wmm-nao',timeout=60000);pg.wait_for_timeout(2500)
def matriz(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);res=[];ruim=0;T0=time.time()
    for nome,vp in (('pc',dict(viewport={'width':1280,'height':900})),('cel',dict(viewport={'width':390,'height':844},has_touch=True,is_mobile=True))):
        cx=b.new_context(reduced_motion='reduce',**vp);cx.route('**/*',rota)
        for s in G:
            base={}
            for l in ('pt','en','es','fr'):
                pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
                r={}
                for v in ((86,87) if l=='pt' else (87,)):
                    abre(pg,l,s,v,'escuro');r[v]=pg.evaluate(COLETA)
                d=r[87];prob=[]
                if not d: prob.append('sem mapa')
                else:
                    if l=='pt' and json.dumps(r[86])!=json.dumps(d): prob.append('pt mudou')
                    if d['err'] or er: prob.append(str(d['err']+er)[:200])
                    if d['larg']>0: prob.append('barra horizontal %d'%d['larg'])
                    if l!='pt':
                        i=LG.index(l);tx=[x for k in('mk','ct','lin','tx','ar','key') for x in d.get(k,[])]+[x.strip() for x in d['ficha'].split('\n')]
                        for x in tx:
                            t=DX.get(s+'#'+x) or DX.get(x)
                            if t and t[i] and t[i]!=x: prob.append('ficou em pt: '+x)
                    c1=d['cor'];pg.screenshot(path=f'{OUT}{s}-{l}-{nome}-escuro.png');pg.evaluate("document.documentElement.setAttribute('data-tema','claro')");pg.wait_for_timeout(150)
                    d2=pg.evaluate(COLETA);pg.screenshot(path=f'{OUT}{s}-{l}-{nome}-claro.png');d['cor']=[c1,d2['cor']]
                pg.close();ruim+=bool(prob);res.append(dict(s=s,l=l,t=nome,prob=prob,d=d));print(s,l,nome,'OK' if not prob else prob,round(time.time()-T0),flush=True)
        cx.close()
    b.close();json.dump(res,open(OUT+'res.json','w'),ensure_ascii=False);print('testes',len(res),'com problema',ruim)
def semgl(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu','--disable-3d-apis'])
    for l in ('pt','es','en','fr'):
        for v in (86,87):
            for t in ('claro','escuro'):
                pg=b.new_page(viewport={'width':390,'height':700});pg.route('**/*',rota)
                pg.goto('https://www.worldadventuresociety.org'+('' if l=='pt' else '/'+l)+f'/destinations/komodo-national-park?v={v}&t={t}');pg.wait_for_timeout(1500)
                print(l,v,t,pg.evaluate("()=>({svgVisivel:[...document.querySelectorAll('figure img')].some(i=>i.offsetHeight>0&&/svg/.test(i.src)),caixa:(document.querySelector('.wmm-nao')||{}).innerText||''})"));pg.screenshot(path=f'{OUT}semgl-{l}-{v}-{t}.png');pg.close()
    b.close()
with sync_playwright() as p: {'matriz':matriz,'semgl':semgl}[sys.argv[1]](p)
