/* Reportagem "Conservar não é preservar" 1.0.0 (1/1/2027). O texto, as fotos e os infográficos moram no Worker; no Webflow fica uma linha.
   Põe o corpo da língua da página logo depois do cabeçalho e carrega o mini-mapa da WAS. Se o porteiro já tiver posto o corpo no código, só carrega o mapa.
   Gerado por ferramentas/reportagens/conservar-preservar-2027-01-01/montagem/montar.py. Nunca editar: versão nova. */
(function(){
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',V='1.0.0';
var l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1];
function mapa(){var m=document.createElement('script');m.src=B+'/v1/mini/mini-mapa-reportagens-v9.js';document.body.appendChild(m);
 if(location.hash.length>1){var a=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(a)a.scrollIntoView()}}
function vai(){
 if(document.getElementById('was-conservar-preservar')){mapa();return}
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/reportagens/conservar-preservar/corpo-'+V+'-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(document.getElementById('was-conservar-preservar'))return;h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));mapa()}).catch(function(){
  if(!vai.n){vai.n=1;setTimeout(vai,1500)}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
