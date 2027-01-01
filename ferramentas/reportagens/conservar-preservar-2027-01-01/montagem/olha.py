#!/usr/bin/env python3
"""Abre a reportagem numa página simulada do portal (cabeçalho do Webflow, tema de verdade, Worker lido do disco) e tira fotos da tela. Não usa a rede.
Foto que ainda não foi gerada aparece como quadro cinza; com FALTA=1 ela falta de verdade.
Uso: python3 -B olha.py <pasta de saída> [pecas|pagina|mede|mapa|ouro]   Precisa de playwright e do Chrome. MapLibre: pasta em MLIB (npm pack maplibre-gl@5)."""
import json,mimetypes,os,re,sys
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); SAI=sys.argv[1]; MODO=sys.argv[2] if len(sys.argv)>2 else 'mede'
sys.path[:0]=[A,R+'/ferramentas/fotos-leves']; VER='1.0.0'; SLUG='conservation-and-preservation'; TIT=json.load(open(A+'/titulos.json')); MLIB=os.environ.get('MLIB','/home/claude/mini-leve/teste/maplibre'); perdidos=set()
def pagina(l,tema):
    return f'''<!doctype html><html lang="{l}" data-wf-page="x"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TIT[l]}</title>
<script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('wasTema','{tema}')}}catch(e){{}}document.documentElement.setAttribute('data-tema','{tema}')</script>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/tema-1.1.47.js"></script>
<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/reportagens/conservar-preservar/conservar-preservar-{VER}.css">
<style>*{{box-sizing:border-box}}body{{margin:0;font-family:Arial;color:#333}}h2{{font-size:32px;margin-top:20px}}p{{margin-bottom:10px}}figure{{margin:0 0 10px}}.pg-avex-container-a{{max-width:1200px;margin:0 auto;padding:0 20px}}.pg-avex-head-title{{font:800 clamp(30px,5vw,56px)/1.08 Montserrat;margin:0}}.pg-avex-head-div{{position:relative;display:flex;align-items:center;gap:22px}}.pg-avex-head-div:before{{content:'';flex:none;width:96px;height:96px;background:#b90000}}.ds-head-icon{{position:absolute;left:18px;width:60px}}@media(max-width:991px){{.pg-avex-head-div:before{{width:66px;height:66px}}}}@media(max-width:767px){{.pg-avex-head-div:before{{width:6px;height:auto;align-self:stretch}}.ds-head-icon{{display:none}}}}</style></head><body>
<header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div"><h1 class="pg-avex-head-title">{TIT[l]}</h1><img class="ds-head-icon" src="https://was-mapa-dados.albertoandrich.workers.dev/v1/icones-cabecalho/fim-do-mundo-1.svg" alt=""></div></div></header><footer class="footer-section" style="background:#000;color:#fff;padding:40px">rodapé</footer>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/reportagens/conservar-preservar/conservar-preservar-{VER}.js"></script></body></html>'''
# só no teste: foto parecida que já existe, no lugar da que ainda não foi gerada
PARECIDA={}
def vaga(k):
    """lugar da foto que ainda não tem versão leve: só no teste"""
    import rotulos; from commons import chave
    f=next(f for f in rotulos.FOTOS.values() if chave(f['arquivo'])==k); w,h=f['wh']
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 1000 {1000*h//w}"><rect width="1000" height="{1000*h//w}" fill="#56606b"/><text x="500" y="{500*h//w}" fill="#fff" font-size="34" font-family="Arial" text-anchor="middle">FOTO A GERAR</text><text x="500" y="{500*h//w+44}" fill="#fff" font-size="20" font-family="Arial" text-anchor="middle">{k[:60]}</text></svg>'
def rota(tema):
    def f(r):
        u=r.request.url.split('?')[0].split('#')[0]
        m=re.match(r'https://www\.worldadventuresociety\.org(?:/(en|es|fr))?/world/'+SLUG+'$',u)
        if m: return r.fulfill(body=pagina(m[1] or 'pt',tema),content_type='text/html; charset=utf-8')
        m=re.match(r'https://(?:was-mapa-dados\.albertoandrich\.workers\.dev|cdn\.jsdelivr\.net/gh/[^/]+/was-mapa-dados@[0-9a-f]+)/(.+)$',u)
        import urllib.parse
        p=None
        if m:
            p=R+'/'+urllib.parse.unquote(m[1]); p=p if os.path.isfile(p) else '/home/claude/was-mapa-dados/'+urllib.parse.unquote(m[1])
            if '/reportagens/conservar-preservar/' in p: p=os.path.dirname(A)+'/publicar/'+os.path.basename(p)
            g=re.search(r'v1/leves-h/(.+)-(1600|800)\.webp$',p)
            if g and not os.path.isfile(p):
                g1=re.sub('-800.webp$','-1600.webp',p)
                if os.path.isfile(g1): p=g1
                elif os.environ.get('FALTA')!='1' and g[1] in PARECIDA: p=R+f'/v1/leves-h/{PARECIDA[g[1]]}-1600.webp'
                elif os.environ.get('FALTA')!='1': return r.fulfill(body=vaga(g[1]),content_type='image/svg+xml')
        m=re.match(r'https://cdn\.jsdelivr\.net/npm/maplibre-gl@[^/]+/dist/(.+)$',u)
        if m: p=MLIB+'/'+m[1]
        if p and os.path.isfile(p): return r.fulfill(body=open(p,'rb').read(),content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream',headers={'Access-Control-Allow-Origin':'*'})
        perdidos.add(u[:140]); return r.abort()
    return f
ABRE="document.querySelectorAll('#was-conservar-preservar details').forEach(d=>d.open=true)"
MEDE='''()=>{const o={};const vw=document.documentElement.clientWidth;const lum=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
const cor=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m};const fundo=e=>{while(e){const c=cor(getComputedStyle(e).backgroundColor);if(c[3]>.99)return c;e=e.parentElement}return [255,255,255,1]};
o.lateral=document.documentElement.scrollWidth-vw;o.fora=[];o.baixo=[];o.corta=[];o.toque=[];const at=document.getElementById('was-conservar-preservar');if(!at)return {erro:'sem corpo'};let menor=99;
const w=document.createTreeWalker(at,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(e.closest('script,style,.wmm,svg')||(vw<=700&&e.closest('.wnel-tb thead')))continue;const r0=document.createRange();r0.selectNodeContents(n);const b=r0.getBoundingClientRect();if(!b.width)continue;
 const st=getComputedStyle(e);const f=fundo(e),c=cor(st.color),a=lum(c),d=lum(f),k=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);menor=Math.min(menor,k);if(k<4.5)o.baixo.push([k.toFixed(2),n.textContent.trim().slice(0,40),st.color,f.join()]);
 if(b.right>vw+1||b.left<-1)o.fora.push(n.textContent.trim().slice(0,40));
 if(parseFloat(st.fontSize)<12)o.corta.push(['pequeno',st.fontSize,n.textContent.trim().slice(0,30)]);}
at.querySelectorAll('.wnel-i').forEach(p=>{const pb=p.getBoundingClientRect();const L=[...p.querySelectorAll('em,b,span,text,time,p,dd,dt')].filter(e=>e.offsetParent!==null||e.tagName==='text').filter(e=>![...e.children].some(x=>/^(EM|B|SPAN|P|SMALL)$/.test(x.tagName))&&e.textContent.trim()).map(e=>{const q=document.createRange();q.selectNodeContents(e);return [e,q.getBoundingClientRect()]}).filter(x=>x[1].width);
 for(const [e,b] of L)if(b.right>pb.right+1||b.left<pb.left-1)o.fora.push(p.id+': '+e.textContent.slice(0,40));
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][1],b=L[j][1];if(L[i][0].contains(L[j][0])||L[j][0].contains(L[i][0]))continue;const x=Math.min(a.right,b.right)-Math.max(a.left,b.left),y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(x>2&&y>3)o.corta.push(['sobre',p.id,L[i][0].textContent.slice(0,25),L[j][0].textContent.slice(0,25)])}});
o.menor=menor.toFixed(2);o.quebradas=[...at.querySelectorAll('img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src.slice(-60));o.h1=document.querySelectorAll('h1').length;return o}'''
if __name__=='__main__':
    os.makedirs(SAI,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--host-resolver-rules=MAP * ~NOTFOUND','--disable-background-networking','--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for l in (os.environ.get('LG') or 'pt en es fr').split():
            for w in [int(x) for x in (os.environ.get('LARG') or '390 1280').split()]:
                for tema in (os.environ.get('TEMA') or 'escuro claro').split():
                    c=b.new_context(viewport={'width':w,'height':844 if w<700 else 900},reduced_motion='reduce'); pg=c.new_page(); er=[]
                    pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.route('**/*',rota(tema))
                    pg.goto(f'https://www.worldadventuresociety.org{"" if l=="pt" else "/"+l}/world/{SLUG}'); pg.wait_for_selector('#was-conservar-preservar'); pg.wait_for_timeout(700)
                    n=f'{SAI}/{l}-{w}-{tema}'
                    if os.environ.get('ABERTO'): pg.evaluate(ABRE); pg.wait_for_timeout(200)
                    if MODO=='pecas':
                        for i,e in enumerate(pg.query_selector_all('.wnel-i')): e.screenshot(path=f'{n}-{i+1}.png')
                    elif MODO=='pagina':
                        pg.evaluate("document.querySelectorAll('img[loading]').forEach(i=>i.loading='eager')"); pg.wait_for_function("[...document.images].every(i=>i.complete)"); pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))"); pg.wait_for_timeout(800); pg.screenshot(path=n+'.png',full_page=True)
                    elif MODO=='ouro':
                        pg.evaluate("document.querySelectorAll('.wnro img').forEach(i=>i.loading='eager')"); pg.wait_for_function("[...document.querySelectorAll('.wnro img')].every(i=>i.complete)"); pg.evaluate("Promise.all([...document.querySelectorAll('.wnro img')].map(i=>i.decode()))"); pg.evaluate("document.querySelector('.wnro details').open=true"); pg.wait_for_timeout(500); pg.query_selector('.wnro').screenshot(path=n+'-ouro.png')
                    elif MODO=='mapa':
                        pg.evaluate("document.getElementById('mapa').scrollIntoView()"); pg.wait_for_timeout(int(os.environ.get('ESPERA','9000'))); pg.screenshot(path=n+'-mapa.png')
                        if os.environ.get('VISTA'):
                            pg.click(f".wmm-vs button:nth-child({os.environ['VISTA']})"); pg.wait_for_timeout(5000); pg.screenshot(path=n+'-vista'+os.environ['VISTA']+'.png')
                    print(l,w,tema,pg.evaluate('document.documentElement.getAttribute("data-tema")'),json.dumps(pg.evaluate(MEDE),ensure_ascii=False) if MODO=='mede' else '',er,flush=True); c.close()
        b.close()
    print('pedidos sem resposta:',sorted(perdidos)[:40])
