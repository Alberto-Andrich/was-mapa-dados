"""Soma eventos.json ao conteúdo ATUAL da Linha do tempo e do Neste dia. Só soma; 'desfazer' tira só o que somou.
Os arquivos têm endereço fixo (as páginas, o Plantão e o workflow "Fotos leves" leem e reescrevem estes nomes): por isso não há versão nova deles.
Uso, na raiz, depois de git pull:  python3 -B ferramentas/exploradores-30b-2027-01-01/aplicar-eventos.py [mostrar|aplicar|desfazer] [letras]
Sem letra: todos. Cada lote só depois de os perfis dele estarem no ar. Em fato antigo, o link novo entra no fim da lista"""
import json, os, re, struct, sys, urllib.parse
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); modo = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'; assert modo in ('mostrar', 'aplicar', 'desfazer')
V = V0 = os.path.normpath(os.path.join(AQ, '..', '..', 'v1')); CF = json.load(open(AQ + '/lote.json', encoding='utf-8')); LO = CF['lotes']; QUEM = {n for l in (sys.argv[2] if len(sys.argv) > 2 else CF['padrao']) for n in LO[l]}
J = lambda p: json.load(open(p, encoding='utf-8')); E = J(AQ + '/eventos.json'); E['eventos'] = [e for e in E['eventos'] if e['n'] in QUEM]; E['ligar'] = [g for g in E['ligar'] if g['n'] in QUEM]
A = {k: f'{V}/{p}' for k, p in dict(D='linha-do-tempo/linha-do-tempo-dados.json', DET='linha-do-tempo/linha-do-tempo-detalhes.json', FR='linha-do-tempo/linha-do-tempo-fr.json', ND='neste-dia/neste-dia-dados.json', NF='neste-dia/neste-dia-fr.json', LUG='globo-tempo/lugares-fatos.json').items()}
X = {k: J(p) for k, p in A.items()}; D, DET, FR, ND, NF, LUG = (X[k] for k in ('D', 'DET', 'FR', 'ND', 'NF', 'LUG'))
def fnv(bs):
    h = 0x811c9dc5
    for b in bs: h = ((h ^ b) * 16777619) & 0xffffffff
    return '%08x' % h
f8 = lambda s: fnv(s.encode())                                                        # Linha do tempo: bytes UTF-8
f16 = lambda s: fnv(struct.unpack('<%dH' % (len(s.encode('utf-16-le')) // 2), s.encode('utf-16-le')))  # Neste dia: unidades UTF-16
def curto(s, n=60):
    s = s.rstrip('.')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
def chave(f):
    f = f.replace(' ', '_'); h = 5381
    for c in f: h = ((h * 33) ^ ord(c)) & 0xffffffff
    return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', f))[:60] + '-' + format(h, 'x')
def poe(m, k, v):
    assert m.get(k, v) == v, (k, m[k], v); m[k] = v
ids = {i['id']: i for i in D['itens']}; pares = {(f['d'], f['y']): f for f in ND['fatos']}; novos = 0
for e in E['eventos']:
    y, md = int(e['d'][:4]), e['d'][5:]; t = [curto(s) for s in e['x']]  # md vazio = só o ano
    if modo == 'desfazer':
        D['itens'] = [i for i in D['itens'] if i['id'] != e['id']]; DET['det'].pop(e['id'], None); LUG['f'].pop(e['id'], None)
        ND['fatos'] = [f for f in ND['fatos'] if not (f['d'] == md and f['y'] == y and f['t'][0] == e['x'][0])]
        for s in (t[0], e['x'][0], *(e.get('dl') or [])[:1]): FR['t'].pop(f8(s), None)
        NF['t'].pop(f16(e['x'][0]), None); continue
    if e['id'] in ids: print(e['id'], 'já está'); continue
    assert not md or (md, y) not in pares and all(i.get('d') != e['d'] for i in D['itens']), ('data já ocupada, conferir', e['id'], e['d'])
    q = urllib.parse.quote(e['img'].replace(' ', '_')); u = f'https://commons.wikimedia.org/wiki/Special:FilePath/{q}?width=900'
    foto = f'{V0}/leves-h/{chave(e["img"])}-1600.webp'
    if modo == 'mostrar' and not os.path.exists(foto): print('falta a foto', e['id'], e['d'], e['h'][0]); novos += 1; continue
    im = Image.open(foto); l3 = [dict(u=l['u'], n=l['n'][:3]) for l in e['l']]
    m, d = (int(md[:2]), int(md[3:])) if md else (1, 1)
    D['itens'].append(dict(id=e['id'], y=round(y + (m - 1) / 12 + (d - 1) / 365, 4), **({'d': e['d']} if md else {}), **({'dl': e['dl'][:3]} if e.get('dl') else {}), th=e['th'], imp=e['imp'], k=e['k'], t=t[:3])); (md or D['itens'][-1].update(y=y))
    DET['det'][e['id']] = dict(x=e['x'][:3], l=l3, img=u, cr=(e['a'] + ' / ' if e['a'] else '') + e['c'] + ' / Wikimedia Commons', fu='https://commons.wikimedia.org/wiki/File:' + e['img'].replace(' ', '_'), imgo=u, h=e['h'], lx=e['lx'])
    if e.get('dl'): poe(FR['t'], f8(e['dl'][0]), e['dl'][3])  # data em texto
    poe(FR['t'], f8(t[0]), t[3]); poe(FR['t'], f8(e['x'][0]), e['x'][3])
    for l in e['l']: poe(FR['t'], f8(l['n'][0]), l['n'][3]); NF['l'].setdefault(l['u'], l['n'][3])
    if e['lug']: LUG['f'][e['id']] = e['lug']
    if md: ND['fatos'].append(dict(d=md, y=y, k=e['k'], t=e['x'][:3], l=l3, p=dict(f=e['img'].replace(' ', '_'), r=round(im.width / im.height, 3), a=e['a'], c=e['c'])))
    if md: poe(NF['t'], f16(e['x'][0]), e['x'][3])
    novos += 1; print(e['id'], e['d'], e['k'], e['h'][0])
for g in E['ligar']:
    u, l3 = g['l']['u'], dict(u=g['l']['u'], n=g['l']['n'][:3]); alvos = [('LT ' + g['lt'], DET['det'][g['lt']])] if g['lt'] else []
    if g['nd']: md, y = g['nd'].split(); alvos.append(('ND ' + g['nd'], pares[(md, int(y))]))
    for onde, f in alvos:
        assert g['tem'] in json.dumps(f, ensure_ascii=False), (onde, g['tem'])
        tem = any(x['u'] == u for x in f.get('l', []))
        if modo == 'desfazer': f['l'] = [x for x in f['l'] if x['u'] != u]
        elif not tem: f.setdefault('l', []).append(l3)
        print(onde, 'já tinha' if tem else 'link', u)
    if modo != 'desfazer': poe(FR['t'], f8(g['l']['n'][0]), g['l']['n'][3]); NF['l'].setdefault(u, g['l']['n'][3])
D['itens'].sort(key=lambda i: i['y']); ND['fatos'].sort(key=lambda f: (f['d'], f['y']))
if modo != 'mostrar':
    for k, p in A.items(): open(p, 'w', encoding='utf-8').write(json.dumps(X[k], ensure_ascii=False, separators=(',', ':')))
print(modo, '| novos', novos, '| Linha do tempo', len(D['itens']), '| Neste dia', len(ND['fatos']))
