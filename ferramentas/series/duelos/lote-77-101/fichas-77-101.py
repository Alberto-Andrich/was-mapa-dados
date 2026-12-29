#!/usr/bin/env python3
"""Fichas das fotos do lote 77 a 101 -> imagens-77-101.json, no mesmo formato do imagens.json da montagem. Toda foto foi olhada em 29/12/2026.
Licença: ../fichas-commons-2026-12-29.json (campo livre) e as poucas já em v1/leves-h citadas em LEITURA.md. As fichas estão em fichas-6.txt. Uso: python3 -B fichas-77-101.py
F(duelo, papel O A B C, arquivo, autor, licença, legenda x4, alt x4, pos=corte, casa=recorte nosso)."""
import json,os,re
A=os.path.dirname(os.path.abspath(__file__)); L=['pt','en','es','fr']; O={}
# T e F: cópia de estrutura/fichas.py em 29/12/2026, para este arquivo não depender de outro que muda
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
exec(open(A+'/fichas-6.txt',encoding='utf8').read())
t=json.dumps(O,ensure_ascii=False,indent=1); assert not re.search(r'\{[a-zA-Z]+\}',t),re.findall(r'\{[a-zA-Z]+\}',t); assert not re.search('[—–@]',re.sub(r'"arquivo": ".*?"','',t))
lic={x['q'][5:]:x for x in json.load(open(A+'/../fichas-commons-2026-12-29.json',encoding='utf8'))}
for s,d in O.items():
    for p,f in d.items():
        x=lic.get(f['arquivo'])
        if not x: print('licença fora do arquivo de fichas (ver LEITURA.md):',s,p,f['arquivo'])
        else:
            assert x['livre'],f['arquivo']; q=x['lic']
            if q.startswith('CC') and q!='CC0' and q not in f['leg']['pt']: print('LICENÇA DIFERENTE',f['arquivo'],q)
            if q=='Public domain' and 'domínio público' not in f['leg']['pt']: print('LICENÇA DIFERENTE',f['arquivo'],q)
open(A+'/imagens-77-101.json','w',encoding='utf8').write(t); print(len(O),'duelos,',sum(map(len,O.values())),'fichas')
