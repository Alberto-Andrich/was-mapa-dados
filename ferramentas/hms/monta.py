"""Monta os nós traduzidos da reportagem Navios da ciência para update_static_content.
Uso: python3 monta.py en|es|fr  (lê /tmp/hn-nodes-all.json) -> /tmp/hn-<lg>-nodes.json
Marcas: <a>..</a> = <a ...> original (na ordem); <b> = <strong>; <i> = <em>. O nó 20975a foi trocado por ebefb7 (parágrafo refeito)."""
import json, re, sys, importlib
lg = sys.argv[1]
T = importlib.import_module('tr_' + lg).T
ALIAS = {'ebefb7': '20975a'}
nodes = json.load(open('/tmp/hn-nodes-all.json'))
out = []; usadas = set()
for n in nodes:
    if n['type'] != 'text': continue
    k = n['id'][-6:]; k = ALIAS.get(k, k)
    if k not in T: raise SystemExit('falta ' + k)
    usadas.add(k)
    h = n['text']['html']
    m = re.match(r'^(<(\w+)[^>]*>)(.*)(</\2>)$', h, re.S)
    op, tag, inner, cl = m.groups()[0], m.groups()[1], m.groups()[2], m.groups()[3]
    t = T[k]
    if tag == 'a':
        out.append({'nodeId': n['id'], 'text': op + re.sub(r'</?a>', '', t) + cl}); continue
    for tg, ph in (('strong', 'b'), ('em', 'i'), ('a', 'a')):
        ori = re.findall(r'<%s(?:\s[^>]*)?>' % tg, inner)
        if t.count('<%s>' % ph) != len(ori): raise SystemExit('marcas %s %s %d/%d' % (k, tg, t.count('<%s>' % ph), len(ori)))
        for o in ori: t = t.replace('<%s>' % ph, o, 1)
        if ph != 'a': t = t.replace('</%s>' % ph, '</%s>' % tg)
    out.append({'nodeId': n['id'], 'text': op + t + cl})
sobra = set(T) - usadas
json.dump(out, open('/tmp/hn-%s-nodes.json' % lg, 'w'), ensure_ascii=False)
print(lg, len(out), 'sobra', sobra)
