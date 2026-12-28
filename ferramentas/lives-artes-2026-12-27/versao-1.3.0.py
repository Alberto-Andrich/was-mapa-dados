"""28/12/2026: versão 1.3.0 = 1.2.0 + 15 artes que estavam como capa dos vídeos no Instagram da WAS (junho a agosto de 2020), com os temas e nomes impressos nelas.
Uso: python3 -B versao-1.3.0.py ARTES   (ARTES: pasta com <id>.jpg, fora do repo). O CSS continua o 1.2.0. O próximo ajuste parte destes arquivos 1.3.0, não de montar.py."""
import json,os,sys,re
from PIL import Image,ImageEnhance,ImageFilter,ImageOps
A=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(A,'../../v1/lives/'); S=os.path.join(A,'../../v1/leves-h/lives/'); N='\u00a0'
T=lambda p,e,s,f:dict(pt=p,en=e,es=s,fr=f.replace(' :',N+':'))
TEMAS={
 '2020-06-27-rapharaine':T('Profissão: guia de montanha','Mountain guide as a profession','Profesión: guía de montaña','Guide de montagne, le métier'),
 '2020-06-30-pehauck':T('As 14x6k, na Bolívia: a volta ao assunto','The 14x6k in Bolivia: back to the subject','Las 14x6k, en Bolivia: de vuelta al tema','Les 14x6k, en Bolivie : retour sur le sujet'),
 '2020-07-02-mnandamay':T('Mal de altitude','Altitude sickness','Mal de altura','Le mal des montagnes'),
 '2020-07-08-marcelo':T('Aconcágua: o gigante das Américas','Aconcagua: the giant of the Americas','Aconcagua: el gigante de las Américas','Aconcagua : le géant des Amériques'),
 '2020-07-09-humbertocostagn02':T('Sobrevivência e bushcraft','Survival and bushcraft','Supervivencia y bushcraft','Survie et bushcraft'),
 '2020-07-09-lukssato':T('Proteções móveis para escalada em rocha','Removable protection for rock climbing','Protecciones móviles para la escalada en roca','Protections amovibles pour l’escalade en rocher'),
 '2020-07-10-clubetrekking':T('Trekking no Rio Grande do Sul','Trekking in Rio Grande do Sul','Trekking en Rio Grande do Sul','Le trekking dans le Rio Grande do Sul'),
 '2020-07-16-giulianotoniolo':T('Bushcraft: a arte do mato','Bushcraft: the art of the woods','Bushcraft: el arte del monte','Bushcraft : l’art des bois'),
 '2020-08-07-danielmfpinheiro':T('Pai, filho e montanha','Father, son and mountain','Padre, hijo y montaña','Père, fils et montagne')}
PESSOAS={
 'millena':('Millena Pitanguy',T('Instrutora da Outward Bound Brasil e educadora do Leave No Trace na época da conversa','Outward Bound Brasil instructor and Leave No Trace educator at the time of the conversation','Instructora de Outward Bound Brasil y educadora de Leave No Trace en la época de la conversación','Instructrice d’Outward Bound Brasil et éducatrice Leave No Trace au moment de la conversation')),
 'humberto':('Humberto Costa',T('Instrutor de sobrevivência e bushcraft','Survival and bushcraft instructor','Instructor de supervivencia y bushcraft','Instructeur de survie et de bushcraft')),
 'sato':('Lucas Sato',T('Guia e instrutor de montanhismo e escalada','Mountaineering and climbing guide and instructor','Guía e instructor de montañismo y escalada','Guide et instructeur d’alpinisme et d’escalade')),
 'clubet':('Tiago Korb',T('Montanhista, à frente do Clube Trekking na época da conversa','Mountaineer, head of Clube Trekking at the time of the conversation','Montañista, al frente del Clube Trekking en la época de la conversación','Alpiniste, à la tête du Clube Trekking au moment de la conversation')),
 'dpinheiro':('Daniel Felix',T('Turismólogo e guia de ecoturismo','Tourism graduate and ecotourism guide','Licenciado en turismo y guía de ecoturismo','Diplômé en tourisme et guide d’écotourisme')),
 'noel':('Sérgio Felix, o Noel',T('Professor de educação física e guia de ecoturismo','Physical education teacher and ecotourism guide','Profesor de educación física y guía de ecoturismo','Professeur d’éducation physique et guide d’écotourisme'))}
GUIA={'2020-07-08-marcelo':'aconcagua'}
d=json.load(open(V+'lives-1.2.0.json',encoding='utf8')); P=d['pessoas']; L={l['id']:l for l in d['lives']}
d['atualizado']='2026-12-28'; d['guias']['aconcagua']=dict(u='/destinations/aconcagua',n=T('Guia do Aconcágua','Guide to Aconcagua','Guía del Aconcagua','Guide de l’Aconcagua'))
for i,t in TEMAS.items(): assert 't' not in L[i],i; L[i]['t']=t
for i,g in GUIA.items(): L[i]['g']=[g]
for k,(n,q) in PESSOAS.items(): P[k]['n']=[n]; P[k]['q']=q
ids=[]
for f in sorted(os.listdir(sys.argv[1])):
    i=f[:-4]; assert i in L and 'r' not in L[i],i; L[i]['r']=1; ids.append(i)
    im=Image.open(os.path.join(sys.argv[1],f)).convert('RGB'); G=(1280,1600)
    g=ImageEnhance.Brightness(ImageOps.fit(im.resize((192,341)),(192,240)).filter(ImageFilter.GaussianBlur(9)).resize(G,Image.BICUBIC)).enhance(.72)
    m=im.resize((round(im.width*G[1]/im.height),G[1]),Image.LANCZOS); g.paste(m,((G[0]-m.width)//2,0))
    for w in (640,320): g.resize((w,w*5//4),Image.LANCZOS).save(f'{S}{i}-{w}.webp','WEBP',quality=82,method=6)
s=json.dumps(d,ensure_ascii=False,separators=(',',':')); assert '\u2014' not in s and '\u2013' not in s
open(V+'lives-1.3.0.json','w',encoding='utf8').write(s)
t=open(V+'lives-1.2.0.js',encoding='utf8').read(); open(V+'lives-1.3.0.js','w',encoding='utf8').write(t.replace('1.2.0','1.3.0'))
for l in ('pt','en','es','fr'):
    t=open(f'{V}pagina-1.2.0-{l}.js',encoding='utf8').read(); n=t.count('lives-1.2.0.js'); assert n>=1; open(f'{V}pagina-1.3.0-{l}.js','w',encoding='utf8').write(t.replace('lives-1.2.0.js','lives-1.3.0.js'))
open(os.path.join(A,'ids.txt'),'w').write('\n'.join(l['id'] for l in d['lives'] if l.get('r'))+'\n')
print('artes novas',len(ids),'com arte',sum('r' in l for l in d['lives']),'de',len(d['lives']),'com tema',sum('t' in l for l in d['lives']))
