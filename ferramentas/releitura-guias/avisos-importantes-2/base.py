"""Corpo mais novo, nas 4 linguas, dos guias 19 a 36. So leitura. Mesma logica do ../corpos.py, mas com id+lingua e guardando de onde veio.
Uso: python3 base.py  -> grava base.json {slug: {id, linguas: {pt: {fonte, sha256, corpo}}}}"""
import json,gzip,glob,os,re,hashlib,collections
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..','..','..')
COL='6b0837c81c01a8c7356ac72e'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
G='rocky-mountain-national-park komodo-national-park phnom-kulen picos-de-europa-national-park sint-eustatius sutjeska-national-park tre-cime-di-lavaredo-dolomites death-valley vanoise-national-park vavau-tonga lake-assal banc-d-arguin-national-park ometepe mount-aragats anavilhanas azores bariloche-nahuel-huapi bjeshket-e-nemuna-national-park'.split()
if __name__=='__main__':
  slug={};T=collections.defaultdict(collections.OrderedDict);venc=collections.defaultdict(set);bk={};locs=set()
  def add(k,src,c):
    if c: T[k].setdefault(c,[]).append(src)
  for p in sorted(glob.glob(R+f'/backup-webflow/trafego-corpos-*/{COL}.json.gz')):
    for x in json.load(gzip.open(p)): locs.add(x['loc']); add((x['id'],x['loc']),p.split('/')[-2],x['valor'])
  for f in sorted(glob.glob(R+'/backup-webflow/cms-gravar/*.gz')):
    n=os.path.basename(f)[:-8]
    for x in json.load(gzip.open(f)):
      fd=x.get('fieldData') or {}
      if fd.get('slug'): slug.setdefault(x['id'],set()).add(fd['slug'])
      if fd.get('corpo'): add((x['id'],x['cmsLocaleId']),'antes:'+n,fd['corpo']); bk.setdefault((x['id'],x['cmsLocaleId'],n[:-5]),[]).append(fd['corpo'])
  for f in sorted(glob.glob(R+'/ferramentas/cms/fila/*.json')):
    d=json.load(open(f)); n=os.path.basename(f)[:-5]
    if not isinstance(d,dict) or d.get('colecao')!=COL or n.startswith('avisos-imp'): continue
    for x in d['itens']:
      k=(x['id'],x['cmsLocaleId']); fd=x.get('fieldData') or {}
      if fd.get('slug') or x.get('slug'): slug.setdefault(x['id'],set()).add(fd.get('slug') or x['slug'])
      bs=bk.get(k+(n,),[]); a=fd.get('corpo'); b=bs[0] if bs else None
      if not a and x.get('trocas') and b:
        a=b
        for t in x['trocas']:
          a=a.replace(t['antes'],t['depois'])
      if a:
        add(k,'depois:'+n+('' if bs else ' (SEM BACKUP: talvez nao gravada)'),a)
        for y in bs:
          if y!=a: venc[k].add(y)
  inv={}
  for i,s in slug.items():
    for z in s: inv.setdefault(z,set()).add(i)
  for k in T:
    for c in T[k]:
      m=re.search(r'worldadventuresociety\.org/destinations/([a-z0-9-]+)',c)
      if m and k[0] not in slug: inv.setdefault(m[1],set()).add(k[0])
  print('linguas',locs)
  out={}
  for g in G:
    for i in inv.get(g,()):
      for loc,l in L.items():
        k=(i,loc)
        if k not in T: print(g,i,l,'SEM CORPO'); continue
        sink=[c for c in T[k] if c not in venc[k]]
        print(g,i,l,len(T[k]),'versoes; pontas',[(T[k][c],len(c)) for c in sink])
        if len(sink)>=1:
          # ponta mais nova: gravada depois do trafego de 22/12 vale mais; entre as outras, a copia de backup de 24/12 e depois a de 22/12
          def nota(c):
            o=T[k][c]
            if any(y.startswith('antes:avisos-imp-2') for y in o): return 9  # backup do modo TESTE desta fila: e o CMS de verdade
            if any(y.startswith('depois:') and 'SEM BACKUP' not in y for y in o): return 4
            if any(y.startswith('antes:destinos-foto-dupla-2026-12-24') for y in o): return 3
            if any('otimiza-2026-12-22' in y for y in o): return 2
            return 1
          sink.sort(key=nota,reverse=True); c=sink[0]; out.setdefault(g,{'id':i,'linguas':{}})['linguas'][l]={'loc':loc,'fonte':T[k][c],'sha256':hashlib.sha256(c.encode()).hexdigest(),'corpo':c}
    if g not in inv: print(g,'NAO ACHADO')
  # galerias de 25/12 (ferramentas/fotos-guias/galeria.py): gravadas DEPOIS do backup que esta no repo. Refaz a mesma insercao, sem rede.
  import subprocess,sys,tempfile
  GAL={'01':['bariloche-nahuel-huapi','death-valley','tre-cime-di-lavaredo-dolomites'],'03':['picos-de-europa-national-park','rocky-mountain-national-park']}
  for n,gs in GAL.items():
    with tempfile.TemporaryDirectory() as d:
      json.dump({g:{l:x['corpo'] for l,x in out[g]['linguas'].items()} for g in gs},open(d+'/e.json','w'))
      print(subprocess.run([sys.executable,'-B',R+'/ferramentas/fotos-guias/galeria.py','teste',n,'--local',d+'/e.json',d+'/s.json'],env={**os.environ,'GUIAS':' '.join(gs)},capture_output=True,text=True,check=True).stdout)
      sai=json.load(open(d+'/s.json'))
    for g in gs:
      if g not in sai: continue  # a base ja veio com a galeria
      for l,x in out[g]['linguas'].items():
        x['corpo']=sai[g][l]; x['fonte']=x['fonte']+['galeria do lote '+n+' refeita']; x['sha256']=hashlib.sha256(sai[g][l].encode()).hexdigest()
  out={g:out[g] for g in G}
  json.dump(out,open(AQ+'/base.json','w'),ensure_ascii=False)
