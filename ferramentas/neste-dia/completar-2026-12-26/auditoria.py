"""Auditoria do 'Neste dia' (só lê). Uso, na raiz: python3 -B ferramentas/neste-dia/completar-2026-12-26/auditoria.py [amostra|lista]"""
import json, os, random, re, sys
from collections import Counter, defaultdict
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(AQ, '..', '..', '..', 'v1')
D = json.load(open(V + '/neste-dia/neste-dia-dados.json', encoding='utf-8'))['fatos']; FR = json.load(open(V + '/neste-dia/neste-dia-fr.json', encoding='utf-8'))
def fnv(s):
    x = 0x811c9dc5; b = s.encode('utf-16-le')
    for i in range(0, len(b), 2): x ^= b[i] | (b[i + 1] << 8); x = (x * 0x01000193) & 0xffffffff
    return '%08x' % x
if 'amostra' in sys.argv:
    for f in sorted(random.Random(20261226).sample(D, 60), key=lambda f: (f['d'], f['y'])): print(f['d'], f['y'], f['k'], '|', f['t'][0], '|', f['p']['f'])
    sys.exit()
curto = lambda f: len(f['t'][0]) < 120                      # uma frase só, sem dizer por que importa
dias = Counter(f['d'] for f in D)
print('fatos', len(D), '| dias com menos de 3:', sorted(d for d, n in dias.items() if n < 3) or 'nenhum', '| dias no ano', len(dias))
print('sem foto', sum(not f.get('p') for f in D), '| foto sem autor', sum(not f['p'].get('a') for f in D), '| sem francês', sum(fnv(f['t'][0]) not in FR['t'] for f in D))
print('mês | fatos | sem contexto (<120 letras) | % | foto sem autor')
for m in range(1, 13):
    a = [f for f in D if f['d'][:2] == '%02d' % m]; c = sum(map(curto, a)); print('%02d | %d | %d | %d%% | %d' % (m, len(a), c, 100 * c / len(a), sum(not f['p'].get('a') for f in a)))
print('total sem contexto', sum(map(curto, D)))
if 'lista' in sys.argv:                                        # sem-contexto.tsv: do mais curto ao mais longo; última coluna = item da Linha do tempo que já tem texto longo nas 4 línguas
    T = json.load(open(V + '/linha-do-tempo/linha-do-tempo-dados.json', encoding='utf-8'))['itens']; DT = json.load(open(V + '/linha-do-tempo/linha-do-tempo-detalhes.json', encoding='utf-8'))['det']; by = {}
    for i in T:
        if i.get('d') and len([x for x in DT.get(i['id'], {}).get('lx') or [] if x]) >= 4: by.setdefault(i['d'], i['id'])
    with open(AQ + '/sem-contexto.tsv', 'w', encoding='utf-8') as s:
        for f in sorted(filter(curto, D), key=lambda f: len(f['t'][0])): print(f['d'], f['y'], len(f['t'][0]), by.get('%04d-%s' % (f['y'], f['d']), 'FALTA'), f['t'][0], sep='\t', file=s)
