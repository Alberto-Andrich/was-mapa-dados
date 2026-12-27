"""Confere v1-novos/ e i18n-novos/: sintaxe, diferença com a versão que sai e a tela nas 4 línguas (navegador local, nada sai para a rede). Uso: python3 -B testes_v1.py"""
import html, json, os, re, subprocess
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../..') + '/'; H = 'https://was-mapa-dados.albertoandrich.workers.dev/'
ler = lambda p: open(p, encoding='utf8').read(); TAB = json.load(open(AQ + '/versoes.json')); LS = ['pt', 'en', 'es', 'fr']
def local(c):  # endereço do Worker -> arquivo novo, ou o que já está no repositório
    for p in (f'{AQ}/' + c.replace('v1/', 'v1-novos/', 1).replace('i18n/', 'i18n-novos/', 1), RZ + c):
        if os.path.isfile(p): return p
for t in TAB:
    if '/mapa-aventura/' in t['novo'] and t['novo'].endswith('.json') or t['novo'].endswith('.svg'): continue  # teste-mapa.js
    a, b = ler(RZ + t['sai']), ler(local(t['novo'])); assert not os.path.exists(RZ + t['novo']) or ler(RZ + t['novo']) == b
    if t['novo'].endswith('.json'):
        json.loads(b); assert re.sub(r'(Alexandre Socci / (?:Rota Polar|Green Pixel)) / WAS', r'\1', b) == re.sub(r'(Alexandre Socci / (?:Rota Polar|Green Pixel)) / WAS', r'\1', a) and a != b
        assert not re.search(r'/ ?WAS ?/|Alexandre Socci / (?:Rota Polar|Green Pixel)(?! / WAS)|(?:Igor Bely / Rota Polar|Michelle Weiss / Mundo por Terra)(?! / WAS)', b), t['novo']
    else:
        r = subprocess.run(['node', '--check', local(t['novo'])], capture_output=True, text=True); assert r.returncode == 0, r.stderr
        for u in set(re.findall(re.escape(H) + r'(v1/[\w./-]+\.(?:json|js))', re.sub(r'/\*.*?\*/', '', b, flags=re.S))): assert u.startswith('v1/cms/') or local(u), u
for u in re.findall(r"'(world_[\w-]+-\d)'", ler(local('v1/legendas/waslegendas-1.0.28.js'))): assert local(f'i18n/legendas/{u}.json'), u
print('ok sintaxe, diferença, endereços e WAS por último nos 3 arquivos de dados')

n = lambda s: re.sub(r'\s+', ' ', html.unescape(s).replace('\u202f', ' ')).strip(); limpo = lambda h: n(re.sub('<[^>]*>', '', h))
fr = lambda s: re.sub(r'\s*([:;?!»])', r'\1', s)  # o espaço fino do francês entra depois; não é o que se testa
W = json.load(open(RZ + 'backup-webflow/rodada-16-2026-12-26/world-by-land-legendas.json')); P = json.load(open(AQ + '/../credito-was-ultimo-2026-12-26/paginas-estaticas.json'))['paginas']
LEG = ['v1/legendas/waslegendas-1.0.28.js']; VEL = ['v1/legendas/waslegendas-1.0.27.js']
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    def abre(l, corpo, scripts, cam, espera=1200):
        pg = nav.new_page(viewport={'width': 1200, 'height': 900}); er = []; pg.on('pageerror', lambda e: er.append(str(e)))
        def rota(r):
            u = r.request.url
            if u.startswith('https://exemplo.test'): return r.fulfill(body=f'<!doctype html><html lang="{l}"><meta charset=utf-8><body>{corpo}' + ''.join(f'<script src="{H}{s}"></script>' for s in scripts), content_type='text/html')
            f = local(u[len(H):].split('?')[0]) if u.startswith(H) else None
            return r.fulfill(path=f, headers={'access-control-allow-origin': '*'}) if f else r.fulfill(status=404, body='')
        pg.route('**/*', rota); pg.goto('https://exemplo.test' + ('' if l == 'pt' else '/' + l) + cam); pg.wait_for_timeout(espera); return pg, er
    txts = lambda pg, s: [n(x) for x in pg.evaluate("s=>[...document.querySelectorAll(s)].map(e=>e.textContent)", s)]
    igual = lambda a, b: [(x, y) for x, y in zip(a, b) if fr(x) != fr(y)] + ([] if len(a) == len(b) else ['tamanho'])
    tot = 0
    for l in LS:
        # 1. os textos que estão hoje no Webflow: 49 + 17 + 1
        ks = list(W['antes'][l]); q = [limpo(W['depois'][l][k]) for k in ks]
        pg, er = abre(l, ''.join(f'<figure><img>{W["antes"][l][k]}</figure>' for k in ks), LEG, '/world/world-by-land'); r = igual(txts(pg, '.dw-cap'), q); assert not r and not er and len(q) == 49, (l, r[:2], er); tot += len(q); pg.close()
        nos = [x['textos'][l] for x in P[0]['nos']]; q = [limpo(x['html_novo']) for x in nos]
        for molde, sel in (('<div><img>%s</div>', '.dw-cap-txt'), ('<figure><img><figcaption>%s</figcaption></figure>', 'figcaption')):
            for cam in ('/world/polar-route', '/mundo-was/rota-polar'):
                pg, er = abre(l, ''.join(molde % x['html_atual'] for x in nos), LEG, cam); r = igual(txts(pg, sel), q); assert not r and not er and len(q) == 17, (l, r[:2], er); pg.close()
        tot += 17
        x = P[1]['nos'][0]['textos'][l]; pg, er = abre(l, x['html_atual'], LEG, '/'); r = igual(txts(pg, '.capa-cred'), [limpo(x['html_novo'])]); assert not r and not er, r; tot += 1; pg.close()
        # 2. já certo no Webflow: nada muda e nada duplica
        pg, er = abre(l, ''.join(W['depois'][l].values()) + ''.join(x['html_novo'] for x in nos), LEG, '/world/x'); r = igual(txts(pg, '.dw-cap,.dw-cap-txt'), [limpo(v) for v in W['depois'][l].values()] + q); assert not r, r[:2]; pg.close()
        # 3. português como chave da tradução (en e es): sem WAS, WAS no meio e WAS no fim dão a legenda da língua, com a WAS no fim
        if l in ('en', 'es'):
            def tres(v): b = v.replace(' / WAS', ''); return [b, re.sub(r' / (Rota Polar|Mundo por Terra)', r' / WAS / \1', b), re.sub(r' / (Rota Polar|Mundo por Terra)', r' / \1 / WAS', b)]
            for cam, pts in (('/world/polar-route', [limpo(x['textos']['pt']['html_novo']) for x in P[0]['nos']]), ('/world/world-by-land', [limpo(W['depois']['pt'][k]) for k in ks])):
                pg, er = abre(l, ''.join(f'<figure><img><figcaption>{html.escape(y)}</figcaption></figure>' for x in pts for y in tres(x)), LEG, cam, 2800); got = txts(pg, 'figcaption'); assert not er
                pg0, _ = abre(l, ''.join(f'<figure><img><figcaption>{html.escape(tres(x)[0])}</figcaption></figure>' for x in pts), VEL, cam, 2800); tem = [g != tres(x)[0] for g, x in zip(txts(pg0, 'figcaption'), pts)]; pg0.close()  # o que a 1.0.27 já traduzia
                assert sum(tem) == (17 if 'polar' in cam else 48), sum(tem)  # a legenda da foto de abertura de World by Land nunca esteve no dicionário
                for i, g in enumerate(got): assert (re.sub(' / WAS', '', g) != tres(pts[i // 3])[0]) == tem[i // 3] and g.count('/ WAS') == 1 and re.search(r'(Rota Polar|Mundo por Terra) / WAS(\.$|, us)', g), (l, cam, g)
                ig = sum(got[i * 3] == got[i * 3 + 1] == got[i * 3 + 2] for i in range(len(pts))); assert ig == len(pts); print('  ', l, cam, 'tradução pela chave em português:', sum(tem), 'legendas x 3 formas do crédito'); pg.close()
        # 4. o que não pode mudar, o que entra depois e laço infinito
        fixo = ['<p id=a>Foto: Igor Bely / WAS / Rota Polar.</p>', '<h2 id=b>Igor Bely / Rota Polar</h2>', '<p class="dw-cap" id=c>Ver <a href=#>Igor Bely / Rota Polar</a> e a Rota Polar de 2022.</p>', '<p class="dw-cap" id=d>Foto: Fulano / WAS / CC BY 4.0.</p>', '<p class="dw-cap" id=e>Foto: Fulano / WAS. A expedição Rota Polar / Mundo por Terra.</p>', '<p class="av2-foto-cap" id=f>Foto: Alexandre Socci / WAS / Green Pixel.</p>', '<p class="dw-cap" id=g>Fotos (Fulano / WAS / Projeto Novo, 2020).</p>', '<p class="dw-cap" id=h>Igor Bely / WAS / Rota Polar / WAS.</p>']
        pg, er = abre(l, ''.join(fixo) + '<div id=z></div>', LEG, '/world/x'); g = [n(x) for x in pg.evaluate("[...'abcdefgh'].map(i=>document.getElementById(i).textContent)")]; o = [limpo(x) for x in fixo]
        assert g[:5] == o[:5] and g[5] == 'Foto: Alexandre Socci / Green Pixel / WAS.' and g[6] == o[6] and g[7] == 'Igor Bely / Rota Polar / WAS.' and not er, g
        pg.evaluate("""()=>{window.M=0;new MutationObserver(m=>M+=m.length).observe(document.body,{childList:true,subtree:true,characterData:true});
          z.innerHTML='<div><figure><img><p class="av2-galeria-cap">Foto: Igor Bely / WAS / Rota Polar.</p></figure></div>';var s=document.createElement('span');s.className='ge-cred';z.appendChild(s);s.textContent='Foto: Alexandre Socci / Rota Polar.';document.getElementById('h').firstChild.nodeValue='Foto: Igor Bely / Rota Polar.'}""")
        pg.wait_for_timeout(700); m1 = pg.evaluate('M'); g = txts(pg, '.av2-galeria-cap,.ge-cred,#h'); assert sorted(g) == sorted(['Foto: Igor Bely / Rota Polar / WAS.', 'Foto: Alexandre Socci / Rota Polar / WAS.', 'Foto: Igor Bely / Rota Polar / WAS.']), g
        pg.wait_for_timeout(5000); m2 = pg.evaluate('M'); assert (m2 == m1 or l == 'fr') and m2 - m1 < 20 and not er, (l, m1, m2)  # em fr o espaço fino entra 3,5 s depois da carga
        pg.wait_for_timeout(2500); assert pg.evaluate('M') == m2, 'não para de mexer'; pg.close()
        # 5. cartão Green Pixel e livros da home
        pg, er = abre(l, '<div><img class="ds-card-img" src="https://x.test/5ce5afd2d716611918a413e7_a.jpg"></div>', LEG, '/world/x'); g = txts(pg, '.ds-card-cred'); assert g and g[0].endswith('Alexandre Socci / Green Pixel / WAS.') and not er, g; pg.close()
        d = json.load(open(local('v1/livros/wasmos6-3.json'))); liv = [k for k, m in d['M'].items() if 'Socci' in json.dumps(m)] + [k for k, b in d['B'].items() if k not in d['M'] and any('Socci' in str(d['F'][i][1]) for i in b)]; assert liv
        pg, er = abre(l, ''.join(f'<a data-livro="{html.escape(k)}"><img class="dw-card-img"><h3>x</h3></a>' for k in liv), ['v1/livros/wasmosaicolivros-1.2.6.js'], '/'); g = txts(pg, '.was-mos-cred'); assert len(g) == len(liv) and all('Alexandre Socci / Rota Polar / WAS' in x for x in g) and not er, (l, g, er); pg.close()
        print('ok', l, '|', len(liv), 'livro(s) da home com o Socci')
    # a página inteira também nas versões de antes, para provar que o teste pega o erro
    pg, er = abre('pt', ''.join(W['antes']['pt'].values()), VEL, '/world/world-by-land'); assert len(igual(txts(pg, '.dw-cap'), [limpo(v) for v in W['depois']['pt'].values()])) == 49; pg.close()
    print('TUDO CERTO:', tot, 'textos do Webflow (67 x 4) iguais ao "depois"; com a 1.0.27 os 49 de World by Land falham, como devia'); nav.close()
