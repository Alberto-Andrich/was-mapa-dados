"""Mede e fotografa o cabeçalho novo em página simulada (o CSS do Webflow não está no repositório; aqui há uma imitação do h1 antigo).
Uso: python3 -B .../testes/cabecalho.py PASTA_DAS_TELAS [PASTA @fontsource]"""
import sys,os,re,json,base64
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))+'/'; O=sys.argv[1]; F=sys.argv[2] if len(sys.argv)>2 else ''
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
FT=''.join('@font-face{font-family:%s;font-weight:%d;src:url(data:font/woff2;base64,%s)}'%(n.capitalize(),w,b64(f'{F}/{n}/files/{n}-latin-{w}-normal.woff2')) for n in('montserrat','lato') for w in(300,400,600,700)) if F else ''
T={'was-lives':dict(pt='WAS Lives',en='WAS Lives',es='WAS Lives',fr='WAS Lives'),'o-que-fazemos':dict(pt='O que fazemos',en='What we do',es='Qué hacemos',fr='Ce que nous faisons')}
LG=dict(pt='pt-BR',en='en',es='es',fr='fr'); PATH={'was-lives':'/lives','o-que-fazemos':'/about/what-we-do'}
VELHO='''body{margin:0;background:#000;font-family:Arial;font-size:14px;line-height:20px}h1{font-size:96px;margin:20px 0 10px;color:#b90000}.home-section-default{background:#000;padding:90px 32px 40px}.form-header{font:600 44px/1.3 Montserrat;color:#fff;max-width:1200px;margin:10px auto 40px}.w-container{max-width:940px;margin:0 auto;padding:12px 0}.head-default.pgs-sobre,.sobre-text-default{display:none}
.menu-topbar{position:fixed;top:0;left:0;right:0;height:69px;background:#080b0f;z-index:9}.menu-homelink{position:fixed;top:15px;left:50%;transform:translateX(-50%);z-index:10}.manu-masterlogo{display:block;width:82px;height:84px;border-radius:50%;background:#225}
@media(max-width:767px){.menu-homelink{position:absolute;top:80px}.manu-masterlogo{width:66px;height:67px}}.sobre-bottom-menu-div{color:#999;text-align:center;padding:30px 0}'''
RODAPE='<style>html[data-tema=claro]:not(#tc_a):not(#tc_b):not(#tc_w) .head-default.pgs-sobre{color:#14181d!important}h1.form-header.pgs-sobre{box-sizing:border-box;padding-left:clamp(20px,4.8vw,40px)}</style>'
def pag(n,l,tema,novo,sob):
    lv=n=='was-lives'
    css=f'<link rel=stylesheet href="{W}lives/lives-1.2.0.css">' if lv else f'<link rel=stylesheet href="{W}site/o-que-fazemos-1.0.0.css">'
    js=f'<script src="{W}lives/pagina-1.2.0-{l}.js"></script>' if lv else f'<script src="{W}site/o-que-fazemos-1.1.0.js"></script>'
    return f'''<!DOCTYPE html><html lang="{LG[l]}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('was_tema','{tema}')}}catch(e){{}}</script><style>{FT}{VELHO}</style><script src="{W}tema/tema-1.1.45.js"></script>{css}{f'<link rel="stylesheet" href="{W}site/cabecalho-{n}-1.0.0.css">' if novo else ''}{f'<link rel="stylesheet" href="{W}site/cabecalho-sobretitulo-1.0.0.css">' if sob else ''}</head><body><a class="menu-homelink" href="/"><span class="manu-masterlogo"></span></a><header class="menu-topbar"></header>
<div class="home-section-default pgs-sobre"><h1 class="form-header pgs-sobre">{T[n][l]}</h1><div class="w-container"><div class="head-default pgs-sobre">Nosso trabalho</div><div class="sobre-text-default pgs-sobre">Texto antigo</div></div><div class="sobre-bottom-menu-div">Conhecendo a WAS | O que fazemos | Onde estamos | Quem somos</div></div><footer class="footer-section" style="background:#000;height:120px"></footer>{RODAPE}{js}</body></html>'''
MED='''()=>{const q=s=>document.querySelector(s),h=q('h1'),r=document.createRange();r.selectNodeContents(h);const t=r.getBoundingClientRect(),a=q('.wv-abre,.wlv-abre'),ra=document.createRange();ra.selectNodeContents(a);const ab=ra.getBoundingClientRect(),g=q('.manu-masterlogo').getBoundingClientRect(),c=getComputedStyle(h,'::before'),H=h.getBoundingClientRect(),cs=getComputedStyle(h);
const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4},L=c=>{c=c.match(/[\\d.]+/g).map(Number);return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])},K=(x,y)=>{x=L(x);y=L(y);return +((Math.max(x,y)+.05)/(Math.min(x,y)+.05)).toFixed(1)};
return{fonte:cs.fontSize+' '+cs.fontWeight,titulo:[t.left,t.top,t.right,t.bottom].map(Math.round),quadrado:[c.width,c.height,c.backgroundImage.includes('.svg')?'icone':'sem'].join(' '),h1:[H.top,H.bottom].map(Math.round),frase:[ab.left,ab.top].map(Math.round),vao:Math.round(ab.top-t.bottom),logo:!(t.right<g.left||t.left>g.right||t.top>=g.bottom||t.bottom<=g.top),contraste:K(cs.color,cs.backgroundColor),frase_ct:K(getComputedStyle(a).color,getComputedStyle(a.closest('section')).backgroundColor),rolagem:document.documentElement.scrollWidth-innerWidth,h1s:document.querySelectorAll('h1').length,cls:+(window.__cls||0).toFixed(4)}}'''
casos=[(n,l,w,t,1,0) for n in T for l,w,t in [('pt',1280,'escuro'),('pt',1440,'escuro'),('pt',1440,'claro'),('fr',1440,'claro'),('en',1024,'escuro'),('es',820,'claro'),('pt',820,'escuro'),('fr',600,'escuro'),('pt',390,'escuro'),('pt',390,'claro'),('fr',390,'claro'),('es',390,'escuro'),('en',390,'escuro')]]
casos+=[(n,'pt',1280,'escuro',0,0) for n in T]+[(n,'fr',1440,'claro',1,1) for n in T]+[(n,'pt',390,'escuro',1,1) for n in T]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); mal=0
    for n,l,w,t,novo,sob in casos:
        pg=b.new_page(viewport=dict(width=w,height=900),color_scheme='light' if t=='claro' else 'dark'); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:120])); ped=[]
        def rota(r):
            u=r.request.url.split('?')[0]
            if u.startswith('http://was.test'): return r.fulfill(body=pag(n,l,t,novo,sob),content_type='text/html; charset=utf-8')
            f=R+'v1/'+u[len(W):] if u.startswith(W) else ''
            if f and os.path.isfile(f): ped.append(u[len(W):]); return r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':{'css':'text/css','js':'text/javascript','svg':'image/svg+xml','json':'application/json','webp':'image/webp'}.get(f.rsplit('.',1)[-1],'application/octet-stream')})
            return r.fulfill(status=404,body='')
        pg.route('**/*',rota)
        pg.add_init_script("new PerformanceObserver(l=>l.getEntries().forEach(e=>e.sources.forEach(s=>{const n=s.node;if(n&&n.nodeType==1&&n.matches('h1,h1 *'))window.__cls=(window.__cls||0)+e.value}))).observe({type:'layout-shift',buffered:true})")
        pg.goto('http://was.test'+('' if l=='pt' else '/'+l)+PATH[n]); pg.wait_for_timeout(2600); m=pg.evaluate(MED)
        nome=f'{n}-{l}-{w}-{t}'+('' if novo else '-antes')+('-sob' if sob else ''); pg.screenshot(path=f'{O}/{nome}.png')
        ok=not novo or(not m['logo'] and m['rolagem']<=0 and m['contraste']>=4.5 and m['h1s']==1 and m['cls']<.01 and not er and('icone' in m['quadrado'])==(w>767) and(abs(m['frase'][0]-m['titulo'][0])<=2 if w>767 else True)); mal+=not ok
        print('ok  ' if ok else 'RUIM',nome,json.dumps(m,ensure_ascii=False),er); pg.close()
    b.close(); print('falhas',mal)
