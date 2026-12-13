"""Fotos leves de arquivos do Wikimedia Commons (para Neste dia, Linha do tempo e outros).
Uso: python3 commons.py <lista.txt: 1 nome de arquivo do Commons por linha> <pasta-saida>
Grava <chave>-480.webp e <chave>-960.webp (só reduz, nunca recorta) e indice.json (lista de chaves prontas).
chave(nome): decodifica %XX, espaço->_, tira a extensão, troca o que não for [A-Za-z0-9_-] por _, corta em 60
e junta '-' + hash djb2 (hex) do nome normalizado. A MESMA regra está em JS (WASLEVEC) nos scripts."""
import io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
# 13/12 v1.1: User-Agent no formato da política do Wikimedia (nome/versão + URL de contato).
UA = 'WAS-fotos-capas/1.1 (https://github.com/Alberto-Andrich/was-mapa-dados; https://worldadventuresociety.org) python-urllib'
COMMIT_CADA = int(os.environ.get('COMMIT_CADA', '0'))  # >0: commit+push a cada N fotos novas (no GitHub Action)
LARGURAS = tuple(int(x) for x in os.environ.get('LARGURAS', '480,960').split(','))  # 13/12: LARGURAS=1600 para fotos de capa (lista commons-capas.txt -> v1/leves-h)

def norm(f):
    return urllib.parse.unquote(f).replace(' ', '_')

def djb2(s):
    h = 5381
    b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h = ((h * 33) ^ (b[i] | (b[i + 1] << 8))) & 0xFFFFFFFF
    return format(h, 'x')

def chave(f):
    n = norm(f)
    base = re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', n))[:60]
    return base + '-' + djb2(n)

def pega(url, tent=6):
    """Baixa com respeito ao 429: usa Retry-After quando vier, senão espera exponencial (10, 20, 40… até 300 s)."""
    espera = 10
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                ra = e.headers.get('Retry-After')
                t = int(ra) if (ra and ra.isdigit()) else espera
                t = min(max(t, 5), 300)
                print(f'  {e.code}; espero {t}s (tentativa {i + 1}/{tent})', flush=True); time.sleep(t); espera = min(espera * 2, 300)
                continue
            if e.code == 404: raise
            print('  tentativa', i + 1, e, flush=True); time.sleep(5)
        except Exception as e:
            print('  tentativa', i + 1, e, flush=True); time.sleep(5)
    raise RuntimeError('falhou: ' + url)

def thumb_url(f, w=1920):
    q = urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + norm(f), 'prop': 'imageinfo',
                                'iiprop': 'url', 'iiurlwidth': w, 'format': 'json'})
    d = json.loads(pega('https://commons.wikimedia.org/w/api.php?' + q))
    ii = next(iter(d['query']['pages'].values()))['imageinfo'][0]
    return (ii.get('thumburl') or ii['url']).split('?')[0], ii['url']

def balde(w):
    """Larguras padrão de miniatura do Wikimedia (já ficam em cache; tamanhos fora delas dão 429 com facilidade)."""
    for b in (250, 330, 500, 960, 1280, 1920, 3840):
        if b >= w: return b
    return 3840

def publica(saida, n):
    """Commit e push parcial, para um cancelamento ou tempo esgotado não perder o que já foi feito."""
    if not COMMIT_CADA: return
    subprocess.run(['git', 'add', saida])
    if subprocess.run(['git', 'diff', '--cached', '--quiet']).returncode == 0: return
    subprocess.run(['git', 'commit', '-q', '-m', f'Fotos capas: +{n} ({time.strftime("%H:%M", time.gmtime())} UTC)'])
    for _ in range(4):
        r1 = subprocess.run(['git', 'pull', '-q', '--rebase', 'origin', os.environ.get('GITHUB_REF_NAME', 'main')])
        r2 = subprocess.run(['git', 'push', '-q', 'origin', 'HEAD:' + os.environ.get('GITHUB_REF_NAME', 'main')])
        if r1.returncode == 0 and r2.returncode == 0: print('  publicado parcial', flush=True); return
        time.sleep(5)
    print('  AVISO: push parcial falhou; fica para o fim', flush=True)

def main(lista, saida, limite_min=75):
    os.makedirs(saida, exist_ok=True)
    t0 = time.time(); erros = 0; novas = 0; desde = 0
    nomes = sorted({l.strip() for l in open(lista) if l.strip() and not l.startswith('#')})
    faltam = [f for f in nomes if not all(os.path.exists(os.path.join(saida, f'{chave(f)}-{w}.webp')) for w in LARGURAS)]
    print(f'lista: {len(nomes)}; faltam: {len(faltam)}', flush=True)
    for f in faltam:
        if time.time() - t0 > limite_min * 60: print('tempo esgotado; o resto fica para a próxima rodada'); break
        k = chave(f)
        alvos = [os.path.join(saida, f'{k}-{w}.webp') for w in LARGURAS]
        try:
            th, orig = thumb_url(f, balde(max(LARGURAS)))
            time.sleep(1)
            try:
                im = Image.open(io.BytesIO(pega(th))); im.load()
            except Exception as e0:
                print('  miniatura falhou, tento o original:', e0, flush=True); time.sleep(3)
                im = Image.open(io.BytesIO(pega(orig, 3))); im.load()
            im = im.convert('RGB')
            for w, a in zip(LARGURAS, alvos):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                x.save(a, 'WEBP', quality=78, method=6)
            novas += 1; desde += 1
            print('ok', k, im.size, flush=True)
            if COMMIT_CADA and desde >= COMMIT_CADA: publica(saida, desde); desde = 0
        except Exception as e:
            erros += 1; print('ERRO', f, e, flush=True)
        time.sleep(2)
    suf = f'-{max(LARGURAS) if 960 not in LARGURAS else 960}.webp'
    prontas = sorted({n[:-len(suf)] for n in os.listdir(saida) if n.endswith(suf)})
    json.dump(prontas, open(os.path.join(saida, 'indice.json'), 'w'), separators=(',', ':'))
    if desde: publica(saida, desde)
    print('novas:', novas, 'prontas:', len(prontas), 'erros:', erros)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
