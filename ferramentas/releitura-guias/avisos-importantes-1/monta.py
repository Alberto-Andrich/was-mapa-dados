"""Monta ferramentas/cms/fila/avisos-imp-1-2026-12-26.json. Mesmo formato do avisos-14, mais antes_sha256 do corpo inteiro.
Rodar antes: python3 base.py. A conta do SHA é a de ferramentas/uma-foto/confere_trava.py."""
import re,json,hashlib,os
from textos import G; from fontes import S
D=os.path.dirname(os.path.abspath(__file__))+'/'
from corpos4 import ID,L
LG=['pt','en','es','fr']; LOC={v:k for k,v in L.items()}
H=lambda v: hashlib.sha256(json.dumps(v or None,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
SEC={'pt':r'egurança','en':r'afety','es':r'egur','fr':r'écurit'}; QF={'pt':'quando for','en':'What to see when','es':'Qué ver cuando','fr':'Que voir quand'}
FON={'pt':'Fontes','en':'Sources','es':'Fuentes','fr':'Sources'}
FIM={'pt':' em 26 de dezembro de 2026.','en':' on 26 December 2026.','es':' el 26 de diciembre de 2026.','fr':' le 26 décembre 2026.'}
def esc(t): return t.replace('&','&amp;').replace("'","’")
def anc(b,end):
  for n in range(24,900):
    a=b[max(0,end-n):end]
    if b.count(a)!=1: continue
    if '"' in a or 'class=' in a: raise SystemExit('aspas na ancora: '+a)
    if b[end-n-1] in ' >': return a
  raise SystemExit('sem ancora')
os.makedirs(D+'novo',exist_ok=True); itens=[]
for g,d in G.items():
  for k,l in enumerate(LG):
    b=open(D+f'base/{g}.{l}.html').read(); q="'" if b.count("class='")>b.count('class="') else '"'
    pat=QF[l] if d['tipo']=='meta' else SEC[l]
    h2=[m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>',b,re.S) if re.search(pat,m[1])]
    assert len(h2)==1,(g,l,[m[1] for m in h2])
    ini=h2[0].end(); fim=b.find('<h2',ini); tag='</li>' if d['tipo']=='li' else '</p></div></div>'
    n=b[ini:fim].count(tag) if d['depois']=='fim' else d['depois']; p=ini
    for _ in range(n): p=b.index(tag,p)+len(tag)
    assert p<fim,(g,l)
    novo=''
    for it in d['itens']:
      x=it[k]
      if d['tipo']=='li': novo+=f'<li class={q}ds-li{q}>{esc(x)}</li>'
      elif d['tipo']=='card': novo+=f'<div class={q}ds-card{q}><div class={q}ds-card-body{q}><h3 class={q}dw-card-h{q}>{esc(x[0])}</h3><p class={q}dw-card-p{q}>{esc(x[1])}</p></div></div>'
      else: novo+=f'<div class={q}ds-card{q}><div class={q}ds-card-body{q}><div class={q}ds-meta{q}>{esc(x[0])}</div><h3 class={q}dw-card-h{q}>{esc(x[1])}</h3><p class={q}dw-card-p{q}>{esc(x[2])}</p></div></div>'
    a=anc(b,p); tr=[{'antes':a,'depois':a+novo}]
    f2=[m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>',b,re.S) if FON[l] in m[1]]; assert len(f2)==1,(g,l)
    m=re.search(r'<p class=.dw-p.>[^<]*</p>',b[f2[0].end():]); assert m and '2026' in m[0],(g,l,m and m[0])
    e=f2[0].end()+m.end(); a=anc(b,e); fm=FIM[l]
    if l=='en' and re.search(r'(November|December) \d+, 2026',m[0]): fm=' on December 26, 2026.'
    tr.append({'antes':a,'depois':a[:-4]+' '+d['data'][k]+fm+'</p>'})
    fs=[x for x in re.finditer(r'<p class=.dw-small.><a href[^>]*>[^<]*</a></p>',b[e:])]; assert fs,(g,l)
    e2=e+fs[-1].end(); a=anc(b,e2); nf=''
    for f in d['fontes']:
      u=S[f][0]
      if u in b: print('já citada',g,l,f); continue
      nf+=f'<p class={q}dw-small{q}><a href={q}{u}{q} class={q}dw-link{q} target={q}_blank{q} rel={q}noopener{q}>{esc(S[f][k+1])}</a></p>'
    if nf: tr.append({'antes':a,'depois':a+nf})
    c=b
    for t in tr:
      assert c.count(t['antes'])==1,(g,l,t['antes']); c=c.replace(t['antes'],t['depois'])
    open(D+f'novo/{g}.{l}.html','w').write(c)
    itens.append({'id':ID[g],'cmsLocaleId':LOC[l],'slug':g,'lingua':l,'antes_sha256':{'corpo':H(b)},'fieldData':{'atualizado-em':'2026-12-26T12:00:00.000Z'},'trocas':tr})
out={'colecao':'6b0837c81c01a8c7356ac72e','aviso':'SEGUNDA LEITURA FEITA em 26/12/2026 (SEGUNDA-LEITURA.md). 1) gravar.py em modo teste; 2) python3 ferramentas/uma-foto/confere_trava.py <esta fila> <backup do teste>; 3) gravar só se a resposta for PODE GRAVAR. O gravar.py sozinho confere os "antes", não o SHA. O texto de base é a cópia mais nova do repositório, não o CMS de hoje.','itens':itens}
json.dump(out,open(D+'../../cms/fila/avisos-imp-1-2026-12-26.json','w'),ensure_ascii=False,indent=1)
print(len(itens),'itens',len(G),'guias')
