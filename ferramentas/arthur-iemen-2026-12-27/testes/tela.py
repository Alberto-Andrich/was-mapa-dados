"""Teste local, sem rede: entrada 1.1.8 (12 cartões) e historia 1.0.7. A ficha da página é IMITADA (não há cópia do modelo no repositório). Uso, na raiz: python3 -B ferramentas/arthur-iemen-2026-12-27/testes/tela.py <pasta das telas>"""
import io, json, os, sys
from PIL import Image
AQ = 'ferramentas/arthur-iemen-2026-12-27/'; T = sys.argv[1]; R = os.getcwd() + '/'; os.makedirs(T, exist_ok=True)
s = open(R + 'ferramentas/uma-foto/teste_entrada.py').read().split('with sync_playwright() as p:')[0].replace("AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQUI)) + '/'", '')
exec(compile(s, 'teste_entrada', 'exec')); FALHAS = 0
def diz(c, *a):
    global FALHAS; FALHAS += not c; print('ok    ' if c else 'FALHOU', *a, flush=True)
NOVOS = {f'v1/uma-foto/{x}': R + AQ + x for x in ('entrada-1.1.8.js', 'entrada-1.0.4.json', 'historia-1.0.7.js')}
FILA = {(x['slug'], x['lingua']): x for x in json.load(open(R + 'ferramentas/cms/fila/arthur-iemen-2026-12-27.json'))['itens']}
CAB = '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>' + BASE + '</style><script src="' + W + 'v1/tema/tema-1.1.37.js"></script></head><body>'
CRJ = "[...document.querySelectorAll('.uf-c')].filter(c=>c.querySelector('a').href.includes('escoltado')).map(c=>c.querySelector('.uf-cr').textContent)[0]"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    def abre2(html, cam, w, tema):
        c = b.new_context(viewport={'width': w, 'height': 900}); c.add_init_script(f"localStorage.setItem('wasTema','{tema}');window.__cls=0"); g = c.new_page(); g.err = []; g.on('pageerror', lambda e: g.err.append(str(e)))
        def rota(r):
            u = r.request.url.split('?')[0]; h = {'access-control-allow-origin': '*'}
            if u.startswith(S): return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            if 'uploads-ssl' in u: return r.fulfill(body=Q, content_type='image/jpeg')
            k = u[len(W):] if u.startswith(W) else ''; f = NOVOS.get(k, R + k)
            return r.fulfill(path=f, content_type=TIPO.get(f.split('.')[-1], 'application/octet-stream'), headers=h) if k and os.path.isfile(f) else r.abort()
        g.route('**/*', rota); g.goto(S + cam); g.wait_for_timeout(900); return c, g
    for w in (390, 768, 1440, 2560):
        for tema in ('escuro', 'claro'):
            for pre in ('', '/en', '/es', '/fr'):
                c, g = abre2(CAB + VELHA + f'<script defer src="{W}v1/uma-foto/entrada-1.1.8.js"></script></body></html>', pre + '/world/one-photo-one-story', w, tema)
                m = g.evaluate(MEDE); m.pop('jsonHtml', None); cr = g.evaluate(CRJ)
                diz(m['n'] == 12 and not m['vao'] and m['min'] >= 4.5 and not m['corta'] and m['lateral'] <= 0 and not m['velho'] and m['ld'] == 12 and not g.err and cr and ('acervo' in cr or pre and 'Arthur' in cr), 'entrada', w, tema, pre or '/pt', 'contraste', m['min'], cr)
                if pre == '' and w in (390, 1440): tela(g, f'entrada-{w}-{tema}')
                c.close()
    for (slug, l), it in FILA.items():
        f = it['fieldData']; pre = '' if l == 'pt' else '/' + l
        if 'historia' not in f: continue
        lista = ''.join(f'<div class="w-dyn-item"><a href="{pre}/historias/{x}">{x}</a></div>' for x in ('nos-trilhos-da-vida', 'pedalando-na-agua', 'um-amigo-na-fronteira'))
        ficha = ''.join(f'<div class="linha"><div class="cpg-umafoto-ficha-pergunta">{q}</div><div class="cpg-umafoto-ficha-resposta">{a}</div></div>' for q, a in (('Fotógrafo', '<a href="/autores/arthur-simoes">Arthur Simões</a>'), ('ano da foto', '2008'), ('quem está na foto', f['pessoa-s-que-aparece-m-na-foto'])))
        html = CAB + f'<section class="cpg-umafoto-section" style="padding:60px 20px"><h1 class="cpg-umafoto-head">{f["name"]}</h1>{ficha}<div class="rtb-conteudogeral w-richtext">{f["historia"]}</div><p>{f["copyright"]}</p><div class="w-dyn-list">{lista}</div></section><script defer src="{W}v1/uma-foto/historia-1.0.7.js"></script></body></html>'
        for w in (390, 1440):
            for tema in ('escuro', 'claro'):
                c, g = abre2(html, f'{pre}/historias/{slug}', w, tema); px = list(Image.open(io.BytesIO(g.screenshot())).convert('RGB').getpixel((6, 300)))
                v = g.evaluate("""PX=>{const rgb=s=>s.match(/[\\d.]+/g).map(Number),lum=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
return{c:Math.min(...[...document.querySelectorAll('.rtb-conteudogeral p,.rtb-conteudogeral a,.rtb-conteudogeral strong,h1')].map(e=>{const a=lum(rgb(getComputedStyle(e).color)),b=lum(PX);return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)})),vis:[...document.querySelectorAll('.w-dyn-item')].filter(e=>e.style.display!='none').length,f:document.querySelector('.linha').textContent,lat:document.documentElement.scrollWidth-innerWidth,p:document.querySelectorAll('.rtb-conteudogeral p').length}}""", px)
                diz(v['c'] >= 4.5 and v['vis'] == 2 and v['p'] == 7 and v['lat'] <= 0 and 'Fotógrafo' not in v['f'] and not g.err, 'história', l, w, tema, 'contraste', round(v['c'], 2), v['f'])
                if l == 'pt': g.screenshot(path=f'{T}/historia-{w}-{tema}.png', full_page=True)
                c.close()
    b.close()
print('TUDO CERTO' if not FALHAS else f'{FALHAS} FALHAS'); sys.exit(bool(FALHAS))
