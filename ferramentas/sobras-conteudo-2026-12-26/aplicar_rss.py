"""Põe as datas de rss-datas-proposta.json em ferramentas/rss/datas.json (só onde d ainda é null). Uso: python3 -B aplicar_rss.py [--gravar] [--repo <raiz>]
Depois: node ferramentas/rss/gerar.mjs, e subir ferramentas/rss/datas.json e worker/rss-dados.js no mesmo commit. Desfazer: reverter o commit."""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[sys.argv.index('--repo') + 1] if '--repo' in sys.argv else os.path.join(A, '..', '..')
f = os.path.join(R, 'ferramentas/rss/datas.json'); d = json.load(open(f)); p = json.load(open(os.path.join(A, 'rss-datas-proposta.json')))['proposta']
n = [k for k in p if k in d and d[k]['d'] is None]; [d[k].update(p[k]) for k in n]
print(len(n), 'datas novas;', len(p) - len(n), 'já tinham data ou saíram do índice')
if '--gravar' in sys.argv:
    open(f + '.novo', 'w').write('{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(d[k], ensure_ascii=False, separators=(',', ':')) for k in sorted(d)) + '\n}\n'); os.replace(f + '.novo', f)
