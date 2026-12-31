/* Relatos 1.0.5 (31/12/2026): os dois relatos no texto 1.0.4; o do Silvio Martins ganhou, no Veja também, o link para o do Aconcágua. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/(?:world|mundo-was)\/(first-hand|[a-z0-9-]+)\/?$/);if(!m)return;
var s=document.currentScript,W='https://was-mapa-dados.albertoandrich.workers.dev',B=(s&&s.src||'').split('/v1/')[0]||W,n=0;
var u=B+'/v1/series/relatos/'+(m[2]==='first-hand'?'entrada':m[2])+'-1.0.4-'+(m[1]||'pt')+'.html',indo=0;
function outra(){if(n++<12)setTimeout(vai,n<4?300:1200)}
function vai(){if(indo||document.getElementById('was-relatos'))return;var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return outra();indo=1;
 fetch(u).then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){indo=0;if(!document.getElementById('was-relatos'))h.insertAdjacentHTML('afterend',t);outra()}).catch(function(){indo=0;outra()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
addEventListener('load',vai);
})();
