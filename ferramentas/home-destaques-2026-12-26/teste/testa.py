import json,os,re,sys,datetime
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(H); R=os.path.abspath(D+'/../..'); TL=os.environ.get('TELAS',D+'/telas')
W='https://was-mapa-dados.albertoandrich.workers.dev/'
N=json.load(open(R+'/v1/plantao/notas.json'))['notas']; CATS=['terra','oceanos','espaco','aventura','historia','ciencia']
PG='''<!doctype html><html lang="%s" data-tema="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>*{box-sizing:border-box}body{margin:0;font-family:Lato,sans-serif;font-size:16px;line-height:1.5;background:%s;color:#333}a{color:#b90000;text-decoration:underline}img{max-width:100%%;display:inline-block;vertical-align:middle}h2,h3{margin:20px 0 10px}p{margin:0 0 10px}.wascapa-img{display:block;height:120px;width:100%%;max-width:1440px;margin:auto;background:#567}</style></head><body><div class="wascapa"><div class="wascapa-img"></div></div><div id="materias-home" style="height:60px"></div><script>%s</script></body></html>'''
JS=open(D+'/home-plantao-1.0.9.js').read()
MED='''()=>{const s=document.querySelector('[data-plantao=home]');if(!s)return null;
const lum=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const rgb=x=>(x.match(/[\\d.]+/g)||[]).map(Number);const fundo=e=>{for(;e;e=e.parentElement){const c=rgb(getComputedStyle(e).backgroundColor);if(c.length<4||c[3]>.99)return c.slice(0,3)}return[255,255,255]};
let min=99,q='';s.querySelectorAll('h2,h3,p,time,.hp-k,.hp-dt,.hp-dl,.hp-live,.hp-ver').forEach(e=>{const a=lum(rgb(getComputedStyle(e).color).slice(0,3)),b=lum(fundo(e)),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(r<min){min=r;q=e.className||e.tagName}});
const B=[...s.querySelectorAll('.hp-big>a')],w=[...s.querySelectorAll('.hp-row>a')];
return{contraste:+min.toFixed(2),pior:q,dest:B.map(a=>[a.getAttribute('href'),Math.round(a.getBoundingClientRect().left),Math.round(a.getBoundingClientRect().top),Math.round(a.getBoundingClientRect().width),Math.round(a.getBoundingClientRect().height)]),um:!!s.querySelector('.hp-um'),row:w.map(a=>[a.dataset.cat,a.getAttribute('href').split('#n-')[1]]),
imgs:[...s.querySelectorAll('.hp-big img')].map(i=>i.currentSrc.split('/').pop()),quebra:[...s.querySelectorAll('img')].filter(i=>i.complete&&!i.naturalWidth).length,
cort:B.flatMap(a=>[...a.querySelectorAll('h3,p')]).filter(e=>e.scrollHeight>e.clientHeight+2).map(e=>e.tagName+' '+e.textContent.slice(0,40)),larg:document.documentElement.scrollWidth-document.documentElement.clientWidth,
sel:[getComputedStyle(s.querySelector('.hp-ver')).userSelect,B[0]&&getComputedStyle(B[0].querySelector('.hp-dl')).userSelect],txt:B.map(a=>a.innerText.replace(/\\n+/g,' | '))}}'''
errs=[];res=[]
def rodar(b,arq,lg,w,tema,modo='',js=JS,dpr=1,nome=None,hover=None):
    c=b.new_context(viewport={'width':w,'height':1000},device_scale_factor=dpr,has_touch=w<900,is_mobile=w<500); p=c.new_page(); pedidos=[]
    p.on('pageerror',lambda e:errs.append((arq,lg,w,str(e))))
    def rota(r):
        u=r.request.url.split('?')[0]; pedidos.append(u)
        if u.startswith('https://site.test'): return r.fulfill(body=PG%(lg,tema,'#0b0f14' if tema=='escuro' else '#fff',js),content_type='text/html')
        if not u.startswith(W): return r.abort()
        f=u[len(W):]
        if f=='v1/plantao/destaques-1.json':
            if modo=='falha': return r.fulfill(status=404)
            if modo=='lento': import time; time.sleep(0)
            f2=H+'/'+arq
        elif modo=='semnotas' and f.endswith('notas.json'): return r.fulfill(status=500)
        elif 'ENSAIO/baffin' in f: f2=R+'/v1/plantao/img/861bf1f32e-960.webp'
        else: f2=R+'/'+f
        return r.fulfill(path=f2,headers={'access-control-allow-origin':'*'}) if os.path.exists(f2) else r.fulfill(status=404)
    p.route('**/*',rota)
    if modo=='lento': p.add_init_script("const _f=window.fetch;window.fetch=(u,o)=>String(u).includes('destaques-1')?new Promise(k=>setTimeout(()=>k(_f(u,o)),3500)):_f(u,o)")
    p.goto('https://site.test/'+('' if lg=='pt' else lg))
    if modo=='lento':
        p.wait_for_selector('.hp-row>a'); antes=p.evaluate(MED); p.wait_for_selector('.hp-big>a'); 
    p.wait_for_timeout(700); p.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); p.wait_for_timeout(500)
    m=p.evaluate(MED)
    if hover: p.hover(hover); p.wait_for_timeout(400)
    if nome:
        s=p.query_selector('[data-plantao=home]')
        if s: s.screenshot(path=f'{TL}/{nome}.jpg',type='jpeg',quality=80)
    c.close()
    if modo=='lento': print('lento: antes',len(antes['dest']),'destaques; depois',len(m['dest']))
    return m,pedidos
if __name__=='__main__':
    novos={c:max((n for n in N if n['cat']==c),key=lambda n:datetime.datetime.fromisoformat(n['data']))['id'] for c in CATS}
    with sync_playwright() as pw:
        b=pw.chromium.launch(); piores=[]
        for arq,q in (('so-saqqara.json',1),('dois.json',2)):
            for lg in('pt','en','es','fr'):
                for w in(390,820,1440):
                    for t in('claro','escuro'):
                        m,ped=rodar(b,arq,lg,w,t,nome=f'{"um" if q==1 else "dois"}-{lg}-{w}-{t}'); ruim=[]
                        if len(m['dest'])!=q or m['um']!=(q==1): ruim.append('destaques')
                        if m['row']!=[[c,novos[c]] for c in CATS]: ruim.append(('fileira',m['row']))
                        if m['larg']>0: ruim.append(('vaza',m['larg']))
                        if m['cort']: ruim.append(m['cort'])
                        if m['quebra']: ruim.append('imagem')
                        if set(m['sel'])!={'none'}: ruim.append(m['sel'])
                        pre='' if lg=='pt' else '/'+lg
                        if any(not d[0].startswith(pre+'/news-features/') for d in m['dest']): ruim.append('link')
                        if any('website-files' in u for u in ped): ruim.append('cdn')
                        if q==1 and any('baffin' in d[0] for d in m['dest']): ruim.append('BAFFIN')
                        if q==2: ruim+=['lado' ] if (m['dest'][0][2]==m['dest'][1][2])!=(w>=820) else []
                        piores.append((m['contraste'],m['pior'],t)); 
                        if ruim: print('RUIM',arq,lg,w,t,ruim)
                        if t=='claro' and lg in('pt','fr'): print(arq,lg,w,m['imgs'],m['dest'])
                        if w==1440 and t=='claro': print(m['txt'][0][:400])
        print('contraste minimo',sorted(set(piores))[:4])
        json.dump({'destaques':[]},open(H+'/zero.json','w'))
        for arq,modo in(('zero.json',''),('dois.json','falha'),('dois.json','lento'),('dois.json','semnotas')):
            m,_=rodar(b,arq,'pt',1440,'claro',modo,nome='extra-'+(modo or 'zero')); print(modo or 'zero',m and (len(m['dest']),len(m['row'])))
        m,_=rodar(b,'dois.json','pt',390,'claro',dpr=3); print('celular 3x',m['imgs'])
        for t in('claro','escuro'): rodar(b,'dois.json','pt',1440,t,nome='hover-'+t,hover='.hp-big>a:first-child')
        b.close()
    print('erros de JS',errs)
