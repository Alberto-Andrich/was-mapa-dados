"""28/12/2026: versão 1.5.0 = 1.4.0 + 3 artes em formato de post (4:5) no lugar das de stories (pedido do Alberto, 12h55).
Trilogia Alpina e Profissão guia de montanha: montadas a partir da própria arte (caixa vazia do cronômetro trocada pelo selo). Tonetti: arte de post achada no arquivo, sem a data antiga (03/JUNHO; a conversa foi em 12/6).
Os .webp novos têm nome novo (<id>-post-640/320) e o registro ganha i='<id>-post'. Uso: python3 -B versao-1.5.0.py PASTA (com <id>.png de 1200x1500)."""
import json, os, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(A + '/../../v1/lives') + '/'; S = os.path.abspath(A + '/../../v1/leves-h/lives') + '/'
d = json.load(open(V + 'lives-1.4.0.json', encoding='utf8')); L = {l['id']: l for l in d['lives']}
for f in sorted(os.listdir(sys.argv[1])):
    if not f.endswith('.png'): continue
    i = f[:-4]; L[i]['i'] = i + '-post'; L[i]['r'] = 1; im = Image.open(os.path.join(sys.argv[1], f)).convert('RGB'); assert im.size == (1200, 1500)
    for w in (640, 320): im.resize((w, w * 5 // 4), Image.LANCZOS).save(f'{S}{i}-post-{w}.webp', 'WEBP', quality=82, method=6); print(i, w)
open(V + 'lives-1.5.0.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
t = open(V + 'lives-1.4.0.js', encoding='utf8').read().replace('1.4.0', '1.5.0')
assert t.count('var u = ARTES + v.id;') == 1; t = t.replace('var u = ARTES + v.id;', 'var u = ARTES + (v.i || v.id);')
open(V + 'lives-1.5.0.js', 'w', encoding='utf8').write(t)
for l in ('pt', 'en', 'es', 'fr'):
    p = open(f'{V}pagina-1.4.0-{l}.js', encoding='utf8').read().replace('lives-1.4.0.js', 'lives-1.5.0.js')
    for i, v in L.items():
        if 'i' in v: p = p.replace(f'lives/{i}-', f'lives/{i}-post-')
    open(f'{V}pagina-1.5.0-{l}.js', 'w', encoding='utf8').write(p)
