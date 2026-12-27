"""Roda o gravar.py verdadeiro e o confere_trava.py contra um CMS de mentira na memória. Nada sai para a rede. Uso: python3 -B teste_gravar.py"""
import copy, glob, gzip, io, json, os, re, runpy, subprocess, sys, tempfile, time, urllib.request
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path[:0] = [A, R + '/ferramentas/cms']; sys.dont_write_bytecode = True
import monta as M
V = json.load(gzip.open(M.S + '/antes-completo.json.gz')); C = json.load(open(A + '/campos-de-hoje.json')); q1 = json.load(open(R + '/ferramentas/cms/fila/seguranca-A-1.json')); CMS = {}
for i in q1['itens']: a = V[i['slug']]['l'][i['lingua']]; CMS[i['id'], i['cmsLocaleId']] = {**(C.get(i['slug'], {}).get(i['lingua']) or {}), **{k: v for k, v in a.items() if k not in ('cmsLocaleId', 'base', 'lida')}}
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
    sys.argv = ['gravar.py', f'{R}/ferramentas/cms/fila/{nome}.json', modo]; so, sys.stdout = sys.stdout, io.StringIO()
    try: runpy.run_path(R + '/ferramentas/cms/gravar.py', run_name='__main__'); r = 'ok'
    except SystemExit as x: r = str(x)
    finally: t, sys.stdout = sys.stdout.getvalue(), so
    b = sorted(glob.glob(f'{D}/backup-webflow/cms-gravar/{nome}-[0-9][0-9][0-9][0-9].json.gz'))[-1]
    v = subprocess.run([sys.executable, '-B', R + '/ferramentas/uma-foto/confere_trava.py', sys.argv[1], b], capture_output=True, text=True).stdout.strip() if modo == 'teste' else ''
    print(nome, modo, '|', r[:110], '|', v[:90].replace('\n', ' '), '| diferentes:', t.count('DIFERENTE'))
S = list(M.T.P); F, _ = M.monta(); N = F.pop('_novo')
print('--- fora de ordem, sem a A-1: tem de ser recusado'); X = copy.deepcopy(CMS); roda('artico-russo-murmansk', 'teste'); roda('artico-russo-murmansk', 'gravar'); print('CMS intacto:', X == CMS)
print('--- a A-1 e depois as quatro'); roda('seguranca-A-1', 'teste'); roda('seguranca-A-1', 'gravar'); D1 = copy.deepcopy(CMS)
for s in S: roda('artico-russo-' + s, 'teste'); roda('artico-russo-' + s, 'gravar')
print('CMS igual ao texto montado:', all(CMS[i['id'], i['cmsLocaleId']]['corpo'] == N[s, i['lingua']] for s in S for i in F[s]['itens']), '| outras páginas intactas:', all(CMS[k] == D1[k] for k in CMS if k[0] not in {i['id'] for s in S for i in F[s]['itens']}))
print('--- gravar de novo: recusado'); roda('artico-russo-murmansk', 'gravar')
print('--- desfazer'); subprocess.run([sys.executable, '-B', A + '/desfaz.py', *S], check=True)
for s in S: roda(f'artico-russo-{s}-DESFAZER', 'teste'); roda(f'artico-russo-{s}-DESFAZER', 'gravar'); os.remove(f'{R}/ferramentas/cms/fila/artico-russo-{s}-DESFAZER.json')
print('CMS voltou ao da A-1:', CMS == D1)
