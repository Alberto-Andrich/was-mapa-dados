"""Testa a pasta gerada por esconder.py. Uso, na raiz: MF=/tmp/mf python3 -B ferramentas/perfis-lancamento-2026-12-26/testes/teste.py [pasta]"""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..'))
from base import *
P = os.path.abspath(sys.argv[1]) + '/' if len(sys.argv) > 1 else AQ
bom = [0]; ruim = []
def ok(n, c, x=''): bom.__setitem__(0, bom[0] + 1) if c else ruim.append((n, str(x)[:200]))
FORA = dict(re.findall(r"'((?:aventureiros-e-exploradores|explorers)/[^']+)': '([^']+)'", re.search(r'const PERFIS_FORA[\s\S]*?\}\)\);', open(P + 'porteiro-novo.js').read())[0]))
AVS = {k.split('/')[1] for k in FORA if k.startswith('avent')}
V = {v['novo']: v for v in json.load(open(P + 'versoes.json'))}
import base64, hashlib
for n, v in V.items():
    b = open(P + 'v1-novos/' + n[3:], 'rb').read(); ok('sha ' + n, 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode() == v['sha384']); ok('não existe ainda em v1 ' + n, not os.path.exists(R + n))
    if n.endswith('.js'): ok('sintaxe ' + n, subprocess.run(['node', '--check', P + 'v1-novos/' + n[3:]], capture_output=True).returncode == 0)
# filas opcionais: cada trecho aparece uma vez, some só o cartão
import glob
nf = 0
for f in glob.glob(P + 'fila-cartoes-*.json'):
    for it in json.load(open(f))['itens']:
        l = comum.LING[it['cmsLocaleId']]; c = c0 = A[it['id'], l]['corpo']; nf += 1
        for t in it['trocas']: ok('uma vez', c.count(t['antes']) == 1); c = c.replace(t['antes'], t['depois'])
        ok('sem link', not any(re.search('/' + k + r"['\"/?#]", re.sub(r'<script[\s\S]*?</script>', '', c)) for k in FORA if 'aventureiros' not in FORA[k])); ok('divs fechadas', c.count('<div') - c.count('</div') == c0.count('<div') - c0.count('</div'))
# corpos reais que têm link para eles, entregues ao porteiro novo
CORPOS = {}
CAM = {AV: 'aventureiros-e-exploradores', EXP: 'explorers', comum.DEST: 'destinations', comum.HIS: 'historico-de-atividades'}
for (i, l), f in A.items():
    c = f.get('corpo')
    if isinstance(c, str) and COL.get(i) in CAM and SLUG.get(i) and any(re.search(r"href=['\"][^'\"]{0,50}/" + k + r"['\"]", c) for k in FORA): CORPOS[('' if l == 'pt' else '/' + l) + '/' + CAM[COL[i]] + '/' + SLUG[i]] = c
tmp = tempfile.mktemp('.json'); json.dump(CORPOS, open(tmp, 'w'))
r = subprocess.run(['node', AQ + 'testes/porteiro_teste.mjs', P, tmp], cwd=R, capture_output=True, text=True); print((r.stdout + r.stderr)[-1800:].strip()); ok('porteiro', r.returncode == 0); os.remove(tmp)
# "Continue a aventura" e guias de destino, num navegador, sem rede
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'
if V:
    from playwright.sync_api import sync_playwright
    cont = next((n for n in V if 'wascontinue' in n), None); dst = next((n for n in V if 'wasdestav-1' in n), None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = b.new_page(); atual = {}
        def rota(r):
            u = r.request.url.split('?')[0]
            if u.startswith(W + 'v1/'):
                n = u[len(W):]; f = P + 'v1-novos/' + n[3:]; f = f if os.path.exists(f) else R + n
                return r.fulfill(path=f, headers={'access-control-allow-origin': '*'}) if os.path.exists(f) else r.abort()
            return r.fulfill(body=atual['h'], content_type='text/html') if u.startswith('https://www.worldadv') else r.abort()
        pg.route('**/*', rota)
        if cont:
            S = json.load(open(P + 'v1-novos/' + next(n for n in V if 'wassugestoes' in n)[3:]))
            ok('dados sem eles', not AVS & (set(S['P']) | set(S['S']) | {x for ls in S['S'].values() for l in ls for x in l}))
            antes = json.load(open(R + 'v1/sugestoes/' + next(v['sai'] for n, v in V.items() if 'wassugestoes' in n)))
            ok('só mudou o que devia', all(S['P'][k] == antes['P'][k] for k in S['P'] if k in antes['P']) and S['R'] == antes['R'] and (bool(set(S['P']) - set(antes['P'])) or all(S['S'][k] == antes['S'][k] or AVS & {x for l in antes['S'][k] for x in l} for k in S['S'])))
            for l in S['S'].items(): ok('sem repetir ' + l[0], len({x for q in l[1] for x in q} | {l[0]}) == sum(map(len, l[1])) + 1, l)
            mud = [k for k in S['S'] if S['S'][k] != antes['S'].get(k)]; ncart = {}
            for k in mud:
                if not sum(map(len, S['S'][k])): continue
                for lg in LS if k == mud[0] else ['pt']:
                    atual['h'] = f'<body><div class="footer-masterdiv"></div><script src="{W}{cont}"></script></body>'
                    pg.goto('https://www.worldadventuresociety.org' + ('' if lg == 'pt' else '/' + lg) + ('/aventureiros-e-exploradores/' if S['P'][k][0] == 'a' else '/explorers/') + k)
                    pg.wait_for_selector('.was-ca-ex .dw-card'); hs = pg.eval_on_selector_all('.was-ca-ex a', 'x=>x.map(a=>a.getAttribute("href"))'); ncart[k] = len(hs)
                    ok('cartões ' + k, len(hs) == sum(map(len, S['S'][k])) and not any(h.split('/')[-1] in AVS for h in hs), hs)
            print('Continue a aventura, cartões por página:', ncart)
        if dst:
            js = open(P + 'v1-novos/' + dst[3:]).read(); M = json.loads(re.search(r'M=(\{.*?\});', js)[1]); M0 = json.loads(re.search(r'M=(\{.*?\});', open(R + 'v1/destinos/' + V[dst]['sai']).read())[1]); ok('guias sem eles', not AVS & {x for l in M.values() for x in l}); g = {}
            for k in [k for k in {**M0, **M} if M0.get(k) != M.get(k)]:
                atual['h'] = f'<body><div id="exploradores-que-passaram-por-aqui"><div class="w-dyn-list"><div class="w-dyn-empty">vazio</div></div></div><script src="{W}{dst}"></script></body>'
                pg.goto('https://www.worldadventuresociety.org/destinations/' + k); pg.wait_for_timeout(400); hs = pg.eval_on_selector_all('.was-dav a', 'x=>x.map(a=>a.getAttribute("href").split("/").pop())'); g[k] = hs; ok('guia ' + k, hs == M.get(k, [])[:4], hs)
            print('guias:', g)
        b.close()
print('certos', bom[0], '| falhas', len(ruim), ruim[:8], '| itens da fila opcional', nf); sys.exit(1 if ruim else 0)
