"""Os três blocos de "Conservar não é preservar": a tabela das 12 categorias da lei, o quadro das seis palavras e o teste de cinco situações. Os textos estão em info_dados.py; cores e tamanhos em base.css.
Nada aqui precisa de script: a tabela é tabela de verdade (no celular cada linha vira um cartão, e os papéis ARIA seguram a leitura), o quadro é lista de definições, e o teste é feito de <details>."""
from html import escape as E
from info_dados import AREAS,SEIS,TESTE,NAO,SIM,q
L=('pt','en','es','fr')
K=q('Infográfico','Infographic','Infografía','Infographie'); RF=q('Fontes','Sources','Fuentes','Sources')
LEI=q('Lei 9.985/2000','Law 9,985/2000','Ley 9.985/2000','Loi 9.985/2000')
KT=q('Teste','Quiz','Prueba','Test'); EX=q('Exemplo:','Example:','Ejemplo:','Exemple :'); ABRE=q('Ver a resposta','See the answer','Ver la respuesta','Voir la réponse')
LEG=q(('sim','com condição','não'),('yes','with conditions','no'),('sí','con condición','no'),('oui','sous condition','non'))
# artigos da lei como aparecem no fim de cada resposta do teste
ART={'art. 10, § 2º':q('art. 10, § 2º','article 10, § 2','art. 10, § 2','art. 10, § 2'),
 'art. 18, caput e § 3º':q('art. 18, caput e § 3º','article 18, opening text and § 3','art. 18, encabezado y § 3','art. 18, texte principal et § 3'),
 'arts. 2º (IX), 7º, 11 e 28':q('arts. 2º (IX), 7º, 11 e 28','articles 2 (IX), 7, 11 and 28','arts. 2 (IX), 7, 11 y 28','art. 2 (IX), 7, 11 et 28'),
 'art. 17':q('art. 17','article 17','art. 17','art. 17'),
 'arts. 14 e 21, § 2º':q('arts. 14 e 21, § 2º','articles 14 and 21, § 2','arts. 14 y 21, § 2','art. 14 et 21, § 2')}
def t(x,l): return E(x[l],quote=False)
def moldura(k,l,d,miolo,fo,nota='',rot=K):
    fs=''.join(f'<li><a href="{E(fo[i][1])}" target="_blank" rel="noopener">{E(fo[i][0],quote=False)}</a></li>' for i in d['fontes'])
    return (f'<figure class="wnel-i" id="wnel-{k}" role="group" aria-labelledby="wnel-{k}-t"><p class="wnel-ik">{rot[l]}</p><h3 id="wnel-{k}-t">{t(d["titulo"],l)}</h3><p class="wnel-is" id="wnel-{k}-s">{t(d["sub"],l)}</p>{miolo}'
      +(f'<p class="wnel-in">{nota}</p>' if nota else '')+f'<div class="wnel-ir"><details><summary>{RF[l]}</summary><ul>{fs}</ul></details><strong>World Adventure Society</strong></div></figure>')
def sinal(v): return 's' if v is SIM else 'n' if v is NAO else 'm'
def bola(c): return f'<i class="{c}" aria-hidden="true"></i>'
def areas(l,fo):
    d=AREAS; assert sum(len(g[1]) for g in d['grupos'])==12
    cs=[t(c,l) for c in d['colunas']]
    h=''.join(f'<th scope="col" role="columnheader">{c}</th>' for c in cs); b=''
    for i,(g,ls) in enumerate(d['grupos']):
        b+=f'<tbody role="rowgroup" class="g{i+1}"><tr role="row" class="g"><th colspan="4" scope="rowgroup" role="rowheader">{t(g,l)}</th></tr>'
        for n,nome,*v in ls:
            b+=f'<tr role="row"><th scope="row" role="rowheader">{t(nome,l)} <small>art.{chr(160)}{n}</small></th>'+''.join(f'<td role="cell"><span class="q" aria-hidden="true">{c}</span><span class="v">{bola(sinal(x))}<span>{t(x,l)}</span></span></td>' for c,x in zip(cs[1:],v))+'</tr>'
        b+='</tbody>'
    lg='<p class="wnel-tl" aria-hidden="true">'+''.join(f'<span>{bola(c)}{x}</span>' for c,x in zip('smn',LEG[l]))+'</p>'
    return moldura('areas',l,d,lg+f'<table class="wnel-tb" role="table" aria-labelledby="wnel-areas-t" aria-describedby="wnel-areas-s"><thead role="rowgroup"><tr role="row">{h}</tr></thead>{b}</table>',fo,t(d['nota'],l))
def seis(l,fo):
    d=SEIS; assert len(d['itens'])==6
    b=''.join(f'<div><dt>{t(a,l)}</dt><dd>{t(x,l)}</dd><dd class="e"><b>{EX[l]}</b> {t(e,l)}</dd></div>' for a,x,e,_ in d['itens'])
    return moldura('seis',l,d,f'<dl class="wnel-sx">{b}</dl>',fo)
def teste(l,fo):
    d=TESTE; assert len(d['itens'])==5; lei=fo['snuc'][1]
    b=''.join(f'<li><details><summary><span class="p">{t(p,l).replace("st-ce","st"+chr(0x2011)+"ce")}</span><span class="a">{ABRE[l]}</span></summary><div class="r"><p class="s">{t(r,l)}</p><p>{t(x,l)} <small><a href="{E(lei)}" target="_blank" rel="noopener">{LEI[l]}, {ART[a][l]}</a></small></p></div></details></li>' for p,r,x,a,_ in d['itens'])
    return moldura('teste',l,d,f'<ol class="wnel-te">{b}</ol>',fo,rot=KT)
