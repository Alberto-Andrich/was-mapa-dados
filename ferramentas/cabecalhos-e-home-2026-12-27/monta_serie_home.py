"""Monta v1/home/serie-home-1.5.0.js = 1.4.0 lendo as três listas de v1/series/listas-home-1.json (Worker) em vez das três páginas do Webflow.
Uso: python3 -B ferramentas/cabecalhos-e-home-2026-12-27/monta_serie_home.py    Depois de publicado: nunca regravar, versão nova."""
import os,hashlib,base64,gzip
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SAI='v1/home/serie-home-1.5.0.js'
s=open('v1/home/serie-home-1.4.0.js').read()
def troca(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
troca('''   A lista vem da própria página de entrada (/court-of-history, /survivors, /unsolved-mysteries), na ordem dela (campo "Atualizado em", do mais novo para o mais velho): história nova entra sozinha.
   Se a página não responder, valem os itens''','''   1.5.0: as três listas vêm prontas do Worker, num arquivo só (series/listas-home-1.json, refeito todo dia pela GitHub, na ordem da página de entrada). O Webflow não é chamado.
   Se o arquivo falhar, vale o jeito da 1.4.0: a própria página de entrada (/court-of-history, /survivors, /unsolved-mysteries). Se nem ela responder, valem os itens''')
troca("function itens(c){var trib=","""/* um pedido só para as três faixas; conferido antes de usar: 9 com título e endereço, senão vale a página */
var LST;function pronta(c){LST=LST||fetch(W+'series/listas-home-1.json').then(function(r){if(!r.ok)throw r.status;return r.json()});
 return Promise.race([LST,new Promise(function(o,n){setTimeout(function(){n('demorou')},5000)})]).then(function(j){var x=j.c[c.c],o=x.o[I]||x.o[0],L=o.map(function(q){var y=x.L[q];return {s:y.s,n:y.n[I],fr:y.fr[I],t:y.t?y.t[I]:'',k:y.k||'',f:y.f?W+y.f:''}});
  if(L.length<9||L.some(function(y){return !y.n||!/^[\\w-]+$/.test(y.s)}))throw 'lista incompleta';return {n:x.n[I],L:L}})}
function itens(c){return pronta(c).catch(function(e){if(window.console)console.warn('serie-home '+c.c+': lista pela página',e);return pelaPagina(c)})}
function pelaPagina(c){var trib=""")
s='''/* 1.5.0 (27/12/2026): Tribunal, Mistérios e Sobreviventes saem de v1/series/listas-home-1.json (Worker), e não mais das 3 páginas do Webflow. O desenho não muda.
   Fonte: ferramentas/cabecalhos-e-home-2026-12-27/monta_serie_home.py. Guia: LEIA.md na mesma pasta. Desfazer: 1.4.0. */
'''+s
open(SAI,'w').write(s); b=s.encode()
print(SAI,len(b),'bytes, gzip',len(gzip.compress(b,9)),'| 1.4.0 gzip',len(gzip.compress(open('v1/home/serie-home-1.4.0.js','rb').read(),9)))
print('integrity sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode())
