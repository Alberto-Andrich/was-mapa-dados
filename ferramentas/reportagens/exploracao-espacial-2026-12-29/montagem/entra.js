/* Reportagem "Da pipa ao foguete que volta" @@VER (29/12/2026). O texto, as fotos e os infográficos moram no Worker; no Webflow fica uma linha.
   Põe o corpo da língua da página logo depois do cabeçalho e carrega o mini-mapa da WAS. Se o porteiro já tiver posto o corpo no código, só carrega o mapa.
   Gerado por ferramentas/reportagens/exploracao-espacial-2026-12-29/montagem/montar.py. Nunca editar: versão nova. */
(function(){
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',V='@@VER';
var l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1];
function vivo(){var r=document.getElementById('was-exploracao-espacial');if(!r||r.dataset.vivo)return;r.dataset.vivo=1;
 r.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var f=b.closest('.wnex-i');if(!f)return;
  if(b.hasAttribute('data-f')){var k=b.getAttribute('data-f');f.querySelectorAll('[data-f]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});f.querySelectorAll('[data-k]').forEach(function(x){x.hidden=!!k&&x.getAttribute('data-k')!==k})}
  if(b.hasAttribute('data-r')){var o=f.querySelector('.wnex-ri');o.scrollBy({left:b.getAttribute('data-r')*Math.max(226,o.clientWidth*.8),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}})}
function mapa(){vivo();var m=document.createElement('script');m.src=B+'/v1/mini/mini-mapa-reportagens-v8.js';document.body.appendChild(m);
 if(location.hash.length>1){var a=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(a)a.scrollIntoView()}}
function vai(){
 if(document.getElementById('was-exploracao-espacial')){mapa();return}
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/reportagens/exploracao-espacial/corpo-'+V+'-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(document.getElementById('was-exploracao-espacial'))return;h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));mapa()}).catch(function(){
  if(!vai.n){vai.n=1;setTimeout(vai,1500)}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
