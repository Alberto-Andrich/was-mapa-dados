"""Simulação, sem rede: roda o gravar.py VERDADEIRO (teste e gravar) e o confere_trava.py contra um CMS de mentira feito de base.json. Não prova o texto que está no CMS hoje.
Uso: python3 -B testes.py [NN ...]"""
import copy, glob, gzip, html, io, json, os, re, runpy, subprocess, sys, tempfile, time, urllib.request
sys.dont_write_bytecode = True
from html.parser import HTMLParser
from base import A, R, LS, LOC, LING
sys.path.insert(0, R + '/ferramentas/cms'); time.sleep = lambda s: None
b = json.load(open(A + '/base.json')); P = R + '/ferramentas/cms/fila/avisos-lugar-certo-'
N = sys.argv[1:] or sorted(re.search(r'-(\d\d)\.json', f)[1] for f in glob.glob(P + '*.json'))
CMS = {(x['id'], LOC[l]): {'slug': g, 'corpo': y['corpo'], 'atualizado-em': y['at']} for g, x in b.items() for l, y in x['l'].items()}
class Resp(io.BytesIO):
    def __enter__(s): return s
    def __exit__(s, *a): pass
def falso(q, timeout=0):
    if q.method == 'GET':
        m = re.search(r'/items/(\w+)\?cmsLocaleId=(\w+)', q.full_url); return Resp(json.dumps({'id': m[1], 'fieldData': CMS[m[1], m[2]], 'isDraft': False}).encode())
    d = json.loads(q.data)
    for i in d['items']: CMS[i['id'], i['cmsLocaleId']].update(i['fieldData'])
    return Resp(json.dumps(d).encode())
urllib.request.urlopen = falso; os.environ['WEBFLOW_TOKEN_CMS'] = 'teste-sem-rede'
def trava(f, itens, muda=''):
    with tempfile.NamedTemporaryFile(suffix='.json.gz') as t:
        with gzip.open(t.name, 'wt', encoding='utf-8') as g: json.dump([{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'fieldData': dict(CMS[i['id'], i['cmsLocaleId']], corpo=CMS[i['id'], i['cmsLocaleId']]['corpo'] + muda)} for i in itens], g, ensure_ascii=False)
        return subprocess.run([sys.executable, '-B', R + '/ferramentas/uma-foto/confere_trava.py', f, t.name], capture_output=True, text=True).returncode == 0
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'path', 'circle', 'rect', 'line', 'polygon', 'use', 'polyline', 'ellipse', 'stop', 'image'}
class H(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.p = []; s.e = []
    def handle_starttag(s, t, a): s.p += [t] if t not in VOID else []
    def handle_endtag(s, t):
        if t not in VOID: s.p.pop() if s.p and s.p[-1] == t else s.e.append(t)
def erros(c): q = H(); q.feed(c); return q.p, q.e
def novo(i): return ' '.join(t['depois'][len(os.path.commonprefix([t['antes'], t['depois']])):] for t in i['trocas'])
ruim = []; tot = 0; vistos = {}
tmp = tempfile.mkdtemp(); os.chdir(tmp)
for n in N:
    f = P + n + '.json'; d = json.load(open(f)); its = d['itens']; antes = copy.deepcopy(CMS)
    assert len(its) <= 40 and trava(f, its) and not trava(f, its, ' '), n
    for modo in ('teste', 'gravar'):
        sys.argv = ['gravar.py', f, modo]; o = io.StringIO(); so, sys.stdout = sys.stdout, o
        try: runpy.run_path(R + '/ferramentas/cms/gravar.py', run_name='__main__')
        finally: sys.stdout = so
        if modo == 'teste': assert CMS == antes
    assert o.getvalue().count('igual') == len(its) and 'DIFERENTE' not in o.getvalue(); assert not trava(f, its), 'segunda gravação devia ser recusada'
    assert {k for k in CMS if CMS[k] != antes[k]} == {(i['id'], i['cmsLocaleId']) for i in its}
    est = {}
    for i in its:
        k = i['id'], i['cmsLocaleId']; w = i['slug'], i['lingua']; c0, c1 = antes[k]['corpo'], CMS[k]['corpo']; tot += 1
        assert w not in vistos, w; vistos[w] = n
        if erros(c0) != erros(c1): ruim.append((w, 'html', erros(c1)))
        x = novo(i); t = html.unescape(re.sub(r'<[^>]+>', ' ', x))
        if re.search('[—–]', t): ruim.append((w, 'travessão'))
        if "'" in t: ruim.append((w, 'apóstrofo reto', re.findall(".{9}'.{5}", t)))
        if re.search(r'[\w.]+@\w', x) or '  ' in x.replace('  <', ' <') and re.search(r'\w  \w', x): ruim.append((w, 'e-mail ou espaço duplo'))
        if len(c1) > 60000: ruim.append((w, 'grande', len(c1)))
        for a in re.findall(r'href=["\']#([^"\']+)', x):
            if not re.search(rf'id=["\']{a}["\']', c1): ruim.append((w, 'âncora', a))
        for j in re.findall(r"ld\+json['\"]>(.*?)</script>", c1, flags=re.S): json.loads(j)
        nums = sorted(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\s](?=\d{3}\b)', '', t))); est.setdefault(w[0], {})[w[1]] = (re.findall(r'<([a-z0-9]+)', x), nums, len(t))
    for g, e in est.items():
        if len(e) != 4: ruim.append((g, 'faltam línguas'))
        for l in e:
            if e[l][0] != e['pt'][0]: ruim.append((g, l, 'estrutura diferente do pt'))
            if e[l][1] != e['pt'][1]: print('números diferentes (olhar):', g, l, set(e[l][1]) ^ set(e['pt'][1]))
    print(n, len(its), 'itens: teste, gravação, trava aceita o texto igual, recusa o mudado e a segunda vez')
print('FALHAS', ruim) if ruim else print('TUDO CERTO', tot, 'itens,', tot // 4, 'guias')
