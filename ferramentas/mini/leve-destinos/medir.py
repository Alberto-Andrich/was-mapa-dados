"""Tamanhos comprimidos (gzip 6) antes e depois."""
import glob, gzip, os, re, statistics as st
V = '/home/claude/was-mapa-dados/v1/mini'; S = os.path.dirname(os.path.abspath(__file__)) + '/saida/v1/mini'; g = lambda p: len(gzip.compress(open(p, 'rb').read(), 6))
for a, b, d in (('destinos-v93', 'destinos-v94', 'dados-destinos-1'), ('aventureiros-v9', 'aventureiros-v10', 'dados-aventureiros-1'), ('v133', 'monta-v1', '')):
    x, y = g(f'{V}/mini-mapa-{a}.js'), g(f'{S}/mini-mapa-{b}.js'); print(f'{a} {os.path.getsize(f"{V}/mini-mapa-{a}.js")} bytes, gzip {x} -> {b} {os.path.getsize(f"{S}/mini-mapa-{b}.js")} bytes, gzip {y} ({100 - y / x * 100:.1f}% menos)')
    if d:
        z = sorted((g(p), os.path.basename(p)) for p in glob.glob(f'{S}/{d}/*.json') if '/textos-' not in p); n = [q[0] for q in z]; print(f'   dados: {len(z)} arquivos, mediana {int(st.median(n))}, p95 {n[int(len(n) * .95)]}, maior {z[-1]} | textos', [(os.path.basename(p)[:9], g(p)) for p in sorted(glob.glob(f'{S}/{d}/textos-*'))])
