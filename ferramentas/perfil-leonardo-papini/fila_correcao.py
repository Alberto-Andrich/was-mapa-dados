"""Faz a fila de correção: python3 -B fila_correcao.py <fila gravada> <fila nova>. Compara com CAMPOS.json e só leva o que muda.
O corpo vai em "trocas" (antes/depois): é essa a trava que o gravar.py cobra (cada "antes" tem de existir UMA vez no corpo atual).
antes_sha256 vai junto para conferir, na conta do gravar.py, mas ele só a cobra quando há {{EMAIL_ATUAL}}."""
import difflib, hashlib, json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(sys.argv[1])); n = json.load(open(os.path.join(AQ, 'CAMPOS.json')))
soma = lambda x: hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def trocas(a, b):
    A, B = (re.findall(r'<[^>]*>|[^<]+', x) for x in (a, b)); assert ''.join(A) == a and ''.join(B) == b
    ops = [[i1, i2, j1, j2] for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if t != 'equal']
    while True:
        ok = True; novo = []
        for o in ops:
            while a.count(''.join(A[o[0]:o[1]])) != 1 or o[0] == o[1]:  # alarga até ser único
                ok = False
                if o[0] > 0: o[0] -= 1; o[2] -= 1
                if o[1] < len(A): o[1] += 1; o[3] += 1
            if novo and o[0] <= novo[-1][1]: ok = False; novo[-1][1] = max(novo[-1][1], o[1]); novo[-1][3] = max(novo[-1][3], o[3])
            else: novo.append(o)
        ops = novo
        if ok: break
    ts = [{'antes': ''.join(A[i1:i2]), 'depois': ''.join(B[j1:j2])} for i1, i2, j1, j2 in ops]
    c = a
    for t in ts: assert c.count(t['antes']) == 1, t['antes'][:80]; c = c.replace(t['antes'], t['depois'])
    assert c == b; return ts
itens = []
for x, y in zip(v['itens'], n['itens']):
    assert x['cmsLocaleId'] == y['cmsLocaleId'] and x['id'] == y['id']
    fx, fy = x['fieldData'], y['fieldData']; muda = [k for k in fy if fx.get(k) != fy[k]]
    it = {'id': x['id'], 'lingua': x['lingua'], 'slug': x['slug'], 'cmsLocaleId': x['cmsLocaleId'], 'antes_sha256': {k: soma(fx[k]) for k in muda}, 'fieldData': {k: fy[k] for k in muda if k != 'corpo'}}
    if 'corpo' in muda: it['trocas'] = trocas(fx['corpo'], fy['corpo']); it['depois_sha256'] = {'corpo': soma(fy['corpo'])}
    itens.append(it); print(x['lingua'], muda, len(it.get('trocas', [])), 'trocas')
json.dump({'colecao': v['colecao'], 'itens': itens}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
