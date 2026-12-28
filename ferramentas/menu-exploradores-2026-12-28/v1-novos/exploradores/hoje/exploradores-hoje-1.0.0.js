/* WAS · Exploradores de hoje 1.0.0 · 28/12/2026. Filtro por área; endereço com #montanhas, #polos... O texto todo já vem no HTML, posto pelo porteiro; se não vier (espelho), este script busca o mesmo corpo. Sem script a lista aparece inteira. */
(function(){
'use strict';
if(window.__wasExplHoje)return;window.__wasExplHoje=1;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1],n=0;
function liga(el){
var R=el.querySelector('.eh');if(!R||R.classList.contains('eh-js'))return;R.classList.add('eh-js');
var b=[].slice.call(R.querySelectorAll('.eh-gr button')),c=[].slice.call(R.querySelectorAll('.eh-c')),t=R.querySelector('.eh-ct');
function pinta(v,grava){
if(!b.some(function(x){return x.getAttribute('data-v')===v}))v='';
var q=0;c.forEach(function(x){var ok=!v||(' '+x.getAttribute('data-a')+' ').indexOf(' '+v+' ')>-1;x.hidden=!ok;if(ok)q++});
b.forEach(function(x){var a=x.getAttribute('data-v')===v;x.setAttribute('aria-pressed',String(a));if(a&&x.parentNode.scrollWidth>x.parentNode.clientWidth)x.parentNode.scrollLeft=Math.max(0,x.offsetLeft-x.parentNode.offsetLeft-60)});
t.textContent=t.getAttribute(q===1?'data-um':'data-v').replace('{n}',q);
if(grava)try{history.replaceState(history.state,'',location.pathname+location.search+(v?'#'+v:''))}catch(e){}
}
function doEndereco(){pinta(location.hash.slice(1),false)}
R.addEventListener('click',function(e){var x=e.target.closest('.eh-gr button');if(x)pinta(x.getAttribute('data-v'),true)});
addEventListener('hashchange',doEndereco);doEndereco();
}
function vai(){
var el=document.getElementById('was-exploradores-hoje');if(el){liga(el);return}
var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
fetch(B+'/v1/exploradores/hoje/corpo-1.0.0-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
if(!document.getElementById('was-exploradores-hoje'))h.insertAdjacentHTML('afterend',t);
liga(document.getElementById('was-exploradores-hoje'));
}).catch(function(){if(!n){n=1;setTimeout(vai,1500)}});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
