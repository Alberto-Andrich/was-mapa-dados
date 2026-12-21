/* WAS 26/11: seletor de idioma do menu v2 nao fecha sozinho ao levar o mouse ate a lista (so fecha com clique fora, Esc ou novo clique). */
(function(){function op(){var u=document.querySelector('.wn-lang ul');return u&&!u.hidden}
function g(ev){var t=ev.target;if(!op()||!t.matches)return;if(t.matches('.wn-bar,.wn-mega,.wn-i'))ev.stopImmediatePropagation()}
document.addEventListener('mouseleave',g,true);document.addEventListener('mouseenter',g,true);
var s=document.createElement('style');s.textContent='.wn-lang ul::before{content:"";position:absolute;left:0;right:0;top:-14px;height:14px}';document.head.appendChild(s)})();