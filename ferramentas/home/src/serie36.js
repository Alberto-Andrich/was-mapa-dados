/* ---------- As três séries (1.4.0): 3 com foto, 6 só de texto e a ligação para todos ----------
   A lista vem da própria página de entrada (/court-of-history, /survivors, /unsolved-mysteries), na ordem dela (campo "Atualizado em", do mais novo para o mais velho): história nova entra sozinha.
   Se a página não responder, valem os itens do series-home-*.json, sem o total; se nem ele, a faixa some. */
var SER=[
{c:'tribunal',id:'faixa-tribunal',path:'/court-of-history',ic:'icones-cabecalho/tribunal-1.svg',k:['O Tribunal da História','The Court of History','El Tribunal de la Historia','Le Tribunal de l’Histoire'],sub:['Quem tem razão?','Who’s right?','¿Quién tiene razón?','Qui a raison\u00a0?'],
 tv:['Ver todos os casos','See all the cases','Ver todos los casos','Voir toutes les affaires'],et:{empate:/^(empate|a tie|tie|égalité)/i,pende:/^(pende|tips|se inclina|penche)/i,todos:/^(quase todos|almost all|casi todos|presque tous)/i,criterio:/^(depende|depends|dépend)/i}},
{c:'sobreviventes',id:'faixa-sobreviventes',cl:' wsh-sob',path:'/survivors',ic:'series/icone-sobreviventes-1.svg',k:['Sobreviventes','Survivors','Supervivientes','Survivants'],sub:['O que fizeram para voltar vivos','What they did to come back alive','Qué hicieron para volver vivos','Ce qu’ils ont fait pour revenir vivants'],
 tv:['Ver todas as histórias','See all the stories','Ver todas las historias','Voir toutes les histoires']},
{c:'misterios',id:'faixa-misterios',cl:' wsh-mis',path:'/unsolved-mysteries',ic:'series/icone-misterios-1.svg',k:['Mistérios sem Resposta','Unsolved Mysteries','Misterios sin Respuesta','Mystères sans réponse'],sub:['O que se sabe e o que falta saber','What we know and what we don’t','Lo que se sabe y lo que falta saber','Ce qu’on sait et ce qu’on ignore'],
 tv:['Ver todos os mistérios','See all the mysteries','Ver todos los misterios','Voir tous les mystères'],et:{aberto:/^(em aberto|open|abierto|ouvert|non résolu)/i,quase:/^(quase|nearly|almost|casi|presque)/i,disputa:/^(em disputa|disputed|en disputa|contesté|débattu)/i}}],
/* corte da foto, olhado uma a uma; sem linha aqui, 50% 50% no Tribunal e 50% 30% nas outras (rosto costuma ficar no alto) */
TP={'where-was-columbus-born':'50% 12%','bonatti-k2-1954-oxygen':'50% 0%','did-cabral-reach-brazil-by-chance':'50% 26%','scott-south-pole-error-or-bad-luck':'50% 30%','darwin-or-wallace-evolution':'50% 28%','did-bartolomeu-de-gusmao-fly-1709':'50% 15%','piri-reis-map-antarctica':'50% 90%','did-maestri-climb-cerro-torre-1959':'50% 8%',
'harrison-okene':'50% 100%','amelia-earhart-fred-noonan-1937':'50% 85%','acre-geoglyphs-open-questions':'0% 50%','eels-sargasso-sea-spawning':'0% 50%','manuscript-512-lost-city':'50% 2%','forgotten-of-tromelin':'50% 50%','jose-salvador-alvarenga':'50% 50%','la-perouse-vanikoro-survivors':'50% 50%'};
/* chamada: o Tribunal tem frase própria; as outras duas usam a primeira frase do resumo (ou mais uma, se a primeira for curta) */
function frase(r){var p=String(r||'').split(/([.!?…]["”»’)]*)\s+(?=["“«‘(¿¡]*\s?[A-ZÀ-ÖØ-ÞŌʻ0-9])/),o='',i=0;for(;i<p.length;i+=2){o+=(o?' ':'')+p[i]+(p[i+1]||'');if(o.length>54&&!/(^|[\s.(])([A-ZÀ-Þ]|Drª?|Dra|Sra?|Mrs?|Mme|Ste?|Sta|Mt|Cap|Capt)\.$/.test(o))break}return o}
function prazo(p){return Promise.race([p,new Promise(function(o,n){setTimeout(function(){n('demorou')},9000)})])}
function itens(c){var trib=c.c==='tribunal',ch='was'+cap(c.c)+'-'+LG,g;try{g=JSON.parse(sessionStorage.getItem(ch))}catch(e){}
 if(g&&g.L&&g.L.length&&Date.now()-g.h<6e5)return Promise.resolve(g);
 return prazo(fetch(PF+c.path,{credentials:'same-origin'}).then(function(r){if(!r.ok)throw r.status;return r.text()})).then(function(h){
  var d=new DOMParser().parseFromString(h,'text/html'),ja={},L=[],tx=function(a,q){var e=a.querySelector(q);return e?e.textContent.replace(/\s+/g,' ').trim():''};
  [].forEach.call(d.querySelectorAll('#casos a.ds-card[data-slug]'),function(a){var s=a.getAttribute('data-slug'),n=tx(a,'.dw-card-h'),b=tx(a,'[data-selo]'),f=a.getAttribute('data-foto')||'',k='',x;if(!n||ja[s]||!/^[\w-]+$/.test(s))return;ja[s]=1;
   for(var q in c.et)if(c.et[q].test(b)){k=q;break}
   x={s:s,n:n,fr:trib?tx(a,'[data-frase]'):frase(tx(a,'p.dw-card-p')),t:b,k:k,f:/\/v1\/[\w.\/%-]+\.webp$/.test(f)?W+f.split('/v1/')[1].replace(/-1600\.webp$/,'-800.webp'):''};
   /* /survivors também mostra histórias que moram em /mishaps */
   if(/(^|\/)mishaps(\/|$)/.test(a.getAttribute('href')||'')){x.p='/mishaps';if(!x.f)x.f=W+'series/cards/'+s+'-800.webp'}
   L.push(x)});
  if(!L.length)throw 'página sem casos';
  var o={h:Date.now(),n:L.length,L:L.slice(0,9)};try{sessionStorage.setItem(ch,JSON.stringify(o))}catch(e){}return o
 }).catch(function(e){if(window.console)console.warn('serie-home '+c.c+': lista de reserva',e);return prazo(dados()).then(function(j){var R=j[c.c];if(!R||!R.length)throw 'sem itens';
  if(!trib)R=R.slice().sort(function(a,b){return a.n.localeCompare(b.n,LG)});
  return {n:0,L:R.slice(0,9).map(function(x){return {s:x.s,n:x.n,fr:trib?x.fr:frase(x.r),t:x.t,k:x.k,f:W+'leves-h/'+x.f+'-800.webp'}})}})})}
function serie(c){var f=faixa(c.id,'wsh-trib'+(c.cl||'')+' wsh-vz',t(c.k)),trib=c.c==='tribunal';if(!f)return;perto(f,function(){itens(c).then(function(g){
 var L=g.L,li=function(x,h){return '<li><a href="'+PF+(x.p||c.path)+'/'+esc(x.s)+'">'+h+'</a></li>'},tit=function(x){return '<h3>'+esc(x.n)+'</h3>'+(x.fr?'<p class="wsh-ch">'+esc(x.fr)+'</p>':'')};
 f.innerHTML='<div class="wsh"><div class="wsh-top"><div class="wsh-tt"><img src="'+W+c.ic+'" alt="" width="44" height="44"><div><h2>'+esc(t(c.k))+'</h2><p>'+esc(t(c.sub))+'</p></div></div></div>'+
 '<ul class="wsh-t3">'+L.slice(0,3).map(function(x){return li(x,(x.f?'<span class="f"><img src="'+esc(x.f)+'" alt="" width="800" height="500" loading="lazy" decoding="async" style="object-position:'+(TP[x.s]||(trib?'50% 50%':'50% 30%'))+'"></span>':'')+'<div class="x">'+(x.t?'<p class="wsh-tag '+(trib?'wsh-bal ':'')+'wsh-'+(x.k||'sem')+'"><span class="wsh-lido">'+esc(t(trib?C.bal:C.sit))+'</span>'+esc(x.t)+'</p>':'')+tit(x)+'</div>')}).join('')+'</ul>'+
 (L.length>3?'<ul class="wsh-t6">'+L.slice(3).map(function(x){return li(x,tit(x))}).join('')+'</ul>':'')+
 '<div class="wsh-acts"><a class="wsh-btn" href="'+PF+c.path+'">'+esc(t(c.tv))+(g.n?' ('+g.n+')':'')+'</a></div></div>';
 [].forEach.call(f.querySelectorAll('.wsh-t3 img'),function(i){i.onerror=function(){i.onerror=null;i.parentNode.parentNode.removeChild(i.parentNode)}});
 f.classList.remove('wsh-vz')}).catch(some(f))})}
