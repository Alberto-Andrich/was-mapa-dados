"""Roda o gravar.py e o confere_trava.py DE VERDADE contra um CMS de mentira com o texto de hoje. Nada sai para a rede. Uso: python3 -B testes_filas.py"""
import copy, glob, importlib.util, json, re, sys
from atual import *
from regra import *
_s = importlib.util.spec_from_file_location('testes1944', R + 'ferramentas/respostas-1944-2026-12-26/testes.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
FILAS = ['credito-mundo-por-terra-aventureiros', 'credito-mundo-por-terra-livros', 'credito-mundo-por-terra-galerias', 'credito-was-ultimo-aventureiros', 'credito-was-ultimo-livros']
assert {os.path.basename(p)[:-5] for p in glob.glob(FI + 'credito-*.json') if json.load(open(p)).get('aviso', '').endswith('credito-was-ultimo-2026-12-26/LEIA.md')} == set(FILAS)
cms = T.mundo(); ini = copy.deepcopy(cms); texto = lambda v: re.sub(r'<[^>]*>', '', v)
sem = lambda s: re.sub(r' / (WAS|Mundo por Terra|Rota Polar|Green Pixel)(?!\w)', '', s)
for n in FILAS:
    alvo = {(i['id'], i['cmsLocaleId']) for i in json.load(open(FI + n + '.json'))['itens']}; antes = copy.deepcopy(cms)
    s, e, cop, env, tr = T.roda(n, cms, 'teste'); assert e is None and not env and cms == antes and tr.startswith('PODE GRAVAR'), (n, e, tr)
    s, e, cop, env, tr = T.roda(n, cms, 'gravar'); assert e is None and s.count(' igual') == len(alvo) and 'DIFERENTE' not in s and len(env) == len(alvo), (n, e, s)
    for k in cms:
        for c in cms[k]:
            a, b = antes[k].get(c), cms[k][c]
            if a != b: assert k in alvo and sem(a) == sem(b) and re.findall('<[^>]*>', sem(a)) == re.findall('<[^>]*>', sem(b)), (n, k, c)
    certo = copy.deepcopy(cms); s2, e2, _, _, tr2 = T.roda(n, cms, 'teste'); assert (e2 or tr2.startswith('NÃO')) and cms == certo, n
    x = copy.deepcopy(ini); k = sorted(alvo)[0]; c = next(iter(json.load(open(FI + n + '.json'))['itens'][0]['antes_sha256']))
    for k in alvo: x[k][c] = (x[k].get(c) or '') + ' '
    assert T.roda(n, x, 'teste')[4].startswith('NÃO'), n
    print('ok', n, '|', len(alvo), 'itens-língua | trava:', tr, '| de novo: recusa | texto mexido: recusa')
for k, fd in cms.items():
    for c, v in fd.items():
        if isinstance(v, str): assert not QUALQUER.search(v) and not re.search(r'Michelle Weiss ?/(?! Mundo por Terra / WAS)', v), (k, c)
print('ok: nenhum "/ WAS /" no meio sobrou no CMS de mentira')
