"""Sete viram Exploradores WAS (Alberto, 26/12/2026, 22h00). Monta ferramentas/cms/fila/exploradores-2200-rotulo.json. Uso: python3 -B monta_filas.py. Guia: LEIA.md.
Mesmo padrão de exploradores-rotulo-2026-12-26 (ferramentas/respostas-1801-2026-12-26/monta.py). Partida: atual.py de credito-was-ultimo (cópias do CMS + filas gravadas).
Não leva antes_sha256: a fila so-ano-aventureiros-* mexe nos mesmos perfis. A trava é o "antes" achado UMA vez (gravar.py) mais confere_rotulo.py."""
import os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI + '/../credito-was-ultimo-2026-12-26')
from atual import *
VEL = {'pt': 'Aventureiros WAS', 'en': 'WAS Adventurers', 'es': 'Aventureros WAS', 'fr': 'Aventuriers WAS'}
NOV = {'pt': 'Exploradores WAS', 'en': 'WAS Explorers', 'es': 'Exploradores WAS', 'fr': 'Explorateurs WAS'}
FRLONGO = 'Aventuriers de la WAS'
SETE = ['arthur-simoes', 'celso-cavallini', 'marcos-palhares', 'max-fercondini', 'mike-oshea', 'sanner-moraes', 'silvio-martins']
UM_DOS = {'pt': ('é um dos aventureiros da WAS.', 'é um dos exploradores da WAS.'), 'en': ('is one of the WAS adventurers.', 'is one of the WAS explorers.'), 'es': ('es uno de los aventureros de la WAS.', 'es uno de los exploradores de la WAS.'), 'fr': ('est l’un des aventuriers de la WAS.', 'est l’un des explorateurs de la WAS.')}
FRASES = {
 'celso-cavallini': {'pt': ('galeria de aventureiros da WAS', 'galeria de exploradores da WAS'), 'en': ('part of the WAS adventurers gallery', 'part of the WAS explorers gallery'), 'es': ('galería de aventureros de la WAS', 'galería de exploradores de la WAS'), 'fr': ('galerie des aventuriers de la WAS', 'galerie des explorateurs de la WAS')},
 'marcos-palhares': {'pt': ('Marcos Palhares é aventureiro da WAS e membro do conselho', 'Marcos Palhares é explorador da WAS e membro do conselho'), 'en': ('Marcos Palhares is a WAS adventurer and sits on the boards', 'Marcos Palhares is a WAS explorer and sits on the boards'), 'es': ('Marcos Palhares es aventurero de la WAS y miembro del consejo', 'Marcos Palhares es explorador de la WAS y miembro del consejo'), 'fr': ('Marcos Palhares est un aventurier de la WAS et siège au conseil', 'Marcos Palhares est un explorateur de la WAS et siège au conseil')},
 'max-fercondini': UM_DOS, 'mike-oshea': UM_DOS,
 'sanner-moraes': {'pt': ('Sanner Moraes é aventureiro da WAS.', 'Sanner Moraes é explorador da WAS.'), 'en': ('Sanner Moraes is a WAS adventurer.', 'Sanner Moraes is a WAS explorer.'), 'es': ('Sanner Moraes es aventurero de la WAS.', 'Sanner Moraes es explorador de la WAS.'), 'fr': ('Sanner Moraes est un aventurier de la WAS.', 'Sanner Moraes est un explorateur de la WAS.')}}
ID = {SLUG[i]: i for (i, l) in ATUAL if COL.get(i) == AV and i in SLUG}
def rotulo(c, l):
    v = FRLONGO if f"dw-kicker'>{FRLONGO} ·" in c else VEL[l]; return (f"dw-kicker'>{v} ·", f"dw-kicker'>{NOV[l]} ·")
def cartao(c, l, nome):
    m = re.findall(r"ds-meta'>([^<]*)</div><h3 class='dw-card-h'>" + re.escape(nome), c); assert len(m) == 1 and m[0] in (VEL[l], FRLONGO), (l, nome, m)
    f = "ds-meta'>%s</div><h3 class='dw-card-h'>" + nome; return (f % m[0], f % NOV[l])
if __name__ == '__main__':
    itens = []
    for s in sorted(SETE + ['danilo-espana-e-luah-galvao']):
        for l in LS:
            c = ATUAL[ID[s], l]['corpo']
            pares = [cartao(c, l, 'Arthur Simões')] if s not in SETE else [rotulo(c, l)] + ([FRASES[s][l]] if s in FRASES else [])
            for a, d in pares: assert c.count(a) == 1 and c.count(d) == 0 and not re.search(r'\d', re.sub(r'h3', '', a + d)), (s, l, a, c.count(a))
            itens.append({'id': ID[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'lido_sha256': {'corpo': h(c)}, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in pares]})
    json.dump({'colecao': AV, 'aviso': 'SÓ COM SEGUNDA LEITURA. DEPOIS de so-ano-aventureiros-* (a trava delas compara o texto inteiro). gravar.py em teste; ferramentas/exploradores-2200-2026-12-26/confere_rotulo.py <fila> <cópia do teste>; gravar só com PODE GRAVAR. confere_trava.py NÃO serve aqui: sem antes_sha256 ele aprova tudo.', 'itens': itens}, open(FI + 'exploradores-2200-rotulo.json', 'w'), ensure_ascii=False, indent=1)
    print(len(itens), 'itens', sum(len(i['trocas']) for i in itens), 'trocas')
