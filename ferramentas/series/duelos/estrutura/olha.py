#!/usr/bin/env python3
"""Abre as páginas montadas num site simulado (classes de verdade do Webflow em ferramentas/livros/teste-pagina/classes.css, tema de verdade, Worker lido do disco), mede e fotografa. Não usa a rede.
Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/olha.py <pasta das páginas> <pasta das fotos> [caminho ...]   caminho: '' = entrada, um slug, ou tribunal:<slug> para o bloco de volta
Variáveis: LG='pt en es fr', LARG='1440 390', TEMA='claro escuro', MAPA=1 (espera o mapa), PRE=nome no começo do arquivo. Mapa: MapLibre em MLIB (npm pack maplibre-gl@5). Letra Lato em LATO (npm pack @fontsource/lato)."""
import json,mimetypes,os,re,sys,urllib.parse
from playwright.sync_api import sync_playwright
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); PG,SAI=map(os.path.abspath,sys.argv[1:3]); ALVO=sys.argv[3:] or ['']; VER=os.environ.get('VER','1.1.0'); MLIB=os.environ.get('MLIB','/tmp/fdm/npm/package/dist'); LATO=os.environ.get('LATO','/tmp/lato/package/files'); W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
CL=re.sub(r'body\{[^}]*\}','',open(R+'/ferramentas/livros/teste-pagina/classes.css',encoding='utf8').read(),count=1)
TIT=lambda h:(re.search(r'"headline": "([^"]+)"',h) or re.search(r'"@type": "CollectionPage".*?"name": "([^"]+)"',h) or [0,'O Tribunal da História'])[1]
BASE=''.join(f"@font-face{{font-family:Lato;font-weight:{w};src:url(https://teste.local/lato-{w}.woff2)}}" for w in (300,400,700))+'body{margin:0;background:#000;color:#fff;font:14px/20px Lato,Arial,sans-serif}.pg-avex-section{background:#000;padding:110px 0 34px}.pg-avex-container-a{max-width:1280px;margin:0 auto;padding:0 30px}.pg-avex-head-div{display:flex;align-items:center;gap:22px}.ds-head-icon{order:-1;flex:none;width:96px;height:96px;padding:18px;background:#b90000}.pg-avex-head-title{margin:0;color:#fff;font:700 clamp(27px,4.2vw,56px)/1.12 Montserrat,Arial}.ds-note{padding:20px 24px;border-top:4px solid #b90000;background:#11161d;font:400 17px/1.55 Lato}.ds-list{padding-left:20px;font:400 18px/1.55 Lato}.ds-card{border-top:4px solid #b90000;background:#11161d;color:inherit}.ds-card-img{display:block;width:100%;height:220px;object-fit:cover}.ds-card-body{padding:20px}.ds-meta{margin-bottom:8px;color:#9aa3ad;font:400 14px/1.45 Lato}@media(max-width:767px){.pg-avex-section{padding-top:84px}.pg-avex-container-a{padding:0 20px}.ds-head-icon{width:66px;height:66px;padding:12px}.pg-avex-head-div{gap:14px}}'
def pagina(l,tema,h,ic='duelos',script=True,corpo=True):
    j=f'<script src="{W}series/duelos/duelos-{VER}.js" defer></script>' if script else ''
    return f'''<!doctype html><html lang="{l}" data-wf-page="x"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>PRÉVIA</title>
<script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('wasTema','{tema}')}}catch(e){{}}document.documentElement.setAttribute('data-tema','{tema}')</script><style>{CL}{BASE}</style>
<script src="{W}tema/tema-1.1.45.js"></script><link rel="stylesheet" href="{W}series/duelos/duelos-{VER}.css"></head><body>
<header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div"><h1 class="pg-avex-head-title">{TIT(h)}</h1><img class="ds-head-icon" src="{W}icones-cabecalho/{ic}-1.svg" alt=""></div></div></header>{h if corpo else ''}<footer class="footer-section" style="background:#000;color:#fff;padding:40px">rodapé</footer>{j}</body></html>'''
def arq(u):   # endereço do Worker -> arquivo do disco. Primeiro o que está nesta pasta, depois v1/
    p=urllib.parse.unquote(u); 
    if p.startswith('v1/series/duelos/'): return PG+'/'+p.split('/')[-1]
    if p=='v1/icones-cabecalho/duelos-1.svg': return f"{A}/icone/duelos-{os.environ.get('ICONE','1')}.svg"
    n=A+'/v1-novos/'+VER+'/'+p[3:]   # recorte ou desenho nosso que ainda não subiu
    return n if p.startswith('v1/leves-h/') and not os.path.isfile(R+'/'+p) and os.path.isfile(n) else R+'/'+p
perdidos=set()
def rota(tema,corpo):
    def f(r):
        u=r.request.url.split('?')[0].split('#')[0]; m=re.match(r'https://www\.worldadventuresociety\.org(?:/(en|es|fr))?/(duel-of-ideas|court-of-history)(?:/([a-z0-9-]+))?$',u)
        if m:
            l=m[1] or 'pt'
            if m[2]=='court-of-history':
                v=open(f'{PG}/volta-{m[3]}-{VER}-{l}.html',encoding='utf8').read(); caso=next(json.load(open(f'{R}/ferramentas/tribunal/saida/{x}')) for x in sorted(os.listdir(R+'/ferramentas/tribunal/saida')) if f'"{m[3]}"' in open(f'{R}/ferramentas/tribunal/saida/{x}').read()[:200])
                h=f'<div class="dw-section w-richtext">{caso["linguas"][l]["corpo"]}</div>{v}<i hidden>"headline": "{caso["linguas"][l]["name"]}"</i>'; return r.fulfill(body=pagina(l,tema,h,'tribunal',False),content_type='text/html; charset=utf-8')
            h=open(f'{PG}/{m[3] or "entrada"}-{VER}-{l}.html',encoding='utf8').read(); return r.fulfill(body=pagina(l,tema,h,corpo=corpo),content_type='text/html; charset=utf-8')
        m=re.match(r'https://(?:was-mapa-dados\.albertoandrich\.workers\.dev|cdn\.jsdelivr\.net/gh/[^/]+/was-mapa-dados@[^/]+)/(.+)$',u); p=arq(m[1]) if m else None
        m=re.match(r'https://cdn\.jsdelivr\.net/npm/maplibre-gl@[^/]+/dist/(.+)$',u)
        if m: p=MLIB+'/'+m[1]
        m=re.match(r'https://teste\.local/(.+)$',u)
        if m: p=f"{LATO}/lato-latin-{m[1][5:8]}-normal.woff2" if m[1].startswith('lato-') else A+'/'+m[1]
        if p and os.path.isfile(p): return r.fulfill(body=open(p,'rb').read(),content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream',headers={'Access-Control-Allow-Origin':'*'})
        perdidos.add(u[:140]); return r.abort()
    return f
MEDE='''(sel)=>{const at=document.querySelector(sel);if(!at)return {erro:'sem corpo'};const vw=document.documentElement.clientWidth,o={lateral:document.documentElement.scrollWidth-vw,fora:[],baixo:[],pequeno:[],toque:[]};let menor=99;
const lum=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};const cor=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m};const fundo=e=>{while(e){const c=cor(getComputedStyle(e).backgroundColor);if(c[3]>.99)return c;e=e.parentElement}return [255,255,255,1]};
const w=document.createTreeWalker(at,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(e.closest('script,style,.wmm,.wmm-fw,.wmm-key,svg,.du-lido'))continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(!b.width)continue;const st=getComputedStyle(e),f=fundo(e),a=lum(cor(st.color)),d=lum(f),k=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);menor=Math.min(menor,k);
if(k<4.5)o.baixo.push([k.toFixed(2),n.textContent.trim().slice(0,40),st.color,f.join()]);if(b.right>vw+1||b.left<-1)o.fora.push(n.textContent.trim().slice(0,40));if(parseFloat(st.fontSize)<13)o.pequeno.push([st.fontSize,n.textContent.trim().slice(0,30)])}
at.querySelectorAll('li a,.ds-card').forEach(a=>{const b=a.getBoundingClientRect();if(a.closest('.du-mais,.du-ponte')&&a.parentElement.firstChild===a&&b.height<40)o.toque.push([Math.round(b.height),a.textContent.slice(0,30)])});
const L=[...at.querySelectorAll('.du-lado')].map(x=>{const b=x.getBoundingClientRect(),i=x.querySelector('.du-ideia').getBoundingClientRect();return [b.left,b.width,i.top,i.height].map(Math.round)});
o.menor=menor.toFixed(2);o.lados=L;o.h1=document.querySelectorAll('h1').length;o.titulos=[...at.querySelectorAll('h2,h3')].length;o.quebradas=[...at.querySelectorAll('img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src.slice(-50));o.mapa=(at.querySelector('.ds-fig-map')||{}).className;return o}'''
if __name__=='__main__':
    os.makedirs(SAI,exist_ok=True); mapa=os.environ.get('MAPA')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for alvo in ALVO:
            for l in os.environ.get('LG','pt').split():
                for w in map(int,os.environ.get('LARG','1440 390').split()):
                    for tema in os.environ.get('TEMA','claro escuro').split():
                        c=b.new_context(viewport={'width':w,'height':844 if w<700 else 900},reduced_motion='reduce',device_scale_factor=1); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:160])); pg.route('**/*',rota(tema,not os.environ.get('SEMCORPO')))
                        t=alvo.startswith('tribunal:'); s=alvo.split(':')[-1]; pg.goto(f'https://www.worldadventuresociety.org{"" if l=="pt" else "/"+l}/{"court-of-history" if t else "duel-of-ideas"}{"/"+s if s else ""}')
                        sel='#was-duelos-volta' if t else '#was-duelos'; pg.wait_for_selector(sel); pg.evaluate("document.querySelectorAll('img[loading]').forEach(i=>i.loading='eager')"); pg.wait_for_function("[...document.images].every(i=>i.complete)"); pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))"); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(700); r=pg.evaluate(MEDE,sel)
                        if mapa and not t and s: pg.evaluate("document.querySelector('.ds-fig-map').scrollIntoView()"); pg.wait_for_timeout(int(os.environ.get('ESPERA','9000'))); r['mapa']=pg.evaluate("document.querySelector('.ds-fig-map').className"); pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300)
                        n=f"{SAI}/{os.environ.get('PRE','')}{('tribunal-volta' if t else s) or 'entrada'}-{l}-{w}-{tema}.png"
                        if t: pg.query_selector(sel).screenshot(path=n)
                        else: pg.screenshot(path=n,full_page=True)
                        print(os.path.basename(n),pg.evaluate('document.documentElement.getAttribute("data-tema")'),json.dumps(r,ensure_ascii=False),er,flush=True); c.close()
    if perdidos: print('pedidos que não achei no disco:',*sorted(perdidos)[:12],sep='\n  ')
