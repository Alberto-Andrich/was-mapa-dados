"""Teste local da página do livro e dos cards, sem abrir o site (24/12/2026).
  python3 -B ferramentas/livros/teste-pagina/teste.py [pasta das telas]
Monta as páginas com as classes (classes.css) e o embed (embed-modelo.html) lidos do Webflow, e com os scripts reais de v1/ (tema, livros, botões).
Só EbonAtoll é a foto verdadeira; as outras são substitutas do repositório, cortadas na medida. Menu e rodapé não entram."""
import html, io, json, os, re, sys, time
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, '../../..')); T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/livros-telas'
os.makedirs(T, exist_ok=True); W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'
le = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
HIDE = re.search(r'<style id="was-livro-foto">.*?</style>', le('ferramentas/livros/FOTOS-FORA-DO-WEBFLOW.md'), re.S).group(0) if os.path.exists(os.path.join(R, 'ferramentas/livros/FOTOS-FORA-DO-WEBFLOW.md')) else ''
def cria(w, h, src='EbonAtoll-7c0fa3ca-1600.webp'):
    im = Image.open(os.path.join(R, 'v1/leves-h', src)).convert('RGB'); k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k) + 1, round(im.height * k) + 1)); x = (im.width - w) // 2; y = (im.height - h) // 2
    b = io.BytesIO(); im.crop((x, y, x + w, y + h)).save(b, 'WEBP', quality=80); return b.getvalue()
FOTOS = {'atol': (1600, 1200, '4x3'), 'pequena': (663, 434, '3x2'), 'empe': (575, 966, '9x16'), 'larga': (1600, 640, '12x5')}
BYTES = {k: cria(*v[:2]) for k, v in FOTOS.items()}; BYTES['capa'] = cria(400, 600)
U = lambda k: f'{W}v1/leves-h/{k}-1600.webp?f={FOTOS[k][2]}'
CRED = 'O atol Ebon, nas Ilhas Marshall, onde Alvarenga chegou à terra, visto do espaço. Imagem: NASA, 1984. Domínio público, via Wikimedia Commons.'
def pagina(novo, foto='', capa='', cred='', n=0):
    e = html.escape; ima = lambda q, u: f'<img loading="lazy" data-lv="{q}" src="{u}" alt="438 Days"' + ('' if u else ' class="w-dyn-bind-empty"') + '>'
    quadro = f'<div data-lv="foto-worker" data-foto="{e(foto)}"><img src="{e(foto)}" alt="{e(cred)}"><p class="dw-cap">{e(cred)}</p></div>' if novo else ''
    head = (HIDE + f'<link rel="stylesheet" href="{W}v1/livros/livro-foto-1.0.0.css">') if novo else ''
    return f'''<!doctype html><html lang="pt-BR" data-wf-page="64deae254b5dc28b3180422c"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>438 Days</title><style>{open(A + '/classes.css', encoding='utf-8').read()}</style><script src="{W}v1/tema/tema-1.1.37.js"></script>{head}</head><body>
<div data-lv="pagina" class="lv-pagina"><section class="dw-section lv-topo"><div class="dw-wrap"><a data-lv="voltar-topo" href="/conteudo/literatura-recomendada" class="dw-link lv-voltar">Literatura recomendada</a><h1 data-lv="titulo" class="lv-h1">438 Days</h1><div data-lv="meta" class="lv-meta"><div data-lv="autor">Jonathan Franklin</div><div data-lv="ano">2015</div><div data-lv="editora" class="w-dyn-bind-empty"></div></div>{quadro}<p data-lv="porque" class="dw-lead lv-lead">A deriva de Salvador Alvarenga, que saiu do México para pescar em 2012 e chegou às Ilhas Marshall 14 meses depois. Não achamos edição em português.</p><div data-lv="mosaico" class="lv-mosaico"><div data-lv="capa" class="lv-capa">{ima('capa-img', capa)}</div><div data-lv="fotos" class="lv-fotos">{''.join(ima('foto', U('atol') if i < n else '') for i in range(4))}</div></div><p data-lv="cred" class="dw-cap lv-cred{'' if cred else ' w-dyn-bind-empty'}">{e(cred)}</p><div data-lv="selo" class="lv-selo">Só em inglês</div></div></section>
<section class="ds-sec-alt lv-analise"><div class="dw-wrap"><h2 data-lv="h-analise" class="dw-h2">Análise</h2><div data-lv="texto" class="lv-texto"><div data-lv="analise" class="w-richtext"><p>O jornalista Jonathan Franklin ouviu Alvarenga por dezenas de horas e checou o relato com colegas, socorristas, médicos e os moradores que o acharam em 30 de janeiro de 2014.</p></div></div></div></section>
<section class="dw-section lv-links"><div class="dw-wrap"><div class="dw-btns"><a data-lv="mais" data-href="/survivors/jose-salvador-alvarenga" href="#" class="dw-btn">Saiba mais</a><a data-lv="voltar" href="/conteudo/literatura-recomendada" class="dw-btn">Voltar</a></div></div></section>
{open(A + '/embed-modelo.html', encoding='utf-8').read()}</div>
<script src="{W}v1/site/waslivrobotoes-1.2.12.js"></script><script src="{W}v1/livros/livros-1.3.0.js"></script></body></html>'''
def cards(onde, novo):
    bib = onde == 'bib'; o = []
    for s, f, u in (('com-foto-cms', '', U('atol')), ('438-days', U('atol'), ''), ('em-pe', U('empe'), ''), ('sem-nada', '', '')):
        im = (f'<img class="dw-card-img{"" if u else " w-dyn-bind-empty"}" loading="lazy" src="{u}" alt="{s}">' if bib else '')
        at = f' data-foto="{f}"' + ('' if bib else f' data-foto-cred="{"NASA, 1984. Domínio público, via Wikimedia Commons." if f else ""}"') if novo else ''
        o.append(f'<div class="dw-card"><a class="dw-card-link w-inline-block" href="#" data-livro="{s}"{at}>{im}<div data-bib="meta"><div data-bib="autor">Jonathan Franklin</div><div data-bib="ano">2015</div></div><h3 class="dw-card-h">{s}</h3><p class="dw-card-p">A deriva de Salvador Alvarenga, que saiu do México para pescar em 2012.</p>' + ('<div data-bib="cred">NASA, 1984. Domínio público, via Wikimedia Commons.</div>' if bib else '') + '<div class="dw-card-more"><div data-bib="mais">Sobre o livro</div></div></a></div>')
    cl = "document.querySelectorAll('.dw-card-link').forEach(function(a){var i=a.querySelector('.dw-card-img');if(!i||i.classList.contains('w-dyn-bind-empty')||!i.getAttribute('src'))a.classList.add('bib-sem-foto')})" if bib else ''
    css = '[data-bib-lista] .dw-cards{grid-template-columns:repeat(4,1fr)}@media(max-width:767px){[data-bib-lista] .dw-cards{grid-template-columns:1fr}}[data-bib-lista] .dw-card-link{display:flex;flex-direction:column;height:100%}[data-bib-lista] .dw-card-link.bib-sem-foto::before{content:"";display:block;width:calc(100% + 52px);margin:-26px -26px 16px;aspect-ratio:1/1;background:#1d2733}[data-bib=cred],.was-mos-cred{margin-top:10px;font-size:11px;color:#8794a1}'
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{open(A + "/classes.css", encoding="utf-8").read()}{css}</style><script src="{W}v1/tema/tema-1.1.37.js"></script></head><body><div class="dw-section"' + ('' if bib else ' data-xc="livros" id="para-ler"') + f'><div class="dw-wrap"><div data-bib-lista="x"><div class="dw-cards">{"".join(o)}</div></div></div></div><script>{cl}</script>' + (f'<script src="{W}v1/livros/livros-foto-1.0.0.js"></script>' if novo else '') + f'<script src="{W}v1/livros/livros-1.3.0.js"></script></body></html>'
P = {'novo-atol': pagina(1, U('atol'), cred=CRED), 'novo-pequena': pagina(1, U('pequena'), cred=CRED), 'novo-empe': pagina(1, U('empe'), cred=CRED), 'novo-larga': pagina(1, U('larga'), cred=CRED)}
for nm, kw in {'capa': dict(capa=W + 'v1/leves-h/capa-1600.webp', cred='Capa: Atria Books.'), 'capa-fotos': dict(capa=W + 'v1/leves-h/capa-1600.webp', n=3, cred='Capa: Atria Books. Fotos: NASA.'), 'sem-foto': dict()}.items():
    P['antigo-' + nm] = pagina(0, **kw); P['depois-' + nm] = pagina(1, **kw)
P['bib-antes'] = cards('bib', 0); P['bib'] = cards('bib', 1); P['perfil'] = cards('perfil', 1)
MODO = {'falta': ''}
def rota(r):
    u = r.request.url
    if u.startswith(S): return r.fulfill(body=P[u.split('/')[-1].split('?')[0]], content_type='text/html; charset=utf-8')
    if u.startswith(W + 'v1/'):
        c = u[len(W):].split('?')[0]; m = re.match(r'v1/leves-h/(\w+)-(1600|800)\.webp$', c)
        if m:
            if MODO['falta'] == 'tudo' or MODO['falta'] == m.group(2): return r.fulfill(status=404, body='')
            time.sleep(.25); return r.fulfill(body=BYTES[m.group(1)], content_type='image/webp')
        f = os.path.join(R, c)
        if os.path.isfile(f):
            if 'livros-1.3.0' in c: time.sleep(.15)
            return r.fulfill(body=open(f, 'rb').read(), content_type={'js': 'text/javascript', 'css': 'text/css'}.get(c.rsplit('.', 1)[-1], 'application/json'), headers={'access-control-allow-origin': '*'})
    r.abort()
OBS = "window.__c=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__c.push([+e.value.toFixed(4),e.startTime|0,e.sources.map(s=>s.node&&(s.node.className||s.node.nodeName)).join()]))).observe({type:'layout-shift',buffered:true})"
MED = '''()=>{const q=s=>document.querySelector(s),b=e=>{if(!e)return null;const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height].map(Math.round)};const f=q('[data-lv=foto-worker]'),i=f&&f.querySelector('img'),c=f&&f.querySelector('.dw-cap');
const lum=s=>{const m=s.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};let bg=c;while(bg&&/rgba\\(0, 0, 0, 0\\)|transparent/.test(getComputedStyle(bg).backgroundColor))bg=bg.parentElement;
let k=null;if(c&&bg){const a=lum(getComputedStyle(c).color),d=lum(getComputedStyle(bg).backgroundColor);k=+((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(2)}
return{tema:document.documentElement.getAttribute('data-tema'),foto:b(i),nat:i&&[i.naturalWidth,i.naturalHeight],legenda:b(c),contraste:k,frase:b(q('.lv-lead')),mosaico:b(q('.lv-mosaico')),larg:[document.documentElement.scrollWidth,innerWidth],mud:window.__c}}'''
err = []
def ok(c, m):
    print(('ok   ' if c else 'FALHA'), m); (c or err.append(m))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    def abre(nome, larg, tema):
        cx = b.new_context(viewport={'width': larg, 'height': 900 if larg > 600 else 844}, device_scale_factor=1); cx.route('**/*', rota)
        cx.add_init_script(f"try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('wasTema','{tema}')}}catch(e){{}}"); cx.add_init_script(OBS)
        g = cx.new_page(); g.on('pageerror', lambda e: print('   erro de script:', str(e)[:120])); g.goto(f'{S}/indicacoes-de-literatura/{nome}'); g.wait_for_timeout(1100)
        if g.evaluate("document.documentElement.getAttribute('data-tema')") != tema: g.evaluate(f"(window.WASTema&&WASTema.set?WASTema.set('{tema}'):document.documentElement.setAttribute('data-tema','{tema}'))"); g.wait_for_timeout(500)
        return cx, g
    for larg in (1366, 820, 390):
        for tema in ('escuro', 'claro'):
            for nome in ('novo-atol', 'novo-pequena', 'novo-empe', 'novo-larga'):
                cx, g = abre(nome, larg, tema); m = g.evaluate(MED); g.screenshot(path=f'{T}/{nome}-{larg}-{tema}.png'); cx.close()
                soma = round(sum(x[0] for x in m['mud']), 4); prop = m['foto'][2] / m['foto'][3]; nat = m['nat'][0] / m['nat'][1]
                ok(m['foto'][2] > 200 and m['legenda'][3] > 0 and m['contraste'] >= 4.5 and m['mosaico'][3] == 0 and m['larg'][0] <= m['larg'][1] and abs(1 - prop / nat) < .08 and soma < .01 and m['tema'] == tema,
                   f"{nome} {larg} {m['tema']}: foto {m['foto'][2]}x{m['foto'][3]}, legenda contraste {m['contraste']}, pulo {soma} {m['mud'] if soma >= .01 else ''}")
            for nm in ('capa', 'capa-fotos', 'sem-foto'):
                for espera in (300, 1500, 1500, 1500, 1500, 1500, 1500, 1500):  # no tema claro a cor do botão Compartilhar varia de uma carga para outra, também entre duas telas do antigo; por isso repete
                    im = []
                    for v in ('antigo-', 'depois-'):
                        cx, g = abre(v + nm, larg, tema); g.wait_for_timeout(espera); im.append(Image.open(io.BytesIO(g.screenshot(full_page=True))).convert('RGB')); cx.close()
                    if im[0].size == im[1].size and ImageChops.difference(*im).getbbox() is None: break
                ok(im[0].size == im[1].size and ImageChops.difference(*im).getbbox() is None, f'livro antigo ({nm}) {larg} {tema}: igual ponto a ponto (espera {espera} ms)')
    for larg in (1366, 390):
        for tema in ('escuro', 'claro'):
            for n in ('bib', 'perfil'):
                cx, g = abre(n, larg, tema); r = g.evaluate("[...document.querySelectorAll('.dw-card-link')].map(a=>{const i=a.querySelector('img'),b=i&&i.getBoundingClientRect();return{s:a.dataset.livro,src:i&&i.getAttribute('src'),w:b&&Math.round(b.width),h:b&&Math.round(b.height),n:i&&i.naturalWidth,sem:a.classList.contains('bib-sem-foto'),cred:!!a.querySelector('[data-bib=cred],.was-mos-cred')}})"); g.screenshot(path=f'{T}/cards-{n}-{larg}-{tema}.png'); cx.close()
                ok(all('-800.webp' in r[i]['src'] and r[i]['n'] and r[i]['w'] and not r[i]['sem'] and r[i]['cred'] for i in (1, 2)) and (r[3]['sem'] if n == 'bib' else r[3]['src'] is None) and (n != 'bib' or '-1600' in r[0]['src']), f"cards {n} {larg} {tema}: {r[1]['w']}x{r[1]['h']}")
    for f in ('800', 'tudo'):
        MODO['falta'] = f; cx, g = abre('bib', 1366, 'escuro'); g.wait_for_timeout(500); r = g.evaluate("(()=>{const a=document.querySelectorAll('.dw-card-link')[1],i=a.querySelector('img');return[i.getAttribute('src'),a.classList.contains('bib-sem-foto')]})()"); cx.close()
        ok(('-1600' in (r[0] or '') and not r[1]) if f == '800' else (r[0] is None and r[1]), f'card quando falta {f}: {r}')
    b.close()
print('TELAS em', T); sys.exit(1 if err else 0)
