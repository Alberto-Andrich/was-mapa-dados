import sys,json,re,importlib,base64,hashlib
sys.dont_write_bytecode=True;sys.path.insert(0,'ferramentas/series')
L=['pt','en','es','fr'];Q=lambda s:re.sub(r'<[^>]+>','',s).replace('&nbsp;',' ')
C={'vivaldi':(1291.37,None,'oceanos','exped',('maio de 1291','May 1291','mayo de 1291','mai 1291')),
'flordelamar':(1511.92,None,'oceanos','naufragio',('fim de 1511','late 1511','fines de 1511','fin 1511')),
'nordicos':(1408.71,'1408-09-16','polos','marco',None),
'roanoke':(1590.63,None,'terras','marco',('agosto de 1590','August 1590','agosto de 1590','août 1590')),
'rongorongo':(1864.0,None,'origens','descob',('1864',)*4),
'baychimo':(1931.9,None,'polos','naufragio',('novembro de 1931','November 1931','noviembre de 1931','novembre 1931')),
'voo19':(1945.926,'1945-12-05','ceu','voo',None),
'wow':(1977.62,'1977-08-15','ciencia','descob',None),
'leichhardt':(1848.257,None,'terras','exped',('abril de 1848','April 1848','abril de 1848','avril 1848'))}
I=[];D={}
for n,(y,d,th,k,dl) in C.items():
    c=importlib.import_module('misterios.'+n).D;i='ms-'+n
    o={'id':i,'y':y,'th':th,'imp':2,'k':k,'t':[c['nome'][l] for l in L]}
    if d:o['d']=d
    if dl:o['dl']=list(dl)
    I.append(o)
    f=c['foto'];D[i]={'h':o['t'],'x':[Q(c['resumo'][l]) for l in L],'lx':[Q(c['lead'][l]) for l in L],'l':[{'u':'/unsolved-mysteries/'+c['slug'],'n':o['t']}],
     'img':'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'+f['chave']+'-800.webp','leg':[Q(f['leg'][l]).rstrip().rsplit(',',1)[0]+', Wikimedia Commons' for l in L],'alt':[f['alt'][l] for l in L]}
    print(n,o['t'][0],'|',D[i]['leg'][0])
X={}
for n,a in (('maryceleste','n680'),('leichhardt','n596')):
    c=importlib.import_module('misterios.'+n).D;X[a]={'u':'/unsolved-mysteries/'+c['slug'],'n':[c['nome'][l] for l in L]}
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
s=open('v1/linha-do-tempo/linha-do-tempo-1.10.6.js').read()
f='/* 1.10.7 (31/12/2026): os misterios novos entram na linha do tempo */\nvar MSI=%s,MSD=%s,MSL=%s;\nfunction misItens(I){MSI.forEach(function(n){if(I.some(function(i){return i.id==n.id}))return;var p=I.findIndex(function(i){return i.y>n.y});if(p<0)I.push(n);else I.splice(p,0,n)})}\nfunction misDet(D){for(var k in MSD)if(!D[k])D[k]=MSD[k];for(k in MSL)if(D[k])D[k].l=(D[k].l||[]).concat([MSL[k]])}\n'%(j(I),j(D),j(X))
s=s.replace('function carregaDet(){',f+'function carregaDet(){',1)
assert s.count('fotosWAS(j.det);DET=')==1 and s.count('tegItens(j.itens);')==1
s=s.replace('fotosWAS(j.det);DET=','fotosWAS(j.det);misDet(j.det);DET=').replace('tegItens(j.itens);','tegItens(j.itens);misItens(j.itens);')
open('v1/linha-do-tempo/linha-do-tempo-1.10.7.js','w').write(s);print(len(s))
