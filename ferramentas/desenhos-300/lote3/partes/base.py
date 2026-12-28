# -*- coding: utf-8 -*-
from urllib.parse import quote
L=("pt","en","es","fr")
OB=[]
def q(t):
    if isinstance(t,str): t=(t,)*4
    assert len(t)==4,t
    return dict(zip(L,t))
def o(id,arquivo,w,h,autor,data,ano,regiao,tema,tecnica,artista,povo,lugar,acervo,titulo,legenda,importa,alt,fontes,licenca="Domínio público",foto="",aviso=""):
    s="Século 17" if ano<1701 else "Século 18"
    e="s17" if ano<1701 else "s18"
    OB.append(dict(id=id,arquivo=arquivo,w=w,h=h,
      pagina="https://commons.wikimedia.org/wiki/File:"+quote(arquivo.replace(" ","_"),safe="_(),.!'-:"),
      autor=q(autor),foto=foto,data=q(data),ano=ano,seculo=s,epoca=e,regiao=regiao,tema=tema,tecnica=tecnica,
      artista=artista,povo=povo,lugar=q(lugar),acervo=q(acervo),licenca=licenca,titulo=q(titulo),legenda=q(legenda),
      importa=q(importa),alt=q(alt),aviso=q(aviso) if aviso else "",link="",fontes=fontes))
