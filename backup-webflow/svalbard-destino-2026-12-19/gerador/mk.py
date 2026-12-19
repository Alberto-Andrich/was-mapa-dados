# uso: python3 mk.py <modulo> create  -> payload de criação PT (sem corpo, foto pela URL do Worker)
#      python3 mk.py <modulo> rest <item> <fileId> <url> -> PT update + EN/ES/FR
import sys,json,importlib;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));import build
OUT='/home/claude/was-mapa-dados/backup-webflow/svalbard-destino-2026-12-19'
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
ICON={'travessia':('6b0c6be4a39f7805db18bf67','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6be4a39f7805db18bf67_6b0c68ce5e8ff86f0c37e348_perereca-travessia.svg'),
'cume':('6b0c6a073e4266c4b6151801','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a073e4266c4b6151801_6b0c68bf3e4266c4b6149e11_perereca-cume.svg'),
'polo':('6b0c6be3a39f7805db18bf2a','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6be3a39f7805db18bf2a_6b0c68cd15bd64a9b38aa962_perereca-polo.svg'),
'expedicao':('6b0c6b727cea50ef88efe0e1','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6b727cea50ef88efe0e1_6b0c68c004b46d653163a7a0_perereca-expedicao.svg'),
'offroad':('6b0c6c5b08995e04711c5c31','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6c5b08995e04711c5c31_6b0c68ca868937b0999b94ec_perereca-offroad.svg'),
'vulcao':('6b0c6a063e4266c4b61517f8','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517f8_6b0c68cf77d6d4459f5089e8_perereca-vulcao.svg'),
'mergulho':('6b0c6a063e4266c4b61517fb','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517fb_6b0c68c90e75ea9f68d8df40_perereca-mergulho.svg'),
'caverna':('6b0c6b727cea50ef88efe0de','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6b727cea50ef88efe0de_6b0c68bf08995e04711b1d72_perereca-caverna.svg'),
'parque-nacional':('6b0c6a063e4266c4b61517fe','https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6a063e4266c4b61517fe_6b0c68cc01bb4a25ba90f0e5_perereca-parque-nacional.svg')}
n=sys.argv[1];mode=sys.argv[2]
D=importlib.import_module(n).D
icon={'fileId':ICON[D['icon']][0],'url':ICON[D['icon']][1]}
if mode=='create':
  worker=f"https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/{D['key']}-1600.webp"
  fd=build.fielddata(D,'pt',{'url':worker,'alt':D['pt']['alt']},icon)
  if D.get('explorers'): fd['exploradores-que-passaram-por-aqui']=D['explorers']
  json.dump(fd,open(f'{OUT}/{D["slug"]}-pt-criacao.json','w'),ensure_ascii=False,indent=1)
  print(json.dumps([{'cmsLocaleIds':[LOC['pt']],'isDraft':False,'fieldData':fd}],ensure_ascii=False))
else:
  item,fid,url=sys.argv[3:6]
  upd=[];new=[]
  for lg in ['pt','en','es','fr']:
    fd=build.fielddata(D,lg,{'fileId':fid,'url':url,'alt':D[lg]['alt']},icon)
    fd['corpo']=build.corpo(D,lg,url)
    if D.get('explorers'): fd['exploradores-que-passaram-por-aqui']=D['explorers']
    json.dump(fd,open(f'{OUT}/{D["slug"]}-{lg}.json','w'),ensure_ascii=False,indent=1)
    if lg=='pt': fd.pop('slug');upd.append({'id':item,'cmsLocaleId':LOC['pt'],'isDraft':False,'fieldData':fd})
    else: new.append({'id':item,'cmsLocaleIds':[LOC[lg]],'isDraft':False,'fieldData':fd})
  json.dump(upd,open(f'{n}_upd.json','w'),ensure_ascii=False);json.dump(new,open(f'{n}_new.json','w'),ensure_ascii=False)
  print(len(json.dumps(upd,ensure_ascii=False)),len(json.dumps(new,ensure_ascii=False)))
