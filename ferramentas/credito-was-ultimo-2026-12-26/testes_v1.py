"""Confere v1-novos/: sintaxe, diferença palavra a palavra com a versão que sai, e o que aparece na tela nas 4 línguas (navegador local, sem rede). Uso: python3 -B testes_v1.py"""
import difflib, glob, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from regra import *
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(AQ + '/../../v1') + '/'; N = AQ + '/v1-novos/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
TAB = json.load(open(AQ + '/versoes.json')); ler = lambda p: open(p, encoding='utf8').read(); novo = lambda b: next(t['novo'] for t in TAB if re.sub(r'[\d.]+\.js(on)?$', '', t['novo']) == b)
def dif(x, y):  # compara por linha e, nas linhas mudadas, por texto entre aspas
    X, Y = x.split('\n'), y.split('\n'); o_ = []
    for o, i, j, k, l in difflib.SequenceMatcher(None, X, Y, autojunk=False).get_opcodes():
        if o == 'equal': continue
        a, b = re.split('([",;])', '\n'.join(X[i:j])), re.split('([",;])', '\n'.join(Y[k:l])); o_ += [(''.join(a[p:q])[:120], ''.join(b[r:s])[:260]) for t, p, q, r, s in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
    return o_
corpo = lambda s: re.sub(r'^(?:\s*/\*.*?\*/)*', '', s, flags=re.S)
for t in TAB:
    if t['novo'].endswith('.js'): r = subprocess.run(['node', '--check', N + t['novo']], capture_output=True, text=True); assert r.returncode == 0, (t['novo'], r.stderr)
    tk = lambda s: re.findall(r'\w+|\s+|[^\w\s]', corpo(s)); a, b = tk(ler(V + t['sai'])), tk(ler(N + t['novo']))
    if t['novo'].endswith('.json') or len(a) > 60000:
        limpa = lambda s: re.sub(r' / (WAS|Mundo por Terra|Rota Polar)(?!\w)', '', corpo(s)); x, y = limpa(ler(V + t['sai'])), limpa(ler(N + t['novo'])); print(t['novo'], 'fora o crédito, igual' if x == y else 'muda também: ' + str(dif(x, y))[:1500]); continue
    print(t['novo'], [(''.join(a[i:j])[:90], ''.join(b[k:l])[:90]) for o, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o != 'equal'][:3])
    for u in re.findall(re.escape(W) + r'((?:livros|legendas)/(?:wasmos|wascred)[\w.-]+)', corpo(ler(N + t['novo']))): assert os.path.exists(N + u), u
JUN = {'pt': 'e', 'en': 'and', 'es': 'y', 'fr': 'et'}
# todo endereço chamado por um .js novo existe em v1-novos/, i18n-novos/, v1/, i18n/ ou é rota do Worker (/v1/cms/)
RZ = os.path.abspath(V + '..') + '/'; IN = AQ + '/i18n-novos/legendas/'
for t in TAB:
    if t['novo'].endswith('.js'):
        for u in set(re.findall(r'/v1/([\w./-]+\.(?:json|js|webp|css)\b)', corpo(ler(N + t['novo'])))): assert u.startswith('cms/') or os.path.exists(N + u) or os.path.exists(V + u), (t['novo'], u)
for u in re.findall(r"'(world_[\w-]+-2)'", ler(N + novo('legendas/waslegendas-'))): assert os.path.exists(IN + u + '.json') or os.path.exists(RZ + 'i18n/legendas/' + u + '.json'), u
tudo = [N + t['novo'] for t in TAB] + [IN + 'world_polar-route-2.json']
for p_ in tudo: x = corpo(ler(p_)); assert 'Belly' not in x and not re.search('Igor Bely / Rota Polar(?! / WAS)', x) or 'linha-do-tempo' in p_, p_
a, b = json.loads(ler(RZ + 'i18n/legendas/world_polar-route.json')), json.loads(ler(IN + 'world_polar-route-2.json')); assert list(a) == list(b)
for k in a: assert [x.replace('Igor Bely / Rota Polar', 'Igor Bely / Rota Polar / WAS') for x in a[k]] == b[k], k
print('ok endereços, "Belly", Igor Bely sempre com WAS e legendas da Rota Polar (', sum('Igor Bely / Rota Polar / WAS' in x for v in b.values() for x in v), 'com WAS )')
def fnv(s):
    x = 2166136261
    for c in s: x = ((x ^ ord(c)) * 16777619) & 0xffffffff
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
    while x: o = d[x % 36] + o; x //= 36
    return o
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path=os.environ.get('CHROME') or None); PT = 'Belugas de teste. Foto: '; R16 = PT + 'Igor Bely / Rota Polar.'; RM = PT + 'Roy Rudnick e Michelle Weiss / Mundo por Terra, uso autorizado.'
    LEG = {fnv(R16): ['Test belugas. Photo: Igor Bely / Rota Polar.', 'Belugas de prueba. Foto: Igor Bely / Rota Polar.'], fnv(RM): ['Test. Photo: Roy Rudnick and Michelle Weiss / Mundo por Terra, used with permission.', 'Prueba. Foto: Roy Rudnick y Michelle Weiss / Mundo por Terra, uso autorizado.']}
    cards = json.loads(ler(N + novo('legendas/wascredcards-'))); mpt = next(k for k, v in cards.items() if v[0] == 'T:mpt'); rp = next(k for k, v in cards.items() if v[0] == 'Igor Bely / Rota Polar / WAS')
    def abre(l, corpo_, scripts, cam='/world/world-by-land'):
        pg = nav.new_page(viewport={'width': 1200, 'height': 900}); erros = []; pg.on('pageerror', lambda e: erros.append(str(e))); pe = '' if l == 'pt' else '/' + l
        def rota(r):
            u = r.request.url
            if u.startswith('https://exemplo.test'): return r.fulfill(body=f'<html lang="{l}"><meta charset=utf-8><body>{corpo_}' + ''.join(f'<script src="{W}{s}"></script>' for s in scripts), content_type='text/html')
            if '/i18n/legendas/world_polar-route-2.json' in u: return r.fulfill(path=IN + 'world_polar-route-2.json', headers={'access-control-allow-origin': '*'})
            if '/i18n/legendas/' in u: return r.fulfill(body=json.dumps(LEG), content_type='application/json', headers={'access-control-allow-origin': '*'})
            if u.startswith(W):
                f = u[len(W):].split('?')[0]
                for b in (N, V):
                    if os.path.isfile(b + f): return r.fulfill(path=b + f, headers={'access-control-allow-origin': '*'})
            return r.fulfill(status=404, body='')
        pg.route('**/*', rota); pg.goto('https://exemplo.test' + pe + cam); pg.wait_for_timeout(1800); return pg, erros
    for l, j in JUN.items():
        roy = f'Roy Rudnick {j} Michelle Weiss / Mundo por Terra / WAS'
        # legendas e cartões
        caps = ''.join(f'<figure><img><figcaption>{x}</figcaption></figure>' for x in (R16, R16.replace(' / Rota', ' / WAS / Rota'), R16.replace('Polar.', 'Polar / WAS.'), RM, RM.replace('Terra,', 'Terra / WAS,')))
        pg, er = abre(l, caps + ''.join(f'<div><img class="ds-card-img" src="https://x.test/{k}_a.jpg"></div>' for k in (mpt, rp)), [novo('legendas/waslegendas-')])
        c = [re.sub(r'\s+', ' ', x) for x in pg.evaluate("[...document.querySelectorAll('figcaption')].map(e=>e.textContent)")]; k = pg.evaluate("[...document.querySelectorAll('.ds-card-cred')].map(e=>e.textContent)")
        assert roy in k[0] and 'Igor Bely / Rota Polar / WAS' in k[1] and not er, (l, k, er)
        if l in ('en', 'es'): assert all(re.search('Test|prueba|Prueba', x) for x in c) and 'WAS' not in c[0] and c[1].endswith('Igor Bely / Rota Polar / WAS.') and c[2] == c[1] and 'WAS' not in c[3] and roy in c[4], (l, c)
        elif l == 'pt': assert c[4] == RM.replace('Terra,', 'Terra / WAS,')
        pg.close()
        # Rota Polar de verdade: as 17 legendas em português (a de hoje, a nova e a antiga, sem WAS) viram as da língua, com o crédito certo
        P17 = [v['textos']['pt'] for v in json.load(open(AQ + '/paginas-estaticas.json'))['paginas'][0]['nos']]; tres = [y for x in P17 for y in (x['atual'], x['novo'], x['novo'].replace(' / WAS', ''))]
        for cam in ('/world/polar-route', '/mundo-was/rota-polar'):
            pg, er = abre(l, ''.join(f'<figure><img><figcaption>{x}</figcaption></figure>' for x in tres), [novo('legendas/waslegendas-')], cam); c = [re.sub(r'\s+', ' ', x) for x in pg.evaluate("[...document.querySelectorAll('figcaption')].map(e=>e.textContent)")]; assert not er and len(c) == 51
            if l in ('en', 'es'):
                for n_, x in enumerate(c): assert re.search('Photo: ' if l == 'en' else ' Foto: ', x) and x != tres[n_] and x.endswith(' / Rota Polar / WAS.' if n_ % 3 < 2 or 'Igor' in x else ' / Rota Polar.'), (l, cam, n_, x)
            pg.close()
        # mosaicos dos livros (completo e o da home)
        for sc in (novo('livros/wasmosaicolivros-'), 'livros/wasmosaicolivros-1.2.5.js'):
            d = json.loads(ler(N + ('livros/wasmos6-2.json' if '1.2.5.' in sc else novo('livros/wasmos')))); liv = [g for g, m in list(d['M'].items()) if 'Michelle Weiss' in json.dumps(m, ensure_ascii=False)] + [g for g, b in d['B'].items() if any('Michelle Weiss' in str(d['F'][i][1]) for i in b)][:3]
            pg, er = abre(l, ''.join(f'<a data-livro="{g}"><img class="dw-card-img"><h3>{g}</h3></a>' for g in liv), [sc]); k = pg.evaluate("[...document.querySelectorAll('.was-mos-cred')].map(e=>e.textContent)")
            assert len(k) == len(liv) and all(roy in x for x in k) and not er, (l, sc, k, er); pg.close()
        # mosaico da home: todas as fotos com o texto que a função mostra
        s = corpo(ler(N + novo('site/wasmosaico-'))); q = len(re.findall('Michelle Weiss / Mundo por Terra / WAS"', s)); assert q == 11
        achou = 0
        for _ in range(6):
            pg, er = abre(l, '<div id="faixa-galeria"><div class="home-section-galeria"><div class="home-galeria-masterdiv"></div></div></div>', [novo('site/wasmosaico-')]); k = pg.evaluate("[...document.querySelectorAll('.wmh-c')].map(e=>e.textContent)"); assert k and not er; assert all(roy in x for x in k if 'Rudnick' in x) and not any(QUALQUER.search(x) for x in k), k; achou += any('Rudnick' in x for x in k); pg.close()
        # linha do tempo: a função de crédito, com os dados verdadeiros
        lt = ler(N + novo('linha-do-tempo/linha-do-tempo-')); fn = re.search(r'function credito\(D\)\{.*?\n', lt)[0]
        r = subprocess.run(['node', '-e', f"const D=JSON.parse(require('fs').readFileSync('{V}linha-do-tempo/linha-do-tempo-detalhes.json')).det;const L={list(JUN).index(l)};{fn};const a=JSON.stringify(D).length;credito(D);console.log(JSON.stringify(Object.keys(D).filter(k=>/Michelle Weiss/.test(D[k].cr||'')).map(k=>D[k].cr)))"], capture_output=True, text=True)
        k = json.loads(r.stdout); assert len(k) == 2 and all(x.startswith(roy + ', ') for x in k), (l, k, r.stderr)
        r = subprocess.run(['node', '-e', f"const L={list(JUN).index(l)};{fn};const D={{a:{{cr:'Igor Bely / Rota Polar'}},b:{{cr:'Alexandre Socci / Rota Polar'}}}};credito(D);console.log(D.a.cr+'|'+D.b.cr)"], capture_output=True, text=True); assert r.stdout.strip() == 'Igor Bely / Rota Polar / WAS|Alexandre Socci / Rota Polar', r.stdout + r.stderr
        print('ok', l, '| Rota Polar (17 legendas, 2 endereços), legendas, cartões, livros, home (Roy e Michelle sorteados em', achou, 'de 6), linha do tempo')
    # infográficos: troca certa, tamanho certo
    s = ler(N + novo('infograficos/infograficos-')); C = 'https://cdn.prod.website-files.com/x/'
    for l in JUN:
        for w in (390, 1280):
            pg = nav.new_page(viewport={'width': w, 'height': 900}); falta = []
            def rota(r):
                u = r.request.url; f = u[len(W):]
                if u.startswith(W): 
                    b = N if os.path.isfile(N + f) else V
                    if not os.path.isfile(b + f): falta.append(f); return r.fulfill(status=404, body='')
                    return r.fulfill(path=b + f, content_type='image/webp')
                return r.fulfill(body='<html><meta charset=utf-8><meta name=viewport content="width=device-width"><body>' + ''.join(f'<img id="{i}" src="{C}x_{i}-pt.webp">' for i in ('rp2-numeros', 'rp2-diario', 'rp2-igloo', 'rp2-barcos', 'rp2-quatro')) + f'<picture><source media="(max-width:600px)" srcset="{C}x_mpt2m-numeros-pt.webp"><img id="mpt" src="{C}x_mpt2-numeros-pt.webp"></picture><script>{s}</script>', content_type='text/html') if 'exemplo' in u else r.fulfill(status=404, body='')
            pg.route('**/*', rota); pg.goto('https://exemplo.test/' + ('' if l == 'pt' else l + '/') + 'world/x'); pg.wait_for_timeout(700)
            k = pg.evaluate("[...document.images].map(i=>[i.id,i.currentSrc.split('/').pop(),i.naturalWidth/i.naturalHeight,+i.getAttribute('width')/+i.getAttribute('height')])")
            assert not falta and all((('-2-' in x[1]) == (x[0] != 'rp2-barcos')) and '-' + l + '-' in x[1] for x in k) and all(abs(x[2] - x[3]) < .003 for x in k if x[0] != 'mpt'), (l, w, k, falta); pg.close()
    print('ok infográficos: 4 línguas, celular e computador'); nav.close()
