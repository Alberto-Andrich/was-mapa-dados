"""Acrescenta fatos novos à Linha do tempo (dados, detalhes, francês) e o lugar deles ao Globo do Tempo.
Uso: python3 ferramentas/linha-do-tempo/adicionar.py <arquivo-do-grupo.py>
O arquivo do grupo define a lista F; cada item é um dicionário com:
  id, y, (d 'AAAA-MM-DD'), th, (th2), imp, k, x [pt,en,es,fr], h [pt,en,es,fr], lx [pt,en,es,fr],
  (dl [pt,en,es,fr]), l [{u, n:[pt,en,es,fr]}], img (arquivo do Commons), cr, (lug [lon,lat,precisão]).
Recusa ids repetidos. Depois rode ferramentas/globo_tempo.py."""
import json, sys, os, urllib.parse
R = os.path.join(os.path.dirname(__file__), '..', '..', 'v1')
def fnv(s):
    h = 0x811c9dc5
    for b in s.encode(): h ^= b; h = (h * 16777619) & 0xffffffff
    return '%08x' % h
def curto(s, n=60):
    s = s.rstrip('.')
    if len(s) <= n: return s
    c = s[:n].rsplit(' ', 1)[0].rstrip(',;:')
    return c + '…'
g = {}; exec(open(sys.argv[1], encoding='utf-8').read(), g); F = g['F']
pd, pdet, pfr, plug = (f'{R}/linha-do-tempo/linha-do-tempo-dados.json', f'{R}/linha-do-tempo/linha-do-tempo-detalhes.json',
                       f'{R}/linha-do-tempo/linha-do-tempo-fr.json', f'{R}/globo-tempo/lugares-fatos.json')
D = json.load(open(pd)); DET = json.load(open(pdet)); FR = json.load(open(pfr)); LUG = json.load(open(plug))
ids = {i['id'] for i in D['itens']}
for f in F:
    assert f['id'] not in ids, f['id']
    ids.add(f['id'])
    t = [curto(f['x'][i]) for i in range(4)]
    it = {'id': f['id'], 'y': f['y']}
    if f.get('d'): it['d'] = f['d']
    it.update({'th': f['th'], 'imp': f['imp'], 'k': f['k'], 't': t[:3]})
    if f.get('th2'): it['th2'] = f['th2']
    if f.get('dl'): it['dl'] = f['dl'][:3]; FR['t'][fnv(f['dl'][0])] = f['dl'][3]
    D['itens'].append(it)
    FR['t'][fnv(t[0])] = t[3]; FR['t'][fnv(f['x'][0])] = f['x'][3]
    ls = []
    for l in f.get('l', []):
        ls.append({'u': l['u'], 'n': l['n'][:3]}); FR['t'][fnv(l['n'][0])] = l['n'][3]
    q = urllib.parse.quote(f['img'].replace(' ', '_'))
    DET['det'][f['id']] = {'x': f['x'][:3], 'l': ls,
        'img': f'https://commons.wikimedia.org/wiki/Special:FilePath/{q}?width=900',
        'cr': f['cr'] + ' / Wikimedia Commons', 'fu': 'https://commons.wikimedia.org/wiki/File:' + f['img'].replace(' ', '_'),
        'imgo': f'https://commons.wikimedia.org/wiki/Special:FilePath/{q}?width=900', 'h': f['h'], 'lx': f['lx']}
    if f.get('lug'): LUG['f'][f['id']] = f['lug']
D['itens'].sort(key=lambda i: i['y'])
json.dump(D, open(pd, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(DET, open(pdet, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(FR, open(pfr, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(LUG, open(plug, 'w'), ensure_ascii=False, separators=(',', ':'))
print('itens', len(D['itens']), 'novos', len(F))
