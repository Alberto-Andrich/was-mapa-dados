"""Ensaio do endereco-1.0.0.js numa página de mentira (nada do site é aberto). Uso: python3 -B ensaio.py  -> confere tudo e refaz as telas."""
import json, os, re
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); JS = open(A + '/../v1/site/endereco-1.0.0.js', encoding='utf8').read()
def html(tema, vezes, onde):
    tag = '<script src="/e.js"></script>' * vezes
    return f'''<!doctype html><html lang="pt" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><style>body{{margin:0;font-family:Arial;background:{'#efece5' if tema=='claro' else '#000'};color:{'#1a1d21' if tema=='claro' else '#fff'}}}p{{padding:40px}}.footer-masterdiv{{background:#1a1d21;color:#aaa;padding:30px}}address,h2,section{{color:red}}</style>{tag if onde=='head' else ''}</head><body><p>Corpo da página de ensaio.</p><div class="footer-masterdiv">Rodapé de ensaio</div>{tag if onde=='fim' else ''}</body></html>'''
def lum(c):
    v = [int(x) / 255 for x in re.findall(r'\d+', c)[:3]]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
SIM = [p + s for p in ('/contact/send-a-message', '/contato/enviar-mensagem', '/contato/send-a-message', '/contact/enviar-mensagem', '/about/where-we-are', '/sobre-a-was/onde-estamos', '/sobre-a-was/where-we-are', '/about/onde-estamos') for s in ('', '/')]
NAO = ['/', '/en', '/contact', '/contact/report-an-error', '/contato/reportar-erro', '/about/who-we-are', '/world/where-we-are', '/mundo-was/onde-estamos', '/about/where-we-are/x', '/de/about/where-we-are', '/en/about', '/contact/members-area']
PAIS = {'pt': 'Brasil', 'en': 'Brazil', 'es': 'Brasil', 'fr': 'Brésil'}; TIT = {'pt': 'Endereço oficial', 'en': 'Official address', 'es': 'Dirección oficial', 'fr': 'Adresse officielle'}
n = 0
with sync_playwright() as p:
    b = p.chromium.launch(); est = {}
    def rota(r):
        r.fulfill(body=JS, content_type='text/javascript; charset=utf-8') if r.request.url.endswith('/e.js') else r.fulfill(body=html(**est), content_type='text/html; charset=utf-8')
    for larg in (390, 1280):
        c = b.new_context(viewport={'width': larg, 'height': 700}); c.route('**/*', rota); g = c.new_page(); erros = []; g.on('pageerror', lambda e: erros.append(str(e)))
        for tema in ('claro', 'escuro'):
            for onde, vezes in (('head', 1), ('fim', 2)):
                est.update(tema=tema, vezes=vezes, onde=onde)
                for l in PAIS:
                    for u in SIM:
                        g.goto('https://ensaio.test' + ('' if l == 'pt' else '/' + l) + u); q = g.locator('section#was-endereco'); assert q.count() == 1, (u, l)
                        t = q.inner_text(); assert t.upper().startswith(TIT[l].upper()) and t.strip().endswith('30220-060, ' + PAIS[l]), t
                        ld = g.locator('script[type="application/ld+json"]'); assert ld.count() == 1; d = json.loads(ld.text_content()); assert d['@type'] == 'Organization' and d['address']['@type'] == 'PostalAddress' and 'telephone' not in d
                        x = g.evaluate('''()=>{const s=document.getElementById('was-endereco'),k=e=>getComputedStyle(e);return {f:k(s).backgroundColor,h:k(s.querySelector('h2')).color,a:k(s.querySelector('address')).color,larga:document.documentElement.scrollWidth-innerWidth,ant:s.nextElementSibling.className}}''')
                        for z in ('h', 'a'):
                            a_, b_ = sorted((lum(x['f']), lum(x[z])), reverse=True); assert (a_ + .05) / (b_ + .05) >= 4.5, (tema, z, x)
                        assert x['larga'] <= 0 and x['ant'] == 'footer-masterdiv', x; n += 1
                        if u in ('/contact/send-a-message', '/about/where-we-are') and vezes == 1 and ((l == 'pt') or (l == 'fr' and larg == 390)): g.screenshot(path=f"{A}/tela-{u.split('/')[1]}-{l}-{tema}-{larg}.png")
                for u in NAO: g.goto('https://ensaio.test' + u); assert g.locator('#was-endereco').count() == 0, u; n += 1
        assert not erros, erros
    b.close()
print('TUDO CERTO', n, 'aberturas')
