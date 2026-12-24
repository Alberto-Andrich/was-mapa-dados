# Teaser 3.1.10 (24/12/2026): igual à 3.1.9, com 203 países e territórios na Burocracia (aparece 200+). Gera a partir da 3.1.9.
# Uso: python3 ferramentas/teaser/versao_3_1_10.py [número], na raiz do repositório. Só publicar DEPOIS da Burocracia 1.0.22.
import sys
A,V='3.1.9','3.1.10'; N=sys.argv[1] if len(sys.argv)>1 else '203'; assert int(N)>200
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js').replace('v3.1.9 ·','v3.1.10 ·').replace('versao_3_1_9.py, a partir da 3.1.8.','versao_3_1_10.py, a partir da 3.1.9.')
def t(a,b):
    global j
    assert j.count(a)==1,(j.count(a),a); j=j.replace(a,b)
t('[199,"",["países na Burocracia de viagem","countries in Travel paperwork","países en Burocracia de viaje","pays dans Formalités de voyage"]','['+N+',"",["países e territórios na Burocracia de viagem","countries and territories in Travel paperwork","países y territorios en Burocracia de viaje","pays et territoires dans Formalités de voyage"]')
t('"199 países e territórios, num globo','"Mais de 200 países e territórios, num globo')
t('"199 countries and territories, on a globe','"More than 200 countries and territories, on a globe')
t('"199 países y territorios, en un globo','"Más de 200 países y territorios, en un globo')
t('"199 pays et territoires, sur un globe','"Plus de 200 pays et territoires, sur un globe')
t('O que você precisa para entrar em cada país, com o seu passaporte.','O que você precisa para entrar em cada país ou território, com o seu passaporte.')
t('What you need to enter each country, with your own passport.','What you need to enter each country or territory, with your own passport.')
t('Lo que necesitas para entrar en cada país, con tu pasaporte.','Lo que necesitas para entrar en cada país o territorio, con tu pasaporte.')
t('Ce qu’il faut pour entrer dans chaque pays, avec votre passeport.','Ce qu’il faut pour entrer dans chaque pays ou territoire, avec votre passeport.')
grava(f'v1/teaser/teaser-{V}.js',j); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
