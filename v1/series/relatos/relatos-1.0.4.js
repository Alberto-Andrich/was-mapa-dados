/* Relatos 1.0.4 (30/12/2026): o texto do Aconcágua é o 1.0.4; os outros seguem no 1.0.3. Da 1.0.3: aceita também /mundo-was/ (endereço do espelho em português) e tenta de novo (até 12 vezes) se o cabeçalho ou o texto ainda não estiverem prontos. No domínio oficial o Worker já põe o texto. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/(?:world|mundo-was)\/(first-hand|[a-z0-9-]+)\/?$/);if(!m)return;
var s=document.currentScript,W='https://was-mapa-dados.albertoandrich.workers.dev',B=(s&&s.src||'').split('/v1/')[0]||W,n=0;
var u=B+'/v1/series/relatos/'+(m[2]==='first-hand'?'entrada':m[2])+(m[2]==='hanging-over-aconcagua'?'-1.0.4-':'-1.0.3-')+(m[1]||'pt')+'.html',indo=0;
function outra(){if(n++<12)setTimeout(vai,n<4?300:1200)}
function vai(){if(indo||document.getElementById('was-relatos'))return;var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return outra();indo=1;
 fetch(u).then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){indo=0;if(!document.getElementById('was-relatos'))h.insertAdjacentHTML('afterend',t);outra()}).catch(function(){indo=0;outra()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
addEventListener('load',vai);
})();
