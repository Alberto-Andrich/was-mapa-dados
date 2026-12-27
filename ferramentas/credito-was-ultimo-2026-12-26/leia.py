"""Escreve o LEIA.md com as tabelas tiradas de versoes.json e levantamento-cms.json. Uso: python3 -B leia.py"""
import json, os
from collections import OrderedDict
AQ = os.path.dirname(os.path.abspath(__file__)) + '/'; T = json.load(open(AQ + 'versoes.json')); C = json.load(open(AQ + 'levantamento-cms.json'))
tv = '\n'.join(f"| `{t['novo']}` | {t['sai'].split('/')[1]} | {t['onde']} | {t['muda']} | `{t['sha384']}` |" for t in T)
g = OrderedDict()
for x in C: g.setdefault((x['fila'], x['slug'], x['campo']), {})[x['lingua']] = x['antes']
tc = '\n'.join(f"| `{f}` | {s} | `{c}` | {sum(len(v) for v in d.values())} | {'; '.join(OrderedDict.fromkeys(a.strip().replace('olar (foto', '(foto').split('. ')[-1].split(', ')[-1] for a in d['pt']))} |" for (f, s, c), d in g.items())
open(AQ + 'LEIA.md', 'w').write(open(AQ + 'leia-modelo.txt').read().replace('{{VERSOES}}', tv).replace('{{CMS}}', tc))
