"""gravar.py e confere_trava.py DE VERDADE contra um CMS de mentira com o guia hang-son-doong de hoje. Nada sai para a rede. Uso: python3 -B testes_doong.py"""
import importlib.util
from monta_doong import *
_s = importlib.util.spec_from_file_location('testes1944', R + 'ferramentas/respostas-1944-2026-12-26/testes.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
cms = {(ID, LOC[l]): copy.deepcopy(dict(ATUAL[ID, l], slug='hang-son-doong')) for l in LS}; ini = copy.deepcopy(cms)
geo = {l: um(r'"latitude":([\d.]+),"longitude":([\d.]+)', hoje(l)).groups() for l in LS}; seg = {x for g in geo.values() for x in g}
s, e, cop, env, tr = T.roda(NOME, cms, 'teste'); assert e is None and not env and cms == ini and tr.startswith('PODE GRAVAR'), (e, tr)
assert not any(x in y for x in seg for y in (s, cop, tr, open(FI + NOME + '.json').read()))
s, e, cop, env, tr = T.roda(NOME, cms, 'gravar'); assert e is None and s.count(' igual') == 4 and 'DIFERENTE' not in s and len(env) == 4, (e, s)
tags = lambda v: re.findall(r'<(/?\w+)', v)
for l in LS:
    a, b = ini[ID, LOC[l]], cms[ID, LOC[l]]; assert [c for c in b if a[c] != b[c]] == ['corpo']; a, b = a['corpo'], b['corpo']; assert tags(a) == tags(b)
    assert not any(x in b for x in seg) and 'lugar-mapa-son-doong' not in b and b.count(SVG) == 1
    for t in re.findall(r"ld\+json['\"]>(.*?)</script>", b, flags=re.S): json.loads(t)
    mm = json.loads(um(r"data-mm='([^']*)'", b)[1]); assert mm['so'] == 1 and 'p' not in mm and mm['lin'][0]['p'][-1] == [106.302, 17.446]
    for q in re.findall(r'\b106\.\d+', b): assert float(q) in {106.3053, 106.6119, 106.302, 106.312, 106.283, 106.2228, 106.345, 106.33, 106.05, 106.7}, q
certo = copy.deepcopy(cms); T.roda(NOME, cms, 'gravar'); assert cms == certo
x = copy.deepcopy(ini)
for k in x: x[k]['corpo'] += ' '
y = copy.deepcopy(x); s, e, cop, env, tr = T.roda(NOME, x, 'gravar'); assert e and x == y and not env and tr.startswith('NÃO')
print('ok', NOME, '| 4 itens-língua, só o corpo | a coordenada não aparece na fila, na cópia, no registro nem no texto novo | repetir não muda nada | texto mexido: recusa')
