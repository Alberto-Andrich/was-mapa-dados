"""Tira da Linha do tempo (dados, detalhes, lugares do globo) os itens cujo id começa com o prefixo dado.
Uso: python3 ferramentas/linha-do-tempo/remover.py lt-a   (depois rode ferramentas/globo_tempo.py)
As traduções em francês ficam no arquivo fr (não atrapalham)."""
import json, sys, os
R = os.path.join(os.path.dirname(__file__), '..', '..', 'v1')
p = sys.argv[1]
pd, pdet, plug = (f'{R}/linha-do-tempo/linha-do-tempo-dados.json', f'{R}/linha-do-tempo/linha-do-tempo-detalhes.json', f'{R}/globo-tempo/lugares-fatos.json')
D = json.load(open(pd)); DET = json.load(open(pdet)); LUG = json.load(open(plug))
n = len(D['itens']); D['itens'] = [i for i in D['itens'] if not i['id'].startswith(p)]
for k in [k for k in DET['det'] if k.startswith(p)]: del DET['det'][k]
for k in [k for k in LUG['f'] if k.startswith(p)]: del LUG['f'][k]
for a, b in ((pd, D), (pdet, DET), (plug, LUG)): json.dump(b, open(a, 'w'), ensure_ascii=False, separators=(',', ':'))
print('removidos', n - len(D['itens']))
