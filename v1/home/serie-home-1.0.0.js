/* serie-home 1.0.0 (14/12/2026, pedidos do Alberto 13/12 20h47 e 22h54-22h56): faixas "Perrengues da Aventura" e "Descobertas por Acaso" da home.
   Antes: cada faixa era um embed que baixava a pagina inteira da colecao no Webflow (/mishaps, /accidental-discoveries) e mais uma pagina por credito.
   Agora: dados da colecao inteira pelo Worker (/v1/cms/serie-home-1.json?c=perrengues|descobertas&l=), foto leve da Cloudflare quando houver,
   e botao "Aleatorio" (sorteia um item qualquer) alem das setas. Mesmo visual de antes (CSS copiado dos embeds).
   Monta dentro de #faixa-perrengues e #faixa-descobertas. Se o Worker falhar, a faixa some (como antes).
   Desfazer: restaurar os embeds (backup-webflow/home-perrengues-descobertas-2026-12-14) e tirar este script da home. */
(function(){
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',
LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',PF=LG==='pt'?'':'/'+LG,
COM={pt:{sh:'Compartilhar',cop:'Copiar link',ok:'Link copiado',mail:'E-mail',rnd:'Aleatório',rndl:'Mostrar um ao acaso'},en:{sh:'Share',cop:'Copy link',ok:'Link copied',mail:'Email',rnd:'Random',rndl:'Show one at random'},es:{sh:'Compartir',cop:'Copiar enlace',ok:'Enlace copiado',mail:'Correo',rnd:'Aleatorio',rndl:'Mostrar uno al azar'},fr:{sh:'Partager',cop:'Copier le lien',ok:'Lien copié',mail:'E-mail',rnd:'Au hasard',rndl:'En montrer un au hasard'}}[LG],
CFG=[{c:'perrengues',faixa:'faixa-perrengues',px:'pgh',at:'data-perrengues',path:'/mishaps',
 T:{pt:{k:'Perrengues da Aventura',ler:'Ler o perrengue',all:'Todos os perrengues',ant:'Perrengue anterior',prox:'Próximo perrengue',dica:'Use as setas para ver outros perrengues'},en:{k:'Adventure Mishaps',ler:'Read the mishap',all:'All mishaps',ant:'Previous mishap',prox:'Next mishap',dica:'Use the arrows to see other mishaps'},fr:{k:'Galères de l’aventure',ler:'Lire la galère',all:'Toutes les galères',ant:'Galère précédente',prox:'Galère suivante',dica:'Utilisez les flèches pour voir d’autres galères'},es:{k:'Percances de la Aventura',ler:'Leer el percance',all:'Todos los percances',ant:'Percance anterior',prox:'Siguiente percance',dica:'Usa las flechas para ver otros percances'}}},
{c:'descobertas',faixa:'faixa-descobertas',px:'dah',at:'data-descobertas',path:'/accidental-discoveries',
 ORDEM:['otzi-iceman','son-doong-forgotten','lascaux-dog','altamira-look-up','carlsbad-bats','naica-crystal-sauna','dead-sea-scrolls-stone','galapagos-detour','easter-island-roggeveen','pitcairn-mutiny','angel-falls-gold','dinosaur-eggs-gobi','velcro-burrs','hydrothermal-vents','coelacanth','columbus-miscalculation','machu-picchu-lost-found','bermuda-sea-venture','surtsey-new-island','sutter-gold'],
 T:{pt:{k:'Descobertas por Acaso',ler:'Ler a descoberta',all:'Todas as descobertas',ant:'Descoberta anterior',prox:'Próxima descoberta',dica:'Use as setas para ver outras descobertas'},en:{k:'Accidental Discoveries',ler:'Read the discovery',all:'All discoveries',ant:'Previous discovery',prox:'Next discovery',dica:'Use the arrows to see other discoveries'},fr:{k:'Découvertes par hasard',ler:'Lire la découverte',all:'Toutes les découvertes',ant:'Découverte précédente',prox:'Découverte suivante',dica:'Utilisez les flèches pour voir d’autres découvertes'},es:{k:'Descubrimientos por Casualidad',ler:'Leer el descubrimiento',all:'Todos los descubrimientos',ant:'Descubrimiento anterior',prox:'Siguiente descubrimiento',dica:'Usa las flechas para ver otros descubrimientos'}}}];
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var SV=function(d){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+d+'"/></svg>'};
var SHUF='M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5';
function css(p){return '.P{max-width:1440px;width:calc(100% - 8vw);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:stretch;min-height:200px;grid-auto-rows:minmax(440px,auto)}'+
'.P-fig{margin:0;position:relative;overflow:hidden;aspect-ratio:16/10;background:#11161d}.P-fig img{width:100%;height:100%;object-fit:cover;object-position:50% 60%;display:block;transition:transform .6s ease,opacity .25s ease}.P a.P-img:hover img{transform:scale(1.03)}'+
'.P-img{align-self:center;display:block}.P-card{position:relative;min-height:0}.P-in{position:absolute;inset:0;display:flex;flex-direction:column}'+
'.P-body{flex:1 1 auto;min-height:0;overflow-y:auto;display:flex;flex-direction:column;justify-content:center;padding-right:4px;transition:opacity .25s ease}'+
'.P-kick{display:flex;align-items:center;gap:12px;color:#fff;font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;margin-bottom:14px}.P-kick img{width:40px;height:40px;background:#b90000;padding:8px;box-sizing:border-box}'+
'.P-quando{color:#9aa4b2;font-size:14px;margin-bottom:6px}.P h2{color:#fff;font-size:clamp(26px,2.6vw,40px);line-height:1.15;margin:0 0 14px}.P p{color:#d6dbe2;font-size:17px;line-height:1.6;margin:0 0 22px}'+
'.P-acts{display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px}.P-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;background:#b90000;color:#fff!important;text-decoration:none!important;font-weight:600}.P-btn:hover{background:#8f0000}'+
'.P-all{color:#64aaff!important;text-decoration:none;font-weight:500}.P-all:hover{text-decoration:underline}'+
'.P-nav{flex:none;display:flex;align-items:center;justify-content:center;gap:18px;border-top:1px solid rgba(255,255,255,.14);margin-top:16px;padding-top:12px}'+
'.P-arr{width:44px;height:44px;display:inline-flex;align-items:center;justify-content:center;background:transparent;border:0;color:rgba(255,255,255,.8);cursor:pointer;padding:0;transition:transform .2s ease,color .2s ease}.P-arr:hover{color:#fff;transform:scale(1.15)}.P-arr svg{width:26px;height:26px}'+
'.P-rnd{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 4px;background:transparent;border:0;color:rgba(255,255,255,.8);cursor:pointer;font:inherit;font-size:14px;font-weight:500;transition:color .2s ease}.P-rnd:hover{color:#fff}.P-rnd svg{width:22px;height:22px;transition:transform .3s ease}.P-rnd:hover svg{transform:rotate(-12deg) scale(1.1)}'+
'.P-cont{color:#9aa4b2;font-size:14px;min-width:64px;text-align:center;font-variant-numeric:tabular-nums}.P-dica{flex:none;color:#7d8794;font-size:12px;text-align:center;margin-top:4px}'+
'.P.carregando .P-body,.P.carregando .P-fig img{opacity:.35}.P p.P-cred{color:#8b95a3;font-size:12px;line-height:1.45;margin:-12px 0 18px}.P p.P-cred:empty{display:none}.P-cred a{color:#8b95a3!important;text-decoration:underline}'+
'.P-share{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0;background:transparent;border:0;color:#fff;font:inherit;font-weight:500;cursor:pointer}.P-share svg{width:20px;height:20px}.P-share:hover{color:#64aaff}'+
'.P-menu{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:12px;font-size:14px}.P-menu[hidden]{display:none}.P-menu a,.P-menu button{color:#64aaff!important;background:none;border:0;padding:0;font:inherit;cursor:pointer;text-decoration:none}.P-menu a:hover,.P-menu button:hover{text-decoration:underline}'+
'@media (max-width:991px){.P{grid-template-columns:1fr;gap:24px;grid-auto-rows:auto}.P-card{height:clamp(340px,58vh,520px)}.P-body{justify-content:flex-start}}'+
'@media (max-width:479px){.P p{font-size:16px}.P-card{height:clamp(360px,62vh,520px)}.P-nav{gap:10px}.P-rnd span{display:none}}';}
function foto(im,u){var l=window.WASLEVE?WASLEVE(u,960):u;im.onerror=null;if(l&&l!==u){im.onerror=function(){im.onerror=null;im.src=u}}im.src=l||u||''}
function faixaDe(cf){
 var faixa=document.getElementById(cf.faixa);if(!faixa||faixa.querySelector('['+cf.at+'="cf"]'))return;
 var T=cf.T[LG],P=cf.px,st=document.createElement('style');st.textContent=css(P).replace(/\.P/g,'.'+P);document.head.appendChild(st);
 var box=document.createElement('section');box.className=P;box.setAttribute(cf.at,'cf');box.setAttribute('aria-label',T.k);faixa.appendChild(box);
 var mh=document.getElementById('materias-home'),g=document.getElementById('faixa-galeria');if(mh&&g&&g.parentNode===mh)mh.insertBefore(faixa,g);
 fetch(W+'cms/serie-home-1.json?c='+cf.c+'&l='+LG).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  var L=(j.itens||[]).filter(function(x){return x.f});if(!L.length)throw 0;
  if(cf.ORDEM)L.sort(function(a,b){var x=cf.ORDEM.indexOf(a.s),y=cf.ORDEM.indexOf(b.s);return (x<0?999:x)-(y<0?999:y)});
  var N=L.length,i=Math.floor(Math.random()*N);
  box.innerHTML='<a class="'+P+'-img" href="#"><figure class="'+P+'-fig"><img src="" alt="" loading="lazy"></figure></a><div class="'+P+'-card"><div class="'+P+'-in"><div class="'+P+'-body" aria-live="polite"></div>'+
   (N>1?'<div class="'+P+'-nav"><button type="button" class="'+P+'-arr '+P+'-ant" aria-label="'+esc(T.ant)+'">'+SV('M15 5l-7 7 7 7')+'</button><span class="'+P+'-cont"></span><button type="button" class="'+P+'-arr '+P+'-prox" aria-label="'+esc(T.prox)+'">'+SV('M9 5l7 7-7 7')+'</button><button type="button" class="'+P+'-rnd" aria-label="'+esc(COM.rndl)+'" title="'+esc(COM.rndl)+'">'+SV(SHUF)+'<span>'+esc(COM.rnd)+'</span></button></div><div class="'+P+'-dica">'+esc(T.dica)+'</div>':'')+'</div></div>';
  var A=box.querySelector('.'+P+'-img'),IM=A.querySelector('img'),B=box.querySelector('.'+P+'-body'),C=box.querySelector('.'+P+'-cont');
  function show(){var c=L[i],href=PF+cf.path+'/'+c.s,url=location.origin+href;A.href=href;foto(IM,c.f);IM.alt=c.alt||c.n;
   var cr=esc(c.cr);if(c.cl&&cr.indexOf('Wikimedia Commons')>-1)cr=cr.replace('Wikimedia Commons','<a href="'+esc(c.cl)+'" target="_blank" rel="noopener">Wikimedia Commons</a>');
   B.innerHTML='<div class="'+P+'-kick">'+(c.ic?'<img src="'+esc(c.ic)+'" alt="">':'')+esc(T.k)+'</div><div class="'+P+'-quando">'+esc(c.m)+'</div><h2>'+esc(c.n)+'</h2><p>'+esc(c.r)+'</p><p class="'+P+'-cred">'+cr+'</p>'+
    '<div class="'+P+'-acts"><a class="'+P+'-btn" href="'+href+'">'+esc(T.ler)+'</a><a class="'+P+'-all" href="'+PF+cf.path+'">'+esc(T.all)+' →</a><button type="button" class="'+P+'-share" aria-expanded="false">'+SV('M4 13v6a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-6M16 7l-4-4-4 4M12 3v12')+esc(COM.sh)+'</button></div>'+
    '<div class="'+P+'-menu" hidden><a target="_blank" rel="noopener" href="https://wa.me/?text='+encodeURIComponent(c.n+' '+url)+'">WhatsApp</a><a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url)+'">Facebook</a><a target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?text='+encodeURIComponent(c.n)+'&url='+encodeURIComponent(url)+'">X</a><a href="mailto:?subject='+encodeURIComponent(c.n)+'&body='+encodeURIComponent(url)+'">'+esc(COM.mail)+'</a><button type="button" class="'+P+'-cop">'+esc(COM.cop)+'</button></div>';
   var SB=B.querySelector('.'+P+'-share'),MN=B.querySelector('.'+P+'-menu');
   SB.addEventListener('click',function(){if(navigator.share){navigator.share({title:c.n,text:c.r,url:url}).catch(function(){});return}var o=MN.hasAttribute('hidden');if(o)MN.removeAttribute('hidden');else MN.setAttribute('hidden','');SB.setAttribute('aria-expanded',o?'true':'false')});
   B.querySelector('.'+P+'-cop').addEventListener('click',function(e){var bt=e.currentTarget,ok=function(){bt.textContent=COM.ok};if(navigator.clipboard)navigator.clipboard.writeText(url).then(ok,function(){window.prompt(COM.cop,url)});else window.prompt(COM.cop,url)});
   B.scrollTop=0;if(C)C.textContent=(i+1)+' / '+N;}
  function ir(n){i=(n+N)%N;box.classList.add('carregando');setTimeout(function(){show();box.classList.remove('carregando')},160)}
  show();
  if(N>1){box.querySelector('.'+P+'-ant').addEventListener('click',function(){ir(i-1)});box.querySelector('.'+P+'-prox').addEventListener('click',function(){ir(i+1)});
   box.querySelector('.'+P+'-rnd').addEventListener('click',function(){var k=Math.floor(Math.random()*(N-1));ir(k>=i?k+1:k)});
   var x0=null;A.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
   A.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50){e.preventDefault();ir(i+(dx<0?1:-1))}});}
 }).catch(function(){if(faixa.parentNode)faixa.parentNode.removeChild(faixa)});}
function go(){CFG.forEach(faixaDe)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
