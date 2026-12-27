"""gravar.py e confere_trava.py DE VERDADE contra um CMS de mentira com o texto de hoje. Nada sai para a rede. Uso: python3 -B testes_fila.py"""
import copy, importlib.util, json, re
from monta_fila import RZ, NOME, URL, hoje
_s = importlib.util.spec_from_file_location('testes1944', RZ + 'ferramentas/respostas-1944-2026-12-26/testes.py')
import sys; sys.path.insert(0, RZ + 'ferramentas/respostas-1944-2026-12-26'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
cms = hoje(); ini = copy.deepcopy(cms); alvo = set(cms)
s, e, cop, env, tr = T.roda(NOME, cms, 'teste'); assert e is None and not env and cms == ini and tr.startswith('PODE GRAVAR'), (e, tr)
s, e, cop, env, tr = T.roda(NOME, cms, 'gravar'); assert e is None and s.count(' igual') == 4 and 'DIFERENTE' not in s and {(x['id'], x['cmsLocaleId']) for x in env} == alvo, (e, s)
tags = lambda v: re.findall('<[^>]*>', v)
for k in cms:
    assert [c for c in cms[k] if cms[k][c] != ini[k].get(c)] == ['corpo']; a, b = ini[k]['corpo'], cms[k]['corpo']
    assert b.count('ExplorersWeb') == 2 and b.count(URL) == 1 and len(tags(b)) == len(tags(a)) + 4 and b.count('—') == a.count('—')
    p = b.index('ExplorersWeb'); assert b.rfind('id="seguranca"', 0, p) > 0 and b.index('ExplorersWeb', p + 1) > b.index('id="galeria"')
certo = copy.deepcopy(cms); s, e, _, _, tr = T.roda(NOME, cms, 'gravar'); assert e and tr.startswith('NÃO') and cms == certo
x = copy.deepcopy(ini)
for k in x: x[k]['corpo'] += ' '
assert T.roda(NOME, x, 'teste')[4].startswith('NÃO')
print('ok', NOME, '| 4 itens, só o corpo muda | trava aceita uma vez, recusa repetir e recusa texto mexido')
