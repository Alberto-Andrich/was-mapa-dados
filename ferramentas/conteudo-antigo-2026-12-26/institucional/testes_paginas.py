"""Testes sem rede, com a leitura REAL das 5 páginas em 4 línguas (26/12). Uso: python3 -B testes_paginas.py"""
import copy, json, re
import monta_paginas as M
for pg in M.PAGINAS:
    if pg == 'contato': continue
    l = json.load(open(f'{M.LEIT}/{pg}.json')); s, ant, e, _ = M.monta(pg, l); assert not e, e
    l2 = copy.deepcopy(l); tot = 0
    for b in l2:
        nv = {x['nodeId']: x.get('html_novo') or x['text'] for x in s.get(b['label'], []) + (ant if b['label'] == 'pt' else [])}; tot += len(nv)
        for n in b['result']['nodes']:
            if n['id'] in nv: n['text']['html'] = nv.pop(n['id'])
        for i, v in nv.items(): b['result']['nodes'].append({'type': 'text', 'id': i, 'text': {'html': v}}); b['result']['pagination']['total'] += 1
    s2, a2, e2, _ = M.monta(pg, l2); assert not s2 and not a2 and all('nó novo' in x for x in e2), (pg, s2, e2)
    for x in s.get('pt', []):
        assert x['texto_antigo'] != x['texto_novo'] and x['texto_antigo'] in M.limpo(next(n['text']['html'] for n in l[0]['result']['nodes'] if n['id'] == x['nodeId']))
        assert not x['formatacao_interna'] or x.get('por_partes'), ('formatado sem partes', pg, x['nodeId'])
    l3 = copy.deepcopy(l); [n['text'].update(html='<p>outro</p>') for n in l3[0]['result']['nodes'] if n['type'] == 'text']; assert M.monta(pg, l3)[2]
    l4 = copy.deepcopy(l); l4[1]['result']['nodes'].pop(); assert M.monta(pg, l4)[2]
    print(pg, 'ok', tot, 'nós: segunda vez não muda nada; recusa texto diferente e leitura incompleta; todo nó com formatação tem troca por partes')
