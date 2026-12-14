"""Imprime o request de criação das variantes EN/ES/FR de um perfil já criado em PT. Uso: python3 locais.py <slug> <item_id> <fp_fileId> <fp_url> <ic_fileId> <ic_url>"""
import sys, json, os
d = os.path.dirname(os.path.abspath(__file__)) + '/../../../backup-webflow/exploradores-lote-a1-2026-12-13/payload/'
slug, iid, fpi, fpu, ici, icu = sys.argv[1:7]
LOC = {'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
items = []
for l, loc in LOC.items():
    fd = json.load(open(f'{d}{slug}-{l}.json'))
    fd['foto-principal'] = {'fileId': fpi, 'url': fpu, 'alt': fd['foto-principal']['alt']}
    fd['icone-do-cabecalho'] = {'fileId': ici, 'url': icu}
    fd.pop('lugares-por-onde-passou', None)
    items.append({'id': iid, 'cmsLocaleIds': [loc], 'isDraft': False, 'fieldData': fd})
print(json.dumps([{'label': slug + '-locais', 'create_collection_items': {'collection_id': '6b0837c0a87db1ef502abe95', 'request': {'items': items}}}], ensure_ascii=False))
