"""28/12/2026: versão 1.4.0 = 1.3.0 + 45 capas dos vídeos no Instagram da WAS (pedido do Alberto, 12h06: "Use a capa do Instagram"), marcadas r=2 ("Capa do vídeo") no lugar de "Arte da conversa".
+ Jean Ouriques (era Gean). Fica sem imagem só a de 28/6, Montanha para Todos: a capa mostra um bebê e espera a autorização dos pais.
Uso: python3 -B versao-1.4.0.py CAPAS   (pasta com <id>.jpg, fora do repo). Se o Breno achar as artes, trocar com nome novo de arquivo."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(A + '/../../v1/lives') + '/'; S = os.path.abspath(A + '/../../v1/leves-h/lives') + '/'
d = json.load(open(V + 'lives-1.3.0.json', encoding='utf8')); L = {l['id']: l for l in d['lives']}; d['atualizado'] = '2026-12-28'
assert d['pessoas']['gean']['n'] == ['Gean Ouriques']; d['pessoas']['gean']['n'] = ['Jean Ouriques']
def apara(im):  # tira só as faixas pretas ou brancas lisas da borda
    a = np.asarray(im.convert('L')).astype(int); liso = lambda v: (v.max() < 14 or v.min() > 250)
    t, b, e, r = 0, a.shape[0], 0, a.shape[1]
    while t < a.shape[0] // 4 and liso(a[t]): t += 1
    while b > a.shape[0] * 3 // 4 and liso(a[b - 1]): b -= 1
    while e < a.shape[1] // 4 and liso(a[t:b, e]): e += 1
    while r > a.shape[1] * 3 // 4 and liso(a[t:b, r - 1]): r -= 1
    m = 4; return im.crop((e + m * (e > 0), t + m * (t > 0), r - m * (r < a.shape[1]), b - m * (b < a.shape[0])))
n = 0
for f in sorted(os.listdir(sys.argv[1])):
    i = f[:-4]; assert i in L and 'r' not in L[i] and i != '2020-06-28-montanhaparatodos', i; L[i]['r'] = 2; n += 1
    im = apara(Image.open(os.path.join(sys.argv[1], f)).convert('RGB')); G = (1280, 1600)
    g = ImageEnhance.Brightness(ImageOps.fit(im.resize((192, round(192 * im.height / im.width))), (192, 240)).filter(ImageFilter.GaussianBlur(9)).resize(G, Image.BICUBIC)).enhance(.72)
    k = min(G[0] / im.width, G[1] / im.height); m = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); g.paste(m, ((G[0] - m.width) // 2, (G[1] - m.height) // 2))
    for w in (640, 320): g.resize((w, w * 5 // 4), Image.LANCZOS).save(f'{S}{i}-{w}.webp', 'WEBP', quality=80, method=6)
s = json.dumps(d, ensure_ascii=False, separators=(',', ':')); assert '\u2014' not in s; open(V + 'lives-1.4.0.json', 'w', encoding='utf8').write(s)
t = open(V + 'lives-1.3.0.js', encoding='utf8').read().replace('1.3.0', '1.4.0')
for a, b in (("arte: 'Arte da conversa com '", "capa: 'Capa do vídeo da conversa com '"), ("arte: 'Artwork for the conversation with '", "capa: 'Cover of the video of the conversation with '"), ("arte: 'Arte de la conversación con '", "capa: 'Portada del video de la conversación con '"), ("arte: 'Visuel de la conversation avec '", "capa: 'Couverture de la vidéo de la conversation avec '")):
    assert t.count(a) == 1, a; t = t.replace(a, a + ', ' + b)
assert t.count('esc(TX[L].arte + nomes') == 1; t = t.replace('esc(TX[L].arte + nomes', 'esc((v.r === 2 ? TX[L].capa : TX[L].arte) + nomes'); open(V + 'lives-1.4.0.js', 'w', encoding='utf8').write(t)
no = "const J=require(process.argv[1]),D=JSON.parse(require('fs').readFileSync(process.argv[2]));console.log(JSON.stringify(Object.fromEntries(['pt','en','es','fr'].map(l=>[l,D.lives.slice(0,12).map((x,i)=>{const s=Object.assign({},x);delete s.r;return x.r===2?[J.cartao(s,D,l,i),J.cartao(x,D,l,i)]:null}).filter(Boolean)]))))"
C = json.loads(subprocess.run(['node', '-e', no, V + 'lives-1.4.0.js', V + 'lives-1.4.0.json'], capture_output=True, text=True, check=True).stdout); esc = lambda x: json.dumps(x, ensure_ascii=False)[1:-1].replace('</', '<\\/')
for l in ('pt', 'en', 'es', 'fr'):
    p = open(f'{V}pagina-1.3.0-{l}.js', encoding='utf8').read().replace('lives-1.3.0.js', 'lives-1.4.0.js')
    for a, b in C[l]: assert p.count(esc(a)) == 1, (l, a[:80]); p = p.replace(esc(a), esc(b))
    open(f'{V}pagina-1.4.0-{l}.js', 'w', encoding='utf8').write(p)
open(A + '/ids.txt', 'w').write('\n'.join(l['id'] for l in d['lives'] if l.get('r')) + '\n')
print('capas novas', n, 'com imagem', sum('r' in l for l in d['lives']), 'de', len(d['lives']), 'na primeira tela', {l: len(C[l]) for l in C})
