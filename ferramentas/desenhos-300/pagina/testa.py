#!/usr/bin/env python3
"""Confere a página com o Chrome local e as imagens de v1. Uso: python3 -B testa.py [pasta dos corpos]. Telas em /tmp/desenhos2/."""
import os, re, sys
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '../../..')); PASTA = sys.argv[1] if len(sys.argv) > 1 else D; TELAS = '/tmp/desenhos2'; os.makedirs(TELAS, exist_ok=True)
FOTOS = PASTA == D; bad = []
def ck(n, c, x=''):
    if not c: bad.append(n)
    print(('  ok   ' if c else '  ERRO ') + n, x)
def rota(r):
    u = unquote(r.request.url.split('?')[0].split('#')[0])
    if 'was-mapa-dados' in u:
        p = os.path.join(R, u.split('.dev/')[1])
        return r.fulfill(path=p, content_type='image/webp') if os.path.exists(p) else r.fulfill(status=404, body='')
    m = re.search(r'portal\.test/(?:(en|es|fr)/)?$', u)
    if m:
        L = m.group(1) or 'pt'; le = lambda n, d=D: open(os.path.join(d, n), encoding='utf8').read()
        return r.fulfill(content_type='text/html; charset=utf-8', body=f'<!doctype html><html lang="{L}"><head><meta name="viewport" content="width=device-width,initial-scale=1">{le(f"cabeca-{L}.html", PASTA)}<style>{le("desenhos-2.1.0.css")}</style><style>body{{margin:0;background:#0b0f14}}html[data-tema="claro"] body{{background:#ddd7ca}}h1{{font:800 44px/1.1 Montserrat;margin:0;padding:40px 20px;color:#fff;background:#11161d}}</style><script>if(/claro/.test(location.search))document.documentElement.setAttribute("data-tema","claro")</script></head><body><header class="pg-avex-section"><h1>Desenhos</h1></header>{le(f"corpo-2.1.0-{L}.html", PASTA)}<script>{le("desenhos-2.1.0.js")}</script></body></html>')
    r.fulfill(status=404, body='')
CONTRASTE = '''()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const fundo=e=>{const q=[];for(;e;e=e.parentElement){const b=P(getComputedStyle(e).backgroundColor);if(b[3]>0){q.push(b);if(b[3]===1)break}}let r=[255,255,255];for(const b of q.reverse())r=r.map((v,i)=>v*(1-b[3])+b[i]*b[3]);return r};
const R={};for(const s of ['.di-ab p','.di-ix h2','.di-ix a','.di-ix b','.di-bu label','#di-q','.di-ab-f','.di-gr legend','.di-gr button[aria-pressed=true]','.di-gr button[aria-pressed=false]:not([disabled])','.di-sl label','.di-sl select','.di-ok','.di-ct span','.di-ct button','.di-ep h2','.di-ep>p','.di-da','.di-c h3','.di-au','.di-av','.di-le','.di-pq','.di-pq strong','.di-lk a','.di-cr','.di-cr a','.di-fm h2','.di-fm p']){const e=document.querySelector('#was-desenhos '+s);if(!e)continue;const a=L(P(getComputedStyle(e).color)),b=L(fundo(e));R[s]=+((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2)}
const i=document.querySelector('#di-q'),a=L(P(getComputedStyle(i,'::placeholder').color)),b=L(fundo(i));R.placeholder=+((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2);return R}'''
PALAVRA = {'pt': 'baleia', 'en': 'whale', 'es': 'ballena', 'fr': 'baleine'}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for L in ('pt', 'en', 'es', 'fr'):
        for tema in ('escuro', 'claro'):
            for larg in (390, 1280):
                print(L, tema, larg); cx = b.new_context(viewport={'width': larg, 'height': 844 if larg < 500 else 900}, has_touch=larg < 500, locale=L); p = cx.new_page(); p.route('**/*', rota); er = []; p.on('pageerror', lambda x: er.append(str(x)))
                base = 'http://portal.test/' + ('' if L == 'pt' else L + '/'); q0 = '?claro' if tema == 'claro' else ''; url = base + q0
                p.goto(url); p.wait_for_timeout(300); vis = lambda: p.locator('.di-c:not([hidden])').count(); N = vis()
                num = lambda: int(re.search(r'\d+', p.locator('.di-ct span').inner_text()).group())
                lado = lambda: p.evaluate('document.documentElement.scrollWidth-innerWidth')
                ck('contagem', num() == N == p.locator('.di-c').count(), N); ck('índice soma', sum(map(int, p.locator('.di-ix b').all_inner_texts())) == N)
                ck('sem rolagem lateral', lado() <= 0, lado())
                cel = larg < 500
                if cel:
                    ck('filtros recolhidos', not p.locator('.di-pn').is_visible()); p.locator('.di-ab-f').tap(); ck('Filtrar abre', p.locator('.di-pn').is_visible() and p.locator('.di-ab-f').get_attribute('aria-expanded') == 'true'); ck('sem rolagem lateral, aberto', lado() <= 0)
                if tema == 'claro' and cel and L == 'pt' and FOTOS: p.locator('.di-fl').scroll_into_view_if_needed(); p.evaluate('document.querySelector(".di-fl").scrollIntoView()'); p.screenshot(path=TELAS + '/4-celular-claro-filtros.png')
                p.locator('.di-gr button[data-k=r][data-v=americas]').click(); n1 = num(); p.locator('.di-sl select[data-k=c]').select_option('gravura'); n2 = num()
                esp = p.locator('.di-c[data-r=americas][data-c=gravura]').count(); ck('região + técnica', n2 == esp == vis() and n2 < n1 < N, (N, n1, n2))
                ta = p.locator('.di-sl select[data-k=a] option').all_inner_texts()[1:]; tot = sum(int(re.search(r'\((\d+)\)$', x).group(1)) for x in ta); ck('lista de artistas segue o filtro', tot >= n2 and len(ta) <= n2 + 2, (len(ta), tot))
                ck('endereço', 'r=americas' in p.url and 'c=gravura' in p.url and (tema != 'claro' or 'claro' in p.url), p.url)
                p.reload(); p.wait_for_timeout(200); ck('endereço reabre igual', num() == n2)
                cr = p.evaluate(CONTRASTE)
                p.locator('.di-ct button').click(); ck('limpar', num() == N and 'gravura' not in p.url and p.locator('.di-ct button').is_hidden())
                p.fill('#di-q', PALAVRA[L].upper()); p.wait_for_timeout(350); nb = num(); ck('busca', 0 < nb < N and nb == vis() and 'q=' in p.url, nb)
                p.fill('#di-q', 'durer'); p.wait_for_timeout(350); nd = num(); p.fill('#di-q', 'Dürer'); p.wait_for_timeout(350); ck('busca sem acento', nd == num() > 0, nd)
                p.fill('#di-q', 'xyzxyz'); p.wait_for_timeout(350); ck('busca vazia avisa', vis() == 0 and len(p.locator('.di-ct span').inner_text()) > 20); p.locator('.di-ct button').click()
                if cel and not p.locator('.di-pn').is_visible(): p.locator('.di-ab-f').tap()
                p.locator('.di-sl select[data-k=p]').select_option('japones'); np = num(); ck('povo', np == p.locator('.di-c[data-p~=japones]').count() > 0, np); cr.update({k: v for k, v in p.evaluate(CONTRASTE).items() if k not in cr})
                p.locator('.di-ct button').click(); cr.update({k: v for k, v in p.evaluate(CONTRASTE).items() if k not in cr})
                ck('contraste >= 4,5', min(cr.values()) >= 4.5 and len(cr) >= 25, (len(cr), min(cr.items(), key=lambda x: x[1])))
                # época pelo índice e obra pelo endereço
                p.locator('.di-ix a').nth(4).click(); p.wait_for_timeout(500); y = p.evaluate('document.querySelector(location.hash).getBoundingClientRect().top'); ck('índice leva à época', -5 <= y <= 130, y)
                p.goto(base + (q0 + '&' if q0 else '?') + 'r=africa#fuji-hokusai'); p.wait_for_timeout(600); y = p.evaluate('document.getElementById("fuji-hokusai").getBoundingClientRect().top'); ck('#obra escondida pelo filtro aparece', -5 <= y <= 200, y)
                # zoom
                tr = lambda: p.evaluate('document.querySelector(".di-vs img").style.transform'); esc = lambda: float(re.search(r'scale\(([\d.]+)', tr()).group(1))
                z = p.locator('#fuji-hokusai .di-im'); z.focus(); p.keyboard.press('Enter'); p.wait_for_timeout(500); ck('Enter abre o zoom', p.locator('.di-v.on').count() == 1); t0 = tr()
                ck('imagem grande carrega', p.evaluate('new Promise(r=>{const i=document.querySelector(".di-vs img");const f=()=>r(i.naturalWidth);i.complete?f():(i.onload=f,i.onerror=()=>r(0))})') > 800)
                cxm, cym = larg / 2, 420; p.mouse.move(cxm, cym); p.mouse.wheel(0, -600); p.wait_for_timeout(100); ck('roda não mexe', tr() == t0)
                p.mouse.down(); p.mouse.move(cxm + 60, cym + 40); p.mouse.up(); ck('parada quando ajustada', tr() == t0)
                bz = lambda a: p.locator(f'.di-v [data-a={a}]').click(); e0 = esc(); bz('i'); bz('i'); ck('+ amplia', esc() > e0 * 2); t1 = tr(); p.mouse.move(cxm, cym); p.mouse.down(); p.mouse.move(cxm + 60, cym + 40); p.mouse.up(); ck('arrasta ampliada', tr() != t1)
                if tema == 'escuro' and not cel and L == 'pt' and FOTOS: p.screenshot(path=TELAS + '/6-zoom-escuro.png')
                bz('o'); bz('o'); bz('o'); ck('− volta ao ajuste', tr() == t0); bz('i'); bz('f'); ck('ajustar', tr() == t0)
                p.keyboard.press('ArrowRight'); ck('seta passa à próxima', p.locator('.di-vc b').inner_text() != p.locator('#fuji-hokusai h3').text_content())
                for _ in range(8): p.keyboard.press('Tab')
                ck('Tab fica dentro', p.evaluate('!!document.activeElement.closest(".di-v")')); p.keyboard.press('Escape'); ck('Esc fecha e devolve o foco', p.locator('.di-v.on').count() == 0 and p.evaluate('document.activeElement.closest(".di-c").id') == 'fuji-hokusai')
                ck('sem erro no script', not er, er); tam = p.evaluate('[...document.querySelectorAll("#was-desenhos button,#was-desenhos select,#was-desenhos input,.di-ix a")].filter(b=>b.checkVisibility()&&b.offsetHeight<44).length'); ck('alvos de 44 px', tam == 0, tam)
                if L == 'pt' and FOTOS:
                    nome = {('escuro', 1280): '1-computador-escuro-topo', ('claro', 1280): '2-computador-claro-topo', ('escuro', 390): '3-celular-escuro-topo'}.get((tema, larg))
                    if nome: p.goto(url); p.wait_for_timeout(700); p.screenshot(path=f'{TELAS}/{nome}.png')
                    if tema == 'claro' and not cel: p.goto(url + '#epoca-s19'); p.wait_for_timeout(1500); p.screenshot(path=TELAS + '/5-computador-claro-cartoes.png')
                cx.close()
    b.close()
print('\nERROS:', bad or 'nenhum'); sys.exit(1 if bad else 0)
