"""Texto de hoje do CMS (cópias + filas gravadas), pelo leitor de credito-was-ultimo-2026-12-26/atual.py, mais as cópias gravadas depois dele. Só lê."""
import os, sys
sys.dont_write_bytecode = True
AQ = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(AQ + '../..') + '/'
sys.path[:0] = [R + 'ferramentas/respostas-1944-2026-12-26', R + 'ferramentas/credito-was-ultimo-2026-12-26']
import comum
comum.DIA[:0] = [(k, 27) for k in ('aconcagua-piloto', 'exploradores-2200', 'exploradores-w78')]
import atual
A, COL, SLUG, ONDE = atual.ATUAL, atual.COL, atual.SLUG, atual.ONDE
LS = ['pt', 'en', 'es', 'fr']
AV, EXP = comum.AV, comum.EXP
SLUG.setdefault('6b1ef28b324727c95a9bd9ca', 'igor-bely')  # página dele em Grandes exploradores: a cópia só traz o corpo, sem o slug
