"""Prova por comparação campo a campo: nos arquivos novos só muda a rota do Tegetthoff e a latitude do trenó. Não grava nada."""
import json, os
V = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../v1') + '/'; L = lambda p: json.load(open(V + p, encoding='utf8'))
def dif(a, b, p=''):
    if type(a) != type(b): return [p]
    if isinstance(a, dict): return [x for k in sorted(set(a) | set(b)) for x in (dif(a[k], b[k], f'{p}/{k}') if k in a and k in b else [f'{p}/{k} ({"só no antigo" if k in a else "só no novo"})'])]
    if isinstance(a, list): return [p + ' (tamanho)'] if len(a) != len(b) else [x for i, (u, v) in enumerate(zip(a, b)) for x in dif(u, v, f'{p}[{i}]')]
    return [] if a == b else [p]
a, b = L('mapa-rotas-v2.json'), L('mapa-rotas-v3.json'); assert [r['id'] for r in a['rotas']] == [r['id'] for r in b['rotas']]
d = dif(a, b); ids = {b['rotas'][int(x.split('[')[1].split(']')[0])]['id'] for x in d}; print('rotas', len(b['rotas']), ids, [x.split('/')[-1] for x in d]); assert ids == {'payer-tegetthoff', 'payer-treno'}
x, y = ({r['id']: r for r in j['rotas']}['payer-tegetthoff'] for j in (a, b)); assert y['pts'] == x['pts'][:57] + [[62.5, 76.4]] + x['pts'][57:] and sum(n for _, n in y['pc']) == len(y['pts'])
d = dif(L('mapa-paradas.json'), L('mapa-paradas-v2.json')); print('paradas', len(d), 'textos'); assert all(x.startswith(('/rotas/payer-tegetthoff', '/rotas/payer-treno[1][5]')) for x in d)
N = {r['id']: r for r in b['rotas']}
for l in ('en', 'es', 'fr'):
    x, y = L(f'i18n/dados-v7-{l}.json'), L(f'i18n/dados-v8-{l}.json'); s, e = set(x) - set(y), set(y) - set(x)
    print(l, len(x), '->', len(y), 'saem', len(s), 'entram', len(e)); assert len(s) == 3 and len(e) == 4 and all(x[k] == y[k] for k in set(x) & set(y))
    for r in ('payer-tegetthoff', 'payer-treno'): assert all(N[r][k] in y for k in ('n', 'txt', 'dados', 'lk') if k != 'dados' or r == 'payer-treno'), r
    usados = json.dumps(a, ensure_ascii=False); assert all(json.dumps(k, ensure_ascii=False) in usados for k in s)
print('tudo certo')
