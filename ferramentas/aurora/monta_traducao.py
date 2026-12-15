"""Monta os nós traduzidos da página Auroras para update_static_content.
Uso: python3 monta_traducao.py en|es|fr  -> /tmp/au-<lg>-nodes.json
<b>..</b> vira o <strong data-w-id> original (na ordem); <a>..</a> vira o <a ...> original (na ordem)."""
import json, re, sys, importlib
lg = sys.argv[1]
T = importlib.import_module('tr_' + lg).T
nodes = json.load(open('/tmp/au-nodes.json'))
out = []
for n in nodes:
    k = n['id'][-6:]
    if k not in T:
        raise SystemExit('falta ' + k)
    h = n['text']['html']
    m = re.match(r'^(<(\w+)[^>]*>)(.*)(</\2>)$', h, re.S)
    if not m:
        raise SystemExit('tag ' + k)
    op, tag, inner, cl = m.group(1), m.group(2), m.group(3), m.group(4)
    t = T[k]
    if tag == 'a':
        out.append({'nodeId': n['id'], 'text': op + t + cl}); continue
    strongs = re.findall(r'<strong[^>]*>', inner)
    links = re.findall(r'<a [^>]*>', inner)
    if t.count('<b>') != len(strongs) or t.count('<a>') != len(links):
        raise SystemExit('marcas ' + k)
    for s in strongs: t = t.replace('<b>', s, 1).replace('</b>', '</strong>', 1)
    for a in links: t = t.replace('<a>', a, 1)
    out.append({'nodeId': n['id'], 'text': op + t + cl})
json.dump(out, open('/tmp/au-%s-nodes.json' % lg, 'w'), ensure_ascii=False)
print(lg, len(out))
