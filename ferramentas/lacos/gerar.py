"""Gera v1/lacos/lacos-<versao>.js a partir de dados.py. Uso: python3 gerar.py 1.0.1"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import dados as D
v = sys.argv[1]
cfg = {}
for slug, p in D.PERFIS.items():
    lac = []
    for l in p['lacos']:
        e = {'s': l[0], 'k': l[1], 'n': D.NOMES.get(l[0], {'pt': ''}), 'f': D.FOTO.get(l[0], ''), 'op': D.OP.get(l[0], '50% 25%'), 't': l[2]}
        if l[0] in D.CRED: e['cr'] = D.CRED[l[0]]
        if not e['n'].get('pt'): e['n'] = {'pt': ''}
        lac.append(e)
    cfg[slug] = {'nomes': p['nomes'], 'lacos': lac}
for slug, c in cfg.items():
    for l in c['lacos']:
        assert l['k'] in D.K, (slug, l['k'])
        assert all(x in l['t'] for x in ('pt', 'en', 'es', 'fr')), (slug, l['s'])
m = open(os.path.join(os.path.dirname(__file__), 'modelo.js')).read()
m = m.replace('__V__', v).replace('__K__', json.dumps(D.K, ensure_ascii=False)).replace('__CFG__', json.dumps(cfg, ensure_ascii=False))
m = m.replace("function nome(x,d){return x.n[lg]||(d&&d.n)||x.n.pt}", "function nome(x,d){return x.n[lg]||(d&&d.n)||x.n.pt||x.s}")
out = os.path.join(os.path.dirname(__file__), '..', '..', 'v1', 'lacos', 'lacos-%s.js' % v)
open(out, 'w').write(m)
print(out, len(cfg), 'perfis', sum(len(c['lacos']) for c in cfg.values()), 'laços')
