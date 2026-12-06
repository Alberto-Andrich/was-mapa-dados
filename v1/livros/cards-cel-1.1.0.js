/* WAS cards de livros no celular 1.1.0 (06/12/2026): carrega o CSS do layout com capa ao lado e, no celular, mostra só o crédito da capa (o das fotos laterais fica num <span class="was-crf"> escondido abaixo de 768 px; no computador aparece tudo). */
(function(){
var l=document.createElement('link');l.rel='stylesheet';l.href='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/cards-cel-1.0.0.css';document.head.appendChild(l);
var st=document.createElement('style');st.textContent='@media (max-width:767px){.was-crf{display:none}}';document.head.appendChild(st);
var CAPA=/^(Capa|Cover|Portada|Couverture)/i,JUNTO=/^((?:Capa|Cover|Portada|Couverture))(\s+(?:e|and|y|et)\s+(?:fotos|photos))(?=\s*:)/i,FOTOS=/[.;]\s+(?:Fotos?|Photos?)\s*:/i;
function trata(el){if(el.getAttribute('data-crf'))return;el.setAttribute('data-crf','1');if(el.children.length)return;var t=el.textContent;if(!CAPA.test(t.trim()))return;
var m=t.match(JUNTO);if(m){el.textContent='';el.appendChild(document.createTextNode(m[1]));var a=document.createElement('span');a.className='was-crf';a.textContent=m[2];el.appendChild(a);el.appendChild(document.createTextNode(t.slice(m[0].length)));return}
var i=t.search(FOTOS);if(i<0)return;var b=document.createElement('span');b.className='was-crf';b.textContent=t.slice(i+1);el.textContent=t.slice(0,i+1);el.appendChild(b)}
function roda(){document.querySelectorAll('[data-bib=cred]').forEach(trata)}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',roda);else roda();
[1500,4000,8000].forEach(function(ms){setTimeout(roda,ms)});
})();
