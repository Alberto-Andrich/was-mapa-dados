"""Junta paginas/pt-*.json (menos os blocos antigos) em paginas/APLICAR-PT.json. Sem rede. Uso: python3 -B monta_aplicar_pt.py (depois de monta_paginas.py)"""
import json, os
from monta_paginas import LEIT, PAGINAS, limpo
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paginas'); simples, formatados = [], []
for pg in PAGINAS:
    f = f'{P}/pt-{pg}.json'
    if not os.path.exists(f): continue
    d = json.load(open(f)); lidos = {n['id']: n['text']['html'] for n in json.load(open(f'{LEIT}/{pg}.json'))[0]['result']['nodes'] if n['type'] == 'text'}
    for x in d['itens']:
        assert lidos[x['nodeId']] == x['html_antigo'] and limpo(x['html_novo']) == x['texto_novo'], x['nodeId']
        b = {'pagina': pg, 'page_id': d['page_id'], 'nodeId': x['nodeId']}
        if x['formatacao_interna']:
            assert x['por_partes']; formatados.append({**b, 'formatacao_interna': x['formatacao_interna'], 'por_partes': x['por_partes'], 'html_antigo': x['html_antigo'], 'html_novo': x['html_novo']})
        else:
            assert '<' not in x['html_antigo'].split('>', 1)[1].rsplit('</', 1)[0]; simples.append({**b, 'texto_antigo': x['texto_antigo'], 'texto_novo': x['texto_novo']})
json.dump({'aviso': 'Português. "sem_formatacao": trocar o texto inteiro do nó, só se o texto atual for igual a texto_antigo (o espaço rígido, \\u00a0, conta como espaço). "com_formatacao": NÃO trocar o nó inteiro; trocar só cada pedaço de por_partes (ids da árvore de 25/12: conferir o texto antes) ou fazer à mão no Designer.',
           'sem_formatacao': simples, 'com_formatacao': formatados}, open(P + '/APLICAR-PT.json', 'w'), ensure_ascii=False, indent=1)
print(len(simples), 'sem formatação;', len(formatados), 'com formatação')
