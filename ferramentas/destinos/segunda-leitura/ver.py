"""python3 ver.py <slug> <lg> [tudo] : texto da página já corrigida, uma linha por elemento; * = mudou"""
import re,sys,html
from leitor import *; import monta
def linhas(h):
    h=re.sub(r'''<div class=['"]dw-nav['"]>.*?</div>''','',h,flags=re.S)
    h=re.sub(r'''<div class=['"]ds-months['"]>.*?</div></div>''','',h,flags=re.S)
    ld=re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',h,re.S); h=re.sub(r'<(script|style)\b.*?</\1>','',h,flags=re.S)
    h=re.sub(r'<img[^>]*?alt="([^"]*)"[^>]*>',r'',h)
    h=re.sub(r'</?(strong|em|b|i|a|span|br)\b[^>]*>','',h)
    h=re.sub(r'</div><div class=.dw-fact-v.>',' = ',h); h=re.sub(r'''</h3><p class=['"]dw-card-p['"]>''',' :: ',h); h=re.sub(r'''</div><h3''',' ## <h3',h); h=re.sub(r'''</div><div class=.dw-(tl|stat)-t.>''',' = ',h)
    h=h.replace('<li','\n<li'); h=re.sub(r'</?(h2|h3|p|li|ul|div|section|figure|figcaption|table|tr)\b[^>]*>','\n',h).replace(' ## \n',' ## ').replace(' :: \n',' :: ')
    L=[html.unescape(x).replace('\xa0',' ').strip() for x in re.sub(r'<[^>]*>','',h).split('\n')]
    return [x for x in L if x],ld
def pag(s,lg,N,C):
    k=s+'|'+lg; a,_=linhas(C[k]['fieldData']['corpo']); b,ld=linhas(N[k]['corpo']); a=set(a); o=[]; pula=0
    for c in('name','resumo','titulo-seo','descricao-seo'): o.append(('*' if N[k].get(c)!=C[k]['fieldData'].get(c) else ' ')+f'<{c}> {N[k].get(c)}')
    for x in b:
        if 'Wikimedia Commons' in x or re.match(r'^(Conheça o destino|Mapa da WAS|Ver no Mapa|Explore o Mapa|■|Galeria$)',x): continue
        if x.startswith('Lugares parecidos'): pula=1
        if x.startswith('Fontes e cr'): pula=0
        if pula: continue
        o.append(('*' if x not in a else ' ')+x)
    return o+['LD '+' || '.join(re.findall(r'"(?:description|dateModified|headline)":"([^"]*)',x)) for x in ld]
if __name__=='__main__':
    C,N,X=monta.tudo()
    for s in sys.argv[2:]:
        print('=====',s); print('\n'.join(pag(s,sys.argv[1],N,C)))
