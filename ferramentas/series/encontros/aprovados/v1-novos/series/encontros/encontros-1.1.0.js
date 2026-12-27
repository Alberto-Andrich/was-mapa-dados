/* Encontros 1.1.0. O texto mora no Worker. No domínio oficial, worker/corpos.js já o põe no código da página, e este script só cuida do mapa.
   Onde o Worker não está na frente (espelho do Webflow), ele busca o texto e o põe logo depois do cabeçalho.
   Mapa: a figura já vem com os pontos (data-mm). O mini-mapa da WAS só é baixado quando ela chega a 1.200 px da tela, e sempre depois do texto.
   Gerado por ferramentas/series/encontros/aprovados/molde/gera.py. Nunca editar: versão nova. */
(function(){
var m=location.pathname.match(/^(?:\/(en|es|fr))?\/encounters(?:\/([a-z0-9-]+))?\/?$/);if(!m)return;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',n=0;
function falhou(f){
 var l=m[1]||'pt',t={pt:['O mapa interativo não abriu neste aparelho.','Explore o Mapa da aventura'],en:['The interactive map did not open on this device.','Explore the Adventure Map'],es:['El mapa interactivo no se abrió en este dispositivo.','Explore el Mapa de la aventura'],fr:['La carte interactive ne s\u2019est pas ouverte sur cet appareil.','Explorez la Carte de l\u2019aventure']}[l];
 f.classList.remove('wmm-espera');var c=document.createElement('div');c.className='wmm-nao';
 c.innerHTML='<p>'+t[0]+'</p><a href="'+(m[1]?'/'+l:'')+'/world/adventure-map">'+t[1]+'</a>';f.insertBefore(c,f.firstChild)}
function mapa(){
 var f=document.querySelector('#was-encontros figure.ds-fig-map');if(!f||mapa.n)return;mapa.n=1;
 function vem(){var c=document.createElement('script');c.src=B+'/v1/mini/mini-mapa-reportagens-v8.js';c.onerror=function(){falhou(f)};document.body.appendChild(c)}
 if(!('IntersectionObserver' in window))return vem();
 var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();vem()}},{rootMargin:'1200px 0px'});o.observe(f)}
function vai(){
 if(document.getElementById('was-encontros'))return mapa();
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/series/encontros/'+(m[2]||'entrada')+'-1.1.0-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-encontros'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));mapa()}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
