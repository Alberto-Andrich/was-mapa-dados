"""Corpo mais novo, nas 4 linguas, dos guias 37 a 53. So leitura. Mesma logica do ../corpos.py, mas com id+lingua e guardando de onde veio.
Uso: python3 base.py                 -> usa o backup mais novo da fila avisos-imp-3-leitura (ou de um teste da avisos-imp-3), se ja estiver no repo; senao, a copia mais nova que achar (PROVISORIO)
     python3 base.py BACKUP.json.gz  -> usa so esse backup, que e o texto real do CMS
Grava base.json {slug: {id, linguas: {pt: {fonte, sha256, corpo}}}} e diz quais guias mudaram em relacao a base anterior, e se foi na seguranca. Falta de lingua para tudo."""
import json,gzip,glob,os,re,sys,hashlib,collections
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..','..','..')
COL='6b0837c81c01a8c7356ac72e'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
G='calf-of-man carretera-austral cinque-terre colca-canyon great-wall-of-china-beijing grytviken saint-helena-island tintamarre lofoten-islands kumano-kodo le-morne-brabant machu-picchu marrakech-high-atlas mayotte iguazu-national-park manu-national-park larvotto-marine-reserve'.split()
ID={'calf-of-man':'6b2bfa4d16ab16bfe1b052b2','carretera-austral':'6b2c5ba2f3cceebe456f23da','cinque-terre':'6b2c2d71c8e43fc4945627fe','colca-canyon':'6b2c117db61fe18b9a608af6','great-wall-of-china-beijing':'6b2c4dae8539b8d1e1763fec','grytviken':'6b26b2a26db181f2333433e2','saint-helena-island':'6b27d0d4c46ad96859f81509','tintamarre':'6b22ae0d47c2f74dfa569e01','lofoten-islands':'6b2c0895b1c48664dbf6e7bd','kumano-kodo':'6b2c4dafb44bdc67fadbe91e','le-morne-brabant':'6b26cfb5db03559be5c046e8','machu-picchu':'6b2c08911bcdac593d27a6de','marrakech-high-atlas':'6b2ce5128252e34827017d30','mayotte':'6b27d37141363cf07908bbcb','iguazu-national-park':'6b0839fe458322cefab2ddc8','manu-national-park':'6b085448f3f3bb23434f395f','larvotto-marine-reserve':'6b2959a4c0e2cc1f64d6fa3d'}  # Santa Helena tem 3 ids velhos (6b27d18...), so em pt: este e o que tem as 4 linguas
SHA=lambda s:hashlib.sha256(s.encode()).hexdigest()
def seg(c):
  m=[m for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>',c) if re.search('egur|afety|écur',m[1])]
  if len(m)!=1: return None
  i=m[0].start(); return c[i:min(x for x in (c.find('</section>',i),c.find('<h2',i+3)) if x>0)]
def grava(out,real):
  p=AQ+'/base.json'; v=json.load(open(p)) if os.path.exists(p) else {}
  falta=[(g,l) for g in G for l in L.values() if l not in out.get(g,{'linguas':{}})['linguas']]
  if falta: sys.exit(f'PAREI, base.json nao mudou. Falta corpo: {falta}')
  for g in G:
    for l in L.values():
      a=(v.get(g) or {'linguas':{}})['linguas'].get(l); b=out[g]['linguas'][l]
      if a and a['sha256']!=b['sha256']: print('MUDOU',g,l,'na SEGURANCA: reler o aviso' if seg(a['corpo'])!=seg(b['corpo']) else 'fora da seguranca')
  json.dump({g:out[g] for g in G},open(p,'w'),ensure_ascii=False)
  print('base.json gravada.','TEXTO REAL DO CMS: '+real if real else 'PROVISORIA: copia do repositorio, pode ser antiga')
def do_backup(f):
  out={}
  for x in json.load(gzip.open(f)):
    fd=x.get('fieldData') or {}; g=next((g for g in G if ID[g]==x['id']),None)
    if not g or not fd.get('corpo'): continue
    if fd.get('slug') and fd['slug']!=g: print('slug diferente no CMS:',g,fd['slug'])
    out.setdefault(g,{'id':x['id'],'linguas':{}})['linguas'][L[x['cmsLocaleId']]]={'loc':x['cmsLocaleId'],'fonte':['CMS:'+os.path.basename(f)[:-8]],'sha256':SHA(fd['corpo']),'corpo':fd['corpo']}
  grava(out,os.path.basename(f))
if __name__=='__main__':
  fs=sys.argv[1:] or sorted(glob.glob(R+'/backup-webflow/cms-gravar/avisos-imp-3-*.json.gz'),key=lambda f:re.search(r'(\d{4})\.json\.gz$',f)[1])
  if fs: do_backup(fs[-1]); sys.exit()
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
    for i in [ID[g]]:
      for loc,l in L.items():
        k=(i,loc)
        if k not in T: print(g,i,l,'SEM CORPO'); continue
        sink=[c for c in T[k] if c not in venc[k]]
        print(g,i,l,len(T[k]),'versoes; pontas',[(T[k][c],len(c)) for c in sink])
        if len(sink)>=1:
          # ponta mais nova: gravada depois do trafego de 22/12 vale mais; entre as outras, a copia de backup de 24/12 e depois a de 22/12
          def nota(c):
            o=T[k][c]
            if any(y.startswith('antes:avisos-imp-3') for y in o): return 9  # backup do modo TESTE desta fila: e o CMS de verdade
            if any('apostrofo-mapa-2026-12-26' in y for y in o): return 8  # gravada hoje
            if any(y.startswith('depois:') and 'SEM BACKUP' not in y for y in o): return 4
            if any(y.startswith('antes:destinos-foto-dupla-2026-12-24') for y in o): return 3
            if any('otimiza-2026-12-22' in y for y in o): return 2
            return 1
          sink.sort(key=nota,reverse=True); c=sink[0]; out.setdefault(g,{'id':i,'linguas':{}})['linguas'][l]={'loc':loc,'fonte':T[k][c],'sha256':hashlib.sha256(c.encode()).hexdigest(),'corpo':c}
    if g not in inv: print(g,'NAO ACHADO')
  grava(out,None)
