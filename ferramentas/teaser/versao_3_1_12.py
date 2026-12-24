# Teaser 3.1.12 (24/12/2026), a partir da 3.1.11: Burocracia 200+ (203), contagem que só some no quarto de cima da tela e crédito "/WAS" nas fotos de quem é da WAS.
import re
A,V='3.1.11','3.1.12'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
j=le(f'v1/teaser/teaser-{A}.js').replace(f'v{A} ·',f'v{V} ·')
def t(a,b):
    global j
    assert j.count(a)==1,(j.count(a),a); j=j.replace(a,b)
# as trocas de texto da 3.1.10 (203 na Burocracia)
f=le('ferramentas/teaser/versao_3_1_10.py'); N='203'
for l in f.splitlines():
    if l.startswith("t('"): exec(l)
# sumir só no fim
t("hin.style.opacity=Math.max(0,1-y/(hh*.75))}","var cr=(root.querySelector('.wt-count')||hin).getBoundingClientRect();hin.style.opacity=cr.height?Math.max(0,Math.min(1,cr.bottom/(vh*.25))):1}")
# créditos
for n in('Alberto Andrich','Ruver Bandeira','Alexandre Socci','Valter Patrial','Roy Rudnick e Michelle Weiss'):
    q=j.count(f'"{n}"]'); assert q,n; print(n,q); j=j.replace(f'"{n}"]',f'"{n}/WAS"]')
j=j.replace(': Alexandre Socci."',': Alexandre Socci/WAS."')
grava(f'v1/teaser/teaser-{V}.js',j); grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
i=j.index('Ruver Bandeira'); print(sorted(set(re.findall(r'\],"([^"]{3,60})"\]',j)))[:60])
