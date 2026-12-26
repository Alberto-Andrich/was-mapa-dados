"""Testes da fila: HTML inteiro, 4 linguas, so o aviso muda, trava aceita o texto igual e recusa o mudado. Uso: python3 teste.py"""
import json,re,os,sys,html,copy
from html.parser import HTMLParser
from confere_trava import confere
AQ=os.path.dirname(os.path.abspath(__file__)); N=sys.argv[1] if len(sys.argv)>1 else '3'; F=json.load(open(AQ+f'/../../cms/fila/avisos-imp-{N}-2026-12-26.json')); B=json.load(open(AQ+'/base.json'))
VOID={'img','br','hr','input','meta','link','source','path','circle','rect','line','polygon','use','polyline','ellipse','stop','image'}
class P(HTMLParser):
  def __init__(s): super().__init__(convert_charrefs=True); s.p=[]; s.e=[]
  def handle_starttag(s,t,a): 
    if t not in VOID: s.p.append(t)
  def handle_startendtag(s,t,a): pass
  def handle_endtag(s,t):
    if t in VOID: return
    if s.p and s.p[-1]==t: s.p.pop()
    else: s.e.append(t)
def html_ok(c): q=P(); q.feed(c); return (not q.p and not q.e),q.p[-3:],q.e[:3]
def troca(c,ts):
  for t in ts:
    if c.count(t['antes'])!=1: return None
    c=c.replace(t['antes'],t['depois'])
  return c
bad=[]; nums={}; est={}
for i in F['itens']:
  k=(i['slug'],i['lingua']); c=B[i['slug']]['linguas'][i['lingua']]['corpo']; n=troca(c,i['trocas'])
  if n is None: bad.append((k,'antes nao bate')); continue
  o0,o1=html_ok(c),html_ok(n)
  if not o1[0]: bad.append((k,'html',o0,o1))
  # so acrescimo: tirando os pedacos novos, volta ao texto antigo, byte a byte
  v=n
  for t in i['trocas']:
    if t['depois'].startswith(t['antes']): v=v.replace(t['depois'],t['antes'],1)
    else: v=v.replace(t['depois'],t['antes'],1)
  if v!=c: bad.append((k,'nao volta ao antigo'))
  novo=''.join(t['depois'][len(os.path.commonprefix([t['antes'],t['depois']])):] for t in i['trocas'])
  tx=html.unescape(re.sub('<[^>]+>',' ',novo))
  if re.search('[—–]',tx): bad.append((k,'travessao'))
  if "'" in tx: bad.append((k,'apostrofo reto',re.findall(".{8}'.{5}",tx)))
  for u in re.findall(r"""href=["']([^"']+)["']""",novo):
    if not re.match(r'https?://[^\s<>"]+$',u): bad.append((k,'link',u))
  av=i['trocas'][0]['depois'][len(i['trocas'][0]['antes']):]
  est.setdefault(i['slug'],{})[i['lingua']]=(re.findall('<[a-z0-9]+',av),novo.count('dw-small'))
  z=html.unescape(re.sub('<[^>]+>',' ',av)); z=re.sub(r'(?<=\d)[.,\u00a0 ](?=\d{3}\b)','',z)
  nums.setdefault(i['slug'],{})[i['lingua']]=sorted(re.findall(r'\d+',z))
for g in est:
  if len(est[g])!=4 or any(x!=est[g]['pt'] for x in est[g].values()): bad.append((g,'estrutura difere entre linguas'))
  for l in nums[g]:
    if nums[g][l]!=nums[g]['pt']: print('numeros diferem (olhar):',g,l,set(nums[g]['pt'])^set(nums[g][l]))
bk=[{'id':i['id'],'cmsLocaleId':i['cmsLocaleId'],'fieldData':{'corpo':B[i['slug']]['linguas'][i['lingua']]['corpo']}} for i in F['itens']]
if confere(F,bk): bad.append('trava recusou o texto igual')
if N=='3':
  b2=copy.deepcopy(bk); b2[0]['fieldData']['corpo']+=' '; b2[5]['fieldData']['corpo']=b2[5]['fieldData']['corpo'].replace('<h2 class="dw-h2">Safety','<h2 class="dw-h2">Safety x').replace('</li></ul></div></section><section id="natureza"','. </li></ul></div></section><section id="natureza"')
  r=confere(F,b2); print('trava com 2 textos mudados:',r)
  if len(r)!=2: bad.append('trava nao recusou')
  if troca(b2[5]['fieldData']['corpo'],F['itens'][5]['trocas']) is not None: bad.append('gravar.py aceitaria seguranca mudada')
print(len(F['itens']),'itens,',len(est),'guias'); print('FALHAS',bad) if bad else print('TUDO CERTO')
