"""Prova: só mudou o combinado, e a linha nova não cruza terra no contorno do nosso mapa. Não grava nada fora da pasta de saída.
Uso: python3 -B prova.py <pasta com as cópias de antes dos arquivos trocados no lugar>"""
import json, os, re, subprocess, sys
RZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'; V = RZ + 'v1/'; AN = sys.argv[1].rstrip('/') + '/'
L = lambda p: json.load(open(p, encoding='utf8')); T = lambda p: open(p, encoding='utf8', newline='').read()
def dif(a, b, p=''):
    if type(a) != type(b): return [p]
    if isinstance(a, dict): return [x for k in sorted(set(a) | set(b)) for x in (dif(a[k], b[k], f'{p}/{k}') if k in a and k in b else [f'{p}/{k} só de um lado'])]
    if isinstance(a, list): return [p + ' (tamanho)'] if len(a) != len(b) else [x for i, (u, v) in enumerate(zip(a, b)) for x in dif(u, v, f'{p}[{i}]')]
    return [] if a == b else [p]
def miolo(a, b):  # parte igual no começo e no fim: o que sobra é o trecho trocado
    i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))); j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]: j += 1
    return a[i:len(a) - j], b[i:len(b) - j]
print('== JSON, campo a campo')
for a, b in ((V + 'mapa-rotas-v3.json', V + 'mapa-rotas-v4.json'), (V + 'mapa-paradas-v2.json', V + 'mapa-paradas-v3.json'), (AN + 'rotas-paradas.json', V + 'rotas-paradas.json'), (AN + 'globo-tempo-dados.json', V + 'globo-tempo/globo-tempo-dados.json'), (AN + 'linha-do-tempo-detalhes.json', V + 'linha-do-tempo/linha-do-tempo-detalhes.json'), (AN + 'fichas.json', RZ + 'ferramentas/mapa-exploradores/fichas/fichas.json'), (AN + 'vida.json', RZ + 'ferramentas/mapa-exploradores/fichas/vida.json')):
    x, y = L(a), L(b); d = dif(x, y); print(os.path.basename(b), len(d), 'campos:')
    for z in d:
        m = re.match(r'/(rotas|itens)\[(\d+)\]', z); print('   ', (y[m[1]][int(m[2])]['id'] + ' ' if m else '') + z)
print('== JS: byte a byte, linha por linha')
for a, b in (('mapa-aventura/mapa-aventura-v111', 'mapa-aventura/mapa-aventura-v112'), ('globo-tempo/globo-tempo-1.8.7', 'globo-tempo/globo-tempo-1.8.8'), ('linha-do-tempo/linha-do-tempo-1.10.3', 'linha-do-tempo/linha-do-tempo-1.10.4')):
    x = T(V + a + '.js').split('\n'); y = T(V + b + '.js').split('\n'); assert y[0].startswith('/*') and y[0].endswith('*/') and len(y) == len(x) + 1
    print(b, '| cabeçalho novo +', [miolo(u, v) for u, v in zip(x, y[1:]) if u != v]); assert subprocess.run(['node', '--check', V + b + '.js']).returncode == 0
print('node --check ok nos 3')
print('== terra')
P = []
for f in L(V + 'mapa-aventura/mapa-base-natural-earth-v2.json')['land']['features']:
    g = f['geometry']
    for q in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
        xs, ys = [p[0] for p in q[0]], [p[1] for p in q[0]]
        if max(xs) > 15 and min(xs) < 70 and max(ys) > 69: P.append(q)
def den(p, r):
    x, y = p; c = False
    for (a, b), (d, e) in zip(r, r[1:] + r[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
terra = lambda p: any(den(p, q[0]) and not any(den(p, h) for h in q[1:]) for q in P)
def cruza(l, n=300): return [(round(p[0] + (q[0] - p[0]) * i / n, 3), round(p[1] + (q[1] - p[1]) * i / n, 3)) for p, q in zip(l, l[1:]) for i in range(n + 1) if terra((p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n))]
assert terra((54.5, 72.6)) and terra((53.0, 72.8)) and not terra((50, 72.6))  # o teste enxerga Nova Zembla
S = subprocess.run(['node', os.path.dirname(os.path.abspath(__file__)) + '/linhas.js'], capture_output=True, text=True); assert S.returncode == 0, S.stderr
for n, l in json.loads(S.stdout).items():
    volta = [p for p in l if p[0] > 44 and p[1] < 75.3]; r = cruza(volta); print(n, len(l), 'pontos | em terra, da altura de 75,3 N até 44 E:', len(r), r[:3])
