import json,sys,glob,re,html
cc=sys.argv[1];f=sys.argv[2] if len(sys.argv)>2 else ''
seen=set()
for p in sorted(glob.glob(f'hemeroteca/busca/perfil-*-{cc}-*{f}*.txt')):
  t=open(p,encoding='utf8',errors='replace').read();h,b=t.split('\n',1)
  try:d=json.loads(b)
  except Exception:print('##',p.split('/')[-1],h,'JSON?',len(b));continue
  pg=(d.get('query')or{}).get('pages',{});out=[]
  for v in pg.values():
    if v['title'] in seen:continue
    i=(v.get('imageinfo')or[{}])[0];w,hh=i.get('width',0),i.get('height',1)
    m=i.get('extmetadata',{});g=lambda k:re.sub('<[^>]+>','',html.unescape(m.get(k,{}).get('value',''))).strip().replace('\n',' ')
    if w>=3000 and w>hh*1.3 and w<hh*2.3:
      seen.add(v['title']);out.append(f"{v['title'][5:]} | {w}x{hh} | {g('LicenseShortName')} | {g('Artist')[:40]} | {g('ImageDescription')[:110]}")
  print('##',p.split('/')[-1],h[:9],len(pg),len(out))
  for o in out[:45]:print(o)
