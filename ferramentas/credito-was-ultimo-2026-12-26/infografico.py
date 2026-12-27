"""Refaz os 6 infográficos (e as 6 versões em pé) com a WAS por último no crédito, com o faz.py das sobras, sem mudar aquela pasta.
Uso: python3 -B infografico.py <pasta node_modules/@fontsource>. Sai em infograficos/ (nomes de sempre; o monta_v1.py põe o "-2")."""
import glob, json, os, runpy, sys
sys.dont_write_bytecode = True
AQ = os.path.dirname(os.path.abspath(__file__)); FZ = AQ + '/../sobras-2026-12-26/infograficos/'
sys.path[:0] = [AQ, FZ]
from regra import regra
import textos
N = 0
def anda(o):
    global N
    if isinstance(o, dict): return {k: anda(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return type(o)(anda(v) for v in o)
    if isinstance(o, str): n = regra(o); N += n != o; return n
    return o
textos.T = anda(textos.T); print('textos mudados:', N)
fontes = os.path.abspath(sys.argv[1]); os.makedirs(AQ + '/infograficos', exist_ok=True)
sys.argv = [FZ + 'faz.py', fontes, AQ + '/infograficos'] + sys.argv[2:]; runpy.run_path(FZ + 'faz.py', run_name='__main__')
from PIL import Image
M = {}
for p in glob.glob(AQ + '/infograficos/rota-polar-tres-barcos*'): os.remove(p)  # não tem crédito com barra: igual à publicada
for p in glob.glob(AQ + '/infograficos/*.webp'):
    b = os.path.basename(p)[:-5]; k, l, t = b.rsplit('-', 2)
    if t in ('1920', '1080'): M.setdefault(k, set()).add(Image.open(p).size)
assert all(len(v) == 1 for v in M.values()), M
json.dump({k: list(v)[0] for k, v in M.items()}, open(AQ + '/infograficos/medidas.json', 'w'), indent=1)
