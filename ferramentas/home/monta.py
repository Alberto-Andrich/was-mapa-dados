"""Monta v1/home/serie-home-1.1.0.js (1.0.0 + src/novas.js) e v1/home/rodizio-capas-2.3.0.js (2.2.7 + ordem nova).
Uso: python3 -B ferramentas/home/monta.py    Depois de publicado: nunca regravar, fazer versão nova."""
import os,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
def troca(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
s=open('v1/home/serie-home-1.0.0.js').read()
s='''/* serie-home 1.1.0 (24/12/2026, chat 75, pedidos do Alberto 19h47): = 1.0.0 + blocos O Tribunal da História, Sobreviventes, Mistérios sem Resposta,
   Para onde ir no mês + próximas datas, Filmoteca e Serviços. Perrengues e Descobertas iguais, mas só buscam os dados quando a pessoa chega perto (antes: no começo).
   Cria sozinho as faixas que faltarem dentro de #materias-home; a ordem é do rodizio-capas-2.3.0. Dados: v1/home/series-home-1.0.0-<língua>.json.
   Fonte: ferramentas/home/ (src/novas.js, monta.py, gera-series.py). Guia: ferramentas/home/APLICAR-SERIES-HOME.md. Desfazer: serie-home-1.0.0.js. */
'''+s
s=troca(s,"function css(p){return '","function perto(el,fn){if(!('IntersectionObserver' in window)){fn();return}var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();fn()}},{rootMargin:'1000px 0px'});o.observe(el)}\nfunction css(p){return '.P:empty{min-height:443px}@media (max-width:991px){.P:empty{min-height:calc(57vw + 546px)!important}}")
s=troca(s," fetch(W+'cms/serie-home-1.json"," perto(box,function(){fetch(W+'cms/serie-home-1.json")
s=troca(s,"parentNode.removeChild(faixa)});}\nfunction go()","parentNode.removeChild(faixa)})});}\nfunction go()")
s=troca(s,"var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',","var W=window.WAS_HOME_BASE||'https://was-mapa-dados.albertoandrich.workers.dev/v1/',")
n=open('ferramentas/home/src/novas.js').read()
ALT=dict(SD=650,PD=957,FD=488,ST=590,PT=1450,SM=745,PM=1260)
for k,v in ALT.items(): n=n.replace('@'+k+'@',str(v))
assert '@S' not in n
open('v1/home/serie-home-1.1.0.js','w').write(s+n)
r=open('v1/home/rodizio-capas-2.2.7.js').read()
r='''/* WAS · rodízio das capas da home · 2.3.0 (24/12/2026, chat 75, pedido do Alberto 19h47) = 2.2.7 + ORDEM NOVA para o lançamento, com 6 faixas novas:
   serviços, Tribunal da História, para onde ir/calendário, Sobreviventes, Mistérios sem Resposta e Filmoteca. Uma capa (reportagem ou guia) entre cada duas faixas fixas,
   como ele pediu em 16/12: 16 capas (10 reportagens e 6 guias), sem repetir. As faixas novas são criadas aqui e preenchidas pelo serie-home-1.1.0.js.
   Guia: ferramentas/home/APLICAR-SERIES-HOME.md. Desfazer: rodizio-capas-2.2.7.js (e serie-home-1.0.0.js). */
'''+r
r=troca(r,"var sobraR = R.slice(6), sobraG = G.slice(6);","var sobraR = R.slice(10), sobraG = G.slice(6); /* 2.3.0: 10 reportagens e 6 guias */\n  ['faixa-servicos', 'faixa-tribunal', 'faixa-planeje', 'faixa-sobreviventes', 'faixa-misterios', 'faixa-filmes'].forEach(function (id) { if (!document.getElementById(id)) { var d = document.createElement('div'); d.id = id; box.appendChild(d); } });")
i=r.index("  var ORDEM = ["); j=r.index("];",i)+2
r=r[:i]+'''  var ORDEM = [r(0), '#faixa-servicos', g(0), '#faixa-radar', r(1), '#faixa-tribunal', g(1), 'nestedia', r(2), '#faixa-planeje', g(2), '#faixa-destinos',
    r(3), '#faixa-sobreviventes', r(4), 'capa:recordes', g(3), '#faixa-exploradores', r(5), '#faixa-misterios', r(6), '#faixa-livros',
    g(4), '#faixa-perrengues', r(7), '#faixa-filmes', g(5), '#faixa-descobertas', r(8), '#faixa-galeria', r(9)];'''+r[j:]
open('v1/home/rodizio-capas-2.3.0.js','w').write(r)
for a in('serie-home-1.1.0.js','rodizio-capas-2.3.0.js'): print(a,os.path.getsize('v1/home/'+a))
