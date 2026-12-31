/* WAS galerias-indice-cedo 1.3.0 (31/12/2026) = 1.2.0 + capa da galeria alberto-andrich-marrakech (Alberto Andrich / WAS). Desfazer: voltar para galerias-indice-cedo-1.2.0.js. */
/* WAS galerias-indice-cedo 1.2.0 (27/12/2026) = 1.1.0 + capa da galeria thistlegorm (Gustavo Gerdel, CC BY-SA 4.0, cor ajustada pela WAS), no lugar da wrack4. Desfazer: voltar para galerias-indice-cedo-1.1.0.js. */
/* WAS galerias-indice-cedo 1.1.0 (27/12/2026) = 1.0.0 + CAPA: galerias sem campo de imagem no CMS (nada novo no CDN do Webflow) têm a capa aqui, pelo endereço. Primeira: leonardo-papini. Desfazer: voltar para galerias-indice-cedo-1.0.0.js. */
/* WAS galerias-indice-cedo 1.0.0 (21/12/2026, chat 70; pedido do Alberto: economia de trafego do Webflow, "fotos em alta" das galerias).
 * Pagina Galerias de Fotos (/conteudo/galerias-de-fotos): as 30 capas eram fotos grandes do Webflow (cerca de 7 MB por visita).
 * No cabecalho: bloqueia a foto de fundo original dos cartoes .pg-galeria-item e poe a copia WebP do Worker (v1/leves, 480 ou 960 px). Se a copia faltar, volta sozinha a original.
 * Nunca editar: fazer versao nova. Desfazer: apagar a linha deste script do cabecalho da pagina (backup-webflow/galerias-indice-2026-12-21/LEIA.md). */
(function(){
var st=document.createElement('style');st.textContent='.pg-galeria-item{background-image:none!important}';document.head.appendChild(st);
var CAPA={'alberto-andrich-marrakech':'https://was-mapa-dados.albertoandrich.workers.dev/v1/galerias/marrakech/marrakech-capa-960.jpg','leonardo-papini':'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/lp-02-arco-iris-na-trindade-960.webp','thistlegorm':'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-800.webp'};
function capa(it){var a=it.closest('a')||it.querySelector('a')||(it.parentElement&&it.parentElement.querySelector('a')),m=/\/galerias\/([^\/?#]+)/.exec(a&&a.getAttribute('href')||'');return m&&CAPA[m[1]]}
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/';
function key(u){var b;try{b=decodeURIComponent(u.split('?')[0].split('/').pop())}catch(e){return null}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
function run(){var w=(window.devicePixelRatio||1)>1.4?960:480;
[].forEach.call(document.querySelectorAll('.pg-galeria-item'),function(it){if(it.getAttribute('data-leve'))return;var bg=it.style.backgroundImage||'',m=/url\(["']?([^"')]+)/.exec(bg);it.setAttribute('data-leve','1');
function put(v){it.style.setProperty('background-image',v,'important')}
var C=capa(it);if(C){put('url("'+C+'")');return}
if(!m||m[1].indexOf('website-files.com')<0){if(bg)put(bg);return}
var k=key(m[1]);if(!k){put(bg);return}var L=W+k+'-'+w+'.webp';put('url("'+L+'")');var t=new Image();t.onerror=function(){put(bg)};t.src=L})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
