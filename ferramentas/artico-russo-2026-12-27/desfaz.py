"""Fila que devolve o texto de antes (o que a seguranca-A-1 deixou). Uso: python3 -B desfaz.py murmansk [outro-slug ...] -> ferramentas/cms/fila/artico-russo-<slug>-DESFAZER.json
Tem trava: só grava se o CMS ainda estiver como a fila artico-russo deixou."""
import gzip, json, os, sys
sys.dont_write_bytecode = True; A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../..'); sys.path.insert(0, R + '/ferramentas/seguranca-2026-12-27')
from estado import h
T = json.load(gzip.open(A + '/antes-completo.json.gz'))
for s in sys.argv[1:]:
    q = json.load(open(f'{R}/ferramentas/cms/fila/artico-russo-{s}.json')); its = []
    for i in q['itens']:
        a = T[s]['l'][i['lingua']]; its.append({**{k: i[k] for k in ('id', 'cmsLocaleId', 'slug', 'lingua')}, 'antes_sha256': {'corpo': i['depois_sha256'], **{k: h(x) for k, x in i['fieldData'].items()}}, 'fieldData': {k: v for k, v in a.items() if k != 'cmsLocaleId'}})
    json.dump({'colecao': q['colecao'], 'aviso': f'DESFAZ a fila artico-russo-{s}', 'itens': its}, open(f'{R}/ferramentas/cms/fila/artico-russo-{s}-DESFAZER.json', 'w'), ensure_ascii=False, indent=1); print(s, 'desfazer:', len(its), 'itens')
