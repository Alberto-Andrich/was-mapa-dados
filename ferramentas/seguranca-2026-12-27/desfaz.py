"""Fila que devolve o texto de antes. Uso: python3 -B desfaz.py seguranca-A-1 [slug ...] -> ferramentas/cms/fila/seguranca-A-1-DESFAZER.json
Os campos voltam inteiros, do antes-completo.json.gz. Tem trava: só grava se o CMS ainda estiver como a fila seguranca deixou."""
import gzip, json, os, sys
sys.dont_write_bytecode = True; A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path.insert(0, A)
from estado import h
n, so = sys.argv[1], sys.argv[2:]; q = json.load(open(f'{R}/ferramentas/cms/fila/{n}.json')); T = json.load(gzip.open(A + '/antes-completo.json.gz')); its = []
for i in q['itens']:
    if so and i['slug'] not in so: continue
    a = T[i['slug']]['l'][i['lingua']]; c = a['corpo']
    for t in i['trocas']: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
    v = {k: a[k] for k in ('corpo', *i['fieldData'])}
    its.append({**{k: i[k] for k in ('id', 'cmsLocaleId', 'slug', 'lingua')}, 'antes_sha256': {'corpo': h(c), **{k: h(x) for k, x in i['fieldData'].items()}}, 'fieldData': v})
json.dump({'colecao': q['colecao'], 'aviso': f'DESFAZ a fila {n}', 'itens': its}, open(f'{R}/ferramentas/cms/fila/{n}-DESFAZER.json', 'w'), ensure_ascii=False, indent=1); print(n, 'desfazer:', len(its), 'itens')
