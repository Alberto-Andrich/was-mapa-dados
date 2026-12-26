"""Teste local do mapa v104 (sem abrir o site). Precisa do Playwright e do maplibre-gl 5.24.0: MAPLIBRE=<pasta dist> python3 -B teste_v104.py <pasta das telas>
Satélite e outros endereços de fora não abrem aqui. Demora uns 30 minutos; para uma parte: LINGUAS=es,fr SO=guia1,guia2. Usa o HTML do mapa guardado em ferramentas/frances-2026-12-25/mapa-embed-depois.html."""
import json, mimetypes, os, sys, datetime
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQ + '/../../..'); T = sys.argv[1]; ML = os.environ['MAPLIBRE'] + '/'; os.makedirs(T, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; EMB = open('ferramentas/frances-2026-12-25/mapa-embed-depois.html').read()
def pagina(v, tema): return f'<!doctype html><html lang="pt-BR" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title><link rel="stylesheet" href="{W}ml/maplibre-gl.css"><link rel="stylesheet" href="{W}v1/mapa-aventura/mapa-aventura-v11.css"></head><body style="margin:0">{EMB}<script src="{W}ml/maplibre-gl.js"></script><script src="{W}v1/mapa-aventura/mapa-aventura-{v}.js"></script></body></html>'
def abre(b, l, v='v104', tema='claro', w=390, sem=False, dia=None, q=''):
    c = b.new_context(viewport={'width': w, 'height': 900}); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:200]))
    if dia: g.clock.set_fixed_time(datetime.datetime.fromisoformat(dia))
    def rota(r):
        u = r.request.url.split('?')[0]
        if u.startswith(S): return r.fulfill(body=pagina(v, tema), content_type='text/html; charset=utf-8')
        p = u[len(W):] if u.startswith(W) else ''
        if sem and 'regras-1' in p: return r.fulfill(status=404, body='', headers={'access-control-allow-origin': '*'})
        for q in (ML + p[3:] if p.startswith('ml/') else '', AQ + '/saida/' + p if p else '', p):
            if q and os.path.isfile(q): return r.fulfill(path=q, content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream', headers={'access-control-allow-origin': '*'})
        r.abort()
    g.route('**/*', rota); g.goto(S + ('' if l == 'pt' else '/' + l) + '/world/adventure-map' + q); g.wait_for_selector('#subf-I', state='attached', timeout=90000); return c, g, er
def vai(g, slug, nome):
    """procura pelo nome e abre o resultado cujo cartão é o do guia certo"""
    g.evaluate("n=>{const b=document.querySelector('#busca');b.value=n;b.dispatchEvent(new Event('input'))}", nome); n = g.locator('#resultados button').count()
    for i in range(min(n, 6)):
        if i: g.evaluate("n=>{const b=document.querySelector('#busca');b.value=n;b.dispatchEvent(new Event('input'))}", nome)
        g.evaluate("i=>document.querySelectorAll('#resultados button')[i].click()", i); g.wait_for_timeout(250)
        if g.evaluate("s=>{const a=[...document.querySelectorAll('#fichaConteudo a')].some(a=>new URL(a.href).pathname.endsWith('/destinations/'+s));return a&&!!document.querySelector('#fichaConteudo .av-A')}", slug): return True
    return False
def pino(g, slug, nome):
    """passa os cartões de guia com "Próximo" até chegar no guia"""
    return g.evaluate("""async s=>{const e=()=>[...document.querySelectorAll('#fichaConteudo a')].some(a=>new URL(a.href).pathname.endsWith('/destinations/'+s))&&!!document.querySelector('#fichaConteudo .av-A');for(let i=0;i<510;i++){document.querySelector('.fnav [data-d="1"]').click();await new Promise(r=>setTimeout(r,12));if(e())return true}return false}""", slug)
VE = '''()=>{const lum=c=>{const v=c.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},n=s=>s.match(/[\\d.]+/g).map(Number).slice(0,3),r=document.querySelector('.g-regra');if(!r)return null;
const f=lum(n(getComputedStyle(r).backgroundColor)),k=[...r.querySelectorAll('b,p')].map(e=>{const a=lum(n(getComputedStyle(e).color));return(Math.max(a,f)+.05)/(Math.min(a,f)+.05)}),F=document.getElementById('ficha');
return{t:[...r.querySelectorAll('p:not(.g-fo)')].map(p=>p.textContent),h:r.querySelector('b').textContent,fo:r.querySelector('.g-fo').textContent,con:Math.min(...k),sobra:Math.max(F.scrollWidth-F.clientWidth,r.scrollWidth-r.clientWidth),tam:[...r.querySelectorAll('p')].map(p=>getComputedStyle(p).fontSize).join()}}'''
tot = mal = 0; ficha = set()
def ok(t, c, x=''):
    global tot, mal; tot += 1; mal += not c
    if not c: print('FALHOU', t, str(x)[:500], flush=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for l, tema, w in (('pt', 'claro', 390), ('en', 'escuro', 1440), ('es', 'escuro', 390), ('fr', 'claro', 1440)):
        if os.environ.get('LINGUAS') and l not in os.environ['LINGUAS'].split(','): continue
        c, g, er = abre(b, l, tema=tema, w=w); R = json.load(open(f'{AQ}/saida/v1/mapa-aventura/guias/regras-1-{l}.json'))['g']; N = {x['s']: x['n'] for x in json.load(open(f'v1/mapa-aventura/guias/guias-1-{l}.json'))['g']}; con = []; c2 = None
        for s, o in R.items():
            if os.environ.get('SO') and s not in os.environ['SO'].split(','): continue
            h = g  # destaques da WAS: a busca abre a ficha do destaque; ao cartão do guia chega-se pelo botão Próximo
            if not vai(g, s, N[s]):
                if not c2: c2, g2, er2 = abre(b, l, tema=tema, w=w, q='?f=guias'); vai(g2, 'petra', N['petra'])
                h = g2; ficha.add(s)
                if not pino(h, s, N[s]): ok(f'{l} {s} não abriu', False); continue
            m = h.evaluate(VE); esp = [(i[2] + '. ' if len(i) > 2 else '') + i[0] for i in o['i']]; ok(f'{l} {s} texto', m and m['t'] == esp, m); ok(f'{l} {s} medida', m and m['sobra'] <= 1 and m['con'] >= 4.5, m); con.append(m['con'] if m else 0)
            if s in ('huascaran-cordillera-blanca', 'tubbataha-reefs-natural-park'): g.evaluate("()=>{[...document.querySelectorAll('button')].filter(b=>/^(Pular|Skip|Saltar|Omitir|Passer)/.test(b.textContent.trim())).forEach(b=>b.click())}"); g.wait_for_timeout(500); g.evaluate("()=>document.querySelector('.g-regra').scrollIntoView({block:'center'})"); g.wait_for_timeout(900); g.screenshot(path=f'{T}/{l}-{tema}-{w}-{s[:6]}.png')
        ok(l + ' guia sem regra', vai(g, 'petra', N['petra']) and g.evaluate(VE) is None); ok(l + ' sem erro', not er, er); print(l, tema, w, f'{tot-mal}/{tot}', 'contraste mínimo', round(min(con), 1), m and (m['h'], m['fo'], m['tam']), flush=True); c.close(); c2 and c2.close()
    # o cartão da v104, sem a caixa, tem de ser igual ao da v103; e sem o arquivo de regras, igual à v103
    H = {}; am = ['huascaran-cordillera-blanca', 'mount-fuji', 'manaslu', 'tubbataha-reefs-natural-park', 'petra', 'bwindi-mountain-gorillas']; N = {x['s']: x['n'] for x in json.load(open('v1/mapa-aventura/guias/guias-1-pt.json'))['g']}
    for k, v, sem in (('v103', 'v103', False), ('v104', 'v104', False), ('sem arquivo', 'v104', True)):
        c, g, er = abre(b, 'pt', v, sem=sem)
        for s in am: ok(f'{k} abre {s}', vai(g, s, N[s])); g.wait_for_timeout(300); H[k, s] = g.evaluate("()=>{const f=document.querySelector('#fichaConteudo').cloneNode(true);f.querySelectorAll('.g-regra').forEach(e=>e.remove());return f.innerHTML}"); ok(f'{k} {s} caixa', bool(g.evaluate(VE)) == (k == 'v104' and s in am[:4]))
        ok(k + ' sem erro', not er, er); c.close()
    for s in am: ok('igual à v103 ' + s, H['v103', s] == H['v104', s] == H['sem arquivo', s])
    c, g, er = abre(b, 'pt', dia='2027-04-01T12:00:00'); vai(g, am[0], N[am[0]]); m = g.evaluate(VE); ok('1/4/2027: sai o fechamento e fica a Laguna 69', m and len(m['t']) == 1 and m['t'][0].startswith('Laguna 69'), m); c.close(); b.close()
print(f'{tot-mal} de {tot} certas; a busca abre a ficha do destaque, não o guia, em:', sorted(ficha))
