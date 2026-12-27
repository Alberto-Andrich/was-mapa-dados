"""Trava da fila exploradores-2200-rotulo. Uso: python3 confere_rotulo.py <fila> <cópia .json.gz do gravar.py em teste>.
Cada "antes" tem de existir UMA vez e o "depois" nenhuma. Também diz em quais itens o texto mudou desde a leitura (ex.: fila so-ano), sem mostrar o texto."""
import gzip, hashlib, json, sys
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
fila = json.load(open(sys.argv[1], encoding='utf-8')); at = {(x['id'], x['cmsLocaleId']): x for x in json.load(gzip.open(sys.argv[2], 'rt', encoding='utf-8'))}
ruins, mudou = [], []
for it in fila['itens']:
    a = at.get((it['id'], it['cmsLocaleId'])) or {}; fd = a.get('fieldData'); q = it['slug'] + ' ' + it['lingua']
    if not fd or a.get('novo'): ruins.append((q, 'item não lido')); continue
    c = fd.get('corpo') or ''
    if fd.get('slug') != it['slug']: ruins.append((q, 'outro item'))
    for t in it['trocas']:
        if c.count(t['antes']) != 1 or t['depois'] in c: ruins.append((q, c.count(t['antes']), t['antes'][:60]))
    if h(c) != it['lido_sha256']['corpo']: mudou.append(q)
if ruins: print('NÃO GRAVE:'); [print(' ', *r) for r in ruins]; sys.exit(1)
print('PODE GRAVAR', len(fila['itens']), 'itens conferidos')
if mudou: print('Texto mudou desde a leitura (normal se a so-ano já foi gravada):', ', '.join(mudou))
