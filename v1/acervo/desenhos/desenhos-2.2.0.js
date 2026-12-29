/* WAS · Acervo > Desenhos e ilustrações 2.2.0 · 28/12/2026. Índice por época, busca, seis filtros e zoom. O texto todo já vem no HTML; sem este script a página continua inteira. A roda do mouse não mexe no zoom (pedido do Alberto, 28/12) */
function monta(){
var R=document.querySelector('.di');if(!R||R.classList.contains('di-js'))return;R.classList.add('di-js');
function qa(s){return[].slice.call(R.querySelectorAll(s))}
var T=JSON.parse(R.getAttribute('data-t')),S=qa('.di-ep'),B=qa('.di-gr button'),X=qa('.di-ix li'),K=['e','r','t','c','p','a'],AT={e:'data-e',r:'data-r',t:'data-m',c:'data-c',p:'data-p',a:'data-a'},F={e:'',r:'',t:'',c:'',p:'',a:''},Q='',QT=[];
/* cada obra: v = valores por filtro, x = texto para a busca (feito só na primeira busca) */
var C=qa('.di-c').map(function(c){var v={};K.forEach(function(k){v[k]=(c.getAttribute(AT[k])||'').split(' ')});return{c:c,v:v,x:null}});
var ct=R.querySelector('.di-ct span'),lp=R.querySelector('.di-ct button'),cx=R.querySelector('#di-q'),fb=R.querySelector('.di-ab-f'),pn=R.querySelector('.di-pn');
var N={},Y=qa('.di-sl select').map(function(s){var k=s.getAttribute('data-k');return{s:s,k:k,o:[].slice.call(s.options).map(function(o){var n=o.text.replace(/ \(\d+\)$/,'');N[k+o.value]=n;return{v:o.value,n:n}})}});
B.forEach(function(b){N[b.getAttribute('data-k')+b.getAttribute('data-v')]=b.textContent});
function limpo(s){s=s.toLowerCase();if(s.normalize)s=s.normalize('NFD').replace(/[\u0300-\u036f]/g,'');return s.replace(/ı/g,'i').replace(/ø/g,'o').replace(/œ/g,'oe').replace(/æ/g,'ae').replace(/ß/g,'ss').replace(/[ðđ]/g,'d').replace(/þ/g,'th').replace(/['’ʻ`´]/g,' ').replace(/[^a-z0-9]+/g,' ').trim()}
function texto(o){if(o.x===null){var p=[o.c.querySelector('img')?o.c.querySelector('img').alt:''];[].forEach.call(o.c.querySelectorAll('.di-tx>p,.di-tx>h3'),function(n){if(!n.classList.contains('di-cr'))p.push(n.textContent)});K.forEach(function(k){o.v[k].forEach(function(v){if(v&&v!=='anonimo')p.push(N[k+v]||'')})});o.x=' '+limpo(p.join(' '))}return o.x}
/* todas as palavras têm de aparecer, no começo de alguma palavra do texto */
function acha(o){return!QT.length||QT.every(function(w){return texto(o).indexOf(' '+w)>-1})}
function ok(o,menos){return K.every(function(k){return k===menos||!F[k]||o.v[k].indexOf(F[k])>-1})}
function vis(){return C.filter(function(o){return!o.c.hidden&&!o.c.querySelector('.di-sem')}).map(function(o){return o.c})}
function algum(){return Q||K.some(function(k){return F[k]})}
function aplica(gravar){
QT=limpo(Q).split(' ').filter(Boolean);
var n=0,m=C.filter(acha),h={};K.forEach(function(k){h[k]={};m.forEach(function(o){if(ok(o,k))o.v[k].forEach(function(v){h[k][v]=(h[k][v]||0)+1})})});
var pe={};C.forEach(function(o){o.c.hidden=true});m.forEach(function(o){if(ok(o)){o.c.hidden=false;n++;pe[o.v.e[0]]=(pe[o.v.e[0]]||0)+1}});
S.forEach(function(s){s.hidden=!pe[s.id.slice(6)]});
X.forEach(function(l){var q=pe[l.getAttribute('data-e')]||0;l.hidden=!q;l.querySelector('b').textContent=q});
B.forEach(function(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');b.setAttribute('aria-pressed',F[k]===v?'true':'false');b.disabled=!!v&&F[k]!==v&&!h[k][v]});
Y.forEach(function(y){var f=document.createDocumentFragment();y.o.forEach(function(o){var q=h[y.k][o.v]||0;if(o.v&&!q&&F[y.k]!==o.v)return;var e=document.createElement('option');e.value=o.v;e.textContent=o.v?o.n+' ('+q+')':o.n;f.appendChild(e)});y.s.textContent='';y.s.appendChild(f);y.s.value=F[y.k];y.s.classList.toggle('on',!!F[y.k])});
var nf=K.filter(function(k){return F[k]}).length;fb.textContent=T.filtrar+(nf?' ('+nf+')':'');
var tx=n?(n===1?T.um:T.varios).replace('{n}',n):T.nenhuma;if(ct.textContent!==tx)ct.textContent=tx;lp.hidden=!algum();
if(gravar&&history.replaceState){var q=location.search.slice(1).split('&').filter(function(p){var k=p.split('=')[0];return k&&k!=='q'&&K.indexOf(k)<0}).concat(K.filter(function(k){return F[k]}).map(function(k){return k+'='+F[k]}));if(QT.length)q.push('q='+encodeURIComponent(Q.trim()));q=q.join('&');history.replaceState(history.state,'',location.pathname+(q?'?'+q:'')+(gravar===2?location.hash:''))}}
function zera(){K.forEach(function(k){F[k]=''});Q='';cx.value=''}
location.search.slice(1).split('&').forEach(function(p){var a=p.split('='),k=a[0],v=a.slice(1).join('=');if(k==='q'){try{Q=decodeURIComponent(v.replace(/\+/g,' ')).slice(0,60)}catch(e){}cx.value=Q}else if(K.indexOf(k)>-1&&Object.prototype.hasOwnProperty.call(N,k+v))F[k]=v});
R.addEventListener('click',function(ev){var b=ev.target.closest('.di-gr button');if(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');F[k]=F[k]===v?'':v;aplica(1);return}
if(ev.target===lp){zera();aplica(1);(fb.offsetParent?fb:cx).focus();return}
if(ev.target===fb){var ab=!pn.classList.contains('on');pn.classList.toggle('on',ab);fb.setAttribute('aria-expanded',ab?'true':'false');return}
if(ev.target.closest('.di-ok')){pn.classList.remove('on');fb.setAttribute('aria-expanded','false');fb.focus({preventScroll:true});R.querySelector('.di-ct').scrollIntoView({block:'center'});return}
var z=ev.target.closest('.di-im');if(z&&!z.classList.contains('di-sem'))abre(z)});
Y.forEach(function(y){y.s.addEventListener('change',function(){F[y.k]=y.s.value;aplica(1)})});
var rl=0;cx.addEventListener('input',function(){clearTimeout(rl);rl=setTimeout(function(){Q=cx.value;aplica(1)},180)});
cx.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();clearTimeout(rl);Q=cx.value;aplica(1);if(fb.offsetParent)cx.blur()}});
/* foto que ainda não chegou ao Worker: troca por um aviso curto */
function sem(img){var z=img.closest('.di-im');if(!z)return;z.classList.add('di-sem');z.disabled=true;z.textContent=T.sem}
C.forEach(function(o){var i=o.c.querySelector('img');if(i)i.addEventListener('error',function(){sem(i)})});
aplica(0);
/* endereço com #obra ou #epoca: se o filtro esconde o alvo, tira os filtros; rola de novo porque as alturas acima são estimadas */
function alvo(){if(!location.hash)return;var d;try{d=document.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(e){}if(!d||!R.contains(d)||!/di-c|di-ep/.test(d.className))return;if(d.hidden){zera();aplica(2)}var n=0;(function vai(){d.scrollIntoView();if(n++<4)requestAnimationFrame(vai)})()}
alvo();window.addEventListener('hashchange',alvo);
R.addEventListener('click',function(ev){var a=ev.target.closest('.di-ix a');if(a&&a.hash===location.hash){ev.preventDefault();alvo()}});
/* zoom */
var W=document.createElement('div');W.className='di-v';W.setAttribute('role','dialog');W.setAttribute('aria-modal','true');W.setAttribute('aria-label',T.zoom);
function bt(a,l,s,c){return'<button type="button" data-a="'+a+'" aria-label="'+l.replace(/"/g,'&quot;')+'"'+(c?' class="'+c+'"':'')+'>'+s+'</button>'}
W.innerHTML='<div class="di-vs"><img alt=""></div><div class="di-vb">'+bt('o',T.menos,'−')+bt('i',T.mais,'+')+bt('f',T.ajusta,'⤢')+bt('x',T.fecha,'✕')+'</div>'+bt('p',T.ant,'‹','di-va p')+bt('n',T.prox,'›','di-va n')+'<p class="di-vc" aria-live="polite"><b></b><span></span></p>';
document.body.appendChild(W);
var V=W.querySelector('.di-vs'),I=V.querySelector('img'),L=[],ix=0,s=1,x=0,y=0,fs=1,w=1,h=1,last=null,pts={},pd=0,de=null;
function ap(){if(s>fs*1.001){var m=80;x=Math.max(m-w*s,Math.min(V.clientWidth-m,x));y=Math.max(m-h*s,Math.min(V.clientHeight-m,y))}I.style.transform='translate('+x+'px,'+y+'px) scale('+s+')'}
function fit(){var cw=V.clientWidth,ch=V.clientHeight-80;fs=Math.min((cw-24)/w,(ch-70)/h);s=fs;x=(cw-w*s)/2;y=62+(ch-62-h*s)/2;ap()}
function zm(f,cx,cy){var n=Math.max(fs,Math.min(s*f,Math.max(fs*10,3)));if(n<=fs*1.001){fit();return}x=cx-(cx-x)*n/s;y=cy-(cy-y)*n/s;s=n;ap()}
function mostra(i){ix=(i+L.length)%L.length;var c=L[ix],m=c.querySelector('.di-im'),g=m.querySelector('img');w=+g.getAttribute('width');h=+g.getAttribute('height');I.width=w;I.height=h;I.src=g.getAttribute('src').replace(/-800\.webp$/,'-1600.webp');I.alt=g.alt;W.querySelector('.di-vc b').textContent=c.querySelector('h3').textContent;W.querySelector('.di-vc span').textContent=c.querySelector('.di-au').textContent+' · '+c.querySelector('.di-da').textContent;fit()}
function abre(z){L=vis();de=z;W.classList.add('on');document.documentElement.style.overflow='hidden';mostra(L.indexOf(z.closest('.di-c')));W.querySelector('[data-a=x]').focus()}
function fecha(){W.classList.remove('on');document.documentElement.style.overflow='';I.removeAttribute('src');if(de)de.focus()}
W.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var a=b.getAttribute('data-a'),cx=V.clientWidth/2,cy=V.clientHeight/2;if(a==='i')zm(1.5,cx,cy);else if(a==='o')zm(1/1.5,cx,cy);else if(a==='f')fit();else if(a==='x')fecha();else mostra(ix+(a==='n'?1:-1))});
V.addEventListener('wheel',function(ev){ev.preventDefault()},{passive:false}); /* 28/12, pedido do Alberto: a roda do mouse não mexe na imagem; o zoom é só pelos botões */
V.addEventListener('pointerdown',function(ev){V.setPointerCapture(ev.pointerId);pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};var k=Object.keys(pts);if(k.length===2)pd=Math.hypot(pts[k[0]].x-pts[k[1]].x,pts[k[0]].y-pts[k[1]].y);last={x:ev.clientX,y:ev.clientY};V.classList.add('dr')});
V.addEventListener('pointermove',function(ev){if(!pts[ev.pointerId])return;pts[ev.pointerId]={x:ev.clientX,y:ev.clientY};var k=Object.keys(pts);if(k.length===2){var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a.x-b.x,a.y-b.y);if(pd)zm(d/pd,(a.x+b.x)/2,(a.y+b.y)/2);pd=d;last=null;return}if(last&&s>fs*1.02){x+=ev.clientX-last.x;y+=ev.clientY-last.y;last={x:ev.clientX,y:ev.clientY};ap()}});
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
 fetch(B+'/v1/acervo/desenhos/corpo-2.2.0-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-desenhos'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));monta()}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
