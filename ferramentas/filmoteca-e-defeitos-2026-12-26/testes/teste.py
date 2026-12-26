#!/usr/bin/env python3
"""Testes locais (Chromium, sem internet). Uso: python3 -B testes/teste.py [pasta das telas]. A página de item do Histórico usa o HTML de maio e as regras de cor do CSS de maio; a página geral da Filmoteca é SIMULADA (o código dela não está no repositório)."""
import gzip, json, os, re, sys, time, glob
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.join(A, '../..'); S = sys.argv[1] if len(sys.argv) > 1 else '/tmp/telas-filmoteca'; os.makedirs(S, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; LS = ['pt', 'en', 'es', 'fr']; pre = lambda l: '' if l == 'pt' else '/' + l
ruim = 0; erros = []
def ok(c, t):
    global ruim; ruim += not c; print('ok  ' if c else 'RUIM', t, flush=True)
LENTO = {'s': 0}
def abre(b, url, html, w=1280, h=900, tema='claro', espera='load'):
    c = b.new_context(viewport={'width': w, 'height': h}); c.add_init_script("try{localStorage.setItem('wasTema','%s')}catch(e){}" % tema); p = c.new_page(); p.on('pageerror', lambda e: erros.append(url + ' ' + str(e)))
    def rota(r):
        u = r.request.url
        if u.startswith(W):
            q = u[len(W):].split('?')[0]
            if 'menu-3.6' in q and LENTO['s']: time.sleep(LENTO['s'])
            for d in (A, R):
                f = os.path.join(d, q)
                if os.path.isfile(f): return r.fulfill(path=f, headers={'access-control-allow-origin': '*', 'content-type': 'text/css' if f.endswith('.css') else 'application/json' if f.endswith('.json') else 'text/javascript'})
            return r.fulfill(status=404, body='')
        if u.startswith('http://was.test/') and r.request.resource_type == 'document': return r.fulfill(content_type='text/html; charset=utf-8', body=html)
        return r.abort()
    p.route('**/*', rota); p.goto('http://was.test' + url, wait_until=espera); return p
sc = lambda f, x='': f'<script src="{W}v1/{f}"{x}></script>'
TEMA = sc('tema/tema-1.1.37.js')
SL = ['preparativos-kon-tiki', 'en-las-ruinas-de-chan-chan', 'agricultural-explorations-ceylon-sumatra-java']
bk = json.load(gzip.open(sorted(glob.glob(R + '/backup-webflow/cms-gravar/filmes-capas-*.json.gz'))[-1])); LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
F = {(i['fieldData']['slug'], l): i['fieldData'] for i in bk for l in LS if i['cmsLocaleId'] == LOC[l]}
at = lambda s: str(s or '').replace('&', '&amp;').replace('"', '&quot;')
def filme(f, chave, video=True):
    g = lambda k: at(f.get(k)); v = g('link-do-arquivo-de-video') if video else ''
    return f'''<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">{TEMA}<link rel=stylesheet href="{W}v1/site/tpl-filmes-1.0.0.css"></head><body style="margin:0"><div data-fm=pg><div data-fm=wrap><a data-fm=voltar href="#"></a><div data-fm=codigo>{g('codigo-was')}</div><h1 data-fm=h1>{g('name')}</h1><p data-fm=orig>{g('titulo-original')}</p><div data-fm=aviso></div><p data-fm=sin>{g('sinopse')}</p><div data-fm=ctx>{f.get('contexto-editorial') or ''}</div><div data-fm=mais>{f.get('mais-na-was') or ''}</div><div data-fm=dados data-video="{v}" data-fonte="{g('ficha-de-origem')}" data-ano="{g('ano-de-divulgacao')}" data-dir="{g('direcao')}" data-pais="{g('pais-de-producao')}" data-dur="{g('duracao')}" data-acervo="{g('acervo-de-origem')}"></div></div></div>{chave}{sc('site/tpl-filmes-1.0.0.js')}</body></html>'''
LE = '''()=>({v:document.querySelectorAll('video').length,raw:document.documentElement.outerHTML.includes('/transcoded/'),st:document.querySelector('.fmf-st').textContent,tx:document.querySelector('[data-fm=wrap]').innerText,src:!!document.querySelector('.fmf-b1')})'''
CUR = dict(zip(LS, ['Em curadoria', 'In curation', 'En curaduría', 'En curation'])); TST = dict(zip(LS, ['Em teste', 'On test', 'En prueba', 'En test']))
CH = sc('filmes/filmoteca-chave-1.0.0.js')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    # 1. página de cada filme
    for s in SL:
        for l in LS:
            u = pre(l) + '/films/' + s; f = F[s, l]
            p = abre(b, u, filme(f, '')); a = p.evaluate(LE); p.context.close()
            p = abre(b, u, filme(f, CH)); n = p.evaluate(LE); p.context.close()
            p = abre(b, u, filme(f, '', False)); c = p.evaluate(LE); p.context.close()
            p = abre(b, u, filme(f, sc('filmes/filmoteca-chave-1.0.0.js', f' data-ligar="{s}"'))); r = p.evaluate(LE); p.context.close()
            ok(a['v'] == 1 and TST[l] in a['st'] and n['v'] == 0 and not n['raw'] and n['st'] == CUR[l] and TST[l] not in n['tx'] and f['sinopse'] in n['tx'] and n['src'] and n['tx'] == c['tx'] and r['tx'] == a['tx'] and r['v'] == 1, f'filme {s} {l}: antes com player; com a chave, "{n["st"]}", texto igual ao da fila do CMS; data-ligar devolve o player')
    for t in ('claro', 'escuro'):
        for w in (1280, 390):
            p = abre(b, '/films/' + SL[0], filme(F[SL[0], 'pt'], CH), w, 1000, t); p.wait_for_timeout(700); p.screenshot(path=f'{S}/filme-{t}-{w}.png'); ok(p.evaluate('document.documentElement.scrollWidth<=innerWidth'), f'filme {t} {w} sem rolagem lateral'); p.context.close()
    outro = dict(F[SL[0], 'pt']); outro['link-do-arquivo-de-video'] = 'https://upload.wikimedia.org/wikipedia/commons/transcoded/a/aa/Outro.webm/Outro.webm.480p.vp9.webm'
    p = abre(b, '/films/outro', filme(outro, CH)); ok(p.evaluate(LE)['v'] == 1, 'outro filme com vídeo não é tocado'); p.context.close()
    # 2. página geral SIMULADA: dados em atributo, em texto e em JSON; e player criado por código que não passou pela limpeza
    for l in LS:
        V = [F[s, l]['link-do-arquivo-de-video'] for s in SL]; tst, cur = TST[l], CUR[l]
        cards = f'<div class="w-dyn-item" data-qualquer="{V[0]}"><h3>A</h3></div><div class="w-dyn-item"><h3>B</h3><div class="u" hidden>{V[1]}</div></div><div class="w-dyn-item" id=c3><h3>C</h3></div>'
        js = f'''<script type="application/json" id=j>{json.dumps({"v": V[2]})}</script>{{CH}}<script>var F=[document.querySelector('[data-qualquer]').dataset.qualquer,document.querySelector('.u').textContent,JSON.parse(j.textContent).v];document.querySelectorAll('.w-dyn-item').forEach(function(c,i){{c.insertAdjacentHTML('beforeend',F[i]?'<span class=s>▶ {tst}</span><figure><video src="'+F[i]+'"></video></figure>':'<span class=s>{cur}</span>')}});setTimeout(function(){{c3.innerHTML='<h3>C</h3><span class=s>▶ {tst}</span><figure><video><source src="{V[2]}"></video></figure>'}},200)</script>'''
        for chave in ('', CH):
            p = abre(b, pre(l) + '/content/film-library', '<!doctype html><meta charset=utf-8><body>' + cards + js.replace('{CH}', chave)); p.wait_for_timeout(500); r = p.evaluate("[document.querySelectorAll('video').length,[...document.querySelectorAll('.s')].map(e=>e.textContent).join('|'),document.querySelectorAll('h3').length]"); p.context.close()
            ok(r == ([0, '|'.join([cur] * 3), 3] if chave else [3, '|'.join(['▶ ' + tst] * 3), 3]), f'página geral simulada {l} {"com" if chave else "sem"} a chave: {r}')
    # 3. Histórico: cor do título em cada momento, com o menu do rodapé chegando 1,5 s depois
    h = gzip.open(R + '/backup-webflow/oficial-antigo-2026-12-22/historico-de-atividades_edital-de-convocacao.gz', 'rt').read(); corpo = re.search(r'<div class="cpg-historico-section">.*?</div></div>(?=<a href="/sobre-a-was/historico)', h, re.S).group(0)
    MAIO = '''<style>body{margin:0;font-family:Lato,sans-serif}.cpg-historico-body{background:#11161d;padding-top:70px}.cpg-historico-container{max-width:940px;margin:0 auto;padding:0 10px}.cpg-historico-title-div{border-left:10px solid #b90000;padding:40px 0 0 40px;margin-bottom:60px}.cpg-historico-title-txt{color:lightsteelblue;font:400 40px/1.4 Vollkorn,serif}.cpg-historico-head-txt1,.cpg-historico-head-txt2{color:#fff;font:900 60px Montserrat,sans-serif;text-transform:uppercase}.cpg-historico-head-txt1{font-weight:100;font-size:40px}.cpg-historico-tags,.rtb-conteudogeral p{color:#fff}.cpg-historico-finalizador{color:#e6e6e6}.cpg-historico-cred-txt{color:#c8b48c}.cpg-historico-cred-div{display:flex;gap:10px}</style>'''
    COR = '''()=>{const h=e=>{const m=getComputedStyle(e).color.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};const t=document.documentElement.dataset.tema,bg=t=='claro'?.914:.008;const o={};for(const s of ['.cpg-historico-head-txt1','.cpg-historico-head-txt2','.cpg-historico-title-txt','.cpg-historico-cred-txt','.rtb-conteudogeral p','.cpg-historico-tags']){const a=h(document.querySelector(s));o[s]=+((Math.max(a,bg)+.05)/(Math.min(a,bg)+.05)).toFixed(1)}return o}'''
    for l in LS:
        for t in ('claro', 'escuro'):
            for css in (0, 1):
                doc = f'<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">{MAIO}{TEMA}' + (f'<link rel=stylesheet href="{W}v1/site/tpl-historico-1.0.0.css">' if css else '') + f'</head><body class="cpg-historico-body">{corpo}{sc("menu/menu-3.60.js")}</body></html>'
                # quem mede é a própria página, quadro a quadro: a espera do menu trava o Playwright
                med = '<script>window.__m=[];(function f(){if(document.querySelector(".cpg-historico-tags"))__m.push([Math.round(performance.now()),(' + COR + ')()]);requestAnimationFrame(f)})()</script>'
                LENTO['s'] = 1.5; p = abre(b, pre(l) + '/historico-de-atividades/edital-de-convocacao', doc.replace('</head>', med + '</head>'), tema=t)
                p.wait_for_timeout(900); m = p.evaluate('__m'); a = m[0][1]; t0 = m[0][0]; ms = max([q[0] - t0 for q in m if q[1]['.cpg-historico-title-txt'] < 3], default=0)
                d = p.evaluate(COR); LENTO['s'] = 0
                if l == 'pt': p.screenshot(path=f'{S}/historico-{t}-{"novo" if css else "antes"}-fim.png')
                tit = '.cpg-historico-title-txt'
                if css: ok(min(a.values()) >= 4.5 and all(q[1] == a for q in m) and a == d, f'histórico {l} {t} NOVO: igual nos {len(m)} quadros, menor contraste {min(a.values())}')
                else: ok((a[tit] < 3 and d[tit] >= 4.5) if t == 'claro' else a == d, f'histórico {l} {t} HOJE: título {a[tit]} no começo, {d[tit]} no fim; ilegível por {ms} ms')
                if css and t == 'claro' and l == 'pt':
                    p.evaluate("document.documentElement.setAttribute('data-tema','escuro')"); p.wait_for_timeout(500); e = p.evaluate(COR); ok(e[tit] > 7, f'histórico: trocar para o escuro devolve o título claro ({e[tit]})')
                p.context.close()
    # 4. menu
    EST = "()=>{const h=document.querySelector('#wn-ham');return [h.querySelector('path').getAttribute('d'),h.getAttribute('aria-label'),h.getAttribute('aria-expanded'),document.querySelector('#wn-dr').hidden,document.documentElement.style.overflow]}"
    for l in LS:
        for t in ('claro', 'escuro'):
            for v in ('3.60', '3.61'):
                p = abre(b, pre(l) + '/', f'<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">{TEMA}</head><body>{sc("menu/menu-" + v + ".js")}<main style="height:2000px"></main></body></html>', 390, 800, t); p.wait_for_selector('#wn-ham'); i = p.evaluate(EST)
                p.click('#wn-ham'); x = p.evaluate(EST); p.keyboard.press('Escape'); f = p.evaluate(EST); p.keyboard.press('Escape'); f2 = p.evaluate(EST); p.click('#wn-ham'); x2 = p.evaluate(EST); p.click('#wn-ham'); f3 = p.evaluate(EST)
                if l == 'pt' and v == '3.61': p.screenshot(path=f'{S}/menu-{t}.png')
                bom = f == i and f2 == i and x2 == x and f3 == i and x != i
                ok(bom if v == '3.61' else not bom, f'menu {v} {l} {t}: depois do Esc, "{f[1]}", {"3 linhas" if f[0] == i[0] else "X"}'); p.context.close()
    p = abre(b, '/', f'<!doctype html><html><head><meta charset=utf-8>{TEMA}</head><body>{sc("menu/menu-3.61.js")}</body></html>'); p.click('.wn-i[data-p=terr]'); p.keyboard.press('Escape'); ok(p.evaluate("[...document.querySelectorAll('.wn-mega')].every(m=>m.hidden)"), 'menu 3.61 no computador: Esc fecha o painel'); p.context.close()
    # 5. mosaico
    for l in LS:
        C = {}
        for v in ('1.0.6', '1.0.7'):
            p = abre(b, pre(l) + '/', '<!doctype html><meta charset=utf-8><body><div id=faixa-galeria><div class=home-section-galeria><div class=home-galeria-head><a class=ge-todos href="#">x</a></div></div></div>'); src = open((A if v == '1.0.7' else R) + f'/v1/site/wasmosaico-{v}.js', encoding='utf8').read()
            C[v] = set(p.evaluate('''src=>{const o=new Set(),sec=document.querySelector('.home-section-galeria');for(let i=0;i<250;i++){sec.__wmh=0;document.querySelectorAll('.wmh-grid,.wmh-nota').forEach(e=>e.remove());(0,eval)(src);document.querySelectorAll('.wmh-c').forEach(e=>o.add(e.textContent))}return [...o]}''', src)); p.context.close()
        n = C['1.0.7']; sobra = [x for x in n if re.search(r'\bvia\b', x)]; ex = next((x for x in n if re.search(r'v[ií]a ', x)), '')
        ok(len(n) > 20 and ((not sobra and any('vía Wikimedia Commons' in x for x in n)) if l == 'es' else not any('vía' in x for x in n)), f'mosaico {l}: {len(n)} créditos; ex.: {ex}')
    print('erros de script:', len(erros), sorted(set(erros))[:4]); b.close()
print('RUINS:', ruim); sys.exit(bool(ruim))
