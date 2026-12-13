import sys,json,importlib;sys.path[:0]=['ferramentas/destinos','ferramentas/destinos/caribe']
import gerar
mod,img,fid,which=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
d=importlib.import_module(mod)
out='backup-webflow/destinos-2026-12-13/caribe-lote2/'
for l in which.split(','):
  fd=gerar.campos(l,d.M,d.T[l],img,fid)
  json.dump(fd,open(out+f"{d.M['slug']}-{l}.json",'w'),ensure_ascii=False,indent=1)
  if l=='pt': fd={'corpo':fd['corpo']}
  print('=====',l);print(json.dumps(fd,ensure_ascii=False))
