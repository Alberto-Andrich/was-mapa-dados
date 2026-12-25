"""Antes e depois do rostos-1.0.0.js em páginas montadas com os scripts em uso. python3 ferramentas/cortes/teste-site.py <pasta das telas> [pagina ...]
   'modelo' imita os cartões dos modelos (dw-card 1:1, 3:2 e 16:9) com todos os exploradores e aventureiros do índice da busca."""
import glob, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from teste import *
from playwright.sync_api import sync_playwright
T = sys.argv[1]; os.makedirs(T, exist_ok=True); so = sys.argv[2:]
ID = {}
for p in sorted(glob.glob(R + 'v1/leves/*.webp')): ID.setdefault(os.path.basename(p)[:24], p[len(R):])
def extra(u):
    if 'website-files.com' in u: return ID.get(urllib.parse.unquote(u.split('?')[0].split('/')[-1])[:24])
    return None
IND = json.load(open(R + 'v1/busca/indice.json'))['itens']
gente = [(e['p'], e['i']) for e in IND if e.get('i') and re.match('/(explorers|aventureiros-e-exploradores)/', e['p'])]
def cartoes(t): return '<section class="dw-section"><h2>%s</h2><div class="%s" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:24px">' % (t[0], t[1]) + ''.join('<div class="dw-card"><a class="dw-card-link" style="display:block" href="%s"><img class="dw-card-img" src="%s" alt=""><p>%s</p></a></div>' % (p, i, p.split('/')[-1]) for p, i in gente) + '</div></section>'
sc = lambda f: f'<script src="{W}v1/{f}"></script>'
PG = {
 'modelo11': ('/explorers/teste', lambda: cartoes(('1:1', 'q')), ''),
 'modelo32': ('/explorers/teste', lambda: cartoes(('3:2', 'q32')), '<style>.q32 .dw-card-img{aspect-ratio:3/2!important;object-position:50% 50%}</style>'),
 'modelo169': ('/explorers/teste', lambda: cartoes(('16:9', 'q169')), '<style>.q169 .dw-card-img{aspect-ratio:16/9!important;object-position:50% 50%}</style>'),
 'busca': ('/search?query=navegador', lambda: '<div id="was-busca" data-idx="' + W + 'v1/busca/indice.json"></div>' + sc('busca/wasbusca-1.1.5.js'), ''),
 'herois': ('/world/herois', lambda: '<div id="herois-lista"></div>' + sc('herois/herois-1.0.3.js'), ''),
 'recordes': ('/records', lambda: '<div data-recordes="pagina"></div>' + sc('recordes/recordes-1.0.3.js'), ''),
 'radar': ('/', lambda: '<section class="rdh" data-radar-app><p data-rdh="kick"></p><div class="rdh-tabs"></div><div class="rdh-out"></div></section>' + sc('radar/radar-home-1.0.13.js'), ''),
 'fundo': ('/teste', lambda: '<section style="display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px">' + ''.join('<div class="pg-avex-img" style="height:130px;background-size:cover;background-position:50%% 50%%;background-image:url(&quot;%s&quot;)"></div>' % i.replace('(', '%28').replace(')', '%29') for p, i in gente[:80]) + '</section>', ''),
 'quando': ('/when-to-go', lambda: '<div data-recordes="pagina"></div>' + sc('quando/quando-1.0.1.js'), ''),
}
MEDE = '''async W=>{const F=await (await fetch(W+'v1/cards/rostos-1.0.0.json')).json(),o={tema:document.documentElement.getAttribute('data-tema'),fotos:0,rosto:0,corta5:0,corta40:0,nomes:[],sobra:document.documentElement.scrollWidth-innerWidth,caixas:{}};
for(const i of document.images){const c=getComputedStyle(i);if(c.objectFit!='cover'||!i.clientWidth||!i.naturalWidth||/blur/.test(c.filter))continue;o.fotos++;const b=decodeURIComponent((i.currentSrc||i.src).split('/').pop());let m,k;
if(m=/^([0-9a-f]{8})[0-9a-f]{10}([0-9a-f]{6})/.exec(b))k=m[1]+m[2];else if(m=/-([0-9a-f]{5,8})-[0-9]+.webp$/.exec(b))k='h'+m[1];if(/recordes.img/.test(i.src))k='r:'+b.replace(/-[0-9]+.webp$/,'');
const f=F[k];if(!f)continue;o.rosto++;const w=i.clientWidth,h=i.clientHeight,r=i.naturalWidth/i.naturalHeight,s=Math.max(w/i.naturalWidth,h/i.naturalHeight),W2=i.naturalWidth*s,H2=i.naturalHeight*s,[x,y]=c.objectPosition.split(' ').map(v=>parseFloat(v)/100);
const cx=(w/h).toFixed(2);o.caixas[cx]=(o.caixas[cx]||0)+1;const L=(w-W2)*x,Tp=(h-H2)*y,x0=L+W2*f[1]/100,x1=L+W2*f[3]/100,y0=Tp+H2*f[2]/100,y1=Tp+H2*f[4]/100;
const q=Math.max((Math.max(0,-x0)+Math.max(0,x1-w))/(x1-x0),(Math.max(0,-y0)+Math.max(0,y1-h))/(y1-y0));if(q>.05){o.corta5++;if(q>.4)o.corta40++;o.nomes.push(b.slice(-26)+' '+q.toFixed(2))}}
o.caixas=Object.entries(o.caixas).sort((a,b)=>b[1]-a[1]).slice(0,3).join(' | ');return o}'''
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for n, (url, corpo, cab) in PG.items():
            if so and n not in so: continue
            for w in (390, 768, 1440, 2560):
                for tema in ('escuro', 'claro') if w in (390, 1440) else ('escuro',):
                    for lado in ('antes', 'depois'):
                        c, g, e = abre(b, w, tema, url, corpo() + (sc('cards/rostos-1.0.0.js') if lado == 'depois' else ''), extra=extra, cabeca=cab, espera=3000)
                        g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(2500)
                        m = g.evaluate(MEDE, W); nomes = m.pop('nomes'); print(n, w, tema, lado, m, 'erros:', e, nomes[:6] if lado == 'depois' else '', flush=True)
                        g.screenshot(path=f'{T}/{n}-{w}-{tema}-{lado}.jpg', type='jpeg', quality=70); c.close()
