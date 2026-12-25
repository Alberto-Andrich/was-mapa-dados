# Teaser 3.1.16 (24/12/2026): 301 exploradores. "Mais de 200 perfis" vira "Mais de 300 perfis" nas 4 línguas; número de reserva 278 -> 301.
# O número ao vivo (contagens-1.json) já vira "300+" sozinho a partir de 301. A partir da 3.1.15; o CSS é igual. Uso: da raiz do repositório.
A,V='3.1.15','3.1.16'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
s=le(f'v1/teaser/teaser-{A}.js')
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
t(f'v{A} ·',f'v{V} ·')
t('[278,"",["grandes exploradores de todos os tempos"','[301,"",["grandes exploradores de todos os tempos"')
for a,b in(('Mais de','perfis'),('More than','profiles'),('Más de','perfiles'),('Plus de','portraits')): t(f'{a} 200 {b}',f'{a} 300 {b}')
grava(f'v1/teaser/teaser-{V}.js',s); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
