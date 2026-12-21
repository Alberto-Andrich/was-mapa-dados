# uso: python3 fila.py <eNN> <nome-da-fila>  -> ferramentas/cms/fila/<eNN>-<nome>.json (depois de mk.py rest)
import json,sys,os
n,nome=sys.argv[1:3];g=os.path.dirname(os.path.abspath(__file__))+'/'
its=json.load(open(g+n+'_upd.json'))+json.load(open(g+n+'_new.json'));out=[]
for it in its:
  fd=dict(it['fieldData']);fd.pop('slug',None);fd.pop('exploradores-que-passaram-por-aqui',None) if not fd.get('exploradores-que-passaram-por-aqui') else None
  fd.pop('foto-principal',None)  # chat 68: foto só no corpo, pelo Worker (regra: nada de campo de imagem do CMS para foto nova)
  out.append({'id':it['id'],'cmsLocaleId':it.get('cmsLocaleId') or it['cmsLocaleIds'][0],'fieldData':fd})
p=f'/home/claude/was-mapa-dados/ferramentas/cms/fila/{n}-{nome}.json'
json.dump({'colecao':'6b0837c81c01a8c7356ac72e','itens':out},open(p,'w'),ensure_ascii=False,indent=1);print(p,[len(o['fieldData']['corpo']) for o in out])
