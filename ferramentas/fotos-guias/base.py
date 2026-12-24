"""Partes comuns das fotos dos guias (24/12/2026): nomes, crédito, licença e leitura das escolhidas. Usado por gerar_fotos.py, aprovar.py e galeria.py."""
import glob, html, json, os, re, sys, urllib.parse
D = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(D, '..', '..'))
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(RAIZ, 'ferramentas', 'fotos-leves'))
from commons import chave, norm  # o MESMO nome de arquivo das outras fotos leves do site
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'; PASTA = os.path.join(RAIZ, 'v1', 'leves-h')
LARG = (800, 1600); LG = ('pt', 'en', 'es', 'fr')
FOTO = {'pt': 'Foto: ', 'en': 'Photo: ', 'es': 'Foto: ', 'fr': 'Photo\u00a0: '}; VIA = {'pt': 'via', 'en': 'via', 'es': 'vía', 'fr': 'via'}
DP = {'pt': 'domínio público', 'en': 'public domain', 'es': 'dominio público', 'fr': 'domaine public'}
J = lambda p: json.load(open(p, encoding='utf-8'))
def lote(x):
    x = str(x).strip()
    if not re.fullmatch(r'\d{1,2}', x): raise SystemExit('lote é um número, por exemplo 01')
    return x.zfill(2)
def escolhidas(n):
    """[(slug, foto)] das escolhas à mão de um lote (lote-NN.json ou lote-NN-a.json, -b.json...)"""
    o = []; ja = set()
    for p in sorted(glob.glob(os.path.join(D, 'escolhidas', f'lote-{n}*.json'))):
        for s, l in J(p).items():
            for z in l:
                if (s, z['t']) not in ja: ja.add((s, z['t'])); o.append((s, z))
    if not o: raise SystemExit(f'não há escolhidas/lote-{n}*.json')
    return o
AUTORES = J(os.path.join(D, 'autores.json'))
def autor(z): return AUTORES.get(z['t']) or re.sub(r'\s+', ' ', z['autor']).strip()
def autor_ruim(a): return not a or len(a) > 60 or bool(re.search(r'https?:|\btalk\b|This (photo|image)|machine-readable|please|\(UTC\)', a, re.I))
def licenca(z, l):
    """(nome da licença na língua, endereço do texto da licença ou '')"""
    t = z['lic'].strip(); u = (z.get('lic_url') or '').replace('http://', 'https://').split('?')[0]
    u = re.sub(r'/deed(\.\w+)?$', '/', u)
    if u and not u.endswith('/'): u += '/'
    if u and not u.startswith('https://creativecommons.org/'): u = ''
    if re.match(r'(public domain|pd)\b', t, re.I): return DP[l], u
    t = re.sub(r'(?<=\d )[a-z]{2,3}$', lambda m: m[0].upper(), t.replace('CC-', 'CC '))
    if re.match(r'CC BY', t) and not u: raise ValueError('licença CC sem endereço: ' + z['t'])
    return t, u
def pagina(t): return 'File:' + urllib.parse.quote(norm(t), safe="_,.()-!:;@*'")
def arq(k, w): return os.path.join(PASTA, f'{k}-{w}.webp')
def medida(p):
    from PIL import Image
    with Image.open(p) as im: return im.size
def fora():
    """fora.txt: fotos reprovadas na conferência, uma por linha: slug número ("petra 22"). Depois de # é comentário."""
    o = set()
    try:
        for l in open(os.path.join(D, 'fora.txt'), encoding='utf-8'):
            p = l.split('#')[0].split()
            if len(p) == 2: o.add((p[0], int(p[1])))
            elif p: raise SystemExit('fora.txt: linha que não entendi: ' + l.strip())
    except FileNotFoundError: pass
    return o
