"""Testes sem rede. O que fazemos: leitura real das 4 línguas. Conhecendo: árvore real de 25/12 em português. As VELHAS: cópia de 22/12."""
import copy, gzip, html, json, re
import monta_paginas as M
R = M.AQUI + '/../../../backup-webflow/'
def arvore():
    ns = []
    def txt(n): return n['textContent'] if n.get('type') == 'String' else '<br>' if n.get('type') == 'LineBreak' else (lambda c: f'<strong>{c}</strong>' if n.get('type') == 'Strong' else c)(''.join(txt(c) for c in n.get('children', []) if isinstance(c, dict)))
    def anda(n):
        if isinstance(n, dict):
            f = n.get('children') or []
            if any(isinstance(c, dict) and c.get('type') == 'String' for c in f): ns.append({'type': 'text', 'id': n['id']['element'], 'text': {'html': '<p>' + ''.join(txt(c) for c in f if isinstance(c, dict)) + '</p>'}}); return
            for v in n.values(): anda(v)
        elif isinstance(n, list): [anda(v) for v in n]
    anda(json.load(open(R + 'consertos-2026-12-25/meet-the-was-elementos.json'))); return ns
def copia(f):
    t = re.sub(r'(?s)<(script|style).*?</\1>', '', gzip.open(R + f'oficial-antigo-2026-12-22/{f}.gz', 'rt').read())
    return [{'type': 'text', 'id': str(i), 'text': {'html': x}} for i, x in enumerate(re.split(r'<(?!br|/?strong|/?a\b)[^>]+>', t[t.index('<body'):])) if x.strip()]
L = {'o-que-fazemos': json.load(open(R + 'o-que-fazemos-2026-12-25/textos-antes.json')), 'conhecendo': [{'label': 'pt', 'result': {'nodes': arvore()}}],
     'quem-somos': [{'label': 'pt', 'result': {'nodes': copia('sobre-a-was_quem-somos')}}], 'onde-estamos': [{'label': 'pt', 'result': {'nodes': copia('sobre-a-was_onde-estamos')}}],
     'newsletter': [{'label': 'pt', 'result': {'nodes': copia('contato_cadastrar-mailing')}}]}
for pg, l in L.items():
    s, e, a, ler = M.monta(pg, l); assert not e, e; a = [x for x in a if 'faltam línguas' not in x]; print(pg, {k: len(v) for k, v in s.items()}, 'avisos:', a); assert not a
    l2 = copy.deepcopy(l)
    for b in l2:
        nv = {x['nodeId']: x['text'] for x in s[b['label']]}
        for n in b['result']['nodes']:
            if n['id'] in nv: n['text']['html'] = nv[n['id']]
    s2, e2, _, _ = M.monta(pg, l2); assert not e2 and not any(s2.values()), (e2, s2)
    if pg not in M.VELHAS:
        l3 = copy.deepcopy(l); [n['text'].update(html='<p>outro</p>') for n in l3[0]['result']['nodes'] if n['type'] == 'text']; assert M.monta(pg, l3)[1]
print('rodar de novo não muda nada; texto diferente é recusado: ok')
