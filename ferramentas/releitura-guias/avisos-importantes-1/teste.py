"""Testes da fila: trava, HTML inteiro, 4 línguas, só o aviso muda. Uso: python3 teste.py"""
import json,re,os,hashlib,gzip,subprocess,sys,tempfile
from html.parser import HTMLParser
D=os.path.dirname(os.path.abspath(__file__))+'/'; Q=D+'../../cms/fila/avisos-imp-1-2026-12-26.json'
IT=json.load(open(Q))['itens']; er=[]
VO={'br','img','hr','input','meta','link','source','wbr','path','circle','rect','line','polygon','polyline','ellipse','use','stop'}
class P(HTMLParser):
  def __init__(s): super().__init__(); s.p=[]; s.e=[]
  def handle_starttag(s,t,a):
    if t not in VO: s.p.append(t)
  def handle_startendtag(s,t,a): pass
  def handle_endtag(s,t):
    if t in VO: return
    if not s.p or s.p[-1]!=t: s.e.append(t)
    else: s.p.pop()
def ck(b): h=P(); h.feed(b); return h.e+h.p
def nums(i):
  t=re.sub('<[^>]+>',' ',' '.join(z['depois'][len(z['antes']):] for z in i['trocas'][:1]))
  t=re.sub(r'(?<=\d)[\s\u00a0\u202f.,](?=\d{3}\b)','',t); return sorted(x.replace(',','.') for x in re.findall(r'\d+(?:[.,]\d+)?',t))
antes=[]
for i in IT:
  k=(i['slug'],i['lingua']); b=open(D+f'base/{k[0]}.{k[1]}.html').read(); c=b
  if hashlib.sha256(json.dumps(b,ensure_ascii=False,sort_keys=True).encode()).hexdigest()!=i['antes_sha256']['corpo']: er.append(('SHA',k))
  for t in i['trocas']:
    if c.count(t['antes'])!=1: er.append(('ANTES',k))
    c=c.replace(t['antes'],t['depois'])
  if ck(b): er.append(('HTML ja vinha ruim',k,ck(b)[:4]))
  if ck(c)!=ck(b): er.append(('HTML',k,ck(c)[:4]))
  r=c
  for t in reversed(i['trocas']): r=r.replace(t['depois'],t['antes'],1)
  if r!=b: er.append(('NAO VOLTA',k))
  for t in i['trocas']:
    if not (t['depois'].startswith(t['antes']) or t['depois'].startswith(t['antes'][:-4])): er.append(('MEXEU',k))
  s=''.join(t['depois'][len(t['antes'])-4:] for t in i['trocas'])
  if re.search('[—–]',s): er.append(('TRAVESSAO',k))
  for u in re.findall(r"href=[\"']([^\"']+)",s):
    if not re.match(r'https?://[^\s<>]+$',u): er.append(('LINK',k,u))
  antes.append({'id':i['id'],'cmsLocaleId':i['cmsLocaleId'],'fieldData':{'corpo':b}})
for g in {i['slug'] for i in IT}:
  a=[i for i in IT if i['slug']==g]
  if [i['lingua'] for i in a]!=['pt','en','es','fr']: er.append(('LINGUAS',g))
  st=[[len(re.findall(p,''.join(z['depois'] for z in i['trocas']))) for p in('<li','<h3','<p','href')] for i in a]
  if any(s!=st[0] for s in st): er.append(('ESTRUTURA',g,st))
  n=[nums(i) for i in a]
  if any(x!=n[0] for x in n): print('números diferem (ver):',g,[sorted(set(x)^set(n[0])) for x in n])
def trava(d):
  f=tempfile.mktemp('.gz'); json.dump(d,gzip.open(f,'wt',encoding='utf-8'),ensure_ascii=False)
  r=subprocess.run([sys.executable,D+'../../uma-foto/confere_trava.py',Q,f],capture_output=True,text=True); os.remove(f); return r.returncode,r.stdout.strip().split('\n')[0]
r=trava(antes); print('trava com o texto da base:',r); 
if r[0]: er.append('trava recusou a base')
antes[5]['fieldData']['corpo']+=' '; r=trava(antes); print('trava com 1 espaço a mais:',r)
if not r[0]: er.append('trava aceitou texto mudado')
print('erros',len(er)); [print(' ',e) for e in er]; sys.exit(bool(er))
