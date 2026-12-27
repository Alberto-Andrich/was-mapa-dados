"""Peças comuns do lote dos 16 (27/12/2026): perfis carregados da Conta 2 + ajustes.py + configuração (lote.json)."""
import copy, importlib.util, json, os, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); EXP = os.path.join(R, 'ferramentas/exploradores')
sys.path[:0] = [B, EXP, os.path.join(R, 'ferramentas/fotos-leves')]
import ajustes, lote
LG = ajustes.LG; C2 = lote.C2
CFG = json.load(open(B + '/lote.json', encoding='utf-8'))
ORDEM = CFG['lotes']['A'] + CFG['lotes']['B']
def carrega(nomes=ORDEM):
    c = dict(perfis=list(nomes), ligar={'roquette': [('Luiz Cruls', '/explorers/luiz-cruls')]}); Ps = lote.carrega(c)   # lê os .py da Conta 2 sem mudar nada neles
    for n, P in Ps.items():
        i = ORDEM.index(n); ajustes.aplica(n, P, f"{CFG['data']}T{CFG['hora']:02d}:{i:02d}:00")
    return Ps
