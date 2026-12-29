"""Base nova, cat-N nova e os 2 scripts de categoria em versão nova, só em saida/. Parte da base com mais registros e da cat de maior número em v1.
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/categorias.py [letras]. Sem letra: só os lotes com todas as fotos. Rodar de novo se as fotos de Kimeu e Mary Leakey chegarem antes de instalar."""
import base64, glob, hashlib, json, os, re, shutil, sys
import comum
from comum import DATA, IDS, J, LG, R, S, W
q = comum.quais(); ns = comum.nomes(q); Ps = comum.carrega(ns); ruim = {P['slug']: comum.falta(n, P) for n, P in Ps.items() if comum.falta(n, P)}
if ruim: raise SystemExit(f'faltam fotos, nada gravado: {ruim}')
CAT = R + '/ferramentas/exploradores/categorias'; V = R + '/v1/exploradores'; BASE = f'base-{DATA}-integra-{"".join(q).lower()}.json'
base0 = max((p for p in glob.glob(CAT + '/base-*.json') if os.path.basename(p) != BASE), key=lambda p: (len(J(p)), os.path.getmtime(p))); X = J(base0); n0 = len(X)
novos = {IDS[P['slug']]['id']: {'s': P['slug'], 'f': W + f"leves-h/{P['card']}-800.webp", 'c': [x.strip() for x in P['categorias'].split(',')],
         'L': {l: {'n': P['nomes'][l], 'k': P['kicker'][l], 'r': P['resumo'][l], 'a': P['foto']['alt'][l], 'o': P['ordem'][l], 'cr': P['card_cr'][l]} for l in LG}} for P in Ps.values()}
if {v['s'] for v in X.values()} & {v['s'] for v in novos.values()} or set(X) & set(novos): raise SystemExit('id ou endereço já está na base')
X.update(novos)
for f in glob.glob(f'{S}/ferramentas/exploradores/categorias/base-*.json'): os.remove(f)
comum.grava('ferramentas/exploradores/categorias/' + BASE, X)
N = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(r'cat-(\d+)', d))); D = f'{S}/v1/exploradores'; shutil.rmtree(D, ignore_errors=True); os.makedirs(f'{D}/cat-{N + 1}')
src = open(CAT + '/gerar_cat.py', encoding='utf-8').read(); assert src.count("out='v1/exploradores/cat'") == 1
os.chdir(S); a = sys.argv; sys.argv = ['gerar_cat.py', S + '/ferramentas/exploradores/categorias/' + BASE]; exec(src.replace("out='v1/exploradores/cat'", f"out='v1/exploradores/cat-{N + 1}'"), {'__name__': 'gerar_cat'}); sys.argv = a; os.chdir(R)
antigas = set(os.listdir(f'{V}/cat-{N}')); assert antigas == set(os.listdir(f'{D}/cat-{N + 1}')), 'categoria a mais ou a menos'
for f in sorted(antigas):
    x, y = ({i['s']: i for i in J(f'{p}/{f}')['itens']} for p in (f'{V}/cat-{N}', f'{D}/cat-{N + 1}')); assert all(y.get(s) == i for s, i in x.items()), (f, 'sumiu ou mudou alguém', [s for s in x if y.get(s) != x[s]])
    print(f'  {f}: {len(x)} -> {len(y)}', sorted(set(y) - set(x)))
for nm in ('categorias-exploradores', 'catgaleria'):
    v = max(int(m[1]) for d in os.listdir(V) if (m := re.fullmatch(nm + r'-1\.0\.(\d+)\.js', d))); s = open(f'{V}/{nm}-1.0.{v}.js', encoding='utf-8').read(); assert s.count(f'cat-{N}/') == 1, (nm, v, 'não lê a cat mais nova')
    s = s.split('\n', 1)[1].replace(f'cat-{N}/', f'cat-{N + 1}/'); p = f'{D}/{nm}-1.0.{v + 1}.js'
    open(p, 'w', encoding='utf-8').write(f'/* {nm} 1.0.{v + 1} ({DATA}): = 1.0.{v}, lendo v1/exploradores/cat-{N + 1} ({len(ns)} perfis novos). Desfazer: voltar para 1.0.{v}. */\n' + s)
    print(os.path.basename(p), 'sha384-' + base64.b64encode(hashlib.sha384(open(p, 'rb').read()).digest()).decode())
print('lotes', ''.join(q), '| base de partida', os.path.basename(base0), n0, '->', len(X))
