"""Texto de hoje do CMS, a partir das cópias do repositório. Usa ../respostas-1944-2026-12-26/comum.py e acrescenta:
1) as filas gravadas depois da meia-noite UTC de 27/12, que não têm data no nome (TARDE);
2) os créditos trocados no CMS em 24/12, 23h45: a cópia daquela pasta é a de ANTES; aqui se refaz a troca com o mesmo programa (creditos-was/regra.py) e se confere com o relatório da gravação (CONFERE)."""
import os, sys
sys.dont_write_bytecode = True
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ + '/../respostas-1944-2026-12-26', AQ]
import comum
from comum import *
import importlib.util
TARDE = ['respostas-1944', 'conteudo-solto', 'seguranca-mexico', 'credito-mundo-por-terra', 'credito-rota-polar']
comum.DIA[:0] = [(k, 27) for k in TARDE]
for x in (ATUAL, ONDE, COL, SLUG, QUEBRAS, SEM_DIA): x.clear()
comum.monta()
_s = importlib.util.spec_from_file_location('regra2412', R + 'ferramentas/creditos-was/regra.py'); velha = importlib.util.module_from_spec(_s); _s.loader.exec_module(velha)
P2345 = 'creditos-was-2026-12-24-2345/'
liso = lambda t: re.sub(r'\s+', ' ', t); REL = liso(open(BK + P2345 + 'relatorio-gravar.md', encoding='utf-8').read()); CONFERE = {'iguais': 0, 'falta': []}
SLUGS_LIVROS = {}
for m in re.finditer(r'^- indicacoes-de-literatura · (\S+) · (\S+) · ', REL, re.M): SLUGS_LIVROS.setdefault(m[2], 1)
for (i, l), fd in ATUAL.items():
    for c, v in fd.items():
        if not ONDE[i, l, c].startswith(P2345) or not isinstance(v, str): continue
        n, ach = velha.aplica(v, cru='credito' in c, padronizar=True, outra=True)
        for a in ach:
            if a.get('depois'):
                if ' - depois: ' + liso(a['depois']) in REL: CONFERE['iguais'] += 1
                else: CONFERE['falta'].append((i, l, c, a['depois']))
        if n != v: fd[c] = n; ONDE[i, l, c] = 'depois de ' + P2345 + ' (refeito)'
