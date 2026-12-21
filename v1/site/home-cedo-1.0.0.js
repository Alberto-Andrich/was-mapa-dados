/* WAS home-cedo 1.0.0 (21/12/2026, chat 70; pedido do Alberto: economia de trafego do Webflow). Roda no cabecalho da Home, antes das fotos carregarem:
 * 1) poe a classe was-gal-bloq no <html> (home-head-1.0.1.css bloqueia a foto de fundo original das galerias; home-galerias-1.0.1.js poe a copia leve);
 * 2) toda <img> do CDN do Webflow (capas do rodizio, mosaico, Radar, destinos) passa a pedir a copia WebP do Worker (v1/leves, 480/960/1600). Se faltar, tenta 960 e depois volta sozinha a original.
 * Nao mexe em logos, icones, bandeiras, nem em imagens com versao por idioma (-pt/-en/-es/-fr).
 * Nunca editar: fazer versao nova. Desfazer: tirar a linha deste script do cabecalho da Home (backup-webflow/home-imagens-2026-12-21/LEIA.md). */
(function(){
var d=document.documentElement;d.className+=(d.className?' ':'')+'was-gal-bloq';
if(!window.MutationObserver)return;
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/',RX=/^https:\/\/cdn\.prod\.website-files\.com\/[^?#]+\.(?:jpe?g|png|webp)$/i,SKIP=/logo|ICON|Flags|FAVICON|WEBCLIP|Lupa/i;
function key(u){var b;try{b=decodeURIComponent(u.split('/').pop())}catch(e){return null}b=b.replace(/\.[A-Za-z0-9]+$/,'').replace(/-p-\d+$/,'');if(/-(?:pt|en|es|fr)$/.test(b))return null;return b.replace(/[^A-Za-z0-9_-]/g,'_')}
function fix(im){var s=im.getAttribute('src')||'';if(!RX.test(s)||SKIP.test(s)||im.getAttribute('data-cedo')===s||im.getAttribute('data-orig'))return;var k=key(s);if(!k)return;
var ss=im.getAttribute('srcset'),n=0;im.setAttribute('data-cedo',s);
im.onerror=function(){n++;if(n===1&&ss){im.removeAttribute('srcset');im.src=W+k+'-960.webp'}else{im.onerror=null;if(ss)im.setAttribute('srcset',ss);im.src=s}};
if(ss)im.setAttribute('srcset',W+k+'-480.webp 480w, '+W+k+'-960.webp 960w, '+W+k+'-1600.webp 1600w');
im.src=W+k+'-960.webp'}
function scan(n){if(n.nodeType!==1)return;if(n.tagName==='IMG')fix(n);else if(n.getElementsByTagName){var l=n.getElementsByTagName('img');for(var j=0;j<l.length;j++)fix(l[j])}}
new MutationObserver(function(ms){for(var x=0;x<ms.length;x++){var m=ms[x];if(m.type==='attributes')fix(m.target);else for(var y=0;y<m.addedNodes.length;y++)scan(m.addedNodes[y])}}).observe(d,{childList:true,subtree:true,attributes:true,attributeFilter:['src']});
})();
