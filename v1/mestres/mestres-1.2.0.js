/* WAS · Mestres 1.2.0 · 29/12/2026. Filtro por campo e por época, busca simples; endereço com #cosmologia, #antiga ou #galileu. O texto todo já vem no HTML, posto pelo porteiro; se não vier (espelho), este script busca o mesmo corpo. Sem script a lista aparece inteira. */
(function(){
'use strict';
if(window.__wasMestres)return;window.__wasMestres=1;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1],n=0;
function limpo(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’'-]/g,' ')}
function liga(el){
var R=el.querySelector('.mt');if(!R||R.classList.contains('mt-js'))return;R.classList.add('mt-js');
var arr=function(q){return [].slice.call(R.querySelectorAll(q))},b=arr('.mt-gr button'),ep=arr('.mt-ep,.mt-gp'),q=R.querySelector('#mt-q'),t=R.querySelector('.mt-ct'),lp=R.querySelector('.mt-lp'),f={campo:'',epoca:''},adia=0;
var c=arr('.mt-c').map(function(x){return{x:x,c:' '+x.getAttribute('data-c')+' ',e:x.closest('.mt-ep').getAttribute('data-e'),t:limpo([].map.call(x.querySelectorAll('h3,h4,.mt-dt,.mt-cp,.mt-tx,.mt-im,.mt-lk'),function(y){return y.textContent}).join(' '))}});
function tem(g,v){return b.some(function(x){return x.getAttribute('data-g')===g&&x.getAttribute('data-v')===v})}
function pinta(){
var ps=limpo(q.value).split(/\s+/).filter(Boolean),k=0;
c.forEach(function(o){var ok=(!f.campo||o.c.indexOf(' '+f.campo+' ')>-1)&&(!f.epoca||o.e===f.epoca)&&ps.every(function(p){return o.t.indexOf(p)>-1});o.x.hidden=!ok;if(ok)k++});
ep.forEach(function(x){x.hidden=!x.querySelector('.mt-c:not([hidden])')});
b.forEach(function(x){var a=x.getAttribute('data-v')===f[x.getAttribute('data-g')],p=x.parentNode;x.setAttribute('aria-pressed',String(a));if(a&&p.scrollWidth>p.clientWidth)p.scrollLeft=Math.max(0,x.offsetLeft-p.offsetLeft-60)});
t.textContent=k?t.getAttribute(k===1?'data-um':'data-v').replace('{n}',k):t.getAttribute('data-z');
lp.hidden=!(f.campo||f.epoca||ps.length);
}
function grava(){try{var h=f.campo||f.epoca;history.replaceState(history.state,'',location.pathname+location.search+(h?'#'+h:''))}catch(e){}}
function doEndereco(){
var h='';try{h=decodeURIComponent(location.hash.slice(1))}catch(e){}
f.campo=h&&tem('campo',h)?h:'';f.epoca=h&&tem('epoca',h)?h:'';q.value='';pinta();
var x=h&&document.getElementById(h);if(x&&R.contains(x)&&x.classList.contains('mt-c'))x.scrollIntoView();
}
R.addEventListener('click',function(e){
var x=e.target.closest('.mt-gr button');
if(x){f[x.getAttribute('data-g')]=x.getAttribute('data-v');pinta();grava();return}
if(e.target.closest('.mt-lp')){f.campo=f.epoca='';q.value='';pinta();grava();q.focus()}
});
q.addEventListener('input',function(){clearTimeout(adia);adia=setTimeout(pinta,120)});
addEventListener('hashchange',doEndereco);doEndereco();
}
function vai(){
var el=document.getElementById('was-mestres');if(el){liga(el);return}
var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
fetch(B+'/v1/mestres/corpo-1.2.0-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
if(!document.getElementById('was-mestres'))h.insertAdjacentHTML('afterend',t);
liga(document.getElementById('was-mestres'));
}).catch(function(){if(!n){n=1;setTimeout(vai,1500)}});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
