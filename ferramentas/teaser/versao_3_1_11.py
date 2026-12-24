# Teaser 3.1.11 (24/12/2026): conserta a contagem regressiva (NaN) da 3.1.8 a 3.1.10. A data da abertura e as metas usavam o mesmo nome (ALVO).
A,V='3.1.9','3.1.11'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js').replace('v3.1.9 ·','v3.1.11 ·')
for a,b in(('var ALVO={destinos','var METAS={destinos'),('(ALVO[k]&&v<=ALVO[k])','(METAS[k]&&v<=METAS[k])')):
    assert j.count(a)==1; j=j.replace(a,b)
assert j.count('var ALVO=')==1
grava(f'v1/teaser/teaser-{V}.js',j); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
