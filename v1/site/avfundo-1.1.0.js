/* WAS Aventureiros v1.1 (cabecalho preto colado sob o menu): no perfil longo (#av2), videos entram antes da linha do tempo e cada secao ganha fundo de borda a borda, alternando preto e azul-escuro */
(function(){function go(){var a=document.getElementById('av2'),c=document.getElementById('av2-corpo');if(!a||!c||!a.offsetHeight)return;
[].forEach.call(c.querySelectorAll('#videos:not(.wv)'),function(e){e.remove()});
var v=document.querySelector('.wv#videos'),anc=c.querySelector('#linha-do-tempo')||c.querySelector('#creditos');
if(v&&anc&&v.getAttribute('data-videos')!==null&&!v.hidden&&v.style.display!='none'){anc.parentNode.insertBefore(v,anc);v.style.setProperty('display','block','important')}
var h=a.querySelector('.pg-avex-section');if(h){var lg=document.querySelector('.manu-masterlogo'),tb=document.querySelector('.menu-topbar'),y=Math.max(lg?lg.getBoundingClientRect().bottom:0,tb?tb.getBoundingClientRect().bottom:0);a.style.paddingTop='0';a.style.background='#000';h.style.paddingTop=Math.max(16,Math.round(y+14-h.getBoundingClientRect().top-scrollY))+'px';h.style.background='#000';h.style.boxShadow='0 0 0 100vmax #000';h.style.clipPath='inset(0 -100vmax)'}
var f=c.querySelector('.dw-section,.dw-alt');if(!f)return;
var L=[].filter.call(f.parentNode.children,function(e){return e.matches('.dw-section,.dw-alt,.wv')&&!e.hidden&&getComputedStyle(e).display!='none'}),n=L.length;
L.forEach(function(e,i){var b=(n-1-i)%2?'#000000':'#11161d';e.style.background=b;e.style.setProperty('--wv-bg',b);e.style.boxShadow='0 0 0 100vmax '+b;e.style.clipPath='inset(0 -100vmax)'})}
if(document.readyState=='complete')go();else window.addEventListener('load',go)})();