"""Os mapas da WAS dos 13: chama o monta() do arquivo de mapas de cada grupo. Nada é copiado."""
import sys
import comum
_p = list(sys.path); M = {1: comum.modulo('mapas_g1', comum.GR + '1/mapas.py'), 2: comum.modulo('mapas_g2', comum.GR + '2/mapas.py'), 3: comum.modulo('mapas_g3', comum.GR + '3/mapas_g3.py')}; sys.path[:] = _p
def monta(n, P): return M[comum.GRUPO[n]].monta(n, P)
