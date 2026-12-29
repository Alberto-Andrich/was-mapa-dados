/* Reportagem "Dos primeiros elementos às estrelas" 1.1.0 (28/12/2026). O texto, as fotos e os infográficos moram no Worker; no Webflow fica uma linha.
   Põe o corpo da língua da página logo depois do cabeçalho e carrega o mini-mapa da WAS. Se o porteiro já tiver posto o corpo no código, só carrega o mapa.
   Gerado por ferramentas/reportagens/primeiros-elementos-2026-12-28/montagem/montar.py. Nunca editar: versão nova. */
(function(){
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',V='1.1.0';
var l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1];
function mapa(){var m=document.createElement('script');m.src=B+'/v1/mini/mini-mapa-reportagens-v8.js';document.body.appendChild(m);
 if(location.hash.length>1){var a=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(a)a.scrollIntoView()}}
function vai(){
 if(document.getElementById('was-primeiros-elementos')){mapa();return}
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/reportagens/primeiros-elementos/corpo-'+V+'-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(document.getElementById('was-primeiros-elementos'))return;h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));mapa()}).catch(function(){
  if(!vai.n){vai.n=1;setTimeout(vai,1500)}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
