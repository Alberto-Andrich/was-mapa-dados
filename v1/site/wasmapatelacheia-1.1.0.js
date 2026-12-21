/* WAS 06/12/2026 v1.1: mini mapa em tela cheia. 1) solta o mapa da faixa .dw-alt (clip-path) e da largura 1100. 2) telas >=768: sem tela cheia do navegador; mapa abaixo da barra do menu, menu e logo por cima. Desfazer: voltar a 1.0.0 ou remove_page_script wasmapatelacheia. */
(function(){var G='(min-width:768px)';
var s=document.createElement('style');s.id='was-mapa-tela-cheia';
s.textContent='html.wmm-trava :has(.wmm-cheia){clip-path:none!important;transform:none!important;filter:none!important;contain:none!important;will-change:auto!important}html.wmm-trava .dw-alt[style*="clip-path"]{clip-path:none!important}.dw-fig-map.wmm-on.wmm-cheia,.ds-fig-map.wmm-on.wmm-cheia{max-width:none!important;width:auto!important}html.wmm-trava,html.wmm-trava body{overscroll-behavior:none}.wmm-cheia,.wmm-cheia .wmm-key{overscroll-behavior:contain}@media '+G+'{html body .wmm-cheia.wmm-cheia{top:var(--was-topo,70px)!important;z-index:85!important}}';
document.head.appendChild(s);
function topo(){var h=document.querySelector('.menu-topbar');if(h){var b=h.getBoundingClientRect();if(b.height>0&&b.bottom>0)document.documentElement.style.setProperty('--was-topo',Math.round(b.bottom)+'px')}}
addEventListener('resize',topo);document.addEventListener('DOMContentLoaded',topo);addEventListener('load',topo);
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.wmm-fs'))topo()},true);
['requestFullscreen','webkitRequestFullscreen'].forEach(function(k){var P=Element.prototype,o=P[k];if(!o)return;P[k]=function(){if(this.matches&&this.matches('.dw-fig-map,.ds-fig-map,.wmm-cheia')&&matchMedia(G).matches)return Promise.resolve();return o.apply(this,arguments)}});
})();