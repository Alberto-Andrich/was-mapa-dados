"""Lote de 26/12/2026 do 'Neste dia': fatos novos, correções e datas trocadas (textos.py). Só mexe no que está listado e sobre o conteúdo ATUAL.
Uso, na raiz do repositório, depois de git pull:  python3 -B ferramentas/neste-dia/completar-2026-12-26/aplicar.py [mostrar|aplicar|desfazer] [pasta-v1]
Os arquivos de dados têm nome fixo (páginas, Plantão e "Fotos leves" leem esses nomes): são reescritos no lugar, sem versão nova.
'aplicar' grava desfazer.json ao lado deste arquivo; 'desfazer' devolve só o que este lote mudou."""
import json, os, re, sys, urllib.parse
from collections import Counter
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from textos import NOVOS, CORRIGIR, COPIAR_DA_LINHA, TEXTO_LONGO
modo = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'; assert modo in ('mostrar', 'aplicar', 'desfazer')
V = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQ, '..', '..', '..', 'v1'); DESF = os.path.join(AQ, 'desfazer.json')
A = dict(ND='neste-dia/neste-dia-dados.json', NF='neste-dia/neste-dia-fr.json', D='linha-do-tempo/linha-do-tempo-dados.json', DET='linha-do-tempo/linha-do-tempo-detalhes.json', LF='linha-do-tempo/linha-do-tempo-fr.json')
X = {k: json.load(open(f'{V}/{p}', encoding='utf-8')) for k, p in A.items()}; ND, NF, D, DET, LF = (X[k] for k in ('ND', 'NF', 'D', 'DET', 'LF'))
def fnv(us):
    h = 0x811c9dc5
    for u in us: h = ((h ^ u) * 16777619) & 0xffffffff
    return '%08x' % h
f8 = lambda s: fnv(s.encode())                                                                    # Linha do tempo: bytes UTF-8
def f16(s): b = s.encode('utf-16-le'); return fnv(b[i] | b[i + 1] << 8 for i in range(0, len(b), 2))  # Neste dia: unidades UTF-16
def fr(s):                                                                                        # espaço que não quebra, no francês
    s = re.sub(r' ([:;?!»%])', '\u00a0\\1', s).replace('« ', '«\u00a0'); return re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', s)
def curto(s, n=60):
    s = s.rstrip('.'); return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
def grava():
    ND['fatos'].sort(key=lambda f: (f['d'], f['y'])); D['itens'].sort(key=lambda i: i['y'])
    for k, p in A.items(): open(f'{V}/{p}', 'w', encoding='utf-8').write(json.dumps(X[k], ensure_ascii=False, separators=(',', ':')))
def fim():
    c = Counter(f['d'] for f in ND['fatos']); print(modo, '| Neste dia', len(ND['fatos']), '| Linha do tempo', len(D['itens']), '| dias com menos de 3:', sorted(k for k, n in c.items() if n < 3) or 'nenhum')
itens = {i['id']: i for i in D['itens']}; det = DET['det']
if modo == 'desfazer':
    R = json.load(open(DESF, encoding='utf-8'))
    for novo, velho in reversed(R['fatos']):                                # velho = null: fato novo, sai
        i = next(i for i, f in enumerate(ND['fatos']) if f['t'][0] == novo)
        if velho: ND['fatos'][i] = velho
        else: del ND['fatos'][i]
    for k, campos in R['itens'].items(): itens[k].update(campos)
    for k, campos in R['det'].items(): det[k].update(campos)
    for k in R['nf']: NF['t'].pop(k, None)
    for k in R['lf']: LF['t'].pop(k, None)
    grava(); fim(); sys.exit()
R = dict(fatos=[], itens={}, det={}, nf=[], lf=[])
cp = lambda o: json.loads(json.dumps(o))
def poe(m, k, v, r):
    if k in m: assert m[k] == v, (k, m[k], v)
    else: m[k] = v; r.append(k)
def links(l): return [dict(u=x['u'], n=x['n'][:3]) for x in l]
def linkfr(l):
    for x in l: NF['l'].setdefault(x['u'], x['n'][3])
def muda(f, t, d=None, l1=None):
    velho = cp(f); f['t'] = t[:3]; poe(NF['t'], f16(t[0]), t[3], R['nf'])
    if d: f['d'] = d
    if l1 and all(x['u'] != l1['u'] for x in f['l']): f['l'] = links([l1]) + f['l']; linkfr([l1])
    R['fatos'].append([t[0], velho]); print(velho['d'] + (' -> ' + d if d else ''), f['y'], '|', velho['t'][0][:60], '=>', t[0][:90])
def acha(d, y, comeco):
    a = [f for f in ND['fatos'] if f['d'] == d and f['y'] == y and f['t'][0].startswith(comeco)]; assert len(a) == 1, ('fato não achado: já aplicado ou mudou', d, y, comeco); return a[0]
print('== novos')
for d, y, k, t, l, (arq, w, h, a, c) in NOVOS:
    t = t[:3] + [fr(t[3])]; assert not any(f['d'] == d and f['y'] == y for f in ND['fatos']), ('já existe', d, y)
    p = dict(f=arq.replace(' ', '_'), r=round(w / h, 3), a=a, c=c)
    if not a: del p['a']
    ND['fatos'].append(dict(d=d, y=y, k=k, t=t[:3], l=links(l), p=p)); linkfr(l); poe(NF['t'], f16(t[0]), t[3], R['nf']); R['fatos'].append([t[0], None]); print(d, y, k, '|', t[0][:90])
print('== copiados da Linha do tempo (texto já revisado lá)')
for i in COPIAR_DA_LINHA:
    x = det[i]['x']; dt = itens[i]['d']; y = int(dt[:-6]); a = [f for f in ND['fatos'] if f['d'] == dt[-5:] and f['y'] == y]
    if len(a) > 1: a = [f for f in a if f['l'] == det[i].get('l') and f['k'] == itens[i]['k']] or a
    if len(a) > 1: a = [f for f in a if f['t'][0][:12] == x[0][:12]]
    assert len(a) == 1, (i, dt, len(a)); f = LF['t'].get(f8(x[0])); assert f, ('sem francês', i); muda(a[0], x + [f])
print('== corrigidos')
for d, y, comeco, m in CORRIGIR:
    t = m['t'][:3] + [fr(m['t'][3])]; velho0 = acha(d, y, comeco)['t'][0]; muda(acha(d, y, comeco), t, m.get('d'), m.get('l1'))
    if 'lt' not in m: continue
    it, de = itens[m['lt']], det[m['lt']]; assert de['x'][0] == velho0, ('Linha do tempo mudou', m['lt'])
    R['itens'][m['lt']] = cp({k: it[k] for k in ('t', 'd', 'y')}); R['det'][m['lt']] = cp({k: de[k] for k in ('x', 'h', 'l', 'lx')})
    de['x'] = t[:3]; c = [curto(s) for s in t]; it['t'] = c[:3]; poe(LF['t'], f8(t[0]), t[3], R['lf'])
    if f8(c[0]) not in LF['t']: poe(LF['t'], f8(c[0]), c[3], R['lf'])   # começo igual ao de antes: o título curto em francês já serve
    if 'h' in m: de['h'] = m['h']
    if 'l1' in m: de['l'] = links([m['l1']]) + de['l']; poe(LF['t'], f8(m['l1']['n'][0]), m['l1']['n'][3], R['lf'])
    if 'd' in m: mm, dd = map(int, m['d'].split('-')); it['d'] = '%04d-%s' % (y, m['d']); it['y'] = round(y + (mm - 1) / 12 + (dd - 1) / 365, 4)
for i, trocas in TEXTO_LONGO:
    R['det'].setdefault(i, {}).setdefault('lx', cp(det[i]['lx']))
    for n, (de, para) in enumerate(trocas): assert det[i]['lx'][n].count(de) == 1, (i, n, de); det[i]['lx'][n] = det[i]['lx'][n].replace(de, para)
if modo == 'aplicar':
    if os.path.exists(DESF): sys.exit('desfazer.json já existe: o lote já foi aplicado')
    json.dump(R, open(DESF, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); grava()
fim()
