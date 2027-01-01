"""Tamanhos antes e depois. gzip 6 e, se houver, brotli."""
import glob, gzip, os, statistics as st, subprocess
V = '/home/claude/was-mapa-dados/v1/mini/mini-mapa-v157.js'; S = os.path.dirname(os.path.abspath(__file__)) + '/saida/v1/mini'
try: import brotli; br = lambda b: len(brotli.compress(b, quality=5))
except ImportError: br = None
nb = lambda ps: list(map(int, subprocess.run(['node', '-e', "const z=require('zlib'),f=require('fs');for(const p of f.readFileSync(0,'utf8').trim().split('\\n'))console.log(z.brotliCompressSync(f.readFileSync(p),{params:{[z.constants.BROTLI_PARAM_QUALITY]:5}}).length)"], input='\n'.join(ps), capture_output=True, text=True, check=True).stdout.split()))
def m(ps): return [os.path.getsize(p) for p in ps], [len(gzip.compress(open(p, 'rb').read(), 6)) for p in ps], nb(ps)
def d(n, ps):
    for t, x in zip(('cru', 'gzip', 'brotli5'), m(ps)): x = sorted(x); print(f'{n:9} {t:8} n={len(x)} mediana={int(st.median(x))} p95={x[int(len(x)*.95)]} max={x[-1]} soma={sum(x)}')
d('v157', [V]); d('v158', [S + '/mini-mapa-v158.js']); d('paginas', [p for p in glob.glob(S + '/dados-1/*.json') if '/textos-' not in p]); d('textos', glob.glob(S + '/dados-1/textos-*'))
for k in ('jean-francois-de-la-perouse', 'matthew-flinders', 'apsley-cherry-garrard'): d(k[:9], glob.glob(f'{S}/dados-1/{k}-????????.json'))
