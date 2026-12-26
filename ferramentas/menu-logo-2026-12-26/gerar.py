# Gera ajustes-1.0.54, tema-1.1.41 e lacos-1.0.7 a partir das versoes no ar. Nao mexe em arquivo antigo.
import os,hashlib,base64
R='/home/claude/was-mapa-dados/v1/';A=os.path.dirname(os.path.abspath(__file__))
def le(f):return open(R+f,encoding='utf-8',newline='').read()
def um(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]);return s.replace(a,b)
def grava(f,s):
    open(R+f,'w',encoding='utf-8',newline='').write(s)
    print(f,'sha384-'+base64.b64encode(hashlib.sha384(s.encode()).digest()).decode())
# ajustes
s=le('ajustes/ajustes-1.0.53.js')
i=s.index('/* 1.0.53 (b): ate 767 px');f=s.index('/* 1.0.53 (c): "Outros exploradores"')
s=s[:i]+open(A+'/ajustes-154-logo.js',encoding='utf-8').read()+'\n'+s[f:]
s=um(s,"/v1/lacos/lacos-1.0.6.js'","/v1/lacos/lacos-1.0.7.js'")
grava('ajustes/ajustes-1.0.54.js','/* WAS ajustes 1.0.54 (26/12/2026) = 1.0.53 + (a) carrega lacos-1.0.7.js; (b) menu aberto no celular: o logo sobe para a barra e nao cobre o botao do Mapa da aventura; (c) o logo tambem nao cobre titulos que nao sao H1 (ex.: Galeria de Fotos). Guia: ferramentas/menu-logo-2026-12-26/LEIA.md. Desfazer: 1.0.53. Base: */\n'+s)
# tema
s=um(le('tema/tema-1.1.40.js'),"'ajustes/ajustes-1.0.53.js'","'ajustes/ajustes-1.0.54.js'")
grava('tema/tema-1.1.41.js','/* tema-1.1.41 (26/12/2026): = 1.1.40 + ajustes-1.0.54 (no lugar do 1.0.53). Só isso. Desfazer: tema-1.1.40.js. */\n'+s)
# lacos
s=le('lacos/lacos-1.0.6.js')
s=um(s,"if(!sec||sec.classList.contains('was-lacos'))return true;","if(!sec)return false;if(sec.classList.contains('was-lacos'))return true;")
s=um(s,"if(g!==grid)g.remove()","if(g!==grid){var u=g.previousElementSibling;if(u&&u!==sub&&u.classList.contains('was-ca-sub'))u.remove();g.remove()}")
i=s.index('var dados={},pronto=false,n=0;')
s=s[:i]+"""/* 1.0.7: espera a faixa "Continue a aventura" nascer, demore o que demorar, olhando so a propria pagina (nenhum pedido a mais).
   Os dados sao pedidos uma vez; so se esse pedido falhar ha uma segunda e ultima tentativa, 10 s depois. Se falhar de novo, fica a faixa simples, completa. */
var dados={},pronto=false,feito=false,ob=null;
function tenta(){if(feito||!pronto)return;try{feito=monta(dados)}catch(e){feito=true}if(feito&&ob)ob.disconnect()}
function pede(resta){fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?c=3&l='+lg).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
 (j.itens||[]).forEach(function(i){dados[i.s]={f:i.f,cr:i.cr,n:i.n}});pronto=true;
 tenta();if(!feito){ob=new MutationObserver(tenta);ob.observe(document.documentElement,{childList:true,subtree:true})}
}).catch(function(){if(resta&&!pronto)setTimeout(function(){pede(0)},10000)})}
pede(1);
})();
"""
grava('lacos/lacos-1.0.7.js','/* WAS Laços de aventura 1.0.7 (26/12/2026) = 1.0.6 + não desiste: se os dados chegavam antes da faixa "Continue a aventura", a 1.0.6 parava na hora e ficava a faixa simples. Também tira o subtítulo que sobrava sem cartões. Textos iguais. Guia: ferramentas/menu-logo-2026-12-26/LEIA.md. Desfazer: ajustes-1.0.53.js (chama a 1.0.6). Base: */\n'+s)
