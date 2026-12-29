/* WAS · Filmes, séries e vídeos 1.1.1 · 29/12/2026: = 1.1.0 lendo o corpo 1.1.1 (sem um vídeo quebrado; 2 endereços oficiais novos). 1.1.0 · 28/12/2026. Novo na 1.1.0: imagem no cartão; se a foto não carregar, volta o cartão colorido. Filtros, busca, contagem e player que só carrega no clique. O texto todo já vem no HTML; sem este script a página continua inteira, com os links. Baseado em desenhos-2.0.0.js. Nunca editar depois de publicar: fazer versão nova. */
(function(){
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',W='https://was-mapa-dados.albertoandrich.workers.dev',n=0,l=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1];
/* a Filmoteca histórica (filmoteca-*.js) entra no lugar dela, no fim, tenha chegado antes ou depois deste script */
function lugar(){var p=document.getElementById('was-filmoteca-lugar'),f=document.getElementById('filmoteca');if(!p)return true;if(f&&f.parentNode!==p)p.appendChild(f);return !!f}
function espera(){if(lugar()||!window.MutationObserver)return;var o=new MutationObserver(function(){if(lugar())o.disconnect()});o.observe(document.body,{childList:true,subtree:true});setTimeout(function(){o.disconnect()},20000)}
function monta(){
espera();
var R=document.querySelector('.fv');if(!R||R.classList.contains('fv-js'))return;R.classList.add('fv-js');
function qa(x){return[].slice.call(R.querySelectorAll(x))}
/* foto que falha: some o quadro e o crédito, fica o cartão colorido com o ícone */
function semFoto(m){var q=m.parentNode,c=q&&q.nextElementSibling;if(!q)return;q.classList.remove('fv-cf');q.removeChild(m);if(c&&c.className==='fv-cr')c.parentNode.removeChild(c)}
qa('.fv-ft').forEach(function(m){if(m.complete&&m.getAttribute('src')&&!m.naturalWidth&&m.currentSrc)semFoto(m);else m.addEventListener('error',function(){semFoto(m)})});
var T=JSON.parse(R.getAttribute('data-t')),S=qa('.fv-ep'),G=qa('.fv-gr button'),X=qa('.fv-ix li[data-s]'),K=['t','m','i','d','a','o','f'],F={},Q='',QT=[];K.forEach(function(k){F[k]=''});
var C=qa('.fv-c').map(function(c){var v={};K.forEach(function(k){v[k]=(c.getAttribute('data-'+k)||'').split(' ')});return{c:c,v:v,x:null}});
var ct=R.querySelector('.fv-ct span'),lp=R.querySelector('.fv-ct button'),cx=R.querySelector('#fv-q'),fb=R.querySelector('.fv-ab-f'),pn=R.querySelector('.fv-pn'),mf=R.querySelector('.fv-mf');
var N={},Y=qa('.fv-sl select').map(function(x){var k=x.getAttribute('data-k');return{s:x,k:k,o:[].slice.call(x.options).map(function(o){N[k+o.value]=o.text;return{v:o.value,n:o.text}})}});
G.forEach(function(b){N[b.getAttribute('data-k')+b.getAttribute('data-v')]=b.textContent});
function limpo(x){x=x.toLowerCase();if(x.normalize)x=x.normalize('NFD').replace(/[\u0300-\u036f]/g,'');return x.replace(/ı/g,'i').replace(/ø/g,'o').replace(/œ/g,'oe').replace(/æ/g,'ae').replace(/['’ʻ`´]/g,' ').replace(/[^a-z0-9]+/g,' ').trim()}
function texto(o){if(o.x===null){var p=[].map.call(o.c.querySelectorAll('h3,.fv-og i,.fv-le,dd,.fv-mc'),function(e){return e.textContent});['t','m'].forEach(function(k){o.v[k].forEach(function(v){if(v)p.push(N[k+v]||'')})});o.x=' '+limpo(p.join(' '))}return o.x}
function acha(o){return!QT.length||QT.every(function(w){return texto(o).indexOf(' '+w)>-1})}
function ok(o,menos){return K.every(function(k){return k===menos||!F[k]||o.v[k].indexOf(F[k])>-1})}
function algum(){return Q||K.some(function(k){return F[k]})}
function aplica(gravar){
QT=limpo(Q).split(' ').filter(Boolean);
var n=0,m=C.filter(acha),h={},pe={};K.forEach(function(k){h[k]={};m.forEach(function(o){if(ok(o,k))o.v[k].forEach(function(v){h[k][v]=(h[k][v]||0)+1})})});
C.forEach(function(o){o.c.hidden=true});m.forEach(function(o){if(ok(o)){o.c.hidden=false;n++;pe[o.v.t[0]]=(pe[o.v.t[0]]||0)+1}});
C.forEach(function(o){if(o.c.hidden&&o.c.classList.contains('fv-on'))para(o.c)});
S.forEach(function(x){x.hidden=!pe[x.id.slice(5)]});
X.forEach(function(x){var q=pe[x.getAttribute('data-s')]||0;x.hidden=!q;x.querySelector('b').textContent=q});
G.forEach(function(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');b.setAttribute('aria-pressed',F[k]===v?'true':'false');b.disabled=!!v&&F[k]!==v&&!h[k][v]});
Y.forEach(function(y){var f=document.createDocumentFragment();y.o.forEach(function(o){var q=h[y.k][o.v]||0;if(o.v&&!q&&F[y.k]!==o.v)return;var e=document.createElement('option');e.value=o.v;e.textContent=o.v?o.n+' ('+q+')':o.n;f.appendChild(e)});y.s.textContent='';y.s.appendChild(f);y.s.value=F[y.k];y.s.classList.toggle('on',!!F[y.k]);if(F[y.k]&&!gravar)mf.open=true});
var nf=K.filter(function(k){return F[k]}).length;fb.textContent=T.filtrar+(nf?' ('+nf+')':'');
var tx=n?(n===1?T.um:T.varios).replace('{n}',n):T.nenhuma;if(ct.textContent!==tx)ct.textContent=tx;lp.hidden=!algum();
if(gravar&&history.replaceState){var q=location.search.slice(1).split('&').filter(function(p){var k=p.split('=')[0];return k&&k!=='q'&&K.indexOf(k)<0}).concat(K.filter(function(k){return F[k]}).map(function(k){return k+'='+F[k]}));if(QT.length)q.push('q='+encodeURIComponent(Q.trim()));q=q.join('&');history.replaceState(history.state,'',location.pathname+(q?'?'+q:'')+(gravar===2?location.hash:''))}}
function zera(){K.forEach(function(k){F[k]=''});Q='';cx.value=''}
/* player: nada é pedido ao site de origem antes do clique */
function para(c){var p=c.querySelector('.fv-pl');if(p)p.parentNode.removeChild(p);c.classList.remove('fv-on');var b=c.querySelector('.fv-aq');if(b)b.firstChild.nodeValue=T.aqui}
function toca(b){var c=b.closest('.fv-c');if(c.classList.contains('fv-on')){para(c);return}
C.forEach(function(o){if(o.c.classList.contains('fv-on'))para(o.c)});
var u=b.getAttribute('data-src'),p=document.createElement('div'),v,q=document.createElement('p'),nome=c.querySelector('h3').textContent;p.className='fv-pl';
if(/\.(mp4|m4v)$/.test(u)){v=document.createElement('video');v.controls=true;v.autoplay=true;v.setAttribute('playsinline','');v.setAttribute('aria-label',nome);v.addEventListener('error',function(){q.textContent=T.naotoca});v.src=u}
else{v=document.createElement('iframe');v.title=nome;v.allow='fullscreen';v.setAttribute('allowfullscreen','');v.src=u}
q.textContent=T.credito+(l==='fr'?' : ':': ')+b.getAttribute('data-cr');p.appendChild(v);p.appendChild(q);c.insertBefore(p,c.firstChild);c.classList.add('fv-on');b.firstChild.nodeValue=T.fechar;c.scrollIntoView({block:'nearest'})}
location.search.slice(1).split('&').forEach(function(p){var a=p.split('='),k=a[0],v=a.slice(1).join('=');if(k==='q'){try{Q=decodeURIComponent(v.replace(/\+/g,' ')).slice(0,60)}catch(e){}cx.value=Q}else if(K.indexOf(k)>-1&&Object.prototype.hasOwnProperty.call(N,k+v))F[k]=v});
R.addEventListener('click',function(ev){var b=ev.target.closest('.fv-gr button');if(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');F[k]=F[k]===v?'':v;aplica(1);return}
if((b=ev.target.closest('.fv-aq'))){toca(b);return}
if(ev.target===lp){zera();aplica(1);(fb.offsetParent?fb:cx).focus();return}
if(ev.target===fb){var ab=!pn.classList.contains('on');pn.classList.toggle('on',ab);fb.setAttribute('aria-expanded',ab?'true':'false');return}
if(ev.target.closest('.fv-ok')){pn.classList.remove('on');fb.setAttribute('aria-expanded','false');fb.focus({preventScroll:true});R.querySelector('.fv-ct').scrollIntoView({block:'center'});return}
var a=ev.target.closest('.fv-ix a,.fv-pc a');if(a&&a.hash===location.hash){ev.preventDefault();alvo()}});
Y.forEach(function(y){y.s.addEventListener('change',function(){F[y.k]=y.s.value;aplica(1)})});
var rl=0;cx.addEventListener('input',function(){clearTimeout(rl);rl=setTimeout(function(){Q=cx.value;aplica(1)},180)});
cx.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();clearTimeout(rl);Q=cx.value;aplica(1);if(fb.offsetParent)cx.blur()}});
aplica(0);
/* #título ou #seção: se o filtro esconde o alvo, tira os filtros; rola de novo porque as alturas acima são estimadas */
function alvo(){if(!location.hash)return;var d;try{d=document.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(e){}if(!d||!R.contains(d)||!/fv-c|fv-ep/.test(d.className))return;if(d.hidden){zera();aplica(2)}var n=0;(function vai(){d.scrollIntoView();if(n++<6)requestAnimationFrame(vai)})()}
alvo();window.addEventListener('hashchange',alvo);
}
/* No domínio oficial, worker/corpos.js já põe o texto no código da página. No espelho do Webflow, este script o busca. */
function vai(){
 if(document.getElementById('was-filmes'))return monta();
 var h=document.querySelector('header.pg-avex-section,.pg-avex-section')||document.getElementById('inicio');if(!h)return;
 fetch(B+'/v1/filmes/catalogo/corpo-1.1.1-'+l+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
  if(!document.getElementById('was-filmes'))h.insertAdjacentHTML('afterend',B===W?t:t.split(W).join(B));monta()}).catch(function(){if(!n++)setTimeout(vai,1500)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
