# Teaser 3.1.15 (24/12/2026, Alberto 21h04): rótulos maiores de exploradores e livros; números dos cartões redondos e atuais; O Tribunal da História em "E tem mais";
# créditos da casa em "Nome / WAS" (decisão dele, 20h29), somando a WAS onde há outro projeto. A partir da 3.1.14; o CSS é igual. Uso: da raiz do repositório.
import re
A,V='3.1.14','3.1.15'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
s=le(f'v1/teaser/teaser-{A}.js')
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
t(f'v{A} ·',f'v{V} ·')
t('[499,"",["destinos de aventura"','[501,"",["destinos de aventura"')
t('[270,"",["exploradores","explorers","exploradores","explorateurs"]','[278,"",["grandes exploradores de todos os tempos","great explorers of all time","grandes exploradores de todos los tiempos","grands explorateurs de tous les temps"]')
t('["livros","books","libros","livres"],"livros"','["livros de aventura, exploração, ciência e natureza","books on adventure, exploration, science and nature","libros de aventura, exploración, ciencia y naturaleza","livres d’aventure, d’exploration, de science et de nature"],"livros"')
for a,b in(('Mais de','perfis'),('More than','profiles'),('Más de','perfiles'),('Plus de','portraits')): t(f'{a} 240 {b}',f'{a} 200 {b}')
for a,bs in(('Mais de',('parques','livros')),('More than',('parks','books')),('Más de',('parques','libros')),('Plus de',('parcs','livres'))):
    for b in bs: t(f'{a} 450 {b}',f'{a} 500 {b}')
# créditos
s=re.sub(r'(Alexandre Socci|Alberto Andrich|Ruver Bandeira|Valter Patrial|Roy Rudnick e Michelle Weiss)/WAS',r'\1 / WAS',s)
t('"Igor Bely"]','"Igor Bely / WAS"]'); t('"Arthur Simões"]','"Arthur Simões / WAS"]'); t('"Mike O\\'Shea"]','"Mike O\\'Shea / WAS"]',3)
t('Igor Belly / Rota Polar','Igor Bely / WAS / Rota Polar',4); t('Michelle Weiss / Mundo por Terra','Michelle Weiss / WAS / Mundo por Terra',4)
# Tribunal, depois de Mistérios; desenho = balança de v1/icones-cabecalho/tribunal-1.svg
i=s.index('["lupa", ['); j=s.index('\n',i)+1
s=s[:j]+'["balanca", ["O Tribunal da História", "The Court of History", "El Tribunal de la Historia", "Le Tribunal de l’Histoire"], ["Quem tem razão? As grandes brigas da exploração, com cada versão, as provas e para onde a balança pende hoje.", "Who’s right? The great quarrels of exploration, with each version, the evidence and which way the scales tip today.", "¿Quién tiene razón? Las grandes disputas de la exploración, con cada versión, las pruebas y hacia dónde se inclina hoy la balanza.", "Qui a raison ? Les grandes querelles de l’exploration, avec chaque version, les preuves et où penche la balance."]],\n'+s[j:]
t('\nlupa:G+','''\nbalanca:'<g transform="scale(.625)" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="10" r="4"/><path d="M32 14v42M20 57h24M13 20h38"/><path d="M13 20 5 40M13 20l8 20M51 20l-8 20M51 20l8 20"/><path d="M4 40h18a9 9 0 0 1-18 0zM42 40h18a9 9 0 0 1-18 0z" stroke="#b90000"/></g>',\nlupa:G+''')
assert 'Belly' not in s and not re.search(r'\w/WAS',s)
grava(f'v1/teaser/teaser-{V}.js',s); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
