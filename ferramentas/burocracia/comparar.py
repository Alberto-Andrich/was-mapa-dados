#!/usr/bin/env python3
"""Compara dados.json antigo e novo (Burocracia WAS). Se nada mudou além da data de geração, devolve o antigo
(sem commit à toa). Se mudou, acrescenta em v1/burocracia/mudancas.json o que mudou em visto e estadia.
Uso: python3 -I comparar.py antigo.json v1/burocracia/dados.json v1/burocracia/mudancas.json"""
import json, sys, os
a_p, n_p, m_p = sys.argv[1:4]
if not os.path.exists(a_p): sys.exit(0)
a, n = json.load(open(a_p, encoding='utf-8')), json.load(open(n_p, encoding='utf-8'))
sem = lambda d: {k: v for k, v in d.items() if k != 'gerado'}
if sem(a) == sem(n):
    open(n_p, 'w', encoding='utf-8').write(open(a_p, encoding='utf-8').read()); print('sem mudança'); sys.exit(0)
log = json.load(open(m_p, encoding='utf-8')) if os.path.exists(m_p) else {'v': 1, 'itens': []}
for k, c in n['p'].items():
    o = a['p'].get(k)
    if not o: log['itens'].append({'data': n['gerado'], 'pais': k, 'o': 'país novo'}); continue
    for q, x in c['pp'].items():
        y = o['pp'].get(q, {})
        if (x.get('r'), x.get('dias')) != (y.get('r'), y.get('dias')):
            log['itens'].append({'data': n['gerado'], 'pais': k, 'pass': q, 'antes': [y.get('r'), y.get('dias')], 'agora': [x.get('r'), x.get('dias')]})
    if c.get('atual') != o.get('atual'): log['itens'].append({'data': n['gerado'], 'pais': k, 'o': 'ficha revista pela base em ' + str(c.get('atual'))})
log['itens'] = log['itens'][-300:]
json.dump(log, open(m_p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('mudou')
