# uso: python3 mk.py <modulo> create  -> payload de criação PT (sem corpo, foto pela URL do Worker)
#      python3 mk.py <modulo> rest <item> <fileId> <url> -> PT update + EN/ES/FR
import sys,json,importlib;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));import build
OUT='/home/claude/was-mapa-dados/backup-webflow/destinos-europa-2026-12-20'
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
ICON={'vulcao':('6b0c6a063e4266c4b61517f8','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517f8_6b0c68cf77d6d4459f5089e8_perereca-vulcao.svg'),
'mergulho':('6b0c6a063e4266c4b61517fb','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517fb_6b0c68c90e75ea9f68d8df40_perereca-mergulho.svg'),
'caverna':('6b0c6b727cea50ef88efe0de','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6b727cea50ef88efe0de_6b0c68bf08995e04711b1d72_perereca-caverna.svg'),
'expedicao':('6b0c6b727cea50ef88efe0e1','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6b727cea50ef88efe0e1_6b0c68c004b46d653163a7a0_perereca-expedicao.svg'),
'parque-nacional':('6b0c6a063e4266c4b61517fe','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517fe_6b0c68cc01bb4a25ba90f0e5_perereca-parque-nacional.svg')}
n=sys.argv[1];mode=sys.argv[2]
D=importlib.import_module(n).D
icon={'fileId':ICON[D['icon']][0],'url':ICON[D['icon']][1]}
if mode=='create':
  worker=f"https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/{D['key']}-1600.webp"
  fd=build.fielddata(D,'pt',{'url':worker,'alt':D['pt']['alt']},icon)
  if D.get('explorers'): fd['exploradores-que-passaram-por-aqui']=D['explorers']
  fd.pop('foto-principal',None)  # dica 269
  json.dump(fd,open(f'{OUT}/{D["slug"]}-pt-criacao.json','w'),ensure_ascii=False,indent=1)
  print(json.dumps([{'cmsLocaleIds':[LOC['pt']],'isDraft':False,'fieldData':fd}],ensure_ascii=False))
else:
  item,fid,url=sys.argv[3:6]
  upd=[];new=[]
  for lg in ['pt','en','es','fr']:
    fd=build.fielddata(D,lg,{'fileId':fid,'url':url,'alt':D[lg]['alt']},icon)
    fd['corpo']=(build.corpo_guerra if D.get('modo')=='guerra' else build.corpo)(D,lg,f"https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/{D['key']}-1600.webp")  # 20/12: foto do corpo pelo Worker (tráfego)
    if D.get('explorers'): fd['exploradores-que-passaram-por-aqui']=D['explorers']
    fd['foto-de-compartilhamento-worker']=url  # 21/12 chat 71: og:image dos destinos sem Foto principal
    json.dump(fd,open(f'{OUT}/{D["slug"]}-{lg}.json','w'),ensure_ascii=False,indent=1)
    if lg=='pt': fd.pop('slug');upd.append({'id':item,'cmsLocaleId':LOC['pt'],'isDraft':False,'fieldData':fd})
    else: new.append({'id':item,'cmsLocaleIds':[LOC[lg]],'isDraft':False,'fieldData':fd})
  json.dump(upd,open(f'{n}_upd.json','w'),ensure_ascii=False);json.dump(new,open(f'{n}_new.json','w'),ensure_ascii=False)
  print(len(json.dumps(upd,ensure_ascii=False)),len(json.dumps(new,ensure_ascii=False)))
