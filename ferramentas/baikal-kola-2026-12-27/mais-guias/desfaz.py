"""Fila que devolve o texto de antes. Uso: python3 -B desfaz.py russia-aviso-yamal-peninsula [outra ...] -> fila/<nome>-DESFAZER.json. Tem trava: só grava se o CMS ainda estiver como a fila deixou."""
import gzip, json, os, sys
sys.dont_write_bytecode = True; A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from monta import h
T = json.load(gzip.open(A + '/antes-completo.json.gz'))
for a in sys.argv[1:]:
    q = json.load(open(f'{A}/fila/{a}.json')); its = []
    for i in q['itens']:
        v = T[i['slug']]['l'][i['lingua']]; its.append({**{k: i[k] for k in ('id', 'cmsLocaleId', 'slug', 'lingua')}, 'antes_sha256': {'corpo': i['depois_sha256'], **{k: h(x) for k, x in i['fieldData'].items()}}, 'fieldData': {k: x for k, x in v.items() if k != 'cmsLocaleId'}})
    json.dump({'colecao': q['colecao'], 'aviso': 'DESFAZ a fila ' + a, 'itens': its}, open(f'{A}/fila/{a}-DESFAZER.json', 'w'), ensure_ascii=False, indent=1); print(a, 'desfazer:', len(its), 'itens')
