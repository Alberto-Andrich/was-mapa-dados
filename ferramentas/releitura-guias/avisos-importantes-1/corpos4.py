"""Corpo mais novo de cada guia nas 4 línguas, das cópias do repositório. Só leitura. Adaptado do lote avisos-14."""
import json,gzip,glob,os,re,html,collections,sys
os.chdir('/home/claude/was-mapa-dados')
COL='6b0837c81c01a8c7356ac72e'
L={'64deae2f4b5dc28b318084c2':'pt','6b084c5316d65d07bf2c66dc':'en','6b084c5316d65d07bf2c66dd':'es','6b0db0cbbd280a2da6c9d11f':'fr'}
G='carstensz-pyramid aconcagua bikini-atoll lhotse kilimanjaro-national-park mount-yasur kamchatka-volcanoes el-nido-palawan ladakh volcanoes-national-park tayrona-ciudad-perdida alaska dwejra-gozo furstensteig krakatoa madeira-levadas-and-peaks ngorongoro-crater torres-del-paine-national-park'.split()
ids=json.load(open('ferramentas/guias/ids.json')); ID={v:k for k,v in ids.items()}
rev={ID[g]:g for g in G if g in ID}
miss=[g for g in G if g not in ID]
if miss: print('sem id',miss)
ev=collections.defaultdict(list); bk={}
def norm(h): return h
for d in glob.glob('backup-webflow/trafego-corpos-*/'+COL+'.json.gz'):
  for x in json.load(gzip.open(d)):
    if x['id'] in rev and x['loc'] in L and x.get('valor'): ev[x['id'],L[x['loc']]].append(('antes',d.split('/')[1],x['valor']))
for f in glob.glob('backup-webflow/cms-gravar/*.gz'):
  n=os.path.basename(f)[:-8]
  for x in json.load(gzip.open(f)):
    fd=x.get('fieldData') or {}
    if fd.get('slug') in G and x['id'] not in rev: rev[x['id']]=fd['slug']
    if x['id'] in rev and fd.get('corpo') and x['cmsLocaleId'] in L:
      k=x['id'],L[x['cmsLocaleId']]; ev[k].append(('antes',n,fd['corpo'])); bk[k,n[:-5]]=fd['corpo']
for f in glob.glob('ferramentas/cms/fila/*.json'):
  if 'avisos-imp-1' in f: continue
  d=json.load(open(f)); n=os.path.basename(f)[:-5]
  if not isinstance(d,dict) or d.get('colecao')!=COL: continue
  for x in d['itens']:
    if x['id'] not in rev or x.get('cmsLocaleId') not in L: continue
    k=x['id'],L[x['cmsLocaleId']]; a=(x.get('fieldData') or {}).get('corpo'); b=bk.get((k,n))
    if x.get('trocas'):
      a=b
      if not b: print('SEM BACKUP',n,rev[x['id']],k[1])
      else:
        for t in x['trocas']: a=a.replace(t['antes'],t['depois'])
    if a:
      ev[k].append(('depois',n,a))
      if b and a!=b: ev[k].append(('vence',n,b))
C={}
for (i,l),e in ev.items():
  venc={h for t,n,h in e if t=='vence'}
  T=collections.OrderedDict()
  for t,n,h in e:
    if t!='vence': T.setdefault(h,[]).append((t,n))
  C[rev[i],l]=(i,[(h,s) for h,s in T.items() if h not in venc],T)
def one(g,l): return C[g,l][1]
if __name__=='__main__':
  for g in G:
    for l in ('pt','en','es','fr'):
      if (g,l) not in C: print(g,l,'NADA'); continue
      i,s,T=C[g,l]; print(g,l,i,len(T),'sinks',[(len(h),[a+':'+b for a,b in src]) for h,src in s])
