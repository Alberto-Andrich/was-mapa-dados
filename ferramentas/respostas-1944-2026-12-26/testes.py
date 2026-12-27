"""Roda o gravar.py e o confere_trava.py DE VERDADE contra um CMS de mentira feito com o texto de hoje (comum.py). Nada sai para a rede. Uso: python3 -B testes.py
Não mostra dado pessoal."""
import contextlib, io, runpy, subprocess, tempfile, time, urllib.request
from comum import *
GRAVAR, TRAVA = R + 'ferramentas/cms/gravar.py', R + 'ferramentas/uma-foto/confere_trava.py'
FILAS = ['respostas-1944-reservada', 'respostas-1944-aconcagua-perfil', 'respostas-1944-aconcagua-galeria', 'respostas-1944-aconcagua-guia', 'respostas-1944-aconcagua-historia', 'respostas-1944-credito-socci']
SO_LER = 'respostas-1944-conferir-creditos-livros'
class Resp(io.BytesIO):
    def __enter__(s): return s
    def __exit__(s, *a): pass

def roda(nome, cms, modo):
    pasta, env = tempfile.mkdtemp(), []
    def abre_(q, timeout=0):
        m = re.search(r'/items/([^?]+)\?cmsLocaleId=(.+)', q.full_url)
        if q.get_method() == 'GET': return Resp(json.dumps({'id': m[1], 'isDraft': False, 'fieldData': cms[m[1], m[2]]}).encode())
        its = json.loads(q.data)['items']; env.extend(its)
        for i in its: cms[i['id'], i['cmsLocaleId']].update(i['fieldData'])
        return Resp(json.dumps({'items': its}).encode())
    velho = urllib.request.urlopen, time.sleep, time.strftime, sys.argv, os.getcwd(); saida, erro = io.StringIO(), None
    urllib.request.urlopen, time.sleep, time.strftime, sys.argv = abre_, lambda s: None, lambda f: '0000', [GRAVAR, FI + nome + '.json', modo]
    os.environ['WEBFLOW_TOKEN_CMS'] = 'de-mentira'; os.chdir(pasta)
    try:
        with contextlib.redirect_stdout(saida): runpy.run_path(GRAVAR, run_name='__main__')
    except SystemExit as e: erro = str(e)
    finally: urllib.request.urlopen, time.sleep, time.strftime, sys.argv = velho[:4]; os.chdir(velho[4])
    cop = f'{pasta}/backup-webflow/cms-gravar/{nome}-0000.json.gz'
    r = subprocess.run([sys.executable, '-B', TRAVA, FI + nome + '.json', cop], capture_output=True, text=True)
    return saida.getvalue(), erro, gzip.open(cop, 'rt', encoding='utf-8').read(), env, r.stdout.strip().split('\n')[0]

def mundo(): return {(i, LOC[l]): copy.deepcopy(dict(fd, slug=SLUG.get(i, 'x'))) for (i, l), fd in ATUAL.items() if l}
marcas = lambda v: re.findall('<[^>]*>', v)
if __name__ == '__main__':
    cms = mundo()
    for n in FILAS:
        f = json.load(open(FI + n + '.json')); alvo = {(i['id'], i['cmsLocaleId']) for i in f['itens']}
        assert len({i['id'] for i in f['itens']}) * 4 == len(alvo) == len(f['itens'])
        antes = copy.deepcopy(cms)
        s, e, cop, env, tr = roda(n, cms, 'teste'); assert e is None and not env and cms == antes and tr.startswith('PODE GRAVAR'), (n, e, tr)
        s, e, cop, env, tr = roda(n, cms, 'gravar'); assert e is None and s.count(' igual') == len(alvo) and 'DIFERENTE' not in s and len(env) == len(alvo), (n, e, s)
        for k in cms:
            for c in cms[k]:
                a, b = antes[k].get(c), cms[k][c]
                if a == b: continue
                assert k in alvo and marcas(a) == marcas(b) and b.count('—') + b.count('–') <= a.count('—') + a.count('–'), (n, c)
                for t in re.findall(r"ld\+json['\"]>(.*?)</script>", b, flags=re.S) + re.findall(r"data-mm='([^']*)'", b): json.loads(t)
        certo = copy.deepcopy(cms); s2, e2, cop2, env2, tr2 = roda(n, cms, 'gravar' if 'galeria' not in n and 'historia' not in n else 'teste')  # rodar de novo
        assert cms == certo and ('reservada' in n or e2 or tr2.startswith('NÃO')), n  # a reservada aceita rodar de novo, mas o texto fica igual
        print('ok', n, '|', len(alvo), 'itens |', tr, '| rodar de novo:', 'recusa' if e2 or tr2.startswith('NÃO') else 'texto igual')
    # Waldemar: só o ano, nas 4 línguas (sem citar a data)
    W = '64deae264b5dc28b3180474b'
    for l in LS:
        c = cms[W, LOC[l]]['corpo']; ld = json.loads(re.search(r"ld\+json'>(.*?)</script>", c, re.S)[1])['mainEntity']
        assert re.fullmatch(r'\d{4}', ld['birthDate']) and not re.search(r'\d{1,2}(?:er)? (?:de )?[a-zA-Zûéç]+ (?:de )?' + ld['birthDate'], c)
        assert c.count(ld['birthDate']) == 4  # caixa, texto, linha do tempo e dados estruturados
    # Aconcágua: todo "7.000" vem com a altura do cume por perto; nada de "cerca de 7 mil"
    for i, campos in (('64deae264b5dc28b318046fb', ['corpo']), ('64deae264b5dc28b318046ce', ['descricao-rte', 'descricao-html']), ('6b08534b6a462c6b86fb4629', ['corpo']), ('64deae264b5dc28b3180473a', ['historia', 'historia-html'])):
        for l in LS:
            for c in campos:
                v = cms[i, LOC[l]][c]; p = [m.start() for m in re.finditer(r'7[.,\s]000\s?m', v)]
                assert p and all(re.search(r'6[.,\s]961', v[max(0, x - 330):x + 260]) for x in p) and not re.search(r'7 mil m|(cerca de|about|unos|environ) 7', v), (i, l, c)
    # leitura dos créditos dos livros: aprova com o texto de 24/12, 23h45, e recusa com o de antes
    s, e, cop, env, tr = roda(SO_LER, cms, 'teste'); assert tr.startswith('NÃO')
    for k, fd in cms.items():
        if COL.get(k[0]) == LIV:
            for c, v in fd.items():
                if isinstance(v, str): fd[c] = v.replace('Igor Bely / Rota Polar', 'Igor Bely / WAS / Rota Polar')
    s, e, cop, env, tr = roda(SO_LER, cms, 'teste'); assert tr.startswith('PODE'); print('ok', SO_LER, '| só leitura |', tr)
    print('tudo certo')
