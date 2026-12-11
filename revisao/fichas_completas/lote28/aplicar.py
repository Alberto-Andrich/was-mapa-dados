"""Aplica textos completos às fichas de uma linha ("ta":1).
Uso: python3 aplicar.py REPO modulo1 [modulo2 ...]  (cada módulo define TX = {"ARQ/QID": {lang: {r,h,ff?,at}}})
Confere: 4 idiomas, campos r/h/at, francês sem ; : ! ? « », números >= 1000 com espaço fino (NBSP) no francês.
Guarda a versão anterior de cada ficha em revisao/fichas_completas/antes/<ARQ>_<QID>.json."""
import json, re, sys, os, importlib.util
REPO = sys.argv[1]
TX = {}
for m in sys.argv[2:]:
    spec = importlib.util.spec_from_file_location(os.path.basename(m)[:-3], m)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    TX.update(mod.TX)

def fr_nbsp(s):
    return re.sub(r'(\d) (\d{3})(?!\d)', '\\1\u00a0\\2', s)

erros = []
for key, t in TX.items():
    for l in ('pt', 'en', 'es', 'fr'):
        if l not in t: erros.append(f'{key}: falta {l}'); continue
        for c in ('r', 'h', 'at'):
            if not t[l].get(c): erros.append(f'{key} {l}: falta {c}')
    if set(t) - {'pt', 'en', 'es', 'fr'}: erros.append(f'{key}: idioma estranho')
    if any(('ff' in t[l]) != ('ff' in t['pt']) for l in t): erros.append(f'{key}: ff desigual')
    if any(len(t[l]['at']) != len(t['pt']['at']) for l in t): erros.append(f'{key}: at desigual')
    fr = t['fr']
    for k, v in fr.items():
        for s in (v if isinstance(v, list) else [v]):
            if re.search(r'[;:!?«»]', s): erros.append(f'{key} fr {k}: pontuação proibida: {s[:60]}')
if erros:
    print('\n'.join(erros)); sys.exit(1)

por_arq = {}
for key in TX:
    a, q = key.split('/'); por_arq.setdefault(a, []).append(q)
os.makedirs(f'{REPO}/revisao/fichas_completas/antes', exist_ok=True)
n = 0
for a, qs in por_arq.items():
    p = f'{REPO}/v1/fichas/{a}.json'
    d = json.load(open(p))
    for q in qs:
        v = d[q]
        if v.get('ta') != 1: print('AVISO: já não é ta:1', a, q)
        json.dump({q: v}, open(f'{REPO}/revisao/fichas_completas/antes/{a}_{q}.json', 'w'), ensure_ascii=False)
        t = json.loads(json.dumps(TX[f'{a}/{q}']))
        for k, val in t['fr'].items():
            t['fr'][k] = [fr_nbsp(x) for x in val] if isinstance(val, list) else fr_nbsp(val)
        v['t'] = t
        v.pop('ta', None)
        n += 1
    txt = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w').write(txt)
print('fichas atualizadas:', n)
