# Teaser 3.1.17 (24/12/2026, 23h35, regra do Alberto): até 1.000 conta de 100 em 100; de 1.000 a 20.000, de 500 em 500; acima de 20.000, de 1.000 em 1.000.
# Áreas protegidas: 10.511 no mapa (mapa-areas-protegidas-v2.json) = "10.500+". A partir da 3.1.16; o CSS é igual. Regra para todo teaser: REGRA-NUMEROS.md
A,V='3.1.16','3.1.17'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
s=le(f'v1/teaser/teaser-{A}.js')
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
t(f'v{A} ·',f'v{V} ·')
t('N=[[10500,','N=[[10511,')
t('var p=v>1000?1000:100;','var p=v>20000?1000:v>1000?500:100;')
t('acima de 1.000, milhares.','até 1.000, de 100 em 100; de 1.000 a 20.000, de 500 em 500; acima de 20.000, de 1.000 em 1.000 (regra do Alberto, 24/12/2026).')
grava(f'v1/teaser/teaser-{V}.js',s); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
