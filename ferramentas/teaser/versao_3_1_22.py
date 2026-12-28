# Teaser 3.1.22 (28/12/2026, pedido do Alberto às 07h57): ordem dos idiomas = inglês, português, espanhol, francês, nos botões do alto, no cartão "4 idiomas" e na frase de abertura.
# A partir da 3.1.21. Uso: da raiz, python3 ferramentas/teaser/versao_3_1_22.py. DOIS ENVIOS: primeiro o .js, depois worker/teaser-html.js.
A,V='3.1.21','3.1.22'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
s=le(f'v1/teaser/teaser-{A}.js')
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
import re
c=re.search(r'v3\.1\.21 · \d\d/12/2026',s); assert c; t(c[0],f'v{V} · 28/12/2026')
t(f'   {A} = ',f'   {V} = {A} + ordem dos idiomas: inglês, português, espanhol, francês. Desfazer: teaser-{A}.js.\n   {A} = ')
t("[['pt','PT'],['en','EN'],['es','ES'],['fr','FR']]","[['en','EN'],['pt','PT'],['es','ES'],['fr','FR']]")
t('English · Español · Français · Português','English · Português · Español · Français')
t('4 idiomas: português, inglês, espanhol e francês','4 idiomas: inglês, português, espanhol e francês')
t('4 languages: Portuguese, English, Spanish and French','4 languages: English, Portuguese, Spanish and French')
t('4 idiomas: portugués, inglés, español y francés','4 idiomas: inglés, portugués, español y francés')
t(': portugais, anglais, espagnol et français',': anglais, portugais, espagnol et français')
grava(f'v1/teaser/teaser-{V}.js',s)
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(f'teaser-{A}.js',f'teaser-{V}.js').replace(f'v{A}',f'v{V}'))
