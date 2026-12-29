"""Transforma origem/<nome>.txt (4 línguas em linhas seguidas: pt, en, es, fr) em <nome>.py, com P no mesmo molde de exploradores-duelos-d. Sem rede, só grava nesta pasta.
Uso, na raiz: python3 -B ferramentas/pessoas-das-reportagens-2026-12-29/montar_perfis.py [nome ...]"""
import os, pprint, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '../..')); sys.path.insert(0, R + '/ferramentas/exploradores')
LG = ('pt', 'en', 'es', 'fr')
CATN = {'Ciência': ('Ciência', 'Science', 'Ciencia', 'Science'), 'Montanhas': ('Montanhas', 'Mountains', 'Montañas', 'Montagnes'), 'Espaço e estratosfera': ('Espaço e estratosfera', 'Space and stratosphere', 'Espacio y estratosfera', 'Espace et stratosphère')}
CATID = {l.rsplit(' ', 1)[0]: l.rsplit(' ', 1)[1].strip() for l in open(R + '/ferramentas/exploradores/CATEGORIAS.md', encoding='utf-8') if re.search(r' [0-9a-f]{32}\s*$', l)}
FT = {'pt': 'Fontes consultadas em 28 e 29 de dezembro de 2026: ', 'en': 'Sources consulted on 28 and 29 December 2026: ', 'es': 'Fuentes consultadas el 28 y el 29 de diciembre de 2026: ', 'fr': 'Sources consultées les 28 et 29 décembre 2026 : '}
def arr(s, l):
    s = s.strip().replace("'", '’')
    if l == 'fr':
        p = re.split(r'(\|/[^\]]+\]\])', s)
        s = ''.join(x if i % 2 else re.sub(r'\s*([;?!»]|:(?=\s|$))', '\u00a0\\1', re.sub(r'«\s*', '«\u00a0', x)) for i, x in enumerate(p))
    return s
def L(xs): assert len(xs) == 4, xs; return {l: arr(x, l) for l, x in zip(LG, xs)}
def quatro(ls, onde): assert len(ls) % 4 == 0, (onde, len(ls), ls[-1][:80]); return [L(ls[i:i + 4]) for i in range(0, len(ls), 4)]
def barra(l, n): x = [y.strip() for y in l.split(' | ')]; assert len(x) == n, l; return x
def le(p):
    b = []
    for l in open(p, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        if l.startswith('@'): b.append((l[1:].split(), []))
        else: b[-1][1].append(l)
    return b
def faz(n):
    P = dict(secoes=[], certezas={}); M = {}
    for (tag, *a), ls in le(f'{B}/origem/{n}.txt'):
        if tag == 'meta': M = dict((x.split('=', 1)[0].strip(), x.split('=', 1)[1].strip()) for x in ls)
        elif tag in ('resumo', 'seo_t', 'seo_d', 'headline', 'lead', 'porque', 'nacionalidade'): P[tag] = quatro(ls, tag)[0]
        elif tag == 'fatos': P['fatos'] = quatro(ls, tag); 
        elif tag in ('foto', 'foto2'): q = quatro(ls, tag); P[tag] = dict(alt=q[0], cap=q[1])
        elif tag == 's':
            q = quatro(ls, a[0]); s = dict(id=a[0], h2=q[0], ps={l: [x[l] for x in q[1:]] for l in LG})
            for k in a[1:]: s[k] = 1
            P['secoes'].append(s)
        elif tag == 'stats': P['stats'] = [[(L([x[0]] * 4) if '/' not in x[0] else L(x[0].split('/'))), L(x[1:])] for x in (barra(l, 5) for l in ls)]
        elif tag == 'tl': P['tl'] = [[(x[0] if '/' not in x[0] else L(x[0].split('/'))), L(x[1:])] for x in (barra(l, 5) for l in ls)]
        elif tag in ('confirmado', 'nao', 'espec'): q = quatro(ls, tag); P['certezas'][tag] = {l: [x[l] for x in q] for l in LG}
        elif tag == 'mapa':
            q = quatro(ls, tag); pts = []; bb = [float(x) for x in M['bbox'].split(',')]
            for x in M['pts'].split(';'):
                v = x.strip().split(','); nm = v[2].split('/'); pts.append([float(v[0]), float(v[1]), nm * 4 if len(nm) == 1 else nm, v[3] if len(v) > 3 else 'r'])
            rt = [[[float(c) for c in p.split(',')] for p in r.split()] for r in M.get('rotas', '').split(';') if r.strip()]
            P['mapa'] = dict(h2=q[0], txt=q[1], alt=q[2], cap=q[3], spec=dict(proj='merc', bbox=bb, W=1000, tracejado=True, rotas=rt, pts={l: [[p[0], p[1], p[2][i], p[3]] for p in pts] for i, l in enumerate(LG)}))
        elif tag == 'feitos': q = quatro(ls, tag); P['feitos'] = [[q[i], q[i + 1]] for i in range(0, len(q), 2)]
        elif tag == 'legado': q = quatro(ls, tag); P['legado'] = {l: [x[l] for x in q] for l in LG}
        elif tag == 'botoes': P['botoes'] = [[L(x[1:]), x[0]] for x in (barra(l, 5) for l in ls)]
        elif tag == 'fontes': q = quatro(ls, tag)[0]; P['fontes'] = {l: FT[l].replace('2026 :', '2026\u00a0:') + q[l] for l in LG}
        else: raise SystemExit((n, tag))
    c1 = M['categorias'].split(',')[0].strip(); anos = f"{M['nasc'][:4]}–{M['morte'][:4]}" if M['morte'] else None
    desde = anos and {l: anos for l in LG} or {'pt': 'nasc. ' + M['nasc'][:4], 'en': 'b. ' + M['nasc'][:4], 'es': 'n. ' + M['nasc'][:4], 'fr': 'née en ' + M['nasc'][:4]}
    out = dict(nome=M['nome'], slug=M['slug'], genero=M['genero'], nome_curto={l: M['curto'] for l in LG}, cat_id=CATID[c1], categorias=M['categorias'], cat_nome=dict(zip(LG, CATN[c1])),
               kicker={l: f'{x} · {desde[l]}' for l, x in zip(LG, CATN[c1])}, ordem={l: M['ordem'] for l in LG}, paises=M['paises'], pais_principal=M['pais'], nasc=M['nasc'], morte=M['morte'], sameAs=M['sameAs'].split(), publicado_em='2026-12-29T12:00:00',
               imgs=dict(main=n + '-1', sec=n + '-2'), **P)
    out['creditos'] = [dict(txt=P['foto']['cap'], arquivo=M['arq1']), dict(txt=P['foto2']['cap'], arquivo=M['arq2'])]
    open(f'{B}/{n}.py', 'w', encoding='utf-8').write(f"# {M['nome']}: gerado por montar_perfis.py a partir de origem/{n}.txt (corrigir lá, não aqui). Fontes em FONTES.md, fotos em FOTOS.md.\nP = " + pprint.pformat(out, width=220, sort_dicts=False) + '\n')
if __name__ == '__main__':
    for n in sys.argv[1:] or sorted(f[:-4] for f in os.listdir(B + '/origem') if f.endswith('.txt')): faz(n); print('feito', n)
