"""Junta o corpo em português mais novo de cada guia, das cópias do repositório. Só leitura. Uso: from corpos import carrega
Como escolhe: cada fila do CMS (ferramentas/cms/fila) substitui o texto lido antes dela (backup-webflow/cms-gravar).
Vale o texto que nenhuma fila substituiu. Empates de Masai Mara, Serengeti, Petra, Fuji e Quioto: vale a fila mais nova, em ORD."""
import json,gzip,glob,os,re,html,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
PT='64deae2f4b5dc28b318084c2';COL='6b0837c81c01a8c7356ac72e'
def txt(h):
  h=re.sub(r'<(script|style)\b.*?</\1>',' ',h or '',flags=re.S)
  h=re.sub(r'<(br|/p|/li|/div|/h\d|/td|/tr|/summary|/section|/figcaption)[^>]*>',' \n',h)
  t=html.unescape(re.sub(r'<[^>]+>','',h)).replace('\xa0',' ')
  t=re.sub(r'[ \t]+',' ',t); return re.sub(r'\s*\n\s*','\n',t).strip()
slug={};ev=collections.defaultdict(list) # id -> (tipo, fonte, texto)
raw={}
def add(i,k,src,h):
  if not h: return
  t=txt(h); raw[t]=h; ev[i].append((k,src,t))
for p in ['2026-12-20','otimiza-2026-12-22','otimiza-2026-12-22-0140','otimiza-2026-12-22-0144']:
  for x in json.load(gzip.open(f'backup-webflow/trafego-corpos-{p}/{COL}.json.gz')):
    if x['loc']==PT: add(x['id'],'antes','trafego-'+p,x['valor'])
bk={}
for f in glob.glob('backup-webflow/cms-gravar/*.gz'):
  n=os.path.basename(f)[:-8]; d=json.load(gzip.open(f))
  for x in d:
    if x.get('cmsLocaleId')!=PT or not x.get('fieldData'): continue
    fd=x['fieldData']
    if fd.get('slug'): slug.setdefault(x['id'],set()).add(fd['slug'])
    if fd.get('corpo'): add(x['id'],'antes',n,fd['corpo']); bk.setdefault((x['id'],n[:-5]),fd['corpo']) 
falhas=[]
for f in glob.glob('ferramentas/cms/fila/*.json'):
  d=json.load(open(f)); n=os.path.basename(f)[:-5]
  if not isinstance(d,dict) or d.get('colecao')!=COL: continue
  for x in d['itens']:
    if x.get('cmsLocaleId')!=PT: continue
    fd=x.get('fieldData') or {}
    if fd.get('slug') or x.get('slug'): slug.setdefault(x['id'],set()).add(fd.get('slug') or x['slug'])
    b=bk.get((x['id'],n)); a=fd.get('corpo')
    if not a and x.get('trocas') :
      if not b: falhas.append((n,x.get('slug'),'sem backup')); 
      a=b
      if a:
        for t in x['trocas']:
          if t['antes'] in a: a=a.replace(t['antes'],t['depois'])
          elif t['depois'] in a: pass
          else: falhas.append((n,x.get('slug'),t['antes'][:50]))
    if a: add(x['id'],'depois',n+('' if b or (x['id'],n) in bk else ' (sem backup)'),a); 
    if a and b and txt(a)!=txt(b): ev[x['id']].append(('vence',n,(txt(b),txt(a))))
S=[i['p'].split('/')[-1] for i in json.load(open('v1/busca/indice.json'))['itens'] if i['p'].startswith('/destinations/')]
ORD=['dados-2026-4-resumo-masai-mara-SEM-TRAVA-1113','dados-2026-1-gnus-b','avisos-4-paises-2026-12-25','avisos-abertura-2-dia26']
C={}
for i,e in ev.items():
  sl=slug.get(i)
  if not sl:
    h=raw[[x for x in e if x[0]!='vence'][-1][2]]; m=re.search(r'worldadventuresociety\.org/destinations/([a-z0-9-]+)',h); sl={m[1]} if m else set()
  s=next(iter(sl),None)
  if s not in S: continue
  T=collections.OrderedDict()
  for k,o,t in e:
    if k!='vence': T.setdefault(t,[]).append(o)
  venc={v[0] for k,o,v in e if k=='vence'}
  sink=[t for t in T if t not in venc]
  if len(sink)>1: sink.sort(key=lambda t:-min([ORD.index(o) for o in T[t] if o in ORD] and [-ORD.index(o) for o in T[t] if o in ORD] or [-9]) if 0 else min([ORD.index(o) for o in T[t] if o in ORD] or [99]))
  t=sink[0]; C.setdefault(s,[]).append((t,T[t],sorted({o for v in T.values() for o in v})))

for k,v in C.items():
  if len(v)>1:
    v.sort(key=lambda x: 0 if 'O que fazer' in x[0] else 1)
def carrega(): return {s: {'texto': v[0][0], 'html': raw[v[0][0]], 'fonte': v[0][1]} for s, v in C.items()}
