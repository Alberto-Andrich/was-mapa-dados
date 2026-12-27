"""Gera os arquivos leves de contexto do 'Neste dia': um por mês e por língua (contexto/MM-pt|en|es|fr.json).
Uso, na raiz do repositório:  python3 -B ferramentas/neste-dia/contexto-2026-12-26/gerar.py [pasta-v1 lida] [pasta de saída]
Lê v1 (sem mudar nada) e escreve em para-v1/neste-dia/contexto. Rodar de novo sempre que o Neste dia ou a Linha do tempo mudarem.
Chave = FNV-1a do texto em português (unidades UTF-16, a mesma do francês). Texto mudou e não rodou de novo: o contexto some, nunca aparece trocado."""
import gzip, json, os, re, sys, unicodedata
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from textos8 import OITO
V = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQ, '..', '..', '..', 'v1')
S = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQ, 'para-v1', 'neste-dia', 'contexto')
LIMITE = 120; LG = ('pt', 'en', 'es', 'fr')          # o mesmo LIMITE está nos dois scripts (letras do texto em português)
le = lambda p: json.load(open(f'{V}/{p}', encoding='utf-8'))
def fnv(s):
    h = 0x811c9dc5; b = s.encode('utf-16-le')
    for i in range(0, len(b), 2): h = ((h ^ (b[i] | b[i + 1] << 8)) * 16777619) & 0xffffffff
    return '%08x' % h
def fr(s): s = re.sub(r' ([:;?!»%])', '\u00a0\\1', s).replace('« ', '«\u00a0'); return re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', s)
pal = lambda s: {w for w in re.findall(r'[a-z0-9]{5,}', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())}
F = le('neste-dia/neste-dia-dados.json')['fatos']; I = le('linha-do-tempo/linha-do-tempo-dados.json')['itens']; T = le('linha-do-tempo/linha-do-tempo-detalhes.json')['det']
por = {}
for i in I:
    if i.get('d') and len([x for x in T.get(i['id'], {}).get('lx') or [] if x]) == 4: por.setdefault(i['d'], []).append(i['id'])
out = {(m, l): {} for m in range(1, 13) for l in LG}; falta = []; n = 0
for f in F:
    t = f['t'][0]
    if len(t.encode('utf-16-le')) // 2 >= LIMITE: continue
    c = por.get('%04d-%s' % (f['y'], f['d']), []); igual = [x for x in c if T[x]['x'][0] == t]
    if not igual: igual = sorted((x for x in c if len(pal(t) & pal(' '.join([T[x]['x'][0], T[x]['h'][0], T[x]['lx'][0]]))) >= 2), key=lambda x: -len(pal(t) & pal(T[x]['x'][0])))   # mesmo dia e ano, e pelo menos 2 palavras em comum
    if igual: ps, i = [x.split('\n\n')[0].strip() for x in T[igual[0]]['lx']], igual[0]
    elif (f['d'], f['y']) in OITO: ps = OITO[f['d'], f['y']]; ps, i = ps[:3] + [fr(ps[3])], None
    else: falta.append((f['d'], f['y'], t)); continue
    n += 1
    for l, p in zip(LG, ps): out[int(f['d'][:2]), l][fnv(t)] = [p, i] if i else [p]
os.makedirs(S, exist_ok=True); tam = []
for (m, l), d in out.items():
    b = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode(); open('%s/%02d-%s.json' % (S, m, l), 'wb').write(b); tam.append((len(b), len(gzip.compress(b, 9)), '%02d-%s' % (m, l)))
print('fatos com contexto', n, '| sem contexto', falta or 'nenhum'); tam.sort()
print('arquivos', len(tam), '| KB por arquivo: menor %.1f, médio %.1f, maior %.1f' % (tam[0][0] / 1024, sum(x[0] for x in tam) / len(tam) / 1024, tam[-1][0] / 1024), '| com gzip: médio %.1f, maior %.1f' % (sum(x[1] for x in tam) / len(tam) / 1024, max(x[1] for x in tam) / 1024), '| total %.0f KB' % (sum(x[0] for x in tam) / 1024))
