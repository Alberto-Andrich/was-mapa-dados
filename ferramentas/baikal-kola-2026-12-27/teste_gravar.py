"""Roda o gravar.py verdadeiro e o confere_trava.py contra um CMS de mentira na memória. Nada sai para a rede. Uso: python3 -B teste_gravar.py"""
import copy, glob, io, json, os, re, runpy, subprocess, sys, tempfile, time, urllib.request
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path[:0] = [A, R + '/ferramentas/cms']; sys.dont_write_bytecode = True
import monta as M
B = M.base(); CMS = {(M.G[s][0], M.LOC[l]): dict(B[s][l]) for s in M.G for l in M.LS}; INI = copy.deepcopy(CMS)
class Resp(io.BytesIO):
    def __enter__(s): return s
    def __exit__(s, *a): pass
def abre(q, timeout=0):
    m = re.search(r'/items/(\w+)\?cmsLocaleId=(\w+)', q.full_url)
    if q.method == 'GET': return Resp(json.dumps({'id': m[1], 'fieldData': CMS[m[1], m[2]], 'isDraft': False}).encode())
    assert q.method == 'PATCH' and q.full_url.endswith('/items'); its = json.loads(q.data)['items']
    for i in its: CMS[i['id'], i['cmsLocaleId']].update(i['fieldData'])
    return Resp(json.dumps({'items': its}).encode())
urllib.request.urlopen = abre; time.sleep = lambda s: None; os.environ['WEBFLOW_TOKEN_CMS'] = 'mentira'; D = tempfile.mkdtemp(); os.chdir(D)
def roda(nome, modo):
    sys.argv = ['gravar.py', f'{A}/fila/{nome}.json', modo]; so, sys.stdout = sys.stdout, io.StringIO()
    try: runpy.run_path(R + '/ferramentas/cms/gravar.py', run_name='__main__'); r = 'ok'
    except SystemExit as x: r = str(x)
    finally: t, sys.stdout = sys.stdout.getvalue(), so
    b = sorted(glob.glob(f'{D}/backup-webflow/cms-gravar/{nome}-[0-9][0-9][0-9][0-9].json.gz'))[-1]
    v = subprocess.run([sys.executable, '-B', R + '/ferramentas/uma-foto/confere_trava.py', sys.argv[1], b], capture_output=True, text=True).stdout.strip() if modo == 'teste' and 'ler' not in nome else ''
    print(nome, modo, '|', r[:110], '|', v[:90].replace('\n', ' '), '| diferentes:', t.count('DIFERENTE')); return b
N = M.monta()[2]; FILAS = ['baikal-sem-viagem', 'kola-sem-viagem']
print('--- leitura'); b = roda('baikal-kola-ler', 'teste'); print('CMS intacto:', CMS == INI); print(subprocess.run([sys.executable, '-B', A + '/monta.py', 'cms', b], capture_output=True, text=True).stdout.split('\n')[0])
print('--- gravar')
for f in FILAS: roda(f, 'teste'); roda(f, 'gravar')
print('CMS igual ao texto montado:', all(CMS[M.G[s][0], M.LOC[l]]['corpo'] == c for (s, l), c in N.items()))
print('--- gravar de novo: tem de ser recusado'); roda(FILAS[0], 'teste'); roda(FILAS[0], 'gravar')
print('--- desfazer'); subprocess.run([sys.executable, '-B', A + '/desfaz.py', *FILAS], check=True)
for f in FILAS: roda(f + '-DESFAZER', 'teste'); roda(f + '-DESFAZER', 'gravar'); os.remove(f'{A}/fila/{f}-DESFAZER.json')
print('CMS voltou ao de antes:', CMS == INI)
