"""Roda o gravar.py VERDADEIRO (teste e gravar) contra um CMS de mentira na memória, sem rede, e o confere_trava.py. Uso: python3 -B testes.py"""
import copy, glob, io, runpy, subprocess, tempfile, time, urllib.request
from comum import *
sys.path.insert(0, R + 'ferramentas/cms'); sys.dont_write_bytecode = True
time.sleep = lambda s: None
FILAS = sorted(os.path.basename(p)[:-5] for p in glob.glob(R + 'ferramentas/cms/fila/conteudo-solto-*.json'))
CMS = {(i, LOC[l]): copy.deepcopy(fd) for (s, l), (i, c, fd) in ATUAL.items()}
patches = []
class Resp(io.BytesIO):
    def __enter__(s): return s
    def __exit__(s, *a): pass
def falso(q, timeout=0):
    if q.method == 'GET':
        m = re.search(r'/items/(\w+)\?cmsLocaleId=(\w+)', q.full_url); return Resp(json.dumps({'id': m[1], 'fieldData': CMS[m[1], m[2]], 'isDraft': False}).encode())
    d = json.loads(q.data); patches.append(d)
    for i in d['items']: assert i['fieldData'], 'item sem campo'; CMS[i['id'], i['cmsLocaleId']].update(i['fieldData'])
    return Resp(json.dumps(d).encode())
urllib.request.urlopen = falso; os.environ['WEBFLOW_TOKEN_CMS'] = 'teste-sem-rede'
def trava(nome, est):
    d = fila(nome); bk = [{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'fieldData': est(i)} for i in d['itens']]
    with tempfile.NamedTemporaryFile(suffix='.json.gz') as t:
        with gzip.open(t.name, 'wt', encoding='utf-8') as g: json.dump(bk, g, ensure_ascii=False)
        r = subprocess.run([sys.executable, '-B', R + 'ferramentas/uma-foto/confere_trava.py', f'{R}ferramentas/cms/fila/{nome}.json', t.name], capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip()
tags = lambda v: re.findall(r'<(/?[a-z0-9]+)', v)
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    for n in FILAS:
        d = fila(n); antes = copy.deepcopy(CMS); ok, s = trava(n, lambda i: CMS[i['id'], i['cmsLocaleId']]); assert ok, (n, s)
        velho, s2 = trava(n, lambda i: ANTES[i['slug'], i['lingua']])
        for modo in ('teste', 'gravar'):
            sys.argv = ['gravar.py', f'{R}ferramentas/cms/fila/{n}.json', modo]; out = io.StringIO(); so, sys.stdout = sys.stdout, out
            try: runpy.run_path(R + 'ferramentas/cms/gravar.py', run_name='__main__')
            finally: sys.stdout = so
            if modo == 'teste': assert CMS == antes
        assert 'DIFERENTE' not in out.getvalue() and out.getvalue().count('igual') == len(d['itens']), out.getvalue()
        mudou = {k: [c for c in CMS[k] if CMS[k][c] != antes[k].get(c)] for k in CMS if CMS[k] != antes[k]}; assert set(mudou) == {(i['id'], i['cmsLocaleId']) for i in d['itens']}
        for k, cs in mudou.items():
            for c in cs:
                a, b = str(antes[k][c]), str(CMS[k][c]); novo = [x for x in re.split(r'(?<=>)|(?=<)', b) if x not in a]
                assert not re.search('[—–]', ' '.join(novo)), (n, k, c)
                t = tags(b); assert t.count('p') == t.count('/p') and t.count('li') == t.count('/li') and t.count('figure') == t.count('/figure') and t.count('div') == t.count('/div'), (n, c)
                for j in re.findall(r"ld\+json['\"]>(.*?)</script>", b, flags=re.S) + re.findall(r"data-mm='([^']*)'", b): json.loads(j)
                assert not any('  ' in x for x in novo) and not re.search(r'[\w.]+@[\w.]+', ''.join(novo))
        print('ok', n, '|', s, '| com o texto de antes da última gravação:', 'PODE GRAVAR (campo não mudou nela)' if velho else 'NÃO GRAVE', '| campos:', sorted({c for v in mudou.values() for c in v}))
        rep, _ = trava(n, lambda i: CMS[i['id'], i['cmsLocaleId']]); assert not rep, 'gravar duas vezes devia ser recusado'
    os.chdir(R)
print('fim', len(FILAS), 'filas;', sum(len(p['items']) for p in patches), 'itens gravados no CMS de mentira')
