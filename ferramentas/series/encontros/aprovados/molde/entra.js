/* Encontros @@VER. O texto mora no Worker. No domínio oficial, worker/corpos.js já o põe no código da página, e este script não faz nada.
   Onde o Worker não está na frente (espelho do Webflow), ele busca o texto e o põe logo depois do cabeçalho.
   Gerado por ferramentas/series/encontros/aprovados/molde/gera.py. Nunca editar: versão nova. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/encounters(?:\/([a-z0-9-]+))?\/?$/);if(!m)return;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',n=0;
function vai(){
 if(document.getElementById('was-encontros'))return;
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/series/encontros/'+(m[2]||'entrada')+'-@@VER-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-encontros'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B))}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
