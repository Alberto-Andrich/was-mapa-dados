/* legal 1.0.0 (31/12/2026): põe o texto da página legal no espelho. No domínio oficial o Worker já põe (worker/corpos.js). Fonte: ferramentas/legal-2026-12-31. Nunca editar: versão nova. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/(?:about|sobre-a-was)\/(privacy|terms|removal-request|children-and-families)\/?$/);if(!m)return;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',n=0,indo=0;
function outra(){if(n++<12)setTimeout(vai,n<4?300:1200)}
function vai(){if(indo||document.getElementById('was-legal'))return;var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return outra();indo=1;
 fetch(B+'/v1/legal/'+m[2]+'-1.0.0-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){indo=0;if(!document.getElementById('was-legal'))h.insertAdjacentHTML('afterend',t)}).catch(function(){indo=0;outra()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
