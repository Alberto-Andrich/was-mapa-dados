/* 1.0.55: perfil de aventureiro (#av2): o subtitulo fica centrado com o NOME.
   Causa: a caixa do H1 tem folga desigual (30 px a esquerda, uns 156 a direita a 1400) e o subtitulo e centrado nessa caixa, nao nas letras.
   Aqui so se mede e se desloca o subtitulo; o H1 e a altura da faixa nao mudam. Se ele for mais largo que o nome, alinha a esquerda com o nome. Nunca desloca para a direita. */
(function(){try{if(window.__wasAj155)return;window.__wasAj155=1;var D=document;
function letras(e){var r=D.createRange();r.selectNodeContents(e);var a=Infinity,b=-Infinity;[].forEach.call(r.getClientRects(),function(x){if(x.width>1){a=Math.min(a,x.left);b=Math.max(b,x.right)}});return b>a?{l:a,r:b}:null}
function centra(){
 var h=D.querySelector('#av2 .pg-avex-section h1');if(!h||!h.parentElement)return;
 [].forEach.call(h.parentElement.children,function(p){
  if(p.tagName!=='P'||!(h.compareDocumentPosition(p)&4))return;
  var ja=parseFloat(p.style.translate)||0,a=letras(h),b=letras(p);if(!a||!b)return;
  var esq=b.l-ja,larg=b.r-b.l,quer=Math.max(a.l,(a.l+a.r-larg)/2),dx=Math.min(0,Math.round(quer-esq));
  if(dx>-2)dx=0;if(dx===ja)return;
  if(dx)p.style.translate=dx+'px 0';else p.style.removeProperty('translate')})
}
var t;function vai(){clearTimeout(t);t=setTimeout(function(){try{centra()}catch(e){}},30)}
function liga(){try{centra()}catch(e){}var s=D.querySelector('#av2 .pg-avex-section');
 /* a faixa muda de tamanho quando o subtitulo entra nela ou a letra carrega */
 if(s&&window.ResizeObserver)new ResizeObserver(vai).observe(s)}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',liga);else liga();
addEventListener('load',function(){vai();setTimeout(vai,1500);setTimeout(vai,4000)});addEventListener('resize',vai);
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(vai);
}catch(e){}})();
