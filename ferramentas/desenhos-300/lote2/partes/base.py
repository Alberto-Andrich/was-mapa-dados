from urllib.parse import quote
L=('pt','en','es','fr')
def t(*a):
    if len(a)==1: a=a*4
    assert len(a)==4,a
    return dict(zip(L,a))
def obra(id,arquivo,w,h,autor,data,ano,regiao,tema,tecnica,artista,povo,lugar,acervo,licenca,titulo,legenda,importa,alt,fontes,foto='',aviso='',**mais):
    s=15 if ano<=1500 else 16
    return dict(id=id,arquivo=arquivo,w=w,h=h,pagina='https://commons.wikimedia.org/wiki/File:'+quote(arquivo.replace(' ','_'),safe="(),;:'!-_."),
      autor=autor,foto=foto,data=data,ano=ano,seculo=f'Século {s}',epoca=f's{s}',regiao=regiao,tema=tema,tecnica=tecnica,artista=artista,povo=povo,
      lugar=lugar,acervo=acervo,licenca=licenca,titulo=titulo,legenda=legenda,importa=importa,alt=alt,aviso=aviso,link='',fontes=[f[0] for f in fontes],_f=fontes,**mais)
LEO=t('Leonardo da Vinci','Leonardo da Vinci','Leonardo da Vinci','Léonard de Vinci')
DUR=t('Albrecht Dürer')
WIN=t('Coleção Real britânica, Windsor','Royal Collection, Windsor','Colección Real británica, Windsor','Collection royale britannique, Windsor')
ALB=t('Museu Albertina, Viena','Albertina Museum, Vienna','Museo Albertina, Viena','Musée Albertina, Vienne')
MET=t('Metropolitan Museum, Nova York','Metropolitan Museum, New York','Metropolitan Museum, Nueva York','Metropolitan Museum, New York')
MILAO=t('Milão, Itália','Milan, Italy','Milán, Italia','Milan, Italie')
NUR=t('Nuremberg, Alemanha','Nuremberg, Germany','Núremberg, Alemania','Nuremberg, Allemagne')
PD='Domínio público'
