/* 1.0.54: o logo e o que ele cobre no celular (no lugar do bloco (b) da 1.0.53).
   Ate 767 px o logo desce para baixo da barra (80 a 147 px).
   TITULO: mede as letras do titulo e o logo; se um cobre o outro, a faixa ganha so o espaco que falta (borda transparente em cima: o fundo aparece atras dela).
     Vale para o H1 de .pg-avex-section e, agora, para as outras caixas de titulo do site, que nem sempre tem H1 (ex.: .pg-galeria-titlediv, em /content/photo-galleries).
   MENU ABERTO: a gaveta comeca em 70 px e o logo cobria o botao "Abrir o Mapa da aventura". Com a gaveta aberta o logo sobe para dentro da barra (10 px do alto, como ja e em /explorers/); ao fechar, volta.
     Se na barra nao houver lugar (tela muito estreita), ele some enquanto a gaveta estiver aberta. */
(function(){try{if(window.__wasAj153)return;window.__wasAj153=1;var D=document,A='data-was-logo',V='--was-logo',st=D.createElement('style');
st.id='was-aj-153';st.textContent='html ['+A+']{border-top:var('+V+') solid transparent!important;background-clip:border-box!important}';(D.head||D.documentElement).appendChild(st);
var CX='.pg-avex-head-div,.pg-galeria-titlediv,.pg-historico-header-div,.cpg-historico-title-div,.cpg-videos-head,.cpg-umafoto-head,.pg-expedicoes-head,.pg-equipe-div,.entrevistas-head,.pg-blog-title,.head-default.pgs-sobre';
var menu=null; /* logo levantado enquanto a gaveta esta aberta */
function limpa(s){s.removeAttribute(A);s.style.removeProperty(V)}
function preso(e){for(;e&&e!==D.body;e=e.parentElement)if(getComputedStyle(e).position==='fixed')return true;return false}
function mede(){
 if(menu)return;
 var g=D.querySelector('.manu-masterlogo');if(!g)return;
 var s=D.querySelector('.pg-avex-section'),h=s&&s.querySelector('h1');
 if(!h){h=[].filter.call(D.querySelectorAll(CX),function(e){return e.offsetHeight&&!e.closest('footer,.footer-section,.wn')})[0];s=h&&(h.closest('.pg-avex-section')||h)}
 if(!h)return;
 var ja=parseFloat(s.style.getPropertyValue(V))||0,l=g.getBoundingClientRect(),sy=window.scrollY||0,falta=0;
 if(innerWidth<768&&l.height&&h.offsetHeight){
  var dy=preso(g)?0:sy,lt=l.top+dy,lb=l.bottom+dy,r=D.createRange();r.selectNodeContents(h);
  var L=[].slice.call(r.getClientRects()).filter(function(x){return x.width>1}),topo=Infinity,cobre=false;
  L.forEach(function(x){topo=Math.min(topo,x.top+sy-ja)});
  L.forEach(function(x){var a=x.top+sy-ja,b=x.bottom+sy-ja;if(x.left<l.right+6&&x.right>l.left-6&&a<lb&&b>lt)cobre=true});
  if(cobre)falta=Math.ceil(lb+12-topo)}
 if(falta<=0){if(ja)limpa(s);return}
 if(falta!==ja){s.style.setProperty(V,falta+'px');s.setAttribute(A,'')}
}
var t;function vai(){clearTimeout(t);t=setTimeout(function(){try{mede()}catch(e){}},30)}
function ja(){try{mede()}catch(e){}}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',ja);else ja();
addEventListener('load',function(){vai();setTimeout(vai,1500);setTimeout(vai,4000)});
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(vai);

function volta(){if(!menu)return;var e=menu;menu=null;['translate','visibility','transition'].forEach(function(p){e.style.removeProperty(p)})}
function sobe(dr){
 volta();if(!dr||dr.hidden||!dr.offsetHeight)return;
 var g=D.querySelector('.manu-masterlogo'),c=dr.querySelector('.wn-dr-in')||dr;if(!g)return;
 var l=g.getBoundingClientRect(),y=c.getBoundingClientRect().top+dr.scrollTop;
 if(!l.height||l.bottom<=y||l.top>=innerHeight)return;
 var e=g.closest('.menu-homelink')||g,cheio=[].some.call(D.querySelectorAll('.wn-bar .wn-g>*'),function(b){var r=b.getBoundingClientRect();return r.width&&r.left<l.right+4&&r.right>l.left-4});
 menu=e;e.style.setProperty('transition','none','important');
 if(cheio||10+l.height>y)e.style.setProperty('visibility','hidden','important');
 else e.style.setProperty('translate','0 '+Math.round(10-l.top)+'px','important');
}
var visto;function gaveta(){try{var dr=D.getElementById('wn-dr');if(!dr||visto===dr)return dr;visto=dr;
 new MutationObserver(function(){try{if(dr.hidden){volta();vai()}else sobe(dr)}catch(e){}}).observe(dr,{attributes:true,attributeFilter:['hidden']});return dr}catch(e){}}
/* o observador entra no primeiro toque no botao, antes de a gaveta abrir: nada roda antes disso */
D.addEventListener('click',function(ev){if(ev.target&&ev.target.closest&&ev.target.closest('.wn-bar'))gaveta()},true);
addEventListener('resize',function(){try{if(visto&&!visto.hidden)sobe(visto);else volta()}catch(e){}vai()});
}catch(e){}})();
