/* ---------- O Tribunal da História (1.3.0): 3 casos com foto, 6 só de texto e a ligação para todos ----------
   A lista vem da própria página de entrada (/court-of-history, do mais novo para o mais velho): caso novo entra sozinho.
   Se a página não responder, valem os 6 casos do series-home-*.json; se nem ele, a faixa some. */
var TRIB=@TRIB@,
TV=['Ver todos os casos','See all the cases','Ver todos los casos','Voir toutes les affaires'],
/* corte da foto de cada caso, igual ao da página de entrada; sem linha aqui, fica no centro */
TP={'where-was-columbus-born':'50% 12%','bonatti-k2-1954-oxygen':'50% 0%','did-cabral-reach-brazil-by-chance':'50% 26%','scott-south-pole-error-or-bad-luck':'50% 30%','darwin-or-wallace-evolution':'50% 28%','did-bartolomeu-de-gusmao-fly-1709':'50% 15%','piri-reis-map-antarctica':'50% 90%','did-maestri-climb-cerro-torre-1959':'50% 8%'},
TB={empate:/^(empate|a tie|tie|égalité)/i,pende:/^(pende|tips|se inclina|penche)/i,todos:/^(quase todos|almost all|casi todos|presque tous)/i,criterio:/^(depende|depends|dépend)/i};
function casos(){var ch='wasTribunal-'+LG,g;try{g=JSON.parse(sessionStorage.getItem(ch))}catch(e){}
 if(g&&g.L&&g.L.length&&Date.now()-g.h<6e5)return Promise.resolve(g);
 return Promise.race([fetch(PF+TRIB.path,{credentials:'same-origin'}),new Promise(function(o,n){setTimeout(function(){n('demorou')},9000)})]).then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(h){
  var d=new DOMParser().parseFromString(h,'text/html'),ja={},L=[],tx=function(a,q){var e=a.querySelector(q);return e?e.textContent.replace(/\s+/g,' ').trim():''};
  [].forEach.call(d.querySelectorAll('#casos a.ds-card[data-slug]'),function(a){var s=a.getAttribute('data-slug'),n=tx(a,'.dw-card-h'),b=tx(a,'[data-selo]'),f=a.getAttribute('data-foto')||'',k='';if(!n||ja[s]||!/^[\w-]+$/.test(s))return;ja[s]=1;
   for(var q in TB)if(TB[q].test(b)){k=q;break}
   L.push({s:s,n:n,fr:tx(a,'[data-frase]'),t:b,k:k,f:/\/v1\/[\w.\/%-]+\.webp$/.test(f)?W+f.split('/v1/')[1].replace(/-1600\.webp$/,'-800.webp'):''})});
  if(!L.length)throw 'página sem casos';
  var o={h:Date.now(),n:L.length,L:L.slice(0,9)};try{sessionStorage.setItem(ch,JSON.stringify(o))}catch(e){}return o
 }).catch(function(e){if(window.console)console.warn('serie-home tribunal: lista de reserva',e);return dados().then(function(j){if(!j.tribunal||!j.tribunal.length)throw 'sem itens';
  return {n:0,L:j.tribunal.slice(0,9).map(function(x){return {s:x.s,n:x.n,fr:x.fr,t:x.t,k:x.k,f:W+'leves-h/'+x.f+'-800.webp'}})}})})}
function tribunal(){var f=faixa(TRIB.id,'wsh-trib wsh-vz',t(TRIB.k));if(!f)return;perto(f,function(){casos().then(function(g){
 var L=g.L,li=function(x,c){return '<li><a href="'+PF+TRIB.path+'/'+esc(x.s)+'">'+c+'</a></li>'},tit=function(x){return '<h3>'+esc(x.n)+'</h3>'+(x.fr?'<p class="wsh-ch">'+esc(x.fr)+'</p>':'')};
 f.innerHTML='<div class="wsh"><div class="wsh-top"><div class="wsh-tt"><img src="'+W+TRIB.ic+'" alt="" width="44" height="44"><div><h2>'+esc(t(TRIB.k))+'</h2><p>'+esc(t(TRIB.sub))+'</p></div></div></div>'+
 '<ul class="wsh-t3">'+L.slice(0,3).map(function(x){return li(x,(x.f?'<span class="f"><img src="'+esc(x.f)+'" alt="" width="800" height="500" loading="lazy" decoding="async" style="object-position:'+(TP[x.s]||'50% 50%')+'"></span>':'')+'<div class="x">'+(x.t?'<p class="wsh-tag wsh-bal wsh-'+(x.k||'sem')+'"><span class="wsh-lido">'+esc(t(C.bal))+'</span>'+esc(x.t)+'</p>':'')+tit(x)+'</div>')}).join('')+'</ul>'+
 (L.length>3?'<ul class="wsh-t6">'+L.slice(3).map(function(x){return li(x,tit(x))}).join('')+'</ul>':'')+
 '<div class="wsh-acts"><a class="wsh-btn" href="'+PF+TRIB.path+'">'+esc(t(TV))+(g.n?' ('+g.n+')':'')+'</a></div></div>';
 [].forEach.call(f.querySelectorAll('.wsh-t3 img'),function(i){i.onerror=function(){i.onerror=null;i.parentNode.parentNode.removeChild(i.parentNode)}});
 f.classList.remove('wsh-vz')}).catch(some(f))})}
