# -*- coding: utf-8 -*-
import json,base,re
import p1,p2,p3,p4,imagens  # imagens: correções depois de olhar cada imagem
C={
"elefante-rembrandt":["o desenho do elefante e quem era Hansken","as datas e viagens do elefante"],
"concha-rembrandt":["a gravura, a data e a concha"],
"shah-jahan-rembrandt":["o desenho e os modelos mogóis que Rembrandt copiou"],
"tanger-hollar":["vida de Hollar e a viagem a Tânger em 1669","Tânger inglesa, dote de Catarina de Bragança"],
"capivara-post":["a tela, o forte de 1637, o presente a Luís XIV","Post e as paisagens do Brasil"],
"mercado-recife-wagener":["quem foi Wagener, soldado e escrivão no Recife","a rua e o mercado no Recife","Nassau e a escravidão no Brasil holandês"],
"geografo-vermeer":["a tela, a data e o museu","globo, mapa na parede e roupa japonesa"],
"mapa-selden":["o mapa, as rotas e a história na Biblioteca Bodleiana"],
"passaros-do-sul-bayer":["os navegadores e as constelações do sul","o atlas Uranometria"],
"mapa-catawba":["o mapa, a cópia e a autoria catawba"],
"kangxi-monte-tai":["o rolo, a viagem do imperador e o monte Tai"],
"barco-shitao":["o álbum, a data e o rio Qinhuai"],
"estrela-kepler":["data, brilho e observação da estrela de 1604","Kepler e a última supernova vista na Via Láctea","a estrela marcada com N no livro"],
"fogo-da-terra-kircher":["o fogo central e os canais entre vulcões","vida e livros de Kircher"],
"vesuvio-kircher":["os terremotos de 1638 e a ideia dos vulcões ligados","a descida na cratera","a gravura do Vesúvio"],
"potala-grueber":["a viagem a Lhasa e a vista do Potala","o percurso de Pequim a Agra, 1661 a 1662","vida de Grueber e morte de Dorville"],
"lua-hevelius":["Hevelius e os mapas da Lua"],
"saturno-huygens":["o anel, a lua Titã e o que Galileu tinha visto"],
"bichinhos-leeuwenhoek":["a carta de 1683, a placa dos dentes e o desenhista contratado","a primeira descrição de bactérias"],
"aranhas-merian":["a prancha 18, as espécies, a viagem","os nomes dos animais e o que hoje se sabe","vida e críticas ao trabalho dela"],
"mangazeia-witsen":["Mangazeia e a rota do Ártico","a cidade das peles, datas","a proibição da rota e o fim da cidade"],
"torre-de-porcelana-nieuhof":["a embaixada de 1655 a 1657 e o livro de 1665","a torre de Nanquim na gravura"],
"nilgai-mansur":["o desenho, a data e o animal","o título de Mansur","as memórias do imperador Jahangir"],
"matsushima-sotatsu":["os biombos, a data e a baía de Matsushima"],
}
R=json.load(open("../../../desenhos-ilustracoes-2026-12-28/obras.json")); R=R if isinstance(R,list) else R["obras"]
V=dict(epoca="s17 s18",regiao="americas africa europa oriente asia oceania artico antartica ceu",tema="gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos",tecnica="pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa")
OB=sorted(base.OB,key=lambda x:x["ano"]); F=["# Fontes do lote 3 (48 obras, 1600 a 1749)\n"]
for x in OB:
    f=x["fontes"]
    if isinstance(f[0],str): assert len(f)==len(C[x["id"]]),x["id"]; f=list(zip(f,C[x["id"]]))
    f=list(f)+imagens.EXTRA.get(x["id"],[])
    x["fontes"]=[u for u,_ in f]
    F.append(f"## {x['titulo']['pt']} (`{x['id']}`)\n- Arquivo: {x['pagina']} ({x['w']} x {x['h']} px). Licença: {x['licenca']}.")
    F+= [f"- {u} : {c}" for u,c in f]; F.append("")
from collections import Counter
e=[]
if len(OB)!=48:e.append(len(OB))
for k in ("id","arquivo"):
    if len({x[k] for x in OB})!=48:e.append("repetido "+k)
    e+= [("nas 60",x[k]) for x in OB if x[k] in {r[k] for r in R}]
for x in OB:
    for k,v in V.items():
        if x[k] not in v.split(): e.append((x["id"],k,x[k]))
    for k in "autor data lugar acervo titulo legenda importa alt".split():
        if set(x[k])!=set(base.L) or not all(x[k].values()): e.append((x["id"],k))
    if max(x["w"],x["h"])<1600 or not 1600<=x["ano"]<=1749: e.append((x["id"],"tam/ano"))
    if set(R[0])-set(x)-{"chave","imagem1600","imagem800","fontes_importa"}: e.append((x["id"],set(R[0])-set(x)))
c=Counter(x["artista"] for x in OB); e+=[a for a in c.items() if a[1]>4]
print("erros",e); print(c.most_common(4),Counter(x["regiao"] for x in OB),Counter(x["tema"] for x in OB),Counter(x["povo"] for x in OB),Counter(x["licenca"] for x in OB),sep="\n")
for x in OB:
    r=x.get("recorte")
    if r and not (len(r)==4 and min(r)>=0 and r[0]+r[2]<=1 and r[1]+r[3]<=1): e.append((x["id"],"recorte"))
    if x.get("fora") and not x.get("motivo"): e.append((x["id"],"motivo"))
if e: print("ERROS",e); raise SystemExit(1)
json.dump(OB,open("../obras.json","w"),ensure_ascii=False,indent=1)
open("../lista-commons.txt","w").write("\n".join(x["arquivo"] for x in OB)+"\n")
open("../FONTES.md","w").write("\n".join(F))
