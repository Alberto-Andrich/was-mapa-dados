/* WAS cards 1.0.0 (13/12/2026, pedido do Alberto às 15h05)
   1) Fotos quebradas nos cards: quando a cópia leve (Worker /v1/leves/...) de uma foto nova ainda não existe
      e o card foi montado copiando o src já trocado (ex.: "Últimos publicados" dos Grandes exploradores),
      a foto ficava quebrada. Aqui: se uma imagem com src em /v1/leves/ falhar, tenta o outro tamanho e
      depois volta à original (data-orig de outra imagem igual na página, ou o original guardado no card).
   2) Créditos das fotos nos cards (.ds-card-cred / .dw-card-cred, inseridos pelo waslegendas): em vez de um
      parágrafo solto no corpo do card, viram uma faixa discreta de uma linha sobre a base da foto
      (texto completo no title). Mesmo visual nos dois temas e nas 4 línguas.
   Desfazer: tirar a linha deste script do rodapé do site (ver backup-webflow/cards-2026-12-13/LEIA.md). */
(function(){if(window.WASCARDS)return;window.WASCARDS='1.0.0';
var W='/v1/leves/',D=document;
function alt(u){var m=u.match(/-(960|1600)\.webp(\?.*)?$/);if(!m)return null;return u.replace(/-(960|1600)\.webp/,'-'+(m[1]==='960'?'1600':'960')+'.webp')}
function orig(im){var s=im.getAttribute('src')||'';var o=im.getAttribute('data-orig');if(o)return o;
 var l=D.querySelectorAll('img[data-orig]');for(var i=0;i<l.length;i++){var x=l[i];if(x.getAttribute('data-leve')===s||x.getAttribute('src')===s)return x.getAttribute('data-orig');}
 var k=s.split('/').pop().replace(/-(960|1600)\.webp.*$/,'');
 for(i=0;i<l.length;i++){var y=l[i].getAttribute('data-orig')||'';var kk=decodeURIComponent(y.split('/').pop()).replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_');if(kk===k)return y;}
 return null}
function rescue(im){if(!im||im.tagName!=='IMG')return;var s=im.getAttribute('src')||'';if(s.indexOf(W)<0)return;var n=+(im.getAttribute('data-wcr')||0);
 if(n===0){var a=alt(s);im.setAttribute('data-wcr','1');if(a){im.src=a;return}}
 if(n<=1){im.setAttribute('data-wcr','2');var o=orig(im);if(o&&o!==s){im.removeAttribute('srcset');im.src=o}}}
D.addEventListener('error',function(e){rescue(e.target)},true);
function scan(){var l=D.querySelectorAll('img[src*="'+W+'"]');for(var i=0;i<l.length;i++){var im=l[i];if(im.complete&&im.naturalWidth===0&&im.getAttribute('loading')!=='lazy')rescue(im);else if(im.complete&&im.naturalWidth===0&&im.currentSrc)rescue(im)}}
/* créditos sobre a foto */
var css='.wcc-on{position:relative}.ds-card-cred.wcc{position:absolute!important;z-index:2;margin:0!important;padding:3px 8px!important;box-sizing:border-box;font:400 11px/16px Lato,system-ui,sans-serif!important;color:#fff!important;background:linear-gradient(0deg,rgba(0,0,0,.62),rgba(0,0,0,.38));white-space:nowrap;overflow:hidden;text-overflow:ellipsis;pointer-events:none;text-align:left;letter-spacing:0}.ds-card-cred.wcc+.ds-card-body{padding-top:inherit}.ds-card-cred.wcc+.dw-card-h,.ds-card-cred.wcc+.dw-kicker{margin-top:revert}';
var st=D.createElement('style');st.id='was-cards-css';st.textContent=css;(D.head||D.documentElement).appendChild(st);
function place(p){var im=p.previousElementSibling;if(!im||im.tagName!=='IMG'){p.classList.remove('wcc');return}var par=p.parentNode;if(getComputedStyle(par).position==='static')par.classList.add('wcc-on');
 var w=im.offsetWidth,h=im.offsetHeight;if(!w||!h){return}p.classList.add('wcc');if(!p.title)p.title=p.textContent;
 p.style.left=im.offsetLeft+'px';p.style.width=w+'px';p.style.top=(im.offsetTop+h-p.offsetHeight)+'px'}
function cred(){var l=D.querySelectorAll('.ds-card-cred');for(var i=0;i<l.length;i++)place(l[i])}
var t;function later(){clearTimeout(t);t=setTimeout(function(){scan();cred()},120)}
new MutationObserver(later).observe(D.documentElement,{childList:true,subtree:true});
addEventListener('load',later);addEventListener('resize',later);D.addEventListener('load',function(e){if(e.target&&e.target.tagName==='IMG')later()},true);
later();
})();
