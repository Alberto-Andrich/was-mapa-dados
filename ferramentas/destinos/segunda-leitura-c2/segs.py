"""Segmentos de texto (um por elemento de bloco), na mesma ordem nas 4 línguas."""
import re
from motor import mapa
def segs(h):
    """[(ini_html, fim_html, texto)] ; pula script/style"""
    t,ix=mapa(h); o=[]; i=0
    for m in re.finditer(r'[^\n]+',t):
        if not m[0].strip(): continue
        a=ix[m.start()]; b=ix[m.end()] if m.end()<len(ix) else len(h)
        o.append((a,b,m[0].strip()))
    return o
