"""Salva em base/<guia>.<lingua>.html o corpo mais novo (o que nenhuma fila substituiu e que saiu de uma fila)."""
from corpos4 import G,C
import os
D='ferramentas/releitura-guias/avisos-importantes-1/base/'
for g in G:
  for l in ('pt','en','es','fr'):
    i,s,T=C[g,l]
    d=[(h,o) for h,o in s if any(a=='depois' for a,b in o)]
    assert len(d)==1,(g,l,len(d))
    open(D+f'{g}.{l}.html','w').write(d[0][0])
