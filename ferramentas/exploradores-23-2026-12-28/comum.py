"""Peças comuns do lote dos 23 (28/12/2026): perfis das 6 pastas de origem (relidos a cada vez) + ajustes.py + configuração (lote.json).
Tudo o que estes scripts geram vai para saida/, com o mesmo caminho do repositório. Quem copia para o lugar é instalar.py."""
import copy, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); FER = R + '/ferramentas'; S = B + '/saida'
sys.path[:0] = [B, FER + '/exploradores', FER + '/fotos-leves']
import ajustes, lote
LG = ajustes.LG; CFG = json.load(open(B + '/lote.json', encoding='utf-8')); LOTES = CFG['lotes']; ORDEM = [n for l in LOTES for n in LOTES[l]]
def quais(padrao=''.join(LOTES)):
    "letras dos lotes pedidos na linha de comando (N, A, C, D ou juntas); sem letra, todos"
    q = next((a for a in sys.argv[1:] if a and set(a) <= set(LOTES)), padrao); return [l for l in LOTES if l in q]
def nomes(q): return [n for l in q for n in LOTES[l]]
def acha(rel):
    "arquivo gerado aqui (saida/) ou, se não houver, o do repositório"
    return next((p for p in (f'{S}/{rel}', f'{R}/{rel}') if os.path.exists(p)), f'{R}/{rel}')
def modulo(nome, p): s = importlib.util.spec_from_file_location(nome, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def carrega(ns=ORDEM):
    out = {}
    for n in ns:
        P = copy.deepcopy(modulo('p23_' + n, f"{FER}/{CFG['pastas'][n]}/{n}.py").P); P['paises'] = ' '.join(re.findall(r'[a-z]{2}', P['paises']))  # o site separa por espaço
        out[n] = ajustes.aplica(n, P, f"{CFG['data']}T{CFG['hora']:02d}:{ORDEM.index(n):02d}:00", n in CFG['fotos_antigas'])
    return out
def liberado(n, P):
    "só entra quem tem PODE no veredito da segunda leitura"
    p = f"{FER}/{CFG['pastas'][n]}/LEITURA.md"; u = P['nome'].split()[-1]
    if not os.path.exists(p): return False
    return any(re.match(r'- \*\*[^*]*' + re.escape(u) + r': PODE\b', l) for l in open(p, encoding='utf-8'))
