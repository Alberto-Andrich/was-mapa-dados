import sys,json,importlib;sys.path[:0]=['ferramentas/destinos','ferramentas/destinos/caribe']
import gerar
mod,img,fid,l=sys.argv[1:5]
d=importlib.import_module(mod)
fd=gerar.campos(l,d.M,d.T[l],img,fid if fid!='-' else None)
json.dump(fd,open(f"backup-webflow/destinos-2026-12-13/caribe-lote2/{d.M['slug']}-{l}.json",'w'),ensure_ascii=False,indent=1)
if len(sys.argv)>5 and sys.argv[5]=='semcorpo': fd.pop('corpo')
print(json.dumps(fd,ensure_ascii=False))
