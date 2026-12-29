"""Mapa novo inteiro no Chromium, com os arquivos do repo e os de ../saida (ou ../saida-teste). Nada vem da internet; o satélite não abre aqui.
Uso: MAPLIBRE=<dist do maplibre-gl 5.24.x> python3 -B teste/tela.py <pasta das telas> [saida|saida-teste] [pt,fr] [390,1280]"""
import json, mimetypes, os, re, sys, glob
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
AQ=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(AQ)+'/'; RZ=os.path.abspath(P+'../..')+'/'; T=sys.argv[1]; os.makedirs(T,exist_ok=True)
SA=P+(sys.argv[2] if len(sys.argv)>2 else 'saida')+'/'; LG=(sys.argv[3] if len(sys.argv)>3 else 'pt,fr').split(','); LA=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '390,1280').split(',')]
ML=os.environ['MAPLIBRE'].rstrip('/')+'/'; W='https://was-mapa-dados.albertoandrich.workers.dev/'; S='https://www.exemplo.test'
NV=os.path.basename(sorted(glob.glob(SA+'mapa-aventura-v*.js'))[-1]); BASE=re.search(r'= (mapa-aventura-v\d+)',open(SA+NV,encoding='utf8').readline())[1]+'.js'
EMB=open(RZ+'ferramentas/frances-2026-12-25/mapa-embed-depois.html',encoding='utf8').read()
def abre(b,l,tema,w,busca,js=NV,quebra=False):
    c=b.new_context(viewport={'width':w,'height':844 if w<700 else 860},has_touch=w<700,is_mobile=w<700,reduced_motion='reduce'); g=c.new_page(); er,falta=[],[]; g.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg=f'''<!doctype html><html lang="{l}" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('wasTema','{tema}');localStorage.setItem('wasMapaTut1','nunca')}}catch(e){{}}</script><script src="{W}v1/tema/tema-1.1.46.js"></script><link rel="stylesheet" href="{W}ml/maplibre-gl.css"><link rel="stylesheet" href="{W}v1/mapa-aventura/mapa-aventura-v11.css"></head><body style="margin:0">{EMB}<script src="{W}ml/maplibre-gl.js"></script><script src="{W}v1/mapa-aventura/{js}"></script></body></html>'''
    def rota(r):
        u=unquote(r.request.url.split('?')[0])
        if u.startswith(S): return r.fulfill(body=pg,content_type='text/html; charset=utf-8')
        p=u[len(W):] if u.startswith(W) else ''; q=''
        if p.startswith('ml/'): q=ML+p[3:]
        elif p=='v1/mapa-aventura/'+NV: q=SA+NV
        elif p.startswith('v1/mapa-aventura/reportagens/'): q='' if quebra else SA+p[len('v1/mapa-aventura/'):]
        elif p: q=RZ+p
        if q and os.path.isfile(q): return r.fulfill(path=q,content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream',headers={'access-control-allow-origin':'*'})
        if p: falta.append(p)
        r.abort()
    g.route('**/*',rota); g.goto(S+('' if l=='pt' else '/'+l)+'/world/adventure-map'+busca); g.wait_for_selector('#cam-RM',state='attached',timeout=90000); g.wait_for_timeout(5000); return c,g,er,falta
PT="()=>window.__wasPontos().map(x=>x.k+':'+x.nome+':'+x.n)"
CT='''()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},K=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},F=e=>{while(e){const c=K(getComputedStyle(e).backgroundColor);if(c[3]>.95)return c;e=e.parentElement}return [255,255,255]};
 const o={menor:99,onde:'',lado:document.documentElement.scrollWidth-innerWidth,baixos:[]};for(const e of document.querySelectorAll('#fichaConteudo *, .camada:has(#cam-S) *, #subf-S *')){if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())||!e.getClientRects().length)continue;const a=L(K(getComputedStyle(e).color)),b=L(F(e)),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(k<o.menor){o.menor=+k.toFixed(2);o.onde=e.textContent.slice(0,40)}}
 for(const e of document.querySelectorAll('#fichaConteudo .rp .btn, #subf-S button, #subf-S summary')){const r=e.getBoundingClientRect();if(r.width&&r.height<44&&!e.dataset.g)o.baixos.push([e.textContent.slice(0,24),Math.round(r.height)])}return o}'''
def busca(g,q,n):
    g.evaluate("q=>{const i=document.querySelector('#busca');i.value=q;i.dispatchEvent(new Event('input'))}",q); g.wait_for_timeout(500)
    r=g.evaluate("()=>[...document.querySelectorAll('#resultados button')].map(b=>b.innerText.replace(/\\n/g,' | '))"); i=next((i for i,x in enumerate(r) if n in x),None); assert i is not None,(q,n,r)
    g.evaluate("i=>document.querySelectorAll('#resultados button')[i].click()",i); g.wait_for_timeout(2500); return r
ROT={'pt':'Grandes reportagens','en':'Feature stories','es':'Grandes reportajes','fr':'Grands reportages'}
if __name__=='__main__':
  with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
    if 'pt' in LG: # desligada, o mapa é igual ao que está no ar; e o arquivo que falta não quebra nada
        c,g,er,f=abre(b,'pt','escuro',1280,'?semtutorial=1',BASE); a=g.evaluate(PT); c.close()
        c,g,er,f=abre(b,'pt','escuro',1280,'?semtutorial=1'); d=g.evaluate(PT); assert a==d and not er,(len(a),len(d),er); print('igual ao mapa do ar com a camada desligada:',len(a),'pontos'); c.close()
        c,g,er,f=abre(b,'pt','escuro',1280,'?semtutorial=1',quebra=True); assert g.evaluate("()=>!document.querySelector('#cam-S')&&!!document.querySelector('#cam-I')") and not er,er; print('sem o arquivo de pontos: a linha some, sem erro'); c.close()
    for l in LG:
      D=json.load(open(glob.glob(SA+f'reportagens/reportagens-*-{l}.json')[-1],encoding='utf8'))
      for w in LA:
        for tema in ('claro','escuro'):
            z=f'{l}-{w}-{tema}'; c,g,er,f=abre(b,l,tema,w,'?semtutorial=1')
            x=g.evaluate("()=>{const i=document.querySelector('#cam-S'),t=i.closest('label');return [i.checked,t.innerText.trim().replace(/\\s+/g,' '),document.querySelector('#subf-S').hidden]}"); assert x[0] is False and ROT[l] in x[1] and str(len(D['p'])) in x[1] and x[2],x
            # painel com a linha da camada; ligar
            g.evaluate("()=>{document.querySelector('.abrir-gaveta').click();const i=document.querySelector('#cam-S');i.click();document.querySelector('#subf-S').open=true;setTimeout(()=>i.closest('label').scrollIntoView({block:'start'}),700)}"); g.wait_for_timeout(2200); g.screenshot(path=f'{T}/{z}-1-painel.png'); m1=g.evaluate(CT)
            nS=g.evaluate("()=>window.__wasPontos().length")
            g.evaluate("()=>document.querySelector('#subf-S .rp-so').click()"); g.wait_for_timeout(2500); ks=set(k.split(':')[0] for k in g.evaluate(PT)); assert ks=={'S'},ks; assert 'f=reportagens' in g.url
            g.evaluate("()=>document.getElementById('palco').classList.remove('gaveta')"); g.wait_for_timeout(1200); g.screenshot(path=f'{T}/{z}-2-so-elas.png')
            g.evaluate("()=>document.querySelector('.f-chip button').click()"); g.wait_for_timeout(1200)
            r=busca(g,'gjoa haven','Gjøa Haven'); h=g.evaluate("()=>[document.querySelectorAll('#fichaConteudo .rp').length,[...document.querySelectorAll('#fichaConteudo .rp a')].map(a=>a.getAttribute('href'))]"); assert h[0]==3 and all(q.startswith(('' if l=='pt' else '/'+l)+'/world/') for q in h[1]),h
            m2=g.evaluate(CT); g.screenshot(path=f'{T}/{z}-3-cartao.png')
            g.evaluate("()=>document.querySelector('#fichaConteudo #aproximar,.fnav #aproximar')?.click()"); g.wait_for_timeout(3500); g.screenshot(path=f'{T}/{z}-4-perto.png')
            print('ok',z,'| contraste',m1['menor'],m1['onde'],'|',m2['menor'],m2['onde'],'| lado',m2['lado'],'| toque<44',m1['baixos']+m2['baixos'],'| erros',er,'| falta',sorted(set(f))[:6],flush=True); assert not er; c.close()
            # aviso oficial, guia ligado e ponto no polo; na busca com a camada desligada, o ponto aberto aparece
            c,g,er,f=abre(b,l,tema,w,'?semtutorial=1'); busca(g,'hadibo','Hadibo'); assert g.evaluate("()=>!document.querySelector('#cam-S').checked&&!!document.querySelector('#fichaConteudo .g-aviso')&&window.__wasPontos().some(x=>x.k==='S')"); g.screenshot(path=f'{T}/{z}-6-aviso.png')
            busca(g,'ushuaia',ROT[l]); print('   ushuaia:',g.evaluate("()=>[...document.querySelectorAll('#fichaConteudo .lug-guia,#fichaConteudo .lug-tb button')].map(x=>x.innerText.replace(/\\n/g,' | '))")); g.screenshot(path=f'{T}/{z}-7-guia.png')
            if any('IceCube' in q['n'] for q in D['p']): busca(g,'icecube','IceCube'); g.screenshot(path=f'{T}/{z}-8-polo.png')
            assert not er,er; c.close()
            alvo='languages-in-contact' if any(q[0]=='languages-in-contact' for q in D['r']) else 'where-is-the-end-of-the-world'; i=[q[0] for q in D['r']].index(alvo); n=sum(any(e[0]==i for e in p['e']) for p in D['p'])
            c,g,er,f=abre(b,l,tema,w,f'?semtutorial=1&f=reportagens&cat={alvo}'); q=g.evaluate("()=>[document.querySelector('.f-chip b')?.innerText,document.querySelector('.camada:has(#cam-S) .n').innerText,window.__wasPontos().reduce((s,x)=>s+x.n,0)]"); assert q[0]==D['r'][i][1] and q[1]==str(n) and q[2]==n,(q,n); g.screenshot(path=f'{T}/{z}-5-uma.png'); assert not er; c.close()
    b.close()
