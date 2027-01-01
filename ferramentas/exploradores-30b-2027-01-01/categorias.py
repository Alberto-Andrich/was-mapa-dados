"""Base nova, cat-N nova e os 2 scripts de categoria em versão nova, só em saida/. Parte da base com mais registros e da cat de maior número em v1.
Na raiz: python3 -B ferramentas/exploradores-30b-2027-01-01/categorias.py [letras]. Sem letra, todos. Foto ausente: avisa e segue (só "montar.py ids" e conferir.py exigem).
A cat mais nova manda: se ela tiver um cartão diferente do da base, o da cat entra na base nova. Depois entra o retrato novo de Anésia Pinheiro Machado (anesia/anesia.json): foto, texto alternativo e crédito."""
import base64, glob, hashlib, json, os, re, shutil, sys
import comum
from comum import DATA, J, LG, R, S, W
import recortes30 as recortes
IDS = comum.le_ids()
q = comum.quais(); ns = comum.nomes(q); Ps = comum.carrega(ns); falta = []
for n, P in Ps.items():
    recortes.legendas(n, P)
    P['card'] = recortes.chaves(n, P)[0]['card']; falta += [P['card']] if not comum.tem(P['card'], 800) else []
CAT = R + '/ferramentas/exploradores/categorias'; V = R + '/v1/exploradores'; BASE = f'base-{DATA}-exploradores30b-{"".join(q).lower()}.json'
base0 = max((p for p in glob.glob(CAT + '/base-*.json') if os.path.basename(p) != BASE), key=lambda p: (len(J(p)), os.path.getmtime(p))); X = J(base0); n0 = len(X)
novos = {IDS.get(P['slug']) or 'ID:' + P['slug']: {'s': P['slug'], 'f': W + f"leves-h/{P['card']}-800.webp", 'c': [x.strip() for x in P['categorias'].split(',')],
         'L': {l: {'n': comum.ajustes.NOME_CMS.get(n, {}).get(l, P['nome']), 'k': P['kicker'][l], 'r': P['resumo'][l], 'a': comum.ajustes.ALT_CARD.get(n, P['foto']['alt'])[l], 'o': P['ordem'][l], 'cr': recortes.cap_card(n, P)[l]} for l in LG}} for n, P in Ps.items()}
if {v['s'] for v in X.values()} & {v['s'] for v in novos.values()} or set(X) & set(novos): raise SystemExit('id ou endereço já está na base')
X.update(novos)
for f in glob.glob(f'{S}/ferramentas/exploradores/categorias/base-*.json'): os.remove(f)
N = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(r'cat-(\d+)', d))); atual = {i['s']: i for f in os.listdir(f'{V}/cat-{N}') for i in J(f'{V}/cat-{N}/{f}')['itens']}
for v in X.values():
    i = atual.get(v['s'])
    if not i: continue
    d = [] if v.get('f', '') == i['f'] else ['foto']
    for l, t in i['L'].items():
        m_ = {x: y for x, y in t.items() if (v['L'].get(l) or {}).get(x) != y}
        if m_: v['L'].setdefault(l, {}).update(m_); d += [f'{l}.{x}' for x in m_]
    v['f'] = i['f']
    if d: print('da cat mais nova para a base:', v['s'], d)
AN = J(comum.B + '/anesia/anesia.json')['anesia-pinheiro-machado']['categoria aviacao (cat-N nova)']; a_ = [v for v in X.values() if v['s'] == 'anesia-pinheiro-machado']; assert len(a_) == 1; a_[0]['f'] = AN['f']; [a_[0]['L'][l].update(AN['L'][l]) for l in LG]
if not os.path.exists(comum.acha(AN['f'].split('.workers.dev/')[1])): falta.append('anesia-pinheiro-machado-cartao (-800; ver /home/claude/quatro-perfis/LEIA.md)')
D = f'{S}/v1/exploradores'; shutil.rmtree(D, ignore_errors=True); os.makedirs(f'{D}/cat-{N + 1}')
comum.grava('ferramentas/exploradores/categorias/' + BASE, X)
src = open(CAT + '/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
os.chdir(S); a = sys.argv; sys.argv = ['gerar_cat.py', S + '/ferramentas/exploradores/categorias/' + BASE]; exec(src.replace("out='v1/exploradores/cat'", f"out='v1/exploradores/cat-{N + 1}'"), {'__name__': 'gerar_cat'}); sys.argv = a; os.chdir(R)
antigas = set(os.listdir(f'{V}/cat-{N}')); assert antigas == set(os.listdir(f'{D}/cat-{N + 1}')), 'categoria a mais ou a menos'
for f in sorted(antigas):
    x, y = ({i['s']: i for i in J(f'{p}/{f}')['itens']} for p in (f'{V}/cat-{N}', f'{D}/cat-{N + 1}')); assert not set(x) - set(y) and all(y[s] == i for s, i in x.items() if s != 'anesia-pinheiro-machado'), (f, 'sumiu ou mudou alguém', [s for s in x if y.get(s) != x[s]])
    print(f'  {f}: {len(x)} -> {len(y)}', sorted(set(y) - set(x)))
for nm in ('categorias-exploradores', 'catgaleria'):
    v = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(nm + r'-1\.0\.(\d+)\.js', d))); s = open(f'{V}/{nm}-1.0.{v}.js', encoding='utf-8').read(); ca = re.findall(r'exploradores/cat-(\d+)/', s); assert len(ca) == 1, (nm, v, ca)  # os dois scripts podem ler cats diferentes
    s = s.split('\n', 1)[1].replace(f'exploradores/cat-{ca[0]}/', f'exploradores/cat-{N + 1}/'); p = f'{D}/{nm}-1.0.{v + 1}.js'
    open(p, 'w', encoding='utf-8').write(f'/* {nm} 1.0.{v + 1} ({DATA}): = 1.0.{v}, lendo v1/exploradores/cat-{N + 1} em vez da cat-{ca[0]} ({len(ns)} perfis novos). Desfazer: voltar para 1.0.{v}. */\n' + s)
    print(os.path.basename(p), 'sha384-' + base64.b64encode(hashlib.sha384(open(p, 'rb').read()).digest()).decode())
print('lotes', ''.join(q), '| base de partida', os.path.basename(base0), n0, '->', len(X))

print('\n'.join('FALTA a foto do cartão: ' + x for x in falta) or 'todos os cartões existem')
