#!/usr/bin/env python3
"""Confere a página com o Chrome local, junto com a Filmoteca (1.4.1) e o tema do site. Uso: python3 -B testa.py. Telas em /tmp/filmes/. Nada sai para a internet: os endereços de fora são cortados e só contados."""
import glob, os, re, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '../../..')); TELAS = '/tmp/filmes'; os.makedirs(TELAS, exist_ok=True); bad = []; fora = []; fotos = []; faltou = []
TEMA = max(glob.glob(R + '/v1/tema/tema-1.1.*.js'), key=lambda p: int(re.search(r'\.(\d+)\.js', p).group(1)))
le = lambda p: open(p, encoding='utf8').read()
def ck(n, c, x=''):
    if not c: bad.append(f'{onde}: {n} {x}')
    if not c or '-v' in sys.argv: print(('  ok   ' if c else '  ERRO ') + n, x)
def rota(r):
    u = r.request.url.split('?')[0].split('#')[0]
    m = re.search(r'portal\.test/(?:(en|es|fr)/)?(?:content/film-library|cont[a-z]+/[a-z-]*(?:film|peli)[a-z-]*)$', u)
    if m:
        L = m.group(1) or 'pt'; q = r.request.url; corpo = '' if 'espelho' in q else le(f'{D}/corpo-1.1.0-{L}.html')
        return r.fulfill(content_type='text/html; charset=utf-8', body=f'<!doctype html><html lang="{L}"><head><meta name="viewport" content="width=device-width,initial-scale=1">{le(f"{D}/cabeca-{L}.html")}<script>localStorage.setItem("wasTema","{"claro" if "claro" in q else "escuro"}")</script><script src="/t.js"></script><link rel="stylesheet" href="/fm.css"><link rel="stylesheet" href="/v1/filmes/catalogo/filmes-1.1.0.css"><style>body{{margin:0;background:#0b0f14;font-family:Lato}}h1{{font:800 44px/1.1 Montserrat;margin:0;padding:40px 20px;color:#fff;background:#11161d}}</style></head><body><header class="pg-avex-section" id="inicio"><h1>Filmes, séries e vídeos</h1></header>{corpo}<script src="/fd.js" defer></script><script src="/fm.js" defer></script><script src="/v1/filmes/catalogo/filmes-1.1.0.js" defer></script></body></html>')
    loc = {'t.js': TEMA, 'fm.css': R + '/v1/filmes/filmoteca-1.4.0.css', 'fd.js': R + '/v1/filmes/filmoteca-dados-1.4.0.js', 'fm.js': R + '/v1/filmes/filmoteca-1.4.1.js'}
    n = u.split('/')[-1]
    if '/v1/leves' in u:
        p = R + u[u.index('/v1/leves'):]
        if 'falha' in r.request.frame.url or not os.path.exists(p): faltou.append(u); return r.fulfill(status=404, body='')
        fotos.append(u); return r.fulfill(path=p, content_type='image/webp')
    if 'portal.test' in u:
        p = loc.get(n) or (os.path.join(D, n) if '/v1/filmes/catalogo/' in u else '')
        if p and os.path.exists(p): return r.fulfill(path=p, content_type={'js': 'text/javascript', 'css': 'text/css', 'html': 'text/html'}[p.rsplit('.', 1)[1]] + '; charset=utf-8')
        print('404', r.request.url); return r.fulfill(status=404, body='')
    fora.append(u); r.abort()
SEL = ['.fv-ab h2','.fv-ab p','.fv-avs','.fv-ix a','.fv-ix b','.fv-pc h2','.fv-pc a b','.fv-pc a span','.fv-bu label','#fv-q','.fv-ab-f','.fv-gr legend','.fv-gr button[aria-pressed=true]','.fv-gr button[aria-pressed=false]:not([disabled])','.fv-mf summary','.fv-sl label','.fv-sl select','.fv-ok','.fv-ct span','.fv-ct button','.fv-ep h2','.fv-ep>p','.fv-tp','.fv-mc','.fv-tm','.fv-c h3','.fv-og','.fv-le','.fv dt','.fv dd','.fv-no','.fv-as','.fv-aq','.fv-te','.fv-cr','.fv-cr a','.fv-il','.fv-fm h2','.fv-fm p','.fv-lk a','.fv-ch h2','.fv-ch p']
CONTRASTE = '''S=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const fundo=e=>{const q=[];for(;e;e=e.parentElement){const b=P(getComputedStyle(e).backgroundColor);if(b[3]>0){q.push(b);if(b[3]===1)break}}let r=[255,255,255];for(const b of q.reverse())r=r.map((v,i)=>v*(1-b[3])+b[i]*b[3]);return r};
const R={};for(const s of S){let min=99;for(const e of document.querySelectorAll('#was-filmes '+s)){const a=L(P(getComputedStyle(e).color)),b=L(fundo(e));min=Math.min(min,(Math.max(a,b)+.05)/(Math.min(a,b)+.05))}if(min<99)R[s]=+min.toFixed(2)}return R}'''
PALAVRA = {'pt': 'polvos', 'en': 'octopus', 'es': 'pulpos', 'fr': 'pieuvres'}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--proxy-server=127.0.0.1:9'])
    for L in ('pt', 'en', 'es', 'fr'):
        for tema in ('escuro', 'claro'):
            for larg in (390, 1280):
                onde = f'{L} {tema} {larg}'; print(onde); cel = larg < 500; cx = b.new_context(viewport={'width': larg, 'height': 844 if cel else 900}, has_touch=cel, locale=L); p = cx.new_page(); p.route('**/*', rota); er = []; p.on('pageerror', lambda x: er.append(str(x)))
                url = 'http://portal.test/' + ('' if L == 'pt' else L + '/') + 'content/film-library' + ('?claro=1' if tema == 'claro' else ''); jun = '&' if '?' in url else '?'
                fora.clear(); fotos.clear(); p.goto(url); p.wait_for_timeout(900); vis = lambda: p.locator('.fv-c:not([hidden])').count(); N = vis(); num = lambda: int(re.search(r'\d+', p.locator('.fv-ct span').inner_text()).group())
                chega = lambda t: p.wait_for_function('t=>location.search.includes(t)', arg=t, timeout=5000)  # espera a busca ser aplicada, em vez de um tempo fixo
                lado = lambda: p.evaluate('document.documentElement.scrollWidth-innerWidth')
                ck('tema', p.evaluate('document.documentElement.dataset.tema') == tema); ck('contagem', num() == N == p.locator('.fv-c').count() > 200, N); ck('índice soma', sum(map(int, p.locator('.fv-ix b').all_inner_texts())) == N); ck('sem rolagem lateral', lado() <= 0, lado())
                ck('Filmoteca no fim, inteira', p.locator('#was-filmoteca-lugar>#filmoteca').count() == 1 and p.locator('.fm-card').count() == 14, p.locator('.fm-card').count())
                ck('nenhum vídeo pedido antes do clique', not [u for u in fora if re.search('eso|usgs|nps|youtube|rtp|ebc', u)] and p.locator('.fv video,.fv iframe').count() == 0, fora[:3])
                ck('links em aba nova', p.locator('.fv-as').count() == N == p.locator('.fv-as[target=_blank][rel=noopener][href^="https://"]').count())
                ck('título original visível', p.evaluate('[...document.querySelectorAll(".fv-c")].every(c=>c.querySelector("h3").textContent.trim())'))
                nf = p.locator('.fv-ft').count(); m = p.evaluate('''()=>{const a=[...document.querySelectorAll(".fv-ft")],r=a.map(x=>{const b=x.parentNode.getBoundingClientRect();return b.width/b.height});return{src:new Set(a.map(x=>x.src)).size,alt:a.every(x=>x.alt.length>10&&x.alt.length<190),lazy:a.every(x=>x.loading==='lazy'&&x.getAttribute('width')&&x.getAttribute('height')),cred:a.every(x=>x.parentNode.nextElementSibling.matches('.fv-cr')&&x.parentNode.nextElementSibling.querySelector('a[href*="commons.wikimedia.org/wiki/File:"]'))}}''')
                ck('imagens: sem repetição, alt, lazy, crédito', nf > 100 and m['src'] == nf and m['alt'] and m['lazy'] and m['cred'], (nf, m)); ck('só as fotos perto da tela são pedidas', 0 < len(set(fotos)) < 40, len(set(fotos))) if larg else None; fotos.clear()
                pr = p.evaluate('''async()=>{const c=[...document.querySelectorAll('.fv-c')].find(c=>c.querySelector('.fv-ft'));c.scrollIntoView();await new Promise(r=>setTimeout(r,300));const i=c.querySelector('.fv-ft'),b=c.querySelector('.fv-im').getBoundingClientRect();return[b.width/b.height,i.naturalWidth]}'''); ck('quadro 16:9 com a foto carregada', abs(pr[0] - 16 / 9) < .03 and pr[1] > 300, pr); p.evaluate('scrollTo(0,0)')
                if cel: ck('filtros recolhidos', not p.locator('.fv-pn').is_visible()); p.locator('.fv-ab-f').tap(); ck('Filtrar abre', p.locator('.fv-pn').is_visible()); ck('sem rolagem lateral, aberto', lado() <= 0)
                if L == 'pt' and cel: p.locator('.fv-fl').evaluate('e=>e.scrollIntoView()'); p.wait_for_timeout(200); p.screenshot(path=f'{TELAS}/celular-{tema}-filtros.png')
                p.locator('.fv-gr button[data-k=t][data-v=serie]').click(); n1 = num(); p.locator('.fv-gr button[data-k=m][data-v=mar]').click(); n2 = num(); p.locator('.fv-gr button[data-k=i][data-v=pt]').click(); n3 = num(); ck('tipo + tema + idioma', 0 < n3 < n2 < n1 < N and n3 == vis() == p.locator('.fv-c[data-t=serie][data-m~=mar][data-i~=pt]').count(), (n1, n2, n3))
                ck('endereço', 't=serie' in p.url and 'm=mar' in p.url and 'i=pt' in p.url and (tema != 'claro' or 'claro' in p.url)); p.reload(); p.wait_for_timeout(500); ck('endereço reabre igual', num() == n3)
                cr = p.evaluate(CONTRASTE, SEL); p.locator('.fv-ct button').click(); ck('limpar', num() == N and p.locator('.fv-ct button').is_hidden())
                if cel and not p.locator('.fv-pn').is_visible(): p.locator('.fv-ab-f').tap()
                p.locator('.fv-mf summary').click()
                for k, v, at in (('d', 'curto', 'data-d'), ('a', '10', 'data-a'), ('o', 'aqui', 'data-o'), ('f', 'nasa', 'data-f')):
                    p.locator(f'.fv-sl select[data-k={k}]').select_option(v); ck(f'filtro {k}', 0 < num() == vis() == p.locator(f'.fv-c[{at}="{v}"]').count() < N, num()); p.locator('.fv-ct button').click()
                p.fill('#fv-q', PALAVRA[L].upper()); chega('q=' + PALAVRA[L].upper()); ck('busca', 0 < num() == vis() < N and 'q=' in p.url, num())
                p.fill('#fv-q', 'xyzxyz'); chega('q=xyzxyz'); ck('busca vazia avisa', vis() == 0 and len(p.locator('.fv-ct span').inner_text()) > 20); p.locator('.fv-ct button').click()
                for k, v in p.evaluate(CONTRASTE, SEL).items(): cr[k] = min(v, cr.get(k, 99))
                ck('contraste >= 4,5', min(cr.values()) >= 4.5 and len(cr) >= 35, [x for x in cr.items() if x[1] < 4.5] or len(cr))
                p.goto(url + jun + 'm=voo#chasing-starlight'); p.wait_for_timeout(900); y = p.evaluate('document.getElementById("chasing-starlight").getBoundingClientRect().top'); ck('#título escondido pelo filtro aparece', -5 <= y <= 200, y)
                p.goto(url); p.wait_for_timeout(600); p.locator('.fv-pc a').first.click(); p.wait_for_timeout(700); y = p.evaluate('document.querySelector(location.hash).getBoundingClientRect().top'); ck('"Para começar" leva ao cartão', -5 <= y <= 200, y)
                fora.clear(); q = p.locator('#na-sombra-do-buraco-negro .fv-aq'); q.click(); p.wait_for_timeout(300); ck('player no clique', p.locator('#na-sombra-do-buraco-negro video').count() == 1 and any('eso1907a' in u for u in fora)); ck('falha avisa', len(p.locator('.fv-pl p').inner_text()) > 25)
                p.locator('#mapping-mammoth-cave .fv-aq').click(); p.wait_for_timeout(200); ck('um player por vez', p.locator('.fv-pl').count() == 1 and p.locator('#mapping-mammoth-cave iframe').count() == 1); p.locator('#mapping-mammoth-cave .fv-aq').click(); ck('fecha', p.locator('.fv-pl').count() == 0)
                tam = p.evaluate('[...document.querySelectorAll("#was-filmes button,#was-filmes select,#was-filmes input,#was-filmes summary,.fv-ix a,.fv-pc a,.fv-as,.fv-lk a")].filter(b=>!b.closest("#filmoteca")&&b.checkVisibility()&&b.offsetHeight<44).length'); ck('alvos de 44 px', tam == 0, tam); ck('sem erro no script', not er, er)
                nome = ('celular' if cel else 'computador') + '-' + tema + '-' + L
                p.goto(url); p.wait_for_timeout(700); p.screenshot(path=f'{TELAS}/{nome}-topo.png'); p.goto(url + '#tipo-serie'); p.wait_for_timeout(1400); p.screenshot(path=f'{TELAS}/{nome}-cartoes.png')
                if L == 'pt': p.evaluate('document.getElementById("colecao-historica").scrollIntoView()'); p.wait_for_timeout(700); p.screenshot(path=f'{TELAS}/{nome}-filmoteca.png')
                if L == 'pt':
                    for a in ('sagan-the-planets-1977', 'antarctic-crossing', 'glorious-journey-muir', 'antarctic-adventure', 'dive-edge-of-creation', 'usp-serra-do-imeri'): p.goto(url + '#' + a); p.wait_for_timeout(900); p.screenshot(path=f'{TELAS}/{nome}-{a}.png')
                cx.close()
    onde = 'foto que falha'; print(onde); p = b.new_page(viewport={'width': 1280, 'height': 900}); p.route('**/*', rota); p.goto('http://portal.test/content/film-library?falha=1#nos-caminhos-dos-viajantes'); p.wait_for_timeout(1500); q = p.locator('#nos-caminhos-dos-viajantes'); ck('volta o cartão colorido, sem quadro quebrado', q.locator('img').count() == 0 and q.locator('.fv-im svg').is_visible() and q.locator('.fv-cr').count() == 0 and q.locator('.fv-cf').count() == 0); p.screenshot(path=f'{TELAS}/falha.png')
    onde = 'espelho'; print(onde); p = b.new_page(); p.route('**/*', rota); p.goto('http://portal.test/es/content/film-library?espelho=1'); p.wait_for_timeout(1200); ck('espelho busca o corpo', p.locator('.fv-c').count() > 200 and p.locator('#was-filmoteca-lugar>#filmoteca').count() == 1)
    onde = 'sem script'; print(onde); cx = b.new_context(java_script_enabled=False); p = cx.new_page(); p.route('**/*', rota); p.goto('http://portal.test/content/film-library'); ck('sem script os links ficam', p.locator('.fv-as').first.is_visible() and not p.locator('.fv-aq').first.is_visible() and not p.locator('.fv-fl').is_visible())
    b.close()
print('\nERROS:', len(bad)); [print('  ', x) for x in bad]; sys.exit(1 if bad else 0)
