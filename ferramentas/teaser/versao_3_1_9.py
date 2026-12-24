# Teaser 3.1.9 (24/12/2026): igual à 3.1.8, com a Burocracia de viagem no número exato (199) até passar de 200. Gera a partir da 3.1.8.
A,V='3.1.8','3.1.9'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js').replace('v3.1.8 ·','v3.1.9 ·').replace('versao_3_1_8.py, a partir da 3.1.7.','versao_3_1_9.py, a partir da 3.1.8.')
a='"pays dans Formalités de voyage"],""]'; assert j.count(a)==1; j=j.replace(a,'"pays dans Formalités de voyage"],"burocracia"]')
a='exploradores:300}'; assert j.count(a)==1; j=j.replace(a,'exploradores:300,burocracia:200}')
grava(f'v1/teaser/teaser-{V}.js',j); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
