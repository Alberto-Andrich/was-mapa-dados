/* Relatos 1.0.0. No domínio oficial o Worker já põe o texto na página; no espelho, este script o busca. Gerado por molde/gera.py. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/world\/(first-hand|[a-z0-9-]+)\/?$/);if(!m)return;
var s=document.currentScript,W='https://was-mapa-dados.albertoandrich.workers.dev',B=(s&&s.src||'').split('/v1/')[0]||W,n=0;
function vai(){if(document.getElementById('was-relatos'))return;var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/series/relatos/'+(m[2]==='first-hand'?'entrada':m[2])+'-1.0.0-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){if(!document.getElementById('was-relatos'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B))}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
