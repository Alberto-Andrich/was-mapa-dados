/* 1.0.53 (b): ate 767 px o logo desce para baixo da barra (80 a 147 px) e a faixa .pg-avex-section so reserva espaco ate 90 px: um titulo que chega ao meio da tela fica sob o logo.
   Mede as letras do H1 e o logo; se um cobre o outro, a faixa ganha so o espaco que falta (borda transparente em cima: o fundo da propria faixa aparece atras dela).
   Nao mexe no padding, que o avfundo dos perfis calcula. Onde nada se cobre, nada muda. */
(function(){try{if(window.__wasAj153)return;window.__wasAj153=1;var D=document,A='data-was-logo',V='--was-logo',st=D.createElement('style');
st.id='was-aj-153';st.textContent='html .pg-avex-section['+A+']{border-top:var('+V+') solid transparent!important;background-clip:border-box!important}';(D.head||D.documentElement).appendChild(st);
function limpa(s){s.removeAttribute(A);s.style.removeProperty(V)}
function preso(e){for(;e&&e!==D.body;e=e.parentElement)if(getComputedStyle(e).position==='fixed')return true;return false}
function mede(){
 var s=D.querySelector('.pg-avex-section'),h=s&&s.querySelector('h1'),g=D.querySelector('.manu-masterlogo');if(!h||!g)return;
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
addEventListener('load',function(){vai();setTimeout(vai,1500);setTimeout(vai,4000)});addEventListener('resize',vai);
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(vai);
}catch(e){}})();

/* 1.0.53 (c): "Outros exploradores": a letra da frase fica em 13 px; so a palavra que nao cabe no cartao ganha pontos de quebra com hifen, entre silabas (espeleomergulha-dor). O hifen so aparece se a palavra quebrar. */
(function(){try{if(window.__wasAj153c)return;window.__wasAj153c=1;var D=document,H='\u00AD',
X='html:not(#f1):not(#f2):not(#f3):not(#f4):not(#f5):not(#f6):not(#f7) .cpg-explorers-outros-link .cpg-outros-frase',st=D.createElement('style');
st.textContent=X+'{box-sizing:border-box;max-width:100%;min-width:0;overflow-wrap:break-word;-webkit-hyphens:manual;hyphens:manual}';(D.head||D.documentElement).appendChild(st);
var cv=D.createElement('canvas').getContext('2d'),VO='aeiouyáéíóúâêôãõàèùëïüœæ',CO='bcçdfghjklmnñpqrstvwxz';
/* vogal | (consoante+l/r, ch, lh, nh, ll, rr, qu, gu ou consoante) + vogal; e consoante | consoante + vogal */
var R1=new RegExp('(['+VO+'])(?=(?:[bcdfgptv][lr]|[cln]h|ll|qu|gu|['+CO+'])['+VO+'])','gi'),R2=new RegExp('(['+VO+'][lmnrs])(?=(?:[bcdfgptv][lr]|['+CO+'])['+VO+'])','gi');
function nl(x){return x.replace(/[^a-zà-ÿœ]/gi,'').length}
function quebra(p){var q=p.replace(R1,'$1'+H).replace(R2,'$1'+H).split(H),o=q.shift();
 /* nunca menos de 3 letras de cada lado */
 while(q.length&&nl(o)<3)o+=q.shift();while(q.length>1&&nl(q[q.length-1])<3){var f=q.pop();q[q.length-1]+=f}if(q.length===1&&nl(q[0])<3)return o+q[0];
 return [o].concat(q).join(H)}
function cabe(){[].forEach.call(D.querySelectorAll('.cpg-explorers-outros-link .cpg-outros-frase'),function(p){
 var pai=p.parentElement,cp=getComputedStyle(pai),cs=getComputedStyle(p),n=p.firstChild;if(!n||n.nodeType!==3)return;
 var util=pai.clientWidth-parseFloat(cp.paddingLeft)-parseFloat(cp.paddingRight)-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);if(util<30)return;
 cv.font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
 var a=n.nodeValue,b=a.split(/([\s-]+)/).map(function(w){return w.length>7&&w.indexOf(H)<0&&cv.measureText(w).width>util-1?quebra(w):w}).join('');
 if(a!==b)n.nodeValue=b})}
var t;function vai(){clearTimeout(t);t=setTimeout(function(){try{cabe()}catch(e){}},80)}
function liga(){vai();var l=D.querySelector('.cpg-explorers-outros-list');if(!l)return;new MutationObserver(vai).observe(l,{childList:true,subtree:true});
 if(D.fonts&&D.fonts.ready)D.fonts.ready.then(vai)}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',liga);else liga();
addEventListener('load',function(){vai();setTimeout(vai,2500)});addEventListener('resize',vai);
}catch(e){}})();
