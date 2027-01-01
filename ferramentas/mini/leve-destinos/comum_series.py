"""Peças comuns de dividir.py e somar.py das séries destinos e aventureiros. Iguais às de ferramentas/mini/leve/comum_mini.py (perfis), mais a tabela SERIES. Cada série tem a sua pasta de dados: nunca misturar."""
import hashlib, json, os, re, subprocess
# série -> último arquivo inteiro, pasta de dados, e se o mapa do motor com px:1 vence o data-mm da página (o aventureiros não lê px)
SERIES = {'destinos': dict(de=93, d='dados-destinos-1', px=True, onde='modelo dos guias de destino'),
          'aventureiros': dict(de=9, d='dados-aventureiros-1', px=False, onde='modelo dos aventureiros')}
LG = ('en', 'es', 'fr'); MARCAS = ('figsvg', 'figtall', 'esc', 'px')
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
CHAVE = re.compile(r'[a-z0-9]+(?:-+[a-z0-9]+)*')
h8 = lambda b: hashlib.sha256(b).hexdigest()[:8]
LINHA = {n: re.compile(r'^const ' + n + r'=(\{.*\});$', re.M) for n in ('IDX', 'CASCA', 'TXT')}

def grava(pasta, nome, b):
    """Arquivo publicado nunca muda: se já existe, tem de ser igual."""
    p = os.path.join(pasta, nome); os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p):
        assert open(p, 'rb').read() == b, 'já existe com outro conteúdo: ' + p
        return 0
    open(p, 'wb').write(b); return 1

def casca(v):
    """O pouco que o motor precisa saber antes de baixar os dados: quantas figuras viram mapa, qual some e as marcas. None = caso comum (só a 1a figura)."""
    def um(x): return {m: x[m] for m in MARCAS if x.get(m)} if isinstance(x, dict) else x
    if isinstance(v, list): r = [um(x) for x in v]; return None if r == [{}] else r
    return um(v) or None

def textos(ordem):
    """Português -> texto na língua, na ordem das páginas; vale o primeiro. Mesma regra de completaIdioma (v157)."""
    T = {l: {} for l in LG}
    def w(v):
        if isinstance(v, list):
            for x in v: w(x)
        elif isinstance(v, dict):
            for l in LG: anda(v, l)
    def anda(v, l):
        if isinstance(v, list):
            for x in v: anda(x, l)
        elif isinstance(v, dict):
            if isinstance(v.get('pt'), str) and isinstance(v.get(l), str): T[l].setdefault(v['pt'], v[l]); return
            for x in v.values(): anda(x, l)
    for v in ordem: w(v)
    return T

def le_motor(p):
    s = open(p, encoding='utf-8', newline='').read(); r = {}
    for n, rx in LINHA.items():
        m = rx.findall(s); assert len(m) == 1, f'{p}: linha {n} não achada (não é um motor dividido?)'; r[n] = json.loads(m[0])
    return s, r

def poe(s, **t):
    for n, v in t.items():
        nova = f'const {n}={J(v)};'; s, k = LINHA[n].subn(lambda _: nova, s); assert k == 1, n
    return s

def node(p): r = subprocess.run(['node', '--check', p], capture_output=True, text=True); assert r.returncode == 0, r.stderr
