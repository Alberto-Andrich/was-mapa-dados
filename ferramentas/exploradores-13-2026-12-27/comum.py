"""Peças comuns do lote dos 13 (27/12/2026): perfis dos grupos 1 a 3 + ajustes.py + configuração (lote.json)."""
import copy, importlib.util, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '..', '..')); EXP = os.path.join(R, 'ferramentas/exploradores'); GR = os.path.join(R, 'ferramentas/exploradores-novos-2026-12-27/grupo-')
sys.path[:0] = [B, EXP, os.path.join(R, 'ferramentas/fotos-leves')]
import ajustes, lote
LG = ajustes.LG; CFG = json.load(open(B + '/lote.json', encoding='utf-8')); ORDEM = CFG['perfis']; GRUPO = CFG['grupos']
def modulo(nome, p): s = importlib.util.spec_from_file_location(nome, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def carrega(nomes=ORDEM):
    out = {}
    for n in nomes:
        P = copy.deepcopy(modulo('p13_' + n, f'{GR}{GRUPO[n]}/{n}.py').P); P['paises'] = ' '.join(re.findall(r'[a-z]{2}', P['paises']))  # o site separa por espaço
        out[n] = ajustes.aplica(n, P, f"{CFG['data']}T{CFG['hora']:02d}:{ORDEM.index(n):02d}:00")
    return out
