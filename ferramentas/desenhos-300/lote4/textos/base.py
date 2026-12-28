OBRAS=[]
def O(id,arq,w,h,autor,data,ano,regiao,tema,tecnica,artista,povo,lugar,acervo,lic,T,C,I,A,fontes,foto='',aviso='',fora=''):
    OBRAS.append(dict(id=id,arquivo=arq,w=w,h=h,autor=autor,foto=foto,data=data,ano=ano,regiao=regiao,tema=tema,tecnica=tecnica,artista=artista,povo=povo,lugar=lugar,acervo=acervo,licenca=lic,titulo=T,legenda=C,importa=I,alt=A,aviso=aviso,fontes=fontes,fora=fora))
PD='Domínio público'
RMG=["National Maritime Museum, Greenwich, Londres","National Maritime Museum, Greenwich, London","National Maritime Museum, Greenwich, Londres","National Maritime Museum, Greenwich, Londres"]
NHM=["Museu de História Natural, Londres","Natural History Museum, London","Museo de Historia Natural, Londres","Natural History Museum, Londres"]
def ca(a): return [f"cerca de {a}",f"about {a}",f"hacia {a}",f"vers {a}"]
