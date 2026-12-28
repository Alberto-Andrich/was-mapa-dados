/* WAS · Acervo > Desenhos e ilustrações 1.0.0 · 28/12/2026. Filtros (época, região, tema) e zoom. O texto todo já vem no HTML; sem este script a página continua inteira. Zoom no molde de v1/acervo/mapas-pagina-1.0.0.js */
function monta(){
var R=document.querySelector('.di');if(!R||R.classList.contains('di-js'))return;R.classList.add('di-js');
var T=JSON.parse(R.getAttribute('data-t')),C=[].slice.call(R.querySelectorAll('.di-c')),S=[].slice.call(R.querySelectorAll('.di-ep')),B=[].slice.call(R.querySelectorAll('.di-gr button')),F={e:'',r:'',t:''};
var ct=R.querySelector('.di-ct span'),lp=R.querySelector('.di-ct button');
function ok(c,f){return(!f.e||c.getAttribute('data-e')===f.e)&&(!f.r||c.getAttribute('data-r')===f.r)&&(!f.t||c.getAttribute('data-m')===f.t)}
function vis(){return C.filter(function(c){return!c.hidden&&!c.querySelector('.di-sem')})}
function aplica(gravar){
var n=0;C.forEach(function(c){c.hidden=!ok(c,F);if(!c.hidden)n++});
S.forEach(function(s){s.hidden=!s.querySelector('.di-c:not([hidden])')});
B.forEach(function(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v'),f={e:F.e,r:F.r,t:F.t};f[k]=v;b.setAttribute('aria-pressed',F[k]===v?'true':'false');b.disabled=!!v&&F[k]!==v&&!C.some(function(c){return ok(c,f)})});
ct.textContent=(n===1?T.um:T.varios).replace('{n}',n);lp.hidden=!(F.e||F.r||F.t);
if(gravar&&history.replaceState){var q=['e','r','t'].filter(function(k){return F[k]}).map(function(k){return k+'='+F[k]}).join('&');history.replaceState(null,'',location.pathname+(q?'?'+q:'')+(gravar===2?location.hash:''))}}
location.search.slice(1).split('&').forEach(function(p){var a=p.split('=');if(F.hasOwnProperty(a[0])&&B.some(function(b){return b.getAttribute('data-k')===a[0]&&b.getAttribute('data-v')===a[1]}))F[a[0]]=a[1]});
R.addEventListener('click',function(ev){var b=ev.target.closest('.di-gr button');if(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');F[k]=F[k]===v?'':v;aplica(1);return}
if(ev.target===lp){F={e:'',r:'',t:''};aplica(1);var t=R.querySelector('.di-gr button');if(t)t.focus();return}
var z=ev.target.closest('.di-im');if(z&&!z.classList.contains('di-sem'))abre(z)});
/* foto que ainda não chegou ao Worker: troca por um aviso curto */
function sem(img){var z=img.closest('.di-im');if(!z)return;z.classList.add('di-sem');z.disabled=true;z.textContent=T.sem}
C.forEach(function(c){var i=c.querySelector('img');if(!i)return;if(i.complete&&i.getAttribute('src')&&!i.naturalWidth&&i.loading!=='lazy')sem(i);else i.addEventListener('error',function(){sem(i)})});
aplica(0);
function alvo(){if(!location.hash)return;var d;try{d=document.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(e){}if(d&&d.classList.contains('di-c')&&d.hidden){F={e:'',r:'',t:''};aplica(2);d.scrollIntoView()}}
alvo();window.addEventListener('hashchange',alvo);
/* zoom */
var W=document.createElement('div');W.className='di-v';W.setAttribute('role','dialog');W.setAttribute('aria-modal','true');W.setAttribute('aria-label',T.zoom);
function bt(a,l,s,c){return'<button type="button" data-a="'+a+'" aria-label="'+l.replace(/"/g,'&quot;')+'"'+(c?' class="'+c+'"':'')+'>'+s+'</button>'}
W.innerHTML='<div class="di-vs"><img alt=""></div><div class="di-vb">'+bt('o',T.menos,'−')+bt('i',T.mais,'+')+bt('f',T.ajusta,'⤢')+bt('x',T.fecha,'✕')+'</div>'+bt('p',T.ant,'‹','di-va p')+bt('n',T.prox,'›','di-va n')+'<p class="di-vc" aria-live="polite"><b></b><span></span></p>';
document.body.appendChild(W);
var V=W.querySelector('.di-vs'),I=V.querySelector('img'),L=[],ix=0,s=1,x=0,y=0,fs=1,w=1,h=1,last=null,pts={},pd=0,de=null;
function ap(){I.style.transform='translate('+x+'px,'+y+'px) scale('+s+')'}
function fit(){var cw=V.clientWidth,ch=V.clientHeight-80;fs=Math.min((cw-24)/w,(ch-70)/h);s=fs;x=(cw-w*s)/2;y=62+(ch-62-h*s)/2;ap()}
function zm(f,cx,cy){var n=Math.max(fs*.8,Math.min(s*f,Math.max(fs*10,3)));x=cx-(cx-x)*n/s;y=cy-(cy-y)*n/s;s=n;ap()}
function mostra(i){ix=(i+L.length)%L.length;var c=L[ix],m=c.querySelector('.di-im'),g=m.querySelector('img');w=+g.getAttribute('width');h=+g.getAttribute('height');I.width=w;I.height=h;I.src=m.getAttribute('data-g');I.alt=g.alt;W.querySelector('.di-vc b').textContent=c.querySelector('h3').textContent;W.querySelector('.di-vc span').textContent=c.querySelector('.di-au').textContent+' · '+c.querySelector('.di-da').textContent;fit()}
function abre(z){L=vis();de=z;W.classList.add('on');document.documentElement.style.overflow='hidden';mostra(L.indexOf(z.closest('.di-c')));W.querySelector('[data-a=x]').focus()}
function fecha(){W.classList.remove('on');document.documentElement.style.overflow='';I.removeAttribute('src');if(de)de.focus()}
W.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var a=b.getAttribute('data-a'),cx=V.clientWidth/2,cy=V.clientHeight/2;if(a==='i')zm(1.5,cx,cy);else if(a==='o')zm(1/1.5,cx,cy);else if(a==='f')fit();else if(a==='x')fecha();else mostra(ix+(a==='n'?1:-1))});
V.addEventListener('wheel',function(ev){ev.preventDefault();zm(ev.deltaY<0?1.15:1/1.15,ev.clientX,ev.clientY)},{passive:false});
V.addEventListener('dblclick',function(ev){if(s>fs*1.3)fit();else zm(2.5,ev.clientX,ev.clientY)});
V.addEventListener('pointerdown',function(ev){V.setPointerCapture(ev.pointerId);pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};var k=Object.keys(pts);if(k.length===2)pd=Math.hypot(pts[k[0]].x-pts[k[1]].x,pts[k[0]].y-pts[k[1]].y);last={x:ev.clientX,y:ev.clientY};V.classList.add('dr')});
V.addEventListener('pointermove',function(ev){if(!pts[ev.pointerId])return;pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};var k=Object.keys(pts);if(k.length===2){var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a.x-b.x,a.y-b.y);if(pd)zm(d/pd,(a.x+b.x)/2,(a.y+b.y)/2);pd=d;last=null;return}if(last){x+=ev.clientX-last.x;y+=ev.clientY-last.y;last={x:ev.clientX,y:ev.clientY};ap()}});
function solta(ev){delete pts[ev.pointerId];pd=0;var k=Object.keys(pts);last=k.length?{x:pts[k[0]].x,y:pts[k[0]].y}:null;if(!last)V.classList.remove('dr')}
V.addEventListener('pointerup',solta);V.addEventListener('pointercancel',solta);
document.addEventListener('keydown',function(ev){if(!W.classList.contains('on'))return;var k=ev.key;if(k==='Escape')fecha();else if(k==='ArrowRight')mostra(ix+1);else if(k==='ArrowLeft')mostra(ix-1);else if(k==='+'||k==='=')zm(1.5,V.clientWidth/2,V.clientHeight/2);else if(k==='-')zm(1/1.5,V.clientWidth/2,V.clientHeight/2);else if(k==='Tab'){var q=[].filter.call(W.querySelectorAll('button'),function(b){return b.offsetParent!==null}),i=q.indexOf(document.activeElement);if(ev.shiftKey&&i<=0){ev.preventDefault();q[q.length-1].focus()}else if(!ev.shiftKey&&i===q.length-1){ev.preventDefault();q[0].focus()}}});
window.addEventListener('resize',function(){if(W.classList.contains('on'))fit()});
}
/* No domínio oficial, worker/corpos.js já põe o texto no código da página. No espelho do Webflow, este script o busca. */
(function(){
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',n=0,l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1];
function vai(){
 if(document.getElementById('was-desenhos'))return monta();
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return;
 fetch(B+'/v1/acervo/desenhos/corpo-1.0.0-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-desenhos'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));monta()}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
