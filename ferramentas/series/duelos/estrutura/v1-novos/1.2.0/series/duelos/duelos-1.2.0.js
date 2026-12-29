/* Duelo de ideias 1.2.0. O texto mora no Worker. No domínio oficial, worker/corpos.js já o põe no código da página, e este script só cuida do mapa e dos filtros da entrada.
   Onde o Worker não está na frente (espelho do Webflow), ele busca o texto e o põe logo depois do cabeçalho.
   Mapa: a figura já vem com os pontos (data-mm). O mini-mapa da WAS só é baixado quando ela chega a 1.200 px da tela, e sempre depois do texto.
   Gerado por ferramentas/series/duelos/estrutura/montar.py. Nunca editar: versão nova. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/duel-of-ideas(?:\/([a-z0-9-]+))?\/?$/);if(!m)return;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',n=0;
function falhou(f){
 var l=m[1]||'pt',t={pt:['O mapa interativo não abriu neste aparelho.','Explore o Mapa da aventura'],en:['The interactive map did not open on this device.','Explore the Adventure Map'],es:['El mapa interactivo no se abrió en este dispositivo.','Explore el Mapa de la aventura'],fr:['La carte interactive ne s\u2019est pas ouverte sur cet appareil.','Explorez la Carte de l\u2019aventure']}[l];
 f.classList.remove('wmm-espera');var c=document.createElement('div');c.className='wmm-nao';
 c.innerHTML='<p>'+t[0]+'</p><a href="'+(m[1]?'/'+l:'')+'/world/adventure-map">'+t[1]+'</a>';f.insertBefore(c,f.firstChild)}
function mapa(){
 var f=document.querySelector('#was-duelos figure.ds-fig-map');if(!f||mapa.n)return;mapa.n=1;
 function vem(){var c=document.createElement('script');c.src=B+'/v1/mini/mini-mapa-reportagens-v8.js';c.onerror=function(){falhou(f)};document.body.appendChild(c)}
 if(!('IntersectionObserver' in window))return vem();
 var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();vem()}},{rootMargin:'1200px 0px'});o.observe(f)}
// filtros da entrada: tudo no próprio aparelho, sem pedir nada à rede. O estado fica no # do endereço, para o botão voltar do navegador trazer a mesma lista
function filtra(){
 var f=document.getElementById('du-filtro');if(!f||f.n)return;f.n=1;
 var sem=function(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()},T=JSON.parse(f.dataset.t),q=f.querySelector('input'),S=[].slice.call(f.querySelectorAll('select')),d=f.querySelector('details'),o=f.querySelector('output'),b=f.querySelector('button');
 var C=[].slice.call(document.querySelectorAll('#casos .ds-card')).map(function(c){return {c:c,t:' '+sem(c.textContent)+' '+(c.dataset.b||'')+' '}});
 function lista(guarda){
  var p=sem(q.value).split(' ').filter(Boolean),n=0,h=[];
  C.forEach(function(x){var ok=p.every(function(w){return x.t.indexOf(' '+w)>-1})&&S.every(function(s){return !s.value||(' '+x.c.dataset[s.dataset.k]+' ').indexOf(' '+s.value+' ')>-1});x.c.hidden=!ok;n+=ok});
  o.textContent=n?n===1?T.conta1:T.conta.replace('#',n):T.nada;
  if(q.value.trim())h.push('q='+encodeURIComponent(q.value.trim()));S.forEach(function(s){if(s.value)h.push(s.dataset.k+'='+s.value)});b.hidden=!h.length;
  if(guarda)try{history.replaceState(history.state,'',h.length?'#'+h.join('&'):location.pathname+location.search)}catch(e){}}
 location.hash.slice(1).split('&').forEach(function(x){var k=x.split('='),v;try{v=decodeURIComponent(k[1]||'')}catch(e){return}if(k[0]==='q')q.value=v;S.forEach(function(s){if(s.dataset.k===k[0]&&[].some.call(s.options,function(i){return i.value===v}))s.value=v})});
 var m=window.matchMedia('(min-width:861px)'),abre=function(){d.open=m.matches||S.some(function(s){return s.value})};abre();m.addEventListener&&m.addEventListener('change',abre);
 q.addEventListener('input',function(){lista(1)});f.addEventListener('change',function(){lista(1)});f.addEventListener('submit',function(e){e.preventDefault();q.blur()});
 b.addEventListener('click',function(){q.value='';S.forEach(function(s){s.value=''});lista(1);q.focus()});
 f.hidden=false;lista()}
function pronto(){mapa();filtra()}
function vai(){
 if(document.getElementById('was-duelos'))return pronto();
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/series/duelos/'+(m[2]||'entrada')+'-1.2.0-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-duelos'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));pronto()}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
