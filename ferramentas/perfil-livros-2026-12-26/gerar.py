"""python3 -B ferramentas/perfil-livros-2026-12-26/gerar.py : confere as provas e grava v1/livros/perfil-para-ler-1.json (nao sobrescreve arquivo publicado diferente: crie -2)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados_locais import A, B, norm, R as RAIZ
from relacoes import R
erros = []
for s, ls in R.items():
    if s not in A: erros.append(f'{s}: sem texto local'); continue
    p = norm(' '.join(v for v in A[s].values() if isinstance(v, str)))
    for b, mot, rp, rl in ls:
        if b not in B: erros.append(f'{s}: livro {b} nao existe'); continue
        l = norm((B[b]['n'] or '') + ' ' + (B[b]['pq'] or ''))
        if not re.search(rp, p): erros.append(f'{s} x {b}: "{rp}" nao esta no perfil')
        if not re.search(rl, l): erros.append(f'{s} x {b}: "{rl}" nao esta no livro: {l[:120]}')
print(len(R), 'perfis;', sum(len(x) for x in R.values()), 'pares;', len({b for x in R.values() for b, *_ in x}), 'livros;', len(erros), 'erros'); print('\n'.join(erros)); print('sem lista:', sorted(set(A) - set(R)))
if erros: sys.exit(1)
json.dump({'v': 1, 'p': {s: [x[0] for x in ls] for s, ls in R.items()}}, open(RAIZ + 'v1/livros/perfil-para-ler-1.json', 'w'), separators=(',', ':'))
