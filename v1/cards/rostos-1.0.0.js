/* WAS rostos 1.0.0 (25/12/2026, pedido do Alberto: retratos cortados no pescoço). Uma camada só, para o site todo: quando o quadro de uma foto
   (img com object-fit:cover, ou fundo CSS com cover) corta o rosto de quem está nela, desloca a foto dentro do quadro. O tamanho do quadro não muda.
   - Onde está o rosto: rostos-1.0.0.json (medido foto a foto por ferramentas/cortes/site.py). Foto fora da lista: não mexe.
   - Mede o quadro de verdade em cada tela (celular, tablet, computador, telão) e refaz a conta ao girar ou redimensionar.
   - Se o rosto já aparece inteiro, não mexe. Posição escolhida à mão (inline) só muda se cortar mais de um quarto do rosto; as escolhidas
     no CSS com !important (ferramenta Reenquadrar) só se, naquele quadro, cortarem mais de 40%. Para deixar um lugar de fora: data-rosto="nao" no elemento ou num pai.
   - Neste dia e Plantão têm foco próprio e não dependem deste arquivo.
   Teste: ferramentas/cortes/. Desfazer: tirar a linha deste script do site. */
(function(){
if(window.WASROSTOS)return;window.WASROSTOS='1.0.0';
var D=document,S=(D.currentScript&&D.currentScript.src)||'',B=/^https?:.*rostos-/.test(S)?S.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/cards/';
var F=null,PADRAO=/^50% (0|15|20|25|50)%$/,FUNDO='[style*="background-image"],.pg-avex-img';
function chave(u){
 u=String(u||'').split(/[?#]/)[0];var b=u.split('/').pop(),m;try{b=decodeURIComponent(b)}catch(e){}
 if(m=/^([0-9a-f]{8})[0-9a-f]{10}([0-9a-f]{6})(?![0-9a-f])/.exec(b))return m[1]+m[2];
 if(/\/leves-[hc]\//.test(u))return (m=/-([0-9a-f]{5,8})-\d{3,4}\.webp$/.exec(b))?'h'+m[1]:'';
 if(m=/\/(recordes\/img|filmes\/capas|series\/cards)\//.exec(u))return m[1].charAt(0)+':'+b.replace(/(-\d{3,4})?\.\w+$/,'');
 return ''}
/* posição atual em %, a partir do valor calculado pelo navegador; livre = espaço que sobra (negativo quando corta) */
function pct(s,livre){var v=parseFloat(s);if(isNaN(v)||/calc/.test(s))return null;return /px$/.test(s)?(v===0?0:livre?100*v/livre:50):v}
function fora(a,b,j,p){var t=(1-j)*p/100;return Math.max(0,(Math.max(0,t-a)+Math.max(0,b-t-j))/(b-a))}
function conta(f,w,h,pos){ /* devolve a posição nova ('50% 12%') ou null */
 var r=f[0]/100,c=w/h,v=r<c,j=v?r/c:c/r;if(j>.985)return null;
 var i=v?2:1,a=f[i]/100,b=f[i+2]/100,al=b-a,x=String(pos).split(' '),px=x[0],py=x[1]||'50%';
 var p=v?pct(py,h-w/r):pct(px,w-h*r);if(p===null||!(al>0))return null;
 var limite=PADRAO.test(px+' '+py.replace(/^0px$/,'0%'))?.05:.25;
 var q=fora(v?Math.max(0,a-.2*al):a,b,j,p);if(q<=limite)return null;
 var t=a,e=b;if(f.length>5){var A=f[i+4]/100,E=f[i+6]/100;if(E-A<j*.85){t=A;e=E}}
 var y=(t+e)/2-j/2;if(v){y=Math.min(y,t-.45*al);y=Math.max(y,e+.06*al-j);if(al*1.06>j)y=a+(al-j)*.35} /* rosto maior que o quadro: os olhos ficam */
 var n=Math.round(100*Math.min(1,Math.max(0,y/(1-j))));
 return [v?px+' '+n+'%':n+'% '+py,q]}
function ver(el,fundo){
 if(!F||!el.isConnected)return;
 var w=el.clientWidth,h=el.clientHeight;if(w<20||h<20)return;
 var P=fundo?'backgroundPosition':'objectPosition',cs=getComputedStyle(el),u;
 if(fundo){var bi=cs.backgroundImage;if(bi.indexOf('url(')<0||bi.indexOf('url(')!==bi.lastIndexOf('url('))return;u=bi.replace(/^.*url\(["']?/,'').replace(/["']?\).*$/,'')}
 else u=el.currentSrc||el.getAttribute('src')||'';
 var k=chave(u),e=el.__wr;
 if(e&&e.k===k&&e.w===w&&e.h===h&&e.s===el.style[P]&&e.c===cs[P])return; /* e.c: folha de estilo que chega depois também conta */
 if(e&&e.nova&&el.style[P]===e.nova){el.style.removeProperty(fundo?'background-position':'object-position');el.style[P]=e.antes} /* volta ao que era e refaz a conta */
 e=el.__wr={k:k,w:w,h:h,s:el.style[P],n:e&&e.k===k&&e.w===w&&e.h===h?e.n+1:0,c:cs[P]};
 var f=F[k];if(!f||e.n>5)return;
 if((fundo?cs.backgroundSize:cs.objectFit)!=='cover'||/blur/.test(cs.filter)||cs.clipPath!=='none'&&/scale|matrix/.test(cs.transform))return;
 if(el.closest('[data-rosto="nao"]'))return;
 var antes=cs[P],c=conta(f,w,h,antes),nova=c&&c[0];if(!nova||nova===antes)return;
 e.antes=el.style[P];el.style[P]=nova;e.nova=e.s=el.style[P];
 var tr=el.style.transition;el.style.transition='none'; /* senão, com transition:all, o valor calculado ainda é o antigo */
 var nao=getComputedStyle(el)[P]===antes;el.style.transition=tr;
 if(nao){ /* há !important no CSS (escolha à mão): respeita, a não ser que neste quadro ela corte mais de 40% do rosto */
  if(c[1]>.4)el.style.setProperty(fundo?'background-position':'object-position',nova,'important');else{el.style[P]=e.antes;e.nova=''}
  e.s=el.style[P]}
 e.c=cs[P];
}
function tudo(){var i,l=D.images;for(i=0;i<l.length;i++)ver(l[i]);l=D.querySelectorAll(FUNDO);for(i=0;i<l.length;i++)if(l[i].tagName!=='IMG')ver(l[i],1)}
var t;function logo(){if(!t)t=setTimeout(function(){t=0;tudo()},120)}
function liga(){
 tudo();
 D.addEventListener('load',function(e){if(e.target&&e.target.tagName==='IMG')ver(e.target)},true);
 new MutationObserver(function(l){for(var i=0;i<l.length;i++){var m=l[i];if(m.type==='childList'?m.addedNodes.length:(m.target.tagName==='IMG'||m.target.style&&m.target.style.backgroundImage)){logo();return}}})
  .observe(D.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['src','srcset','style','class']});
 addEventListener('resize',logo);addEventListener('load',logo)}
fetch(B+'rostos-1.0.0.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){F=j;if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',liga);else liga()}).catch(function(){});
})();
