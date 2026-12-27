"""Segunda leitura: 10 casos difíceis da ordem do crédito, em 4 línguas, na waslegendas 1.0.28 inteira; o custo; e as somas de versoes.json. Navegador local, nada sai para a rede. Uso: python3 -B testes_segunda.py"""
import base64, hashlib, json, os
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../..') + '/'; H = 'https://was-mapa-dados.albertoandrich.workers.dev/'
def local(c):
    for p in (f'{AQ}/' + c.replace('v1/', 'v1-novos/', 1).replace('i18n/', 'i18n-novos/', 1), RZ + c):
        if os.path.isfile(p): return p
for t in json.load(open(AQ + '/versoes.json')): assert t['sha384'] == 'sha384-' + base64.b64encode(hashlib.sha384(open(local(t['novo']), 'rb').read()).digest()).decode(), t['novo']
C = [  # (nome, html, texto esperado); None = fica igual
 ('WAS num link logo depois', '<figcaption>Foto: Igor Bely / Rota Polar / <a href="#">WAS</a>.</figcaption>', None),
 ('WAS em negrito, com a barra', '<p class="dw-cap">Foto: Alexandre Socci / Green Pixel<b> / WAS</b>.</p>', None),
 ('WAS no meio e no fim, em nós separados', '<p class="dw-cap">Foto: Igor Bely / WAS / Rota Polar <i>/ WAS</i>.</p>', 'Foto: Igor Bely / Rota Polar / WAS.'),
 ('dois fotógrafos com WAS', '<figcaption>Fotos: Fulana / WAS / Beltrano / WAS.</figcaption>', None),
 ('licença por extenso e banco de imagens', '<p class="dw-cap">Foto: Fulana / WAS / Domínio público. Mapa: Beltrano / WAS / Unsplash.</p>', None),
 ('texto corrido depois do crédito', '<p class="dw-cap">Fulana / WAS / Arquivo mostra o rio cheio em 1998 e a ponte.</p>', None),
 ('nome por extenso', '<p class="dw-cap">Foto: Igor Bely / Rota Polar / World Adventure Society.</p>', None),
 ('dois projetos e licença', '<p class="dw-cap">Foto: Alexandre Socci / WAS / Rota Polar / Green Pixel / CC BY 4.0.</p>', 'Foto: Alexandre Socci / Rota Polar / Green Pixel / WAS / CC BY 4.0.'),
 ('parágrafo comum e título', '<div class="x"><p>A viagem de Igor Bely / Rota Polar.</p><h3>Michelle Weiss / WAS / Mundo por Terra</h3></div>', None),
 ('crédito dentro de crédito, sem espaços', '<div class="foto-cap">Mar aberto. <span class="wc-cred">Foto: Igor Bely/WAS/Rota Polar</span></div>', 'Mar aberto. Foto: Igor Bely / Rota Polar / WAS')]
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); n = lambda s: ' '.join(s.replace('\u202f', ' ').replace('\xa0', ' ').split())
    def abre(l, corpo, js):
        pg = nav.new_page(); er = []; pg.on('pageerror', lambda e: er.append(str(e)))
        def rota(r):
            u = r.request.url
            if u.startswith('https://exemplo.test'): return r.fulfill(body=f'<!doctype html><html lang="{l}"><meta charset=utf-8><body>{corpo}{js}', content_type='text/html')
            f = local(u[len(H):].split('?')[0]) if u.startswith(H) else None
            return r.fulfill(path=f, headers={'access-control-allow-origin': '*'}) if f else r.fulfill(status=404, body='')
        pg.route('**/*', rota); pg.goto('https://exemplo.test' + ('' if l == 'pt' else '/' + l) + '/world/x'); return pg, er
    for l in ('pt', 'en', 'es', 'fr'):
        pg, er = abre(l, ''.join(f'<section>{h}</section>' for _, h, _ in C), f'<script src="{H}v1/legendas/waslegendas-1.0.28.js"></script>'); pg.wait_for_timeout(1500)
        pega = lambda: [n(x) for x in pg.evaluate("[...document.querySelectorAll('section')].map(e=>e.textContent)")]
        antes = [n(x) for x in pg.evaluate("h=>h.map(x=>{const d=document.createElement('div');d.innerHTML=x;return d.textContent})", [h for _, h, _ in C])]
        def confere(quando):
            for (nome, _, q), a, g in zip(C, antes, pega()): assert g.replace(' .', '.').replace(' :', ':') == (q or a).replace(' .', '.'), (l, quando, nome, g)
        confere('carga')
        pg.evaluate("()=>{document.querySelectorAll('section *').forEach(e=>{for(const t of e.childNodes)if(t.nodeType==3)t.nodeValue=t.nodeValue})}"); pg.wait_for_timeout(600); confere('mexida de novo')  # quem reescreve o mesmo texto não acumula WAS
        pg.evaluate("()=>{window.M=0;new MutationObserver(m=>M+=m.length).observe(document.body,{childList:true,subtree:true,characterData:true})}"); pg.wait_for_timeout(5000); a = pg.evaluate('M'); pg.wait_for_timeout(1500); assert pg.evaluate('M') == a and not er, (l, er); pg.close(); print('ok', l, '10 casos, na carga e depois de mexer; parado no fim')
    # custo: página grande (6 mil elementos, 300 legendas) e 2 mil elementos entrando depois; só o módulo da ordem
    ordem = open(AQ + '/ordem.js', encoding='utf8').read()
    pg, er = abre('pt', '<div><p>texto <b>x</b></p></div>' * 2000 + '<figure><figcaption>Foto: Igor Bely / WAS / Rota Polar.</figcaption></figure>' * 300, '<script>const RS=window.setTimeout;window.G=0;window.setTimeout=(f,t)=>RS(()=>{const a=performance.now();f();window.G+=performance.now()-a},t)</script><script>' + ordem + '</script>')
    pg.evaluate("()=>{for(let i=0;i<2000;i++){const d=document.createElement('div');d.innerHTML='<p>novo <i>y</i></p>';document.body.appendChild(d)}}"); pg.wait_for_timeout(800); g = pg.evaluate('G'); assert g < 60 and not er, g
    assert pg.evaluate("[...document.querySelectorAll('figcaption')].every(e=>e.textContent=='Foto: Igor Bely / Rota Polar / WAS.')"); print('ok custo: %.1f ms para 2 mil elementos novos numa página com 300 legendas' % g); nav.close()
print('ok somas sha384 dos', len(json.load(open(AQ + '/versoes.json'))), 'arquivos')
