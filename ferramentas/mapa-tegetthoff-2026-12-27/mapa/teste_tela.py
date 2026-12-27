"""Mapa v111, globo 1.8.7 e linha do tempo 1.10.3 inteiros no Chromium, com os arquivos do repo (nada vem da internet; o satélite não abre aqui).
Uso: MAPLIBRE=<pasta dist do maplibre-gl 5.24.0> python3 -B teste_tela.py <pasta das telas> [mapa|globo|linha]"""
import mimetypes, os, sys
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../../..') + '/'; T = sys.argv[1]; SO = sys.argv[2] if len(sys.argv) > 2 else ''; ML = os.environ['MAPLIBRE'].rstrip('/') + '/'; os.makedirs(T, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; EMB = open(RZ + 'ferramentas/frances-2026-12-25/mapa-embed-depois.html', encoding='utf8').read()
NOME = {'pt': 'A descoberta da Terra de Francisco José', 'en': 'The discovery of Franz Josef Land', 'es': 'El descubrimiento de la Tierra de Francisco José', 'fr': 'La découverte de la Terre François-Joseph'}
QUEM = {'pt': 'Karl Weyprecht e Julius Payer', 'en': 'Karl Weyprecht and Julius Payer', 'es': 'Karl Weyprecht y Julius Payer', 'fr': 'Karl Weyprecht et Julius Payer'}
P = {'pt': ('20 de maio de 1874', 'Partida, em julho de 1872.'), 'en': ('20 May 1874', 'Departure, in July 1872.'), 'es': ('20 de mayo de 1874', 'Salida, en julio de 1872.'), 'fr': ('20 mai 1874', 'Départ, en juillet 1872.')}
def abre(b, l, tema, w, tipo, busca='', js=('v111', '1.8.7', '1.10.3')):
    c = b.new_context(viewport={'width': w, 'height': 900}, has_touch=w < 700, is_mobile=w < 700, reduced_motion='reduce'); g = c.new_page(); er, falta = [], []; g.on('pageerror', lambda e: er.append(str(e)[:200]))
    if tipo == 'linha': corpo = f'<section style="padding:20px 0;background:{"#0b1119" if tema == "escuro" else "#fff"}"><div data-linha-tempo></div></section><script src="{W}v1/linha-do-tempo/linha-do-tempo-{js[2]}.js"></script>'; cab = ''
    else: corpo = EMB + f'<script src="{W}ml/maplibre-gl.js"></script><script src="{W}v1/mapa-aventura/mapa-aventura-{js[0]}.js"></script><script src="{W}v1/globo-tempo/globo-tempo-{js[1]}.js"></script>'; cab = f'<link rel="stylesheet" href="{W}ml/maplibre-gl.css"><link rel="stylesheet" href="{W}v1/mapa-aventura/mapa-aventura-v11.css">'
    pagina = f'<!doctype html><html lang="{l}" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{cab}</head><body style="margin:0">{corpo}</body></html>'
    def rota(r):
        u = unquote(r.request.url.split('?')[0])
        if u.startswith(S): return r.fulfill(body=pagina, content_type='text/html; charset=utf-8')
        p = u[len(W):] if u.startswith(W) else ''; q = ML + p[3:] if p.startswith('ml/') else RZ + p if p else ''
        if q and os.path.isfile(q): return r.fulfill(path=q, content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream', headers={'access-control-allow-origin': '*'})
        if p: falta.append(p)
        r.abort()
    g.route('**/*', rota); g.goto(S + ('' if l == 'pt' else '/' + l) + ('/' if tipo == 'linha' else '/mundo-was/mapa-da-aventura') + busca); return c, g, er, falta
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'])
    CASOS = (('pt', 'claro', 390), ('pt', 'escuro', 1440), ('en', 'claro', 1440), ('es', 'escuro', 390), ('fr', 'claro', 1440))
    for l, tema, w in CASOS:
        if SO in ('', 'mapa'):
            c, g, er, falta = abre(b, l, tema, w, 'mapa', '?semtutorial=1'); g.wait_for_selector('#cam-RM', state='attached', timeout=90000); g.wait_for_timeout(2500)
            for q in ('tegetthoff', 'weyprecht'):
                g.evaluate("q=>{const i=document.querySelector('#busca');i.value=q;i.dispatchEvent(new Event('input'))}", q); r = g.evaluate("()=>[...document.querySelectorAll('#resultados button')].map(b=>b.innerText)"); assert any(NOME[l] in x for x in r), (l, q, r)
            g.evaluate("n=>[...document.querySelectorAll('#resultados button')].find(b=>b.innerText.includes(n)).click()", NOME[l]); g.wait_for_selector('.rt-par li', state='attached', timeout=20000); g.wait_for_timeout(3000)
            x = g.evaluate("()=>document.querySelector('#fichaConteudo').innerText"); assert all(k in x for k in (NOME[l], QUEM[l], *P[l])) and '1872–1874' in x, x
            anos = g.evaluate("()=>[...document.querySelectorAll('.rt-par li .d')].map(e=>e.textContent)"); assert [a.split(' · ')[-1] for a in anos] == ['1872', '1872', '1873–1874', '1874', '1874'], anos
            g.screenshot(path=f'{T}/mapa-{l}-{tema}-{w}.png')
            g.evaluate("()=>document.querySelector('.rt-par').scrollIntoView()"); g.wait_for_timeout(400); g.screenshot(path=f'{T}/mapa-{l}-{tema}-{w}-paradas.png')
            g.evaluate("()=>document.querySelectorAll('.rt-par button')[2].click()"); g.wait_for_timeout(3000); g.screenshot(path=f'{T}/mapa-{l}-{tema}-{w}-terra.png')
            print('ok mapa', l, tema, w, '| erros', er, '| falta', sorted(set(falta)), flush=True); assert not er; c.close()
        if SO in ('', 'globo'):
            for f in ('x-payer-tegetthoff',) + (('x-payer-treno',) if w == 1440 else ()):
                c, g, er, falta = abre(b, l, tema, w, 'globo', f'?modo=tempo&fato={f}'); g.wait_for_selector('.wt-card', state='visible', timeout=120000); g.wait_for_timeout(5000); g.evaluate("()=>{const b=[...document.querySelectorAll('button,a')].find(b=>/^(Pular o tutorial|Skip|Saltar|Omitir|Passer)/.test(b.textContent.trim()));b&&b.click()}"); g.wait_for_timeout(9000)
                x = g.evaluate("()=>document.querySelector('.wt-card').innerText"); assert ('81°51′' in x) if 'treno' in f else (NOME[l] in x and '1872–1874' in x and P[l][0] in x), x
                g.screenshot(path=f'{T}/globo-{l}-{tema}-{w}-{f[8:]}.png'); print('ok globo', f, l, tema, w, '| erros', er, '| falta', sorted(set(falta)), flush=True); assert not er; c.close()
        if SO in ('', 'linha'):
            for f in ('x-payer-tegetthoff', 'x-payer-treno'):
                c, g, er, falta = abre(b, l, tema, w, 'linha', f'#lt-{f}'); g.wait_for_selector('.wlt-card', timeout=60000); g.wait_for_timeout(4500); x = g.evaluate("()=>document.querySelector('.wlt-card').innerText")
                assert ('81' in x and '51' in x and ' 50 ' not in x) if 'treno' in f else (NOME[l] in x and QUEM[l] in x and '1872–1874' in x and P[l][0] in x), x
                g.screenshot(path=f'{T}/linha-{l}-{tema}-{w}-{f[8:]}.png'); print('ok linha', f, l, tema, w, '| erros', er, '| falta', sorted(set(falta)), flush=True); assert not er; c.close()
    b.close()
