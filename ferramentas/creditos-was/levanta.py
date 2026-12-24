"""Levantamento sem rede: conta os créditos dos oito autores nos backups do CMS, nas galerias, nos arquivos atuais de v1/ e nas legendas traduzidas (i18n).
Uso: python3 ferramentas/creditos-was/levanta.py  (imprime Markdown). O CMS vivo só o modo teste do workflow conta."""
import collections, glob, json, os, re
from corpus import RAIZ, corpus
from creditos_was import trata
from regra import CLASSES, GRUPO, aplica
COL = {'6b0837c81c01a8c7356ac72e': 'Destinos', '6b0837c0a87db1ef502abe95': 'Grandes exploradores', '64deae254b5dc28b3180428d': 'Perfis de aventureiros', '64deae254b5dc28b318043cb': 'Livros'}
LIN = {'c2': 'pt', 'dc': 'en', 'dd': 'es', '1f': 'fr'}
V1 = ['legendas/wascredcards-12.json', 'legendas/waslegendas-1.0.25.js', 'home/wasreportagenshome-1.1.9.js', 'destinos/wasdestav-dados-2.json', 'sugestoes/wassugestoes03.json',
      'exploradores/cat/oceanos-e-navegacao.json', 'mapa-aventura/exploradores/exploradores-2-*.json', 'mapa-aventura/guias/fotos/*-2.json', 'linha-do-tempo/linha-do-tempo-detalhes.json',
      'livros/wasmos47.json', 'livros/wasmos6.json', 'site/wasmosaico-1.0.5.js', 'mini/mini-mapa-v136.js', 'busca/indice.json', 'mapa-rotas.json', 'mapa-expedicoes-was.json', 'teaser/teaser-3.1.13.js']
tab, ex = collections.defaultdict(collections.Counter), collections.defaultdict(collections.OrderedDict)
def soma(tipo, achados, onde):
    for x in (a[1] if isinstance(a, tuple) else a for a in achados):
        for p in x['pessoas']: tab[tipo][x['classe'], p] += 1
        if x['classe'] != 'texto': ex[tipo, x['classe']].setdefault(re.sub(r'\s+', ' ', x['antes'])[-150:], []).append(onde)
def folhas(j, k=''):
    if isinstance(j, dict):
        for a, b in j.items(): yield from folhas(b, a)
    elif isinstance(j, list):
        for b in j: yield from folhas(b, k)
    elif isinstance(j, str): yield k, j
def le(p): return open(p, encoding='utf-8').read()
def arquivo(p):
    t = le(p)
    fs = list(folhas(json.loads(t))) if p.endswith('.json') else [('', a or b) for a, b in re.findall(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'', t)]
    return [x for k, s in fs for x in aplica(s, bool(re.match(rf'(?:{GRUPO.pattern})\s*/', s)) or 'wascredcards' in p or k == 'cr')[1]]

for o, col, i, l, c, v, s in corpus():
    if isinstance(v, str) and GRUPO.search(v.replace('&nbsp;', ' ')): soma('CMS: ' + COL.get(col, col), trata({c: v})[1], f'{s if s != "?" else i} {LIN.get(l[-2:], l[-4:])} {c}')
for g, ls in json.load(open(RAIZ + '/backup-webflow/galerias-revisao-2026-12-15/titulos-antes.json')).items():
    for l, f in ls.items(): soma('CMS: Galerias (backup de 15/12)', trata({'copyright': f.get('copyright') or ''})[1], f'{g} {l}')
for pad in V1:
    for p in sorted(glob.glob(f'{RAIZ}/v1/{pad}')): soma('v1/' + pad, arquivo(p), os.path.basename(p))
for p in sorted(glob.glob(RAIZ + '/i18n/legendas/*.json')):
    n = os.path.basename(p)
    if n.startswith('mundo-was_') or n.startswith('conteudo_'): continue  # cópias com o endereço antigo
    soma('i18n/legendas (reportagens fixas, traduções)', arquivo(p), n)
print('| onde | classe | por pessoa |\n|---|---|---|')
for t, c in tab.items():
    for k in CLASSES:
        d = {p: q for (z, p), q in c.items() if z == k}
        if d and k != 'texto': print(f'| {t} | {k} | ' + '; '.join(f'{p}: {q}' for p, q in sorted(d.items())) + ' |')
print('\n## Exemplos\n')
for (t, k), d in ex.items():
    print(f'### {t} · {k} ({len(d)} textos diferentes)')
    for a, w in list(d.items())[:12]: print(f'- {a}  ({len(w)}x; {w[0]})')
