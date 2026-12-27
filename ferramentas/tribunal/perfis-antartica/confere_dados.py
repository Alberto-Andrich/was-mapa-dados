"""Compara v1/ com a versão do último commit (git show, só leitura) e confere que só mudou o combinado."""
import json, os, re, subprocess, sys
import dados_v1 as D
RAIZ = D.R[:-3]; REV = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
velho = lambda p: subprocess.run(['git', '-C', RAIZ, 'show', f'{REV}:v1/{p}'], capture_output=True, check=True).stdout.decode()
def dif(a, b, c=''):
    if type(a) != type(b): return [(c, a, b)]
    if isinstance(a, dict): return [x for k in sorted(set(a) | set(b)) for x in (dif(a[k], b[k], c + '/' + str(k)) if k in a and k in b else [(c + '/' + str(k), a.get(k), b.get(k))])]
    if isinstance(a, list): return [(c, 'tamanho', '')] if len(a) != len(b) else [x for i, (m, n) in enumerate(zip(a, b)) for x in dif(m, n, f'{c}/{i}')]
    return [] if a == b else [(c, a, b)]
for p, pares in D.PARES.items():
    a, b = velho(p), D.le(p); t = b
    for x, y in pares: assert b.count(y) == 1 and x not in b, (p, x); t = t.replace(y, x)
    assert t == a, p; d = dif(json.loads(a), json.loads(b)); assert len(d) == len(pares), (p, len(d))
    print(p, '| textos mudados', len(d), '| desfazendo, volta byte a byte')
for p, un in D.CHAVES.items():
    a, b = json.loads(velho(p)), json.loads(D.le(p)); d = dif(a, b); assert all(x[1] is None for x in d) and len(d) == 2, d
    for f in (D.F27, D.F30): assert b['t'][D.fnv(un(f[0][1]))] == f[3][1]
    print(p, '| chaves novas', [x[0][-8:] for x in d], '| nenhuma sumiu nem mudou')
nd, nf = json.loads(D.le(D.ND)), json.loads(D.le(D.NF))['t']; assert not [f for f in nd['fatos'] if D.fnv(D.u16(f['t'][0])) not in nf]; print('Neste dia: fatos', len(nd['fatos']), '| sem francês 0')
li, lf, det = json.loads(D.le('linha-do-tempo/linha-do-tempo-dados.json'))['itens'], json.loads(D.le(D.LF))['t'], json.loads(D.le(D.LD))['det']
for i in li:  # o título curto é o começo da frase: tem de continuar batendo, nas três línguas
    if i['id'] in ('n53', 'n58'): assert all(det[i['id']]['x'][n].startswith(t.rstrip('…')) for n, t in enumerate(i['t'])) and lf[D.fnv(det[i['id']]['x'][0].encode())]
print('Linha do tempo: títulos curtos continuam sendo o começo da frase')
for m in ('01',):
    for l in ('pt', 'en', 'es', 'fr'):
        q = f'neste-dia/contexto/{m}-{l}.json'; a, b = json.loads(velho(q)), json.loads(D.le(q)); s, e = set(a) - set(b), set(b) - set(a); o = [k for k in set(a) & set(b) if a[k] != b[k]]; assert not o
        assert s == {D.fnv(D.u16(D.F27[0][0]))} and e == {D.fnv(D.u16(f[0][1])) for f in (D.F27, D.F30)}, (s, e); print(q, '| saiu', *s, '| entraram', *sorted(e), '| outros iguais', len(set(a) & set(b)))
r = subprocess.run(['git', '-C', RAIZ, 'status', '--porcelain', 'v1'], capture_output=True, text=True).stdout; print(r)
