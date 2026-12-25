# Teste local (sem rede) do teaser 3.1.18 e do menu 3.56. Uso, na raiz: python3 -B ferramentas/huni-kuin-fora/teste_tela.py <pasta das capturas>
import json, os, re, sys
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); R = os.getcwd() + '/'
PROIBIDO = re.compile(r'huni|kuin|kaxinaw|hk-abertura', re.I)
# a página do teaser é a do Worker, com o número novo (é só isso que o gerador muda)
H = json.loads(re.search(r'export default (.*);', open(R + 'worker/teaser-html.js', encoding='utf8').read(), re.S)[1])
H = {l: h.replace('3.1.17', '3.1.18') for l, h in H.items()}
TIPO = {'js': 'text/javascript', 'css': 'text/css', 'webp': 'image/webp', 'jpg': 'image/jpeg', 'png': 'image/png', 'json': 'application/json', 'woff2': 'font/woff2'}
tema = sorted((f for f in os.listdir('v1/tema') if re.match(r'tema-[\d.]+\.js$', f)), key=lambda f: [int(x) for x in re.findall(r'\d+', f)])[-1]
ruim = 0
def diz(ok, *a):
    global ruim; ruim += not ok; print('ok ' if ok else 'RUIM', *a)
def arquivo(u):
    m = re.search(r'/(v1/[^?#]+)', u); p = m and R + m[1]
    return p if p and os.path.isfile(p) else None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome') if not os.environ.get('PW') else p.chromium.launch()
    def nova(w, h, html, url, toque=False):
        c = b.new_context(viewport={'width': w, 'height': h}, has_touch=toque); pg = c.new_page(); er, pedidos = [], []
        pg.on('pageerror', lambda e: er.append(str(e)))
        def f(r):
            u = r.request.url; pedidos.append(u)
            if u == url: return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            a = arquivo(u)
            if a: return r.fulfill(path=a, content_type=TIPO.get(a.rsplit('.', 1)[-1], 'application/octet-stream'), headers={'access-control-allow-origin': '*'})
            r.abort()
        pg.route('**/*', f); pg.goto(url); pg.wait_for_timeout(1500); return c, pg, er, pedidos
    for l in ('pt', 'en', 'es', 'fr'):
        for w in (390, 1440):
            url = 'http://t.test/' + ('' if l == 'pt' else l); c, pg, er, ped = nova(w, 900, H[l], url)
            n = pg.locator('#wt-track .wt-rc').count(); html = pg.content()
            diz(n == 26 and not er and not PROIBIDO.search(html) and not any(PROIBIDO.search(x) for x in ped) and 'teaser-3.1.18.js' in ' '.join(ped), 'teaser', l, w, 'cartões', n, 'erros', er[:2], 'contagem', pg.eval_on_selector_all('[data-c]', 'e=>e.map(x=>x.textContent).join(":")'))
            pg.evaluate("()=>{document.querySelectorAll('.ck').forEach(e=>e.remove());document.querySelector('#wt-track').scrollIntoView({block:'center'})}"); pg.wait_for_timeout(1500)
            pg.screenshot(path=f'{OUT}/teaser-{l}-{w}.png'); c.close()
    for l in ('pt', 'en', 'es', 'fr'):
        for w in (390, 1440):
            for t in ('claro', 'escuro'):
                if l != 'pt' and t == 'escuro': continue
                url = 'https://t.test/' + ('' if l == 'pt' else l + '/') + 'content/library'
                html = f'<!DOCTYPE html><html lang="{l}" data-tema="{t}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>try{{localStorage.setItem("was-tema","{t}")}}catch(e){{}}</script><style>body{{margin:0;min-height:1400px}}</style></head><body><main style="padding:120px 24px"><h1>Teste</h1></main><script src="/v1/tema/{tema}"></script><script src="/v1/menu/menu-3.56.js"></script></body></html>'
                c, pg, er, ped = nova(w, 1000, html, url, w == 390)
                pg.evaluate("t=>document.documentElement.setAttribute('data-tema',t)", t)
                if w == 390: pg.click('#wn-ham'); sel = '#wn-dr .wn-ac:first-child'
                else: pg.click('.wn-i[data-p="rep"]'); sel = '#wn-p-rep'
                pg.wait_for_timeout(700)
                if w == 390 and pg.get_attribute(sel + ' > button', 'aria-expanded') != 'true': pg.click(sel + ' > button'); pg.wait_for_timeout(300)
                links = pg.eval_on_selector_all(sel + ' a', 'e=>e.map(a=>[a.getAttribute("href"),a.innerText.trim(),a.getBoundingClientRect().height])')
                vazio = [x for x in links if not x[1] or x[2] < 10]
                col = pg.eval_on_selector_all('#wn-p-rep .wn-col', 'e=>e.map(c=>c.querySelectorAll("li").length)')
                larg = pg.evaluate('document.documentElement.scrollWidth')
                diz(not er and not vazio and col == [10, 11, 7] and larg <= w and not PROIBIDO.search(pg.evaluate('document.querySelector(".wn").outerHTML')), 'menu', l, w, t, 'colunas', col, 'links', len(links), 'vazios', vazio, 'largura', larg, 'erros', er[:2])
                if w == 390: pg.evaluate("()=>{const a=[...document.querySelectorAll('#wn-dr a')].find(x=>/northwest-passage/.test(x.href));a.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(200)
                pg.screenshot(path=f'{OUT}/menu-{l}-{w}-{t}.png'); c.close()
    b.close()
print('RUINS:', ruim); sys.exit(1 if ruim else 0)
