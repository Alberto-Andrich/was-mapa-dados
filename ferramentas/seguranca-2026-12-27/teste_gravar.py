"""Roda o gravar.py verdadeiro (teste e gravar) e o confere_trava.py contra um CMS de mentira na memória, montado com o estado. Nada sai para a rede. Uso: python3 -B teste_gravar.py"""
import glob, io, json, os, re, runpy, subprocess, sys, tempfile, time, urllib.request
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path[:0] = [A, R + '/ferramentas/cms']
from estado import LOC; from monta import FILAS
E = json.load(open('/tmp/w/estado.json')); CMS = {(E[s]['id'], LOC[l]): dict(E[s]['l'][l]['fd']) for s in E for l in LOC}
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
def roda(nome, modo, trava=True):
    sys.argv = ['gravar.py', f'{R}/ferramentas/cms/fila/{nome}.json', modo]; so, sys.stdout = sys.stdout, io.StringIO()
    try: runpy.run_path(R + '/ferramentas/cms/gravar.py', run_name='__main__'); r = 'ok'
    except SystemExit as x: r = str(x)
    finally: t, sys.stdout = sys.stdout.getvalue(), so
    b = sorted(glob.glob(f'{D}/backup-webflow/cms-gravar/{nome}-[0-9][0-9][0-9][0-9].json.gz'))[-1]
    v = subprocess.run([sys.executable, '-B', R + '/ferramentas/uma-foto/confere_trava.py', sys.argv[1], b], capture_output=True, text=True).stdout.strip() if trava and modo == 'teste' else ''
    print(nome, modo, r[:300], v[:200], 'DIFERENTES:' + str(t.count('DIFERENTE')))
for f in FILAS: roda(f, 'teste'); roda(f, 'gravar')
print('--- desfazer a A-1 e gravar de novo:'); X = json.dumps(E['murmansk']['l']['pt']['fd'], sort_keys=True)
subprocess.run([sys.executable, '-B', A + '/desfaz.py', 'seguranca-A-1'], check=True); roda('seguranca-A-1-DESFAZER', 'teste'); roda('seguranca-A-1-DESFAZER', 'gravar')
print('murmansk voltou igual:', json.dumps(CMS[E['murmansk']['id'], LOC['pt']], sort_keys=True) == X); os.remove(f'{R}/ferramentas/cms/fila/seguranca-A-1-DESFAZER.json'); roda('seguranca-A-1', 'teste'); roda('seguranca-A-1', 'gravar')
print('--- depois, em 30/12:'); [roda(f, m, False) for f in ('kgari-2026-12-30', 'kgari-campos-2026-12-30') for m in ('teste', 'gravar')]
k = CMS[E['kgari']['id'], LOC['pt']]['corpo']; print('K\'gari com as duas:', 'fire.qld.gov.au' in k, '23 de janeiro' in k, '23 e 29 de dezembro' not in k)
print('--- gravar de novo tem de ser recusado:'); roda('seguranca-A-1', 'gravar')
