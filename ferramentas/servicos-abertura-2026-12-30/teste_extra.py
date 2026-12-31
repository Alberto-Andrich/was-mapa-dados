# botões (rola e leva o foco), impressão, texto dos <p> intacto, larguras 1280/1024/700/360/320 em francês. uso: python3 teste_extra.py 1.0.0
import sys, re; src = open(__file__.replace('teste_extra', 'teste'), encoding='utf-8').read(); sys.argv = [sys.argv[0], sys.argv[1], '/tmp/ab-extra']; exec(src.split('mal = n = 0')[0])
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for pg in PG:
        cx = b.new_context(viewport={'width': 1440, 'height': 900}); p = cx.new_page(); url = f'{SITE}/fr/{pg}'; er = []; p.on('pageerror', lambda e: er.append(str(e)[:150]))
        def rota(r):
            u = r.request.url
            if u.startswith(W):
                f = {'__r.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf', '__b.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'}.get(u.rsplit('/', 1)[1]) or RA + urlparse(u).path
                return r.fulfill(path=f, headers={'access-control-allow-origin': '*', 'content-type': mimetypes.guess_type(f)[0] or 'text/plain'}) if os.path.isfile(f) else r.fulfill(status=404, body='')
            return r.fulfill(content_type='text/html', body=html(pg, 'fr', 'claro')) if u == url else r.abort()
        cx.route('**/*', rota); p.goto(url); p.wait_for_timeout(1300); lg = {}
        for w in (1280, 1024, 700, 360, 320):
            p.set_viewport_size({'width': w, 'height': 900}); p.wait_for_timeout(120); o = p.evaluate(MED); lg[w] = (o['h'], len(o['corte']), len(o['mini']), p.evaluate("Math.round(document.querySelector('#was-abre').getBoundingClientRect().right)-innerWidth"))
        p.set_viewport_size({'width': 1440, 'height': 900}); p.wait_for_timeout(100); p.click('.wns-bt'); p.wait_for_timeout(1100)
        fo = p.evaluate("(()=>{const a=document.activeElement,r=a.getBoundingClientRect();return a.tagName+'#'+a.id+'.'+a.className.slice(0,20)+' y='+Math.round(r.top)})()"); p.emulate_media(media='print'); im = p.evaluate("getComputedStyle(document.querySelector('#was-abre')).display")
        print(pg, '| foco', fo, '| impressão', im, '| larg', lg, '| lead', p.locator('.dw-lead').first.inner_text()[:30] if im else '', '|', p.locator('#was-abre').count(), er); cx.close()
    b.close()
