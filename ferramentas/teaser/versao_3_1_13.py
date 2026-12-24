# Teaser 3.1.13 (24/12/2026, pedido do Alberto às 17h59): idiomas na ordem English, Español, Français, Português. A partir da 3.1.12.
A,V='3.1.12','3.1.13'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js').replace(f'v{A} ·',f'v{V} ·'); a='Português · English · Español · Français'; assert j.count(a)>=1,j.count(a)
grava(f'v1/teaser/teaser-{V}.js',j.replace(a,'English · Español · Français · Português')); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
