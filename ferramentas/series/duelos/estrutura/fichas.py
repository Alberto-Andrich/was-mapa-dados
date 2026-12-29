#!/usr/bin/env python3
"""Fichas das fotos dos duelos da segunda leva -> imagens.json (não mexe nas seis primeiras). Toda foto foi aberta e olhada em 28/12/2026. Prova da licença: FOTOS-LICENCAS.md.
Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/fichas.py
F(duelo, papel O A B C, arquivo do Commons, autor, licença, legenda nas 4 línguas, alt nas 4 línguas, pos=corte, casa=recorte nosso). '@' no alt: foto ainda não vista, montar.py não usa."""
import json,os
A=os.path.dirname(os.path.abspath(__file__)); L=['pt','en','es','fr']; O={}
T={'an':['autor não identificado','unknown author','autor no identificado','auteur non identifié'],'bc':['Biblioteca do Congresso dos Estados Unidos','Library of Congress','Biblioteca del Congreso de Estados Unidos','Bibliothèque du Congrès des États-Unis'],
 'D':['domínio público','public domain','dominio público','domaine public'],'rec':[' (recorte)',' (cropped)',' (recorte)',' (recadrage)'],'via':['via','via','vía','via'],'foto':['foto de','photo by','foto de','photo de'],
 'apartir':['a partir de','after','a partir de','d’après'],'grav':['gravura de','engraving by','grabado de','gravure de'],'mij':['Marinha Imperial Japonesa','Imperial Japanese Navy','Armada Imperial Japonesa','Marine impériale japonaise'],'jik':['Universidade Jikei','Jikei University','Universidad Jikei','Université Jikei'],'ngs':['Biblioteca Estadual de Nova Gales do Sul','State Library of New South Wales','Biblioteca Estatal de Nueva Gales del Sur','Bibliothèque d’État de Nouvelle-Galles du Sud'],'arn':['Arquivo Nacional','National Archives of Brazil','Archivo Nacional de Brasil','Archives nationales du Brésil'],'nar':['Arquivos Nacionais dos Estados Unidos','U.S. National Archives','Archivos Nacionales de Estados Unidos','Archives nationales des États-Unis'],
 'livro':['do livro','from the book','del libro','tiré du livre']}
def tr(t,i):
    for k,v in T.items(): t=t.replace('{'+k+'}',v[i])
    return t
def F(s,p,arq,autor,lic,leg,alt,pos=None,casa=None,inteira=False):
    assert len(leg)==len(alt)==4,(s,p); p={'O':'abertura','A':'a','B':'b','C':'corpo'}[p]; d={'arquivo':arq}
    if casa: d['casa']='leves-h/'+casa
    if pos: d['pos']=pos
    if inteira: d['inteira']=True
    up=lambda x:x[:1].upper()+x[1:]
    d['leg']={l:f"{leg[i]}{T['rec'][i] if casa else ''}. {up(tr(autor,i))}, {tr('{D}' if lic=='D' else lic,i)}, {T['via'][i]}" for i,l in enumerate(L)}; d['alt']=dict(zip(L,alt)); O.setdefault(s,{})[p]=d
for n in (1,2,3,4,5,6):
    exec(open(f'{A}/fichas-{n}.txt',encoding='utf8').read())
if __name__=='__main__':
    j=json.load(open(A+'/imagens.json',encoding='utf8')); v=list(j)[:6]; j={k:j[k] for k in v}; assert not set(v)&set(O); j.update(O)
    json.dump(j,open(A+'/imagens.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(O),'duelos,',sum(map(len,O.values())),'fichas')
