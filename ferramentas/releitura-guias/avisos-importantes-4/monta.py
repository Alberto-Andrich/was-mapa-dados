"""Monta as filas ferramentas/cms/fila/avisos-imp-4-2026-12-26.json (17 guias) a partir de base.json (python3 base.py) e textos.py.
Trava: o "antes" de cada guia e a secao de seguranca INTEIRA; o gravar.py so grava se ela existir igual, uma vez, no CMS. O SHA do corpo todo e o da secao vao em cada item; confere_trava.py os compara com o backup do modo teste."""
import json,re,os,hashlib,html
from textos import T
from base import G
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..','..','..')
b=json.load(open(AQ+'/base.json')); h=lambda s:hashlib.sha256(s.encode()).hexdigest()
D={'perigo':{'pt':'Perigos naturais e de saúde conferidos em 26 de dezembro de 2026.','en':'Natural and health hazards checked on 26 December 2026.','es':'Peligros naturales y de salud verificados el 26 de diciembre de 2026.','fr':'Dangers naturels et sanitaires vérifiés le 26 décembre 2026.'},
 'seguranca':{'pt':'Riscos de segurança conferidos em 26 de dezembro de 2026.','en':'Security risks checked on 26 December 2026.','es':'Riesgos de seguridad verificados el 26 de diciembre de 2026.','fr':'Risques de sécurité vérifiés le 26 décembre 2026.'}}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
assert list(T)==G,'ordem ou guia faltando'
itens=[]
for g in G:
  t=T[g]
  for n,l in enumerate(['pt','en','es','fr'],1):
    x=b[g]['linguas'][l]; c=x['corpo']
    def aj(s):
      s=esc(s)
      if l=='fr' and '\u00a0:' in c: s=re.sub(r' ([:;?!%])','\u00a0\\1',s)
      if l=='fr' and '\u00a0:' in c: s=re.sub(r'(?<=\d) (?=\d{3}\b)','\u00a0',s)
      if l=='en' and ('meters' in c and 'metres' not in c): s=s.replace('metres','meters')
      return s
    m=[m for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>',c) if re.search('egur|afety|écur',m[1])]; assert len(m)==1,(g,l)
    ini=m[0].start(); fim=min(x for x in (c.find('</section>',ini),c.find('<h2',ini+5)) if x>0); sec=c[ini:fim]; asp=m[0][0][10]=="'"  # Timanfaya en e es: HTML com aspas simples e sem <section>
    hq=lambda s:re.sub('<[^>]+>',lambda z:z[0].replace('"',"'"),s) if asp else s
    cart=hq('<a class="dw-cards">')[3:-1] in sec
    tit=t.get('t2') or ([t['t']] if 't' in t else None); assert bool(tit)==cart,(g,l)
    if cart: marca='</p></div></div>'; novo=''.join(f'<div class="ds-card"><div class="ds-card-body"><h3 class="dw-card-h">{aj(tt[l])}</h3><p class="dw-card-p">{aj(a[l])}</p></div></div>' for tt,a in zip(tit,t['a'],strict=True))
    else: marca='</li>'; novo=''.join(f'<li class="ds-li">{aj(a[l])}</li>' for a in t['a'])
    i=sec.rindex(marca)+len(marca); antes=sec[:i]; novo=hq(novo); assert c.count(antes)==1
    f=[m for m in re.finditer(r'<h2[^>]*>[^<]*</h2>',c)][-1].start()
    p=re.search(r'<p class=.dw-p.>.*?</p>',c[f:])[0]; assert c.count(p)==1
    u=re.findall(r'<p class=.dw-small.><a [^>]*>[^<]*</a></p>',c[f:])[-1]; assert c.count(u)==1,(g,l)
    fd=D[t.get('d','perigo')][l]
    if l=='en' and 'December 24, 2026' in p: fd=fd.replace('26 December 2026','December 26, 2026')
    fs=''.join(f'<p class="dw-small"><a href="{esc(s[0])}" class="dw-link" target="_blank" rel="noopener">{aj(s[n])}</a></p>' for s in t['f'] if s[0] not in c); fs=hq(fs)
    itens.append({'id':b[g]['id'],'cmsLocaleId':x['loc'],'slug':g,'lingua':l,'base':x['fonte'],'corpo_antes_sha256':h(c),'secao_antes_sha256':h(antes),
      'fieldData':{'atualizado-em':'2026-12-26T12:00:00.000Z'},'trocas':[{'antes':antes,'depois':antes+novo},{'antes':p,'depois':p[:-4]+' '+fd+'</p>'},{'antes':u,'depois':u+fs}]})
velhos=[(i['slug'],i['lingua']) for i in itens if not any(y.startswith('antes:avisos-imp-4-') for y in i['base'])]
AV=('NAO GRAVAR: %d de %d itens montados sobre copia do repositorio, nao sobre o texto real do CMS. Ver ferramentas/releitura-guias/avisos-importantes-4/LEIA.md.'%(len(velhos),len(itens))) if velhos else 'Base: texto real do CMS (backup avisos-imp-4). Segunda leitura feita em 26/12/2026 (SEGUNDA-LEITURA.md). Antes de gravar: gravar.py em modo TESTE, confere_trava.py com o backup, e gravar so com PODE GRAVAR.'
json.dump({'colecao':'6b0837c81c01a8c7356ac72e','aviso':AV,'itens':itens},open(R+'/ferramentas/cms/fila/avisos-imp-4-2026-12-26.json','w'),ensure_ascii=False,indent=1); print(len(itens),'itens;',AV)
