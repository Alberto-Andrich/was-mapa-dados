/* WAS: ao trocar de idioma, a nova pagina abre na mesma posicao (13/12/2026, pedido do Alberto 20h11).
   Ao clicar num link que leva a mesma pagina em outro idioma (/, /en, /es, /fr), guarda o titulo/bloco que esta no topo da tela
   e a distancia ate ele; na pagina nova, rola ate o mesmo bloco (o Webflow mantem a mesma estrutura nos 4 idiomas).
   Se nao achar o bloco, usa a proporcao da rolagem. Vale por 60 s e so para a mesma pagina. */
(function(){
var K='was-idioma-pos',TOPO=80;
function base(p){return (p||'/').replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/+$/,'')||'/'}
function loc(p){var m=(p||'').match(/^\/(en|es|fr)(?=\/|$)/);return m?m[1]:'pt'}
function blocos(){return [].slice.call(document.querySelectorAll('h1,h2,h3,h4,figure,section,.w-richtext>p'))}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
  var u;try{u=new URL(a.getAttribute('href'),location.href)}catch(_){return}
  if(u.origin!==location.origin)return;
  if(base(u.pathname)!==base(location.pathname)||loc(u.pathname)===loc(location.pathname))return;
  var b=blocos(),idx=-1,dt=0;
  for(var i=0;i<b.length;i++){var r=b[i].getBoundingClientRect();if(r.height===0)continue;if(r.top<=TOPO+1){idx=i;dt=TOPO-r.top}else break}
  var h=document.documentElement.scrollHeight-innerHeight;
  try{sessionStorage.setItem(K,JSON.stringify({p:base(location.pathname),i:idx,d:dt,r:h>0?scrollY/h:0,y:scrollY,t:Date.now()}))}catch(_){}
},true);
var s=null;try{s=JSON.parse(sessionStorage.getItem(K)||'null')}catch(_){}
if(!s||Date.now()-s.t>60000||s.p!==base(location.pathname))return;
try{sessionStorage.removeItem(K)}catch(_){}
if('scrollRestoration' in history)history.scrollRestoration='manual';
var parado=false;['wheel','touchstart','keydown'].forEach(function(ev){addEventListener(ev,function(){parado=true},{once:true,passive:true})});
function vai(){if(parado||s.y<5)return;var b=blocos(),y;
  if(s.i>=0&&b[s.i]){y=b[s.i].getBoundingClientRect().top+scrollY-TOPO+s.d}
  else{y=s.r*(document.documentElement.scrollHeight-innerHeight)}
  scrollTo(0,Math.max(0,Math.round(y)))}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
addEventListener('load',function(){vai();setTimeout(vai,600);setTimeout(vai,1500)});
})();
