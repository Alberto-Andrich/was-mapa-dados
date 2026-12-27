"""Os três mini-mapas novos, no ponto do resgate e no de Bellingshausen, em página mínima (satélite trocado por cor lisa). Uso: python3 -B tela_mini.py <pasta> [parte do nome do arquivo]   (MapLibre 5.24.0 em /tmp/ml/package/dist)"""
import io, mimetypes, os, sys, urllib.parse
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'; T = sys.argv[1]; SO = sys.argv[2] if len(sys.argv) > 2 else ''; W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; b_ = io.BytesIO(); Image.new('RGB', (256, 256), (74, 92, 104)).save(b_, 'JPEG'); LADR = b_.getvalue()
CASOS = [('mini-mapa-v148', 'explorers/julius-payer', [52.4, 72.71]), ('mini-mapa-v148', 'explorers/karl-weyprecht', [52.4, 72.71]), ('mini-mapa-v148', 'explorers/fabian-von-bellingshausen', [-2.3, -69.4]), ('mini-mapa-destinos-v92', 'destinations/franz-josef-land', [52.4, 72.71]), ('mini-mapa-aventureiros-v8', 'aventureiros-e-exploradores/julius-payer', [52.4, 72.71])]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'])
    for js, pg, xy in [z for z in CASOS if SO in z[0]]:
        for tema, w in (('claro', 1440), ('escuro', 390)):
            html = f'<!doctype html><html lang="pt" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;background:{"#fff" if tema == "claro" else "#0b1119"}"><figure class="ds-fig-map" style="margin:0"><img alt="mapa" src="{W}x-mapa.svg"><figcaption>Mapa</figcaption></figure><script src="{W}v1/mini/{js}.js" defer></script></body></html>'
            def rota(r):
                u = urllib.parse.unquote(r.request.url.split('?')[0]); h = {'access-control-allow-origin': '*'}
                if u.startswith(S): return r.fulfill(body=html, content_type='text/html; charset=utf-8')
                f = '/tmp/ml/package/dist/' + os.path.basename(u) if 'npm/maplibre-gl@' in u else R + 'v1/mapa-aventura/mapa-' + u.split('_mapa-', 1)[1] if 'website-files' in u and '_mapa-' in u else R + u[len(W):] if u.startswith(W) else R + 'v1/' + u.split('/v1/', 1)[1] if 'was-mapa-dados@' in u else ''
                if f and os.path.isfile(f): return r.fulfill(body=open(f, 'rb').read(), content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream', headers=h)
                if 'gibs.earthdata' in u or 'maps.eox' in u: return r.fulfill(body=LADR, content_type='image/jpeg', headers=h)
                r.abort()
            c = b.new_context(viewport={'width': w, 'height': 900}, has_touch=w < 700, reduced_motion='reduce', service_workers='block'); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:200])); g.route('**/*', rota); g.goto(S + '/' + pg); g.wait_for_selector('.wmm.pronto', timeout=60000); g.wait_for_timeout(2500)
            n = f"{js}-{pg.split('/')[1]}-{w}"; tem = g.evaluate("xy=>window.__wmm[0].S.cfg.pts.filter(p=>p[0]==xy[0]&&p[1]==xy[1]).map(p=>(p[2].pt||p[2])+' | '+((p[4]||{}).pt||p[4]))", xy); g.screenshot(path=f'{T}/{n}-abre.png')
            g.evaluate("xy=>window.__wmm[0].map.jumpTo({center:xy,zoom:4.6})", xy); g.wait_for_timeout(2500); g.screenshot(path=f'{T}/{n}-ponto.png'); print(n, tem, er, flush=True); assert tem and not er; c.close()
    b.close()
