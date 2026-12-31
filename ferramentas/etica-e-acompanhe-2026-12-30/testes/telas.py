"""Fotografa e mede as páginas em simulação (menu, H1 e rodapé imitados; tema de verdade, do repositório).
  python3 -B testes/telas.py /tmp/telas"""
import os, sys, json
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.abspath(A + '/../..'); O = sys.argv[1]
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
TEMA = sorted((f for f in os.listdir(R + '/v1/tema') if f.startswith('tema-1.1.')), key=lambda f: int(f.split('.')[2]))[-1]
H1 = {('etica', 'pt'): 'Ética e Transparência', ('acompanhe', 'pt'): 'Acompanhe a WAS', ('acompanhe', 'en'): 'Follow WAS', ('acompanhe', 'es'): 'Sigue a la WAS', ('acompanhe', 'fr'): 'Suivre la WAS'}
def pag(n, l, tema):
    return f'''<!DOCTYPE html><html lang="{l}" data-tema="{tema}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('was_tema','{tema}')}}catch(e){{}}</script><style>body{{margin:0;background:#000;font:14px/20px Arial;color:#fff}}html[data-tema=claro] body{{background:#f7f5f0;color:#1a1d21}}.top{{height:69px;background:#080b0f}}.cab{{padding:34px 32px 0;max-width:1200px;margin:auto}}h1{{font:700 46px/1.15 Montserrat;margin:0;border-left:10px solid #b90000;padding-left:20px}}@media(max-width:640px){{h1{{font-size:30px}}.cab{{padding:24px 18px 0}}}}h2{{font-size:36px;margin:20px 0}}a{{color:#06c}}</style><script src="{W}tema/{TEMA}"></script></head><body><div class="top"></div><div class="cab"><h1>{H1[n, l]}</h1></div>{open(f"{A}/html-{n}-{l}.html").read()}<footer style="height:80px;background:#080b0f"></footer></body></html>'''
MED = '''()=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4},P=c=>c.match(/[\\d.]+/g).map(Number),L=c=>.2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2]);
const fundo=e=>{for(;e;e=e.parentElement){const c=P(getComputedStyle(e).backgroundColor);if(c.length<4||c[3]>.9)return c}return[255,255,255]};let min=99,q='';const pq=[],fo=[];
document.querySelectorAll('.wet *').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('svg'))return;if(r.right>innerWidth+1||r.left<-1)fo.push(e.className||e.tagName);if(![...e.childNodes].some(n=>n.nodeType==3&&n.data.trim()))return;const a=L(P(getComputedStyle(e).color)),b=L(fundo(e)),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(k<min){min=k;q=e.textContent.slice(0,30)}if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline'&&e.tagName!='INPUT')fo.push('estoura '+e.textContent.slice(0,20))});
document.querySelectorAll('.wet .wet-b').forEach(e=>{if(e.getBoundingClientRect().height<44)pq.push(e.textContent)});const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
return{contraste:+min.toFixed(1),onde:q,rolagem:document.documentElement.scrollWidth-innerWidth,fora:fo,pequenos:pq,repetidos:ids.filter((x,i)=>ids.indexOf(x)!=i),alturaEsquema:Math.round(document.querySelector('.wet-t').getBoundingClientRect().top-document.querySelector('.wet').getBoundingClientRect().top)}}'''
casos = [(n, l, w, t) for n, l in H1 for w in (1440, 820, 390) for t in ('escuro', 'claro')] + [('acompanhe', 'fr', 1024, 'claro'), ('etica', 'pt', 1024, 'claro'), ('etica', 'pt', 320, 'claro')]
mal = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for n, l, w, t in casos:
        c = b.new_context(viewport=dict(width=w, height=900), color_scheme='light' if t == 'claro' else 'dark', permissions=['clipboard-read', 'clipboard-write']); pg = c.new_page(); er = []; pg.on('pageerror', lambda e: er.append(str(e)[:150]))
        def rota(r):
            u = r.request.url.split('?')[0]
            if u.startswith('https://was.test'): return r.fulfill(body=pag(n, l, t), content_type='text/html; charset=utf-8')
            f = R + '/v1/' + u[len(W):] if u.startswith(W) else ''
            return r.fulfill(path=f) if f and os.path.isfile(f) else r.fulfill(status=404, body='')
        pg.route('**/*', rota); pg.goto('https://was.test/' + ('' if l == 'pt' else l + '/') + 'about/x'); pg.wait_for_timeout(900); m = pg.evaluate(MED); m['tema'] = pg.evaluate("document.documentElement.getAttribute('data-tema')")
        if n == 'acompanhe':
            pg.click('#wet-copiar'); pg.wait_for_timeout(150); m['copiado'] = pg.evaluate('navigator.clipboard.readText()'); m['aviso'] = pg.inner_text('#wet-aviso')
        pg.screenshot(path=f'{O}/{n}-{l}-{w}-{t}.png', full_page=True)
        ok = m['contraste'] >= 4.5 and m['rolagem'] <= 0 and not (m['fora'] or m['pequenos'] or m['repetidos'] or er) and m['tema'] == t and (n == 'etica' or m['copiado'].endswith(('/' if l == 'pt' else f'/{l}/') + 'rss.xml'))
        mal += not ok; print('ok  ' if ok else 'RUIM', n, l, w, t, json.dumps(m, ensure_ascii=False), er); c.close()
    b.close()
print('falhas', mal, '| tema', TEMA)
