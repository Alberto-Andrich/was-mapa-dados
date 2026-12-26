"""python3 -B ferramentas/perfil-livros-2026-12-26/teste.py [pasta das telas] : perfil de aventureiro montado aqui, com os scripts reais de v1/. Capas, autores e a rota do Worker sao substitutos."""
import io, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from dados_locais import B, R as RAIZ
from relacoes import R as REL
from PIL import Image
from playwright.sync_api import sync_playwright
T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/perfil-livros-telas'; os.makedirs(T, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'
le = lambda p: open(os.path.join(RAIZ, p), encoding='utf-8').read()
im = Image.open(RAIZ + 'v1/leves-h/EbonAtoll-7c0fa3ca-800.webp').convert('RGB').resize((400, 400)); buf = io.BytesIO(); im.save(buf, 'WEBP'); FOTO = buf.getvalue()
def bib(lg): return {'v': 1, 'l': lg, 'itens': [dict(s=s, n=x['l'][lg][2], e='', a='Autor (teste)', y='2000', pq=x['l'][lg][1], i='en* pt', cr='', h='', f=(W + 'foto/' + s + '.webp') if x['img'] else '', o=1) for s, x in B.items()]}
AUT = {'igor-bely': ['atlantico-travessias'], 'max-fercondini': ['mar-calmo-nao-faz-bom-marinheiro'], 'fora-da-lista': []}
def perfil(s, lg):
    m = {b['s']: b for b in bib(lg)['itens']}
    return {'v': 1, 's': s, 'n': s.replace('-', ' ').title(), 'autor': [m[b] for b in AUT.get(s, [])], 'rel': [dict(m['they-came-to-japan'], lg=0, sc=4)]}
def pagina(v): return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{le('ferramentas/livros/teste-pagina/classes.css')}</style><script src="{W}v1/tema/tema-1.1.42.js"></script></head><body><main><div class="dw-section"><div class="dw-wrap"><h1 class="dw-h2">Perfil</h1></div></div><div class="dw-alt" id="siga" style="min-height:3200px"><div class="dw-wrap"><p>Corpo do perfil.</p></div></div><div class="dw-section" id="creditos"><div class="dw-wrap"><p>Créditos</p></div></div></main><script src="{W}v1/livros/perfil-livros-{v}.js"></script></body></html>'''
CX = {'v': '1.0.5', 'falha': '', 'ped': []}
def rota(r):
    u = r.request.url; c = u[len(W):].split('?')[0] if u.startswith(W) else ''; h = {'access-control-allow-origin': '*'}
    if u.startswith(S): return r.fulfill(body=pagina(CX['v']), content_type='text/html; charset=utf-8')
    if not c: return r.abort()
    CX['ped'].append(c)
    if CX['falha'] and CX['falha'] in c: return r.fulfill(status=503, body='{}', headers=h)
    q = dict(x.split('=') for x in u.split('?')[1].split('&')) if '?' in u else {}
    if c == 'v1/cms/livros-perfil-1.json': return r.fulfill(json=perfil(q['s'], q['l']), headers=h)
    if c == 'v1/cms/livros-bib-1.json': return r.fulfill(json=bib(q['l']), headers=h)
    if c.startswith('foto/') or c.startswith('v1/leves'): return r.fulfill(body=FOTO, content_type='image/webp')
    f = RAIZ + c
    if os.path.isfile(f): return r.fulfill(body=open(f, 'rb').read(), content_type={'js': 'text/javascript', 'css': 'text/css'}.get(c.rsplit('.', 1)[-1], 'application/json'), headers=h)
    r.abort()
MED = '''()=>{const lum=s=>{const m=s.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
const k=e=>{let b=e;while(b&&/rgba\\(0, 0, 0, 0\\)|transparent/.test(getComputedStyle(b).backgroundColor))b=b.parentElement;const a=lum(getComputedStyle(e).color),d=lum(b?getComputedStyle(b).backgroundColor:'rgb(255,255,255)');return +((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1)};
const s=document.getElementById('para-ler-temas'),au=document.getElementById('livros-do-autor'),t=s?[...s.querySelectorAll('.dw-h2,.dw-card-h,.dw-card-p,[data-bib=autor],[data-bib=ano],.was-idi-c,[data-bib=mais],.was-mos-cred')].filter(e=>e.textContent.trim()).map(e=>[k(e),e.className||e.dataset.bib]):[];
t.sort((a,b)=>a[0]-b[0]);return{tema:document.documentElement.getAttribute('data-tema'),faixa:s&&s.querySelector('h2').textContent,livros:s?[...s.querySelectorAll('[data-livro]')].map(a=>a.dataset.livro):[],autor:au?[...au.querySelectorAll('[data-livro]')].map(a=>a.dataset.livro):[],pior:t[0],larg:[document.documentElement.scrollWidth,innerWidth],classes:[...document.querySelector('main').children].map(e=>e.className).join(' ')}}'''
ruim = []
def ok(c, m): print('ok   ' if c else 'FALHA', m); c or ruim.append(m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    def abre(slug, lg='pt', larg=1366, tema='escuro', rola=True, tela=''):
        CX['ped'] = []; cx = b.new_context(viewport={'width': larg, 'height': 900}); cx.route('**/*', rota)
        cx.add_init_script(f"try{{localStorage.setItem('was-tema','{tema}')}}catch(e){{}}"); g = cx.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:120]))
        g.goto(f"{S}{'' if lg == 'pt' else '/' + lg}/aventureiros-e-exploradores/{slug}"); g.wait_for_timeout(500)
        if g.evaluate("document.documentElement.getAttribute('data-tema')") != tema: g.evaluate(f"window.WASTema&&WASTema.set?WASTema.set('{tema}'):document.documentElement.setAttribute('data-tema','{tema}')")
        if rola: g.evaluate("window.scrollTo(0,document.body.scrollHeight)"); g.wait_for_timeout(2200)
        m = g.evaluate(MED); m['erros'] = er; m['ped'] = list(CX['ped'])
        if tela:
            e = g.query_selector('#para-ler-temas'); e and e.screenshot(path=f'{T}/{tela}.png')
        cx.close(); return m
    for s in sorted(REL):
        m = abre(s); quer = [x[0] for x in REL[s] if x[0] not in AUT.get(s, [])]
        ok(m['livros'] and set(m['livros']) <= set(quer) and len(m['livros']) == min(4, len(quer)) and not m['erros'], f"{s}: {m['livros']} {m['erros'] or ''}")
    for tema in ('escuro', 'claro'):
        for larg in (1366, 500, 390):
            for s, lg in (('marcos-palhares', 'pt'), ('waldemar-niclevicz', 'fr'), ('carolina-schrappe', 'es'), ('igor-bely', 'en')):
                m = abre(s, lg, larg, tema, tela=f'{s}-{lg}-{larg}-{tema}')
                ok(m['tema'] == tema and m['pior'][0] >= 4.5 and m['larg'][0] <= m['larg'][1] and not m['erros'], f"{s} {lg} {larg} {m['tema']}: {m['faixa']}, pior contraste {m['pior']}, largura {m['larg']}, faixas {m['classes']}")
    m = abre('fora-da-lista'); ok(m['faixa'] is None and 'v1/cms/livros-bib-1.json' not in m['ped'], 'perfil fora da lista: sem faixa e sem pedir a biblioteca')
    m = abre('waldemar-niclevicz', rola=False); ok(m['faixa'] is None and 'v1/cms/livros-bib-1.json' not in m['ped'], 'sem rolar: biblioteca nao e pedida')
    for f in ('perfil-para-ler-1', 'livros-bib', 'livros-perfil-1'):
        CX['falha'] = f; m = abre('igor-bely'); ok(m['faixa'] is None and not m['erros'] and (m['autor'] or f == 'livros-perfil-1'), f'rota {f} fora do ar: sem faixa, sem erro, autor {m["autor"]}')
    CX['falha'] = ''; CX['v'] = '1.0.4'; m = abre('marcos-palhares'); print('antes (1.0.4), com a mesma resposta:', m['livros'])
    b.close()
print('TUDO CERTO' if not ruim else f'{len(ruim)} FALHAS')
