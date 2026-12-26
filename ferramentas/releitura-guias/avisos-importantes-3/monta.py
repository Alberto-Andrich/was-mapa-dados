"""Monta a fila ferramentas/cms/fila/avisos-imp-3-2026-12-26.json (17 guias, 68 itens) a partir de base.json (python3 base.py) e textos.py.
Trava: o "antes" de cada guia e a secao de seguranca INTEIRA; o gravar.py so grava se ela existir igual, uma vez, no CMS. O SHA do corpo todo e o da secao vao em cada item; confere_trava.py os compara com o backup do modo teste."""
import json,re,os,hashlib,html
from textos import T
from base import G,seg
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'..','..','..')
b=json.load(open(AQ+'/base.json')); h=lambda s:hashlib.sha256(s.encode()).hexdigest()
D={'perigo':{'pt':'Perigos naturais e de saúde conferidos em 26 de dezembro de 2026.','en':'Natural and health hazards checked on 26 December 2026.','es':'Peligros naturales y de salud verificados el 26 de diciembre de 2026.','fr':'Dangers naturels et sanitaires vérifiés le 26 décembre 2026.'},
 'seguranca':{'pt':'Riscos de segurança conferidos em 26 de dezembro de 2026.','en':'Security risks checked on 26 December 2026.','es':'Riesgos de seguridad verificados el 26 de diciembre de 2026.','fr':'Risques de sécurité vérifiés le 26 décembre 2026.'}}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
assert list(T)==G,'ordem ou guia faltando'
REAL=all(f.startswith('CMS:') for g in G for x in b[g]['linguas'].values() for f in x['fonte']); print('BASE:','texto real do CMS' if REAL else 'PROVISORIA, fila marcada NAO GRAVAR')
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
    q="'" if "class='dw-h2'" in c else '"'; Q=lambda s:s.replace('"',q)  # Manu usa aspas simples
    sec=seg(c); assert sec,(g,l,'secao de seguranca')
    cart=Q('class="dw-cards"') in sec
    tit=t.get('t2'); assert bool(tit)==cart,(g,l)
    if cart: marca='</p></div></div>'; novo=''.join(Q('<div class="ds-card"><div class="ds-card-body"><h3 class="dw-card-h">')+aj(tt[l])+Q('</h3><p class="dw-card-p">')+aj(x2[l])+'</p></div></div>' for tt,x2 in zip(tit,t['a'],strict=True))
    else: marca='</li>'; novo=''.join('<li class="ds-li">'+aj(x2[l])+'</li>' for x2 in t['a'])
    i=sec.rindex(marca)+len(marca); antes=sec[:i]; assert c.count(antes)==1
    f=[m for m in re.finditer(r'<h2[^>]*>[^<]*</h2>',c)][-1].start()
    p=re.search(Q('<p class="dw-p">')+'.*?</p>',c[f:])[0]; assert c.count(p)==1
    u=re.findall(Q('<p class="dw-small">')+r'<a [^>]*>[^<]*</a></p>',c[f:])[-1]; assert c.count(u)==1,(g,l)
    fd=D[t.get('d','perigo')][l]
    if l=='en' and 'December 24, 2026' in p: fd=fd.replace('26 December 2026','December 26, 2026')
    fs=''.join(Q('<p class="dw-small"><a href="')+esc(s[0])+Q('" class="dw-link" target="_blank" rel="noopener">')+aj(s[n])+'</a></p>' for s in t['f'] if s[0] not in c)
    itens.append({'id':b[g]['id'],'cmsLocaleId':x['loc'],'slug':g,'lingua':l,'base':x['fonte'],'corpo_antes_sha256':h(c),'secao_antes_sha256':h(antes),
      'fieldData':{'atualizado-em':'2026-12-26T12:00:00.000Z'},'trocas':[{'antes':antes,'depois':antes+novo},{'antes':p,'depois':p[:-4]+' '+fd+'</p>'},{'antes':u,'depois':u+fs}]})
AV='Base real do CMS. Falta a segunda leitura. Depois: gravar.py em modo TESTE, confere_trava.py com esse backup, e gravar so com PODE GRAVAR.' if REAL else 'NAO GRAVAR: base provisoria, copia do repositorio. Rodar antes a fila avisos-imp-3-leitura em modo TESTE e refazer (LEIA.md).'
json.dump({'colecao':'6b0837c81c01a8c7356ac72e','aviso':AV,'itens':itens},open(R+'/ferramentas/cms/fila/avisos-imp-3-2026-12-26.json','w'),ensure_ascii=False,indent=1); print(len(itens),'itens')
