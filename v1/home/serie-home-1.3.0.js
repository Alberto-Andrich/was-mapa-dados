/* 1.3.0 (27/12/2026, pedido do Alberto às 12h45): O Tribunal da História com os 3 casos mais novos em cima, 6 cartões só de texto embaixo e o botão para todos os casos.
   A lista vem da página /court-of-history (caso novo entra sozinho). As outras faixas não mudam. Fonte: ferramentas/home/monta-tribunal.py. Guia: ferramentas/tribunal/HOME.md. Desfazer: 1.2.0. */
/* 1.2.0 (26/12/2026): so a frase da Filmoteca (filmes sem player ate confirmar direitos). Desfazer: 1.1.0. */
/* serie-home 1.1.0 (24/12/2026, chat 75, pedidos do Alberto 19h47): = 1.0.0 + blocos O Tribunal da História, Sobreviventes, Mistérios sem Resposta,
   Para onde ir no mês + próximas datas, Filmoteca e Serviços. Perrengues e Descobertas iguais, mas só buscam os dados quando a pessoa chega perto (antes: no começo).
   Cria sozinho as faixas que faltarem dentro de #materias-home; a ordem é do rodizio-capas-2.3.0. Dados: v1/home/series-home-1.0.0-<língua>.json.
   Fonte: ferramentas/home/ (src/novas.js, monta.py, gera-series.py). Guia: ferramentas/home/APLICAR-SERIES-HOME.md. Desfazer: serie-home-1.0.0.js. */
/* serie-home 1.0.0 (14/12/2026, pedidos do Alberto 13/12 20h47 e 22h54-22h56): faixas "Perrengues da Aventura" e "Descobertas por Acaso" da home.
   Antes: cada faixa era um embed que baixava a pagina inteira da colecao no Webflow (/mishaps, /accidental-discoveries) e mais uma pagina por credito.
   Agora: dados da colecao inteira pelo Worker (/v1/cms/serie-home-1.json?c=perrengues|descobertas&l=), foto leve da Cloudflare quando houver,
   e botao "Aleatorio" (sorteia um item qualquer) alem das setas. Mesmo visual de antes (CSS copiado dos embeds).
   Monta dentro de #faixa-perrengues e #faixa-descobertas. Se o Worker falhar, a faixa some (como antes).
   Desfazer: restaurar os embeds (backup-webflow/home-perrengues-descobertas-2026-12-14) e tirar este script da home. */
(function(){
var W=window.WAS_HOME_BASE||'https://was-mapa-dados.albertoandrich.workers.dev/v1/',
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
function perto(el,fn){if(!('IntersectionObserver' in window)){fn();return}var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();fn()}},{rootMargin:'1000px 0px'});o.observe(el)}
function css(p){return '.P:empty{min-height:443px}@media (max-width:991px){.P:empty{min-height:calc(57vw + 546px)!important}}.P{max-width:1440px;width:calc(100% - 8vw);margin:0 auto;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:stretch;min-height:200px;grid-auto-rows:minmax(440px,auto)}'+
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
 perto(box,function(){fetch(W+'cms/serie-home-1.json?c='+cf.c+'&l='+LG).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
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
 }).catch(function(){if(faixa.parentNode)faixa.parentNode.removeChild(faixa)})});}
function go(){CFG.forEach(faixaDe)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
/* ===== 1.1.0: O Tribunal da História, Sobreviventes, Mistérios sem Resposta, Para onde ir + Calendário, Filmoteca e Serviços ===== */
(function(){
var W=window.WAS_HOME_BASE||'https://was-mapa-dados.albertoandrich.workers.dev/v1/',V='1.0.0',
LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',I={pt:0,en:1,es:2,fr:3}[LG],PF=LG==='pt'?'':'/'+LG,LOC=['pt-BR','en-GB','es-ES','fr-FR'][I],
mh=document.getElementById('materias-home');if(!mh||window.__wasSeriesHome)return;window.__wasSeriesHome=1;
var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})},t=function(a){return a[I]},cap=function(s){return s.charAt(0).toUpperCase()+s.slice(1)};
var sv=function(d,x){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+(x||'<path d="'+d+'"/>')+'</svg>'};
var C={rnd:['Aleatório','Random','Aleatorio','Au hasard'],rndl:['Mostrar um ao acaso','Show one at random','Mostrar uno al azar','En montrer un au hasard'],sh:['Compartilhar','Share','Compartir','Partager'],cop:['Copiar link','Copy link','Copiar enlace','Copier le lien'],ok:['Link copiado','Link copied','Enlace copiado','Lien copié'],mail:['E-mail','Email','Correo','E-mail'],bal:['A balança hoje: ','The scales today: ','La balanza hoy: ','La balance aujourd’hui\u00a0: '],sit:['Situação: ','Status: ','Estado: ','Statut\u00a0: ']};
var SER=[
{c:'sobreviventes',id:'faixa-sobreviventes',inv:1,path:'/survivors',ic:'series/icone-sobreviventes-1.svg',k:['Sobreviventes','Survivors','Supervivientes','Survivants'],sub:['O que fizeram para voltar vivos','What they did to come back alive','Qué hicieron para volver vivos','Ce qu’ils ont fait pour revenir vivants'],
 ler:['Ler a história','Read the story','Leer la historia','Lire l’histoire'],all:['Todas as histórias','All stories','Todas las historias','Toutes les histoires'],ant:['História anterior','Previous story','Historia anterior','Histoire précédente'],prox:['Próxima história','Next story','Siguiente historia','Histoire suivante']},
{c:'misterios',id:'faixa-misterios',path:'/unsolved-mysteries',ic:'series/icone-misterios-1.svg',k:['Mistérios sem Resposta','Unsolved Mysteries','Misterios sin Respuesta','Mystères sans réponse'],sub:['O que se sabe e o que falta saber','What we know and what we don’t','Lo que se sabe y lo que falta saber','Ce qu’on sait et ce qu’on ignore'],
 ler:['Ler o mistério','Read the mystery','Leer el misterio','Lire le mystère'],all:['Todos os mistérios','All mysteries','Todos los misterios','Tous les mystères'],ant:['Mistério anterior','Previous mystery','Misterio anterior','Mystère précédent'],prox:['Próximo mistério','Next mystery','Siguiente misterio','Mystère suivant']}];
/* os mesmos nomes do menu; se um serviço mudar de nome, mudar aqui numa versão nova */
var SRV=[
['/emergency-numbers','<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.8"/><path d="M9.4 3.4l.9 5.200M14.6 3.4l-.9 5.200M9.4 20.6l.9-5.200M14.6 20.6l-.9-5.200"/>',['Resgate e emergência','Rescue and emergency','Rescate y emergencia','Secours et urgences'],['Para quem ligar em cada país','Who to call in each country','A quién llamar en cada país','Qui appeler dans chaque pays']],
['/travel-requirements','<rect x="5" y="2.5" width="14" height="19" rx="2"/><circle cx="12" cy="10" r="3.6"/><path d="M8.4 10h7.2M12 6.4c-1.4 1.9-1.4 5.3 0 7.2M12 6.4c1.4 1.9 1.4 5.3 0 7.2M9 17h6"/>',['Antes de embarcar','Before you board','Antes de embarcar','Avant d’embarquer'],['Visto, passaporte e regras de entrada','Visa, passport and entry rules','Visado, pasaporte y reglas de entrada','Visa, passeport et règles d’entrée']],
['/travel-health','<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',['Saúde do viajante','Travel health','Salud del viajero','Santé du voyageur'],['Vacinas, malária e guias de saúde','Vaccines, malaria and health guides','Vacunas, malaria y guías de salud','Vaccins, paludisme et guides santé']],
['/trip-plan','<path d="M5 3h10l4 4v14H5z"/><path d="M8.5 9h5M8.5 12.5h4"/><circle cx="15" cy="16" r="3.6"/><path d="M15 14v2l1.3 1"/>',['Se eu não voltar','If I’m not back','Si no vuelvo','Si je ne reviens pas'],['O plano que diz quando e como pedir ajuda','The plan that says when and how to call for help','El plan que dice cuándo y cómo pedir ayuda','Le plan qui dit quand et comment appeler les secours']],
['/packing-lists','<path d="M8 7V5.5a4 3 0 0 1 8 0V7"/><rect x="5" y="7" width="14" height="14" rx="3"/><path d="M9 14.5l2.2 2.2L15.5 12"/>',['Listas de equipamento','Packing lists','Listas de equipo','Listes d’équipement'],['O que levar em cada aventura, e por quê','What to take on each adventure, and why','Qué llevar en cada aventura y por qué','Quoi emporter pour chaque aventure, et pourquoi']],
['/adventure-calculators','<path d="M2.5 20l6.500-12 4 6.500 2.200-3.500L21.500 20z"/><path d="M9 8V3.500l4 1.500-4 1.500"/>',['Calculadoras de aventura','Adventure calculators','Calculadoras de aventura','Calculatrices d’aventure'],['Tempo de trilha, água e altitude','Hiking time, water and altitude','Tiempo de caminata, agua y altitud','Temps de marche, eau et altitude']],
['/when-to-go','<circle cx="12" cy="12" r="9"/><path d="M15.5 8.500l-2 5-5 2 2-5z"/>',['Para onde ir em cada mês','Where to go each month','Adónde ir cada mes','Où partir chaque mois'],['A melhor época de mais de 400 lugares','The best season for more than 400 places','La mejor época de más de 400 lugares','La meilleure saison de plus de 400 lieux']],
['/adventure-calendar','<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8.500 3v4M15.500 3v4"/><circle cx="12" cy="15.500" r="2" fill="currentColor"/>',['Calendário 2027','2027 calendar','Calendario 2027','Calendrier 2027'],['Eclipses, corridas, regatas e festas','Eclipses, races, regattas and festivals','Eclipses, carreras, regatas y fiestas','Éclipses, courses, régates et fêtes']]];
var X={srvH:['Antes de sair de casa','Before you leave home','Antes de salir de casa','Avant de partir de chez vous'],srvP:['Serviços da WAS, com data e fonte.','WAS services, with dates and sources.','Servicios de la WAS, con fecha y fuente.','Les services de la WAS, datés et sourcés.'],
quH:['Para onde ir em %m','Where to go in %m','Adónde ir en %m','Où partir en %m'],quA:['Escolher outro mês','Choose another month','Elegir otro mes','Choisir un autre mois'],quN:['Clima e avisos de segurança mudam. Leia o guia do lugar e o aviso do seu governo antes de comprar a passagem.','Weather and safety advice change. Read the place’s guide and your government’s advice before you buy a ticket.','El clima y los avisos de seguridad cambian. Lee la guía del lugar y el aviso de tu gobierno antes de comprar el pasaje.','La météo et les consignes de sécurité changent. Lisez le guide du lieu et l’avis de votre gouvernement avant d’acheter un billet.'],
caH:['Próximas datas','Coming up','Próximas fechas','Prochaines dates'],caA:['Ver o calendário inteiro','See the full calendar','Ver el calendario completo','Voir tout le calendrier'],caN:['Datas conferidas em %d. Confirme com o organizador.','Dates checked on %d. Confirm with the organiser.','Fechas comprobadas el %d. Confirma con el organizador.','Dates vérifiées le %d. À confirmer auprès de l’organisateur.'],
fiH:['Filmoteca','Film library','Filmoteca','Filmothèque'],fiP:['Filmes antigos de exploração, com ficha e história.','Classic exploration films, with credits and background.','Películas antiguas de exploración, con ficha e historia.','Des films d’exploration anciens, avec fiche et histoire.'],fiA:['Todos os filmes','All films','Todas las películas','Tous les films'],pl:['Planeje a aventura','Plan your adventure','Planea la aventura','Préparez l’aventure']};
/* ---------- estilo: 5 ids para vencer o tema automático; cores para os dois temas ---------- */
var K='html:not(#wsa):not(#wsb):not(#wsc):not(#wsd):not(#wse)',Q=K+' .wsh-fx ';
var bal=function(p){return 'url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 28\' fill=\'none\' stroke=\'%23000\' stroke-width=\'2.2\' stroke-linecap=\'round\' stroke-linejoin=\'round\'%3E%3Cpath d=\'M16 4v21M10 25.5h12'+p+'\'/%3E%3C/svg%3E")'};
var st=document.createElement('style');st.id='wsh-css';st.textContent=
K+' .wsh-fx{--tx:#fff;--sc:#d6dbe2;--mu:#a4adb9;--lk:#7ab6ff;--ln:rgba(255,255,255,.16);--cd:#1a2029;--hv:#232b36;width:100%;box-sizing:border-box;padding:clamp(40px,5vw,72px) 0;color:var(--tx);font-family:Lato,system-ui,sans-serif}'+
K+'[data-tema="claro"] .wsh-fx{--tx:#1a1d21;--sc:#333b46;--mu:#4a5361;--lk:#8f140c;--ln:#cdc6b8;--cd:#fff;--hv:#fbf4ec}'+
Q+'*{box-sizing:border-box}'+
Q+'.wsh{max-width:1440px;width:calc(100% - 8vw);margin:0 auto}'+
Q+':is(h2,h3,p,ul,figure){margin:0;padding:0;border:0;background:none;text-transform:none}'+
Q+':is(h2,h3){font-family:Montserrat,system-ui,sans-serif;font-weight:700;color:var(--tx)!important;text-align:left}'+
Q+'a{text-decoration:none}'+Q+':is(a,button):focus-visible{outline:3px solid var(--lk);outline-offset:3px}'+
/* série */
Q+'.wsh-s{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:20px 48px;align-items:center}'+
Q+'.wsh-inv{grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}'+Q+'.wsh-inv .wsh-foto{order:2}'+
Q+'.wsh-fig{display:block;position:relative;overflow:hidden;aspect-ratio:16/10;background:#11161d!important}'+
Q+'.wsh-fig img{display:block;width:100%;height:100%;object-fit:cover;transition:opacity .25s ease,transform .6s ease}'+Q+'a.wsh-fig:hover img{transform:scale(1.03)}'+Q+'.wsh-fig.troca img{opacity:.25}'+
Q+'.wsh-pilha{display:grid;grid-template-columns:minmax(0,1fr)}'+Q+'.wsh-pilha>*{grid-area:1/1;visibility:hidden;opacity:0;transition:opacity .25s ease}'+Q+'.wsh-pilha>.on{visibility:visible;opacity:1}'+
Q+'.wsh-leg{margin-top:8px;font-size:13px;line-height:1.45;color:var(--mu)!important}'+Q+'.wsh-leg a{color:var(--mu)!important;text-decoration:underline!important}'+
Q+'.wsh-kick{display:flex;align-items:center;gap:12px;margin-bottom:18px}'+Q+'.wsh-kick img{flex:none;width:44px;height:44px;padding:8px;background:#b90000!important}'+
Q+'.wsh-kick b{display:block;font:700 14px/1.25 Montserrat,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--tx)!important}'+Q+'.wsh-kick span{display:block;font-size:15px;line-height:1.35;color:var(--mu)!important}'+
Q+'.wsh-q{font-size:15px;line-height:1.4;color:var(--mu)!important;margin-bottom:6px}'+
Q+'.wsh-it h2{font-size:clamp(25px,2.3vw,36px);line-height:1.17;margin-bottom:12px;overflow-wrap:break-word}'+
Q+'.wsh-fr{font-size:18px;line-height:1.4;font-weight:700;color:var(--tx)!important;margin-bottom:8px}'+
Q+'.wsh-r{font-size:17px;line-height:1.55;color:var(--sc)!important}'+
Q+'.wsh-tag{display:flex;width:-moz-fit-content;width:fit-content;max-width:100%;align-items:center;gap:9px;margin:0 0 14px;padding:6px 13px;border-radius:4px;background:#3d4654!important;color:#fff!important;font:700 14px/1.3 Montserrat,system-ui,sans-serif}'+
Q+'.wsh-aberto{background:#1f4e79!important}'+Q+'.wsh-quase{background:#1f6b3a!important}'+Q+'.wsh-disputa{background:#855400!important}'+
Q+'.wsh-bal::before{content:"";flex:none;width:28px;height:24.5px;background:currentColor;-webkit-mask:var(--b) 50% 50%/contain no-repeat;mask:var(--b) 50% 50%/contain no-repeat}'+
Q+'.wsh-empate,'+Q+'.wsh-criterio{--b:'+bal('M5 9L27 9M5 9l-4 8M5 9l4 8M0.5 17a4.5 4 0 0 0 9 0zM27 9l-4 8M27 9l4 8M22.5 17a4.5 4 0 0 0 9 0z')+'}'+
Q+'.wsh-pende{background:#1f4e79!important;--b:'+bal('M5 6.5L27 11.5M5 6.5l-4 8M5 6.5l4 8M0.5 14.5a4.5 4 0 0 0 9 0zM27 11.5l-4 8M27 11.5l4 8M22.5 19.5a4.5 4 0 0 0 9 0z')+'}'+
Q+'.wsh-todos{background:#1f6b3a!important;--b:'+bal('M5 4.5L27 13.5M5 4.5l-4 8M5 4.5l4 8M0.5 12.5a4.5 4 0 0 0 9 0zM27 13.5l-4 8M27 13.5l4 8M22.5 21.5a4.5 4 0 0 0 9 0z')+'}'+
Q+'.wsh-lido{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}'+
Q+'.wsh-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px;margin-top:20px}'+
Q+'a.wsh-btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 22px;border:0;background:#b90000!important;color:#fff!important;font:600 16px/1.2 Montserrat,system-ui,sans-serif}'+Q+'a.wsh-btn:is(:hover,:focus-visible){background:#8f0000!important}'+
Q+'a.wsh-all{display:inline-flex;align-items:center;min-height:44px;color:var(--lk)!important;font-weight:700;font-size:16px;background:none!important}'+Q+'a.wsh-all:hover{text-decoration:underline!important;color:var(--lk)!important}'+
Q+'.wsh-nav{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;margin-top:18px;padding-top:10px;border-top:1px solid var(--ln)}'+
Q+'.wsh-nav button{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-width:44px;min-height:44px;margin:0;padding:0 6px;border:0!important;border-radius:4px;background:transparent!important;color:var(--sc)!important;font:600 15px/1 Lato,system-ui,sans-serif;cursor:pointer;-webkit-user-select:none;user-select:none}'+
Q+'.wsh-nav button:is(:hover,:focus-visible){background:var(--hv)!important;color:var(--tx)!important}'+Q+'.wsh-nav svg{width:22px;height:22px;stroke:currentColor!important}'+
Q+'.wsh-cont{min-width:52px;text-align:center;font-size:15px;color:var(--mu)!important;font-variant-numeric:tabular-nums}'+
Q+'.wsh-menu{flex-basis:100%;display:flex;flex-wrap:wrap;gap:4px 18px}'+Q+'.wsh-menu[hidden]{display:none}'+Q+'.wsh-menu :is(a,button){display:inline-flex;align-items:center;min-height:44px;color:var(--lk)!important;font-size:15px}'+
/* títulos das faixas compactas */
Q+'.wsh-top{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:6px 28px;margin-bottom:22px}'+Q+'.wsh-top h2{font-size:clamp(24px,2.3vw,34px);line-height:1.18}'+Q+'.wsh-top p{font-size:16px;line-height:1.45;color:var(--mu)!important;margin-top:4px}'+
Q+'.wsh-tt{display:flex;align-items:center;gap:14px}'+
Q+'.wsh-tt>img{flex:none;width:44px;height:44px;padding:8px;background:#b90000!important}'+
Q+':is(.wsh-t3,.wsh-t6){display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;list-style:none}'+
Q+'.wsh-t6{gap:12px 20px;margin-top:20px}'+
Q+':is(.wsh-t3,.wsh-t6) li{display:flex;margin:0}'+
Q+':is(.wsh-t3,.wsh-t6) a{display:flex;flex-direction:column;width:100%;background:var(--cd)!important;border:1px solid var(--ln)!important;color:var(--tx)!important}'+
Q+':is(.wsh-t3,.wsh-t6) a:is(:hover,:focus-visible){background:var(--hv)!important;border-color:#b90000!important}'+
Q+'.wsh-t3 .f{display:block;aspect-ratio:16/10;overflow:hidden;background:#11161d!important}'+
Q+'.wsh-t3 .f img{display:block;width:100%;height:100%;object-fit:cover}'+
Q+'.wsh-t3 .x{padding:18px 20px 22px}'+
Q+'.wsh-t3 h3{font-size:clamp(20px,1.6vw,23px);line-height:1.24;overflow-wrap:break-word}'+
Q+'.wsh-t3 .wsh-ch{margin-top:8px;font-size:17px;line-height:1.45;color:var(--sc)!important}'+
Q+'.wsh-t6 a{padding:15px 20px 17px}'+
Q+'.wsh-t6 h3{font-size:16px;line-height:1.3;overflow-wrap:break-word}'+
Q+'.wsh-t6 .wsh-ch{margin-top:4px;font-size:15px;line-height:1.4;color:var(--mu)!important}'+
Q+'.wsh-criterio.wsh-criterio{background:#6b3f7f!important;--b:'+bal('M5 5.5L27 13M27 5.5L5 13M5 13l-4 7M5 13l4 7M0.5 20a4.5 4 0 0 0 9 0zM27 13l-4 7M27 13l4 7M22.5 20a4.5 4 0 0 0 9 0z')+'}'+
Q+'.wsh-sem::before{display:none}'+
K+' .wsh-trib.wsh-vz{min-height:1015px}'+
/* serviços */
Q+'.wsh-sv{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;list-style:none}'+Q+'.wsh-sv li{display:flex;margin:0}'+
Q+'.wsh-sv a{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;align-items:start;width:100%;padding:16px;background:var(--cd)!important;border:1px solid var(--ln)!important;color:var(--tx)!important}'+Q+'.wsh-sv a:is(:hover,:focus-visible){background:var(--hv)!important;border-color:#b90000!important}'+
Q+'.wsh-sv i{display:grid;place-items:center;width:44px;height:44px;background:#b90000!important;color:#fff!important}'+Q+'.wsh-sv i svg{width:26px;height:26px;stroke:#fff!important;color:#fff!important}'+
Q+'.wsh-sv b{display:block;font:700 16px/1.25 Montserrat,system-ui,sans-serif;color:var(--tx)!important;overflow-wrap:break-word;hyphens:manual}'+Q+'.wsh-sv span span{display:block;margin-top:4px;font-size:15px;line-height:1.38;color:var(--mu)!important}'+
/* planeje */
Q+'.wsh-pl{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:36px 48px;align-items:start}'+
Q+'.wsh-pl .wsh-top{align-items:center;min-height:46px;margin-bottom:14px}'+Q+'.wsh-qu{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;list-style:none}'+Q+'.wsh-qu li{display:flex;margin:0}'+
Q+'.wsh-qu a{display:flex;flex-direction:column;width:100%;background:var(--cd)!important;border:1px solid var(--ln)!important;color:var(--tx)!important}'+Q+'.wsh-qu a:hover,'+Q+'.wsh-fi a:hover{background:var(--hv)!important}'+
Q+':is(.wsh-qu,.wsh-fi) .f{display:block;aspect-ratio:16/10;overflow:hidden;background:#11161d!important}'+Q+':is(.wsh-qu,.wsh-fi) .f img{display:block;width:100%;height:100%;object-fit:cover}'+
Q+':is(.wsh-qu,.wsh-fi) .x{display:block;padding:12px 14px 14px}'+Q+':is(.wsh-qu,.wsh-fi) .x>span{display:block;font-size:14px;line-height:1.35;color:var(--mu)!important}'+Q+':is(.wsh-qu,.wsh-fi) .x>b{display:block;margin:3px 0 4px;font:700 17px/1.25 Montserrat,system-ui,sans-serif;color:var(--tx)!important;overflow-wrap:break-word}'+
Q+'.wsh-n{margin-top:14px;font-size:14px;line-height:1.45;color:var(--mu)!important}'+
Q+'.wsh-ca{list-style:none}'+Q+'.wsh-ca li{display:grid;grid-template-columns:62px minmax(0,1fr);gap:16px;align-items:center;margin:0;padding:13px 0;border-top:1px solid var(--ln)}'+
Q+'.wsh-ca time{display:block;padding:8px 2px;background:#b90000!important;color:#fff!important;text-align:center;font:700 13px/1.1 Montserrat,system-ui,sans-serif}'+Q+'.wsh-ca time b{display:block;font-size:23px;color:#fff!important}'+
Q+'.wsh-ca div b{display:block;font:700 16px/1.28 Montserrat,system-ui,sans-serif;color:var(--tx)!important}'+Q+'.wsh-ca div span{display:block;margin-top:2px;font-size:15px;line-height:1.35;color:var(--mu)!important}'+
/* filmes */
Q+'.wsh-fi{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;list-style:none}'+Q+'.wsh-fi li{display:flex;margin:0}'+Q+'.wsh-fi a{display:flex;flex-direction:column;width:100%;background:var(--cd)!important;border:1px solid var(--ln)!important;color:var(--tx)!important}'+Q+'.wsh-fi .f{position:relative}'+
Q+'.wsh-fi .f::after{content:"";position:absolute;left:10px;bottom:10px;width:38px;height:38px;background:#b90000 url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'%23fff\'%3E%3Cpath d=\'M8 5v14l11-7z\'/%3E%3C/svg%3E") 50% 50%/22px no-repeat}'+
/* altura guardada enquanto o conteúdo não chegou (medida nas 4 línguas) */
K+' .wsh-serie.wsh-vz{min-height:650px}'+K+' .wsh-plano.wsh-vz{min-height:957px}'+K+' .wsh-filmes.wsh-vz{min-height:488px}'+
'@media (max-width:1180px){'+Q+'.wsh-sv{grid-template-columns:repeat(2,minmax(0,1fr))}}'+
'@media (max-width:991px){'+Q+'.wsh-s,'+Q+'.wsh-inv,'+Q+'.wsh-pl{grid-template-columns:minmax(0,1fr)}'+Q+'.wsh-inv .wsh-foto{order:0}'+
Q+'.wsh-fi{display:flex;overflow-x:auto;scroll-snap-type:x proximity;padding-bottom:10px;-webkit-overflow-scrolling:touch}'+Q+'.wsh-fi li{flex:0 0 min(270px,72vw);scroll-snap-align:start}'+
K+' .wsh-serie.wsh-vz{min-height:calc(590px + 57vw)}'+K+' #faixa-sobreviventes.wsh-vz{min-height:calc(500px + 57vw)}'+K+' .wsh-plano.wsh-vz{min-height:1450px}}'+
'@media (max-width:640px){'+Q+'.wsh-sv{gap:8px}'+Q+'.wsh-sv a{grid-template-columns:36px minmax(0,1fr);gap:10px;padding:10px;align-items:center;min-height:64px}'+Q+'.wsh-sv i{width:36px;height:36px}'+Q+'.wsh-sv b{font-size:14.5px}'+Q+'.wsh-sv span span{display:none}'+Q+'.wsh-ca li:nth-child(n+5){display:none}'+Q+'.wsh-sh{display:none}'+Q+'.wsh-qu{gap:10px}'+Q+'.wsh-qu .x{padding:10px}'+Q+'.wsh-qu .x>b{font-size:15px}'+Q+'.wsh-r{font-size:16px}'+Q+'.wsh-nav{gap:4px 8px;justify-content:space-between}'+
K+' .wsh-serie.wsh-vz{min-height:calc(745px + 57vw)}'+K+' #faixa-sobreviventes.wsh-vz{min-height:calc(615px + 57vw)}'+K+' .wsh-plano.wsh-vz{min-height:1260px}}'+
'@media (max-width:1180px){'+
K+' .wsh-trib.wsh-vz{min-height:945px}'+
'}'+
'@media (max-width:991px){'+
Q+'.wsh-t3{grid-template-columns:repeat(2,minmax(0,1fr))}'+
Q+'.wsh-t6{grid-template-columns:repeat(2,minmax(0,1fr))}'+
Q+'.wsh-t3 li:first-child{grid-column:1/-1}'+
Q+'.wsh-t3 li:first-child a:has(.f){display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);align-items:center}'+
K+' .wsh-trib.wsh-vz{min-height:calc(895px + 54vw)}'+
'}'+
'@media (max-width:640px){'+
Q+'.wsh-t3{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;scroll-padding:6px;margin:-6px;padding:6px 6px 12px;-webkit-overflow-scrolling:touch}'+
Q+'.wsh-t3 li{flex:0 0 min(300px,82%);scroll-snap-align:start}'+
Q+'.wsh-t3 li:first-child a:has(.f){display:flex;align-items:stretch}'+
Q+'.wsh-t3 .x{padding:14px 16px 18px}'+
Q+'.wsh-t3 .wsh-ch{font-size:16px}'+
Q+'.wsh-t6{grid-template-columns:minmax(0,1fr);gap:8px;margin-top:12px}'+
Q+'.wsh-t6 a{padding:12px 16px 13px}'+
K+' .wsh-trib.wsh-vz{min-height:1310px}'+
'}'+
'@media (max-width:384px){'+Q+'.wsh-sv a{grid-template-columns:32px minmax(0,1fr);gap:8px;padding:8px}'+Q+'.wsh-sv i{width:32px;height:32px}'+Q+'.wsh-sv b{font-size:13px}'+Q+'.wsh-nav{gap:4px 0}'+Q+'.wsh-cont{min-width:44px}}'+
'@media (prefers-reduced-motion:reduce){'+Q+'*{transition:none!important}'+Q+'a.wsh-fig:hover img{transform:none}}';
document.head.appendChild(st);
/* ---------- partes comuns ---------- */
function faixa(id,cl,nome){var f=document.getElementById(id);if(!f){f=document.createElement('div');f.id=id;mh.appendChild(f)}if(f.firstElementChild)return null;f.className='wsh-fx '+cl;f.setAttribute('role','region');f.setAttribute('aria-label',nome);return f}
function perto(el,fn){if(!('IntersectionObserver' in window)){fn();return}var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();fn()}},{rootMargin:'1000px 0px'});o.observe(el)}
var G={};function pega(u){return G[u]||(G[u]=fetch(W+u).then(function(r){if(!r.ok)throw 0;return r.json()}))}
function some(f){return function(e){if(window.console)console.warn('serie-home',f.id,e);if(f.parentNode)f.parentNode.removeChild(f)}}
function sorteia(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=a[i];a[i]=a[j];a[j]=x}return a}
var dados=function(){return pega('home/series-home-'+V+'-'+LG+'.json')};
/* ---------- séries ---------- */
function serie(c){var f=faixa(c.id,'wsh-serie wsh-vz',t(c.k));if(!f)return;perto(f,function(){dados().then(function(j){
 var L=j[c.c];if(!L||!L.length)throw 'sem itens';var N=L.length,i=Math.floor(Math.random()*N),url=function(x){return PF+c.path+'/'+x.s};
 f.innerHTML='<div class="wsh wsh-s'+(c.inv?' wsh-inv':'')+'"><div class="wsh-foto"><a class="wsh-fig" tabindex="-1" aria-hidden="true"><img alt="" width="800" height="500" decoding="async"></a><div class="wsh-pilha wsh-lgs">'+L.map(function(x){return '<p class="wsh-leg">'+x.leg+'</p>'}).join('')+'</div></div>'+
 '<div class="wsh-txt"><div class="wsh-kick"><img src="'+W+c.ic+'" alt="" width="44" height="44"><div><b>'+esc(t(c.k))+'</b><span>'+esc(t(c.sub))+'</span></div></div><div class="wsh-pilha wsh-its" aria-live="polite">'+
 L.map(function(x){return '<article class="wsh-it"><p class="wsh-q">'+esc(cap(x.q))+' · '+esc(x.o)+'</p><h2>'+esc(x.n)+'</h2>'+(x.t?'<p class="wsh-tag wsh-'+x.k+(c.c==='tribunal'?' wsh-bal':'')+'"><span class="wsh-lido">'+esc(t(c.c==='tribunal'?C.bal:C.sit))+'</span>'+esc(x.t)+'</p>':'')+(x.fr?'<p class="wsh-fr">'+esc(x.fr)+'</p>':'')+'<p class="wsh-r">'+esc(x.r)+'</p><div class="wsh-acts"><a class="wsh-btn" href="'+url(x)+'" aria-label="'+esc(t(c.ler)+': '+x.n)+'">'+esc(t(c.ler))+'</a><a class="wsh-all" href="'+PF+c.path+'">'+esc(t(c.all))+'&nbsp;→</a></div></article>'}).join('')+'</div>'+
 '<div class="wsh-nav"><button type="button" data-a="-1" aria-label="'+esc(t(c.ant))+'">'+sv('M15 5l-7 7 7 7')+'</button><span class="wsh-cont"></span><button type="button" data-a="1" aria-label="'+esc(t(c.prox))+'">'+sv('M9 5l7 7-7 7')+'</button><button type="button" data-a="r" title="'+esc(t(C.rndl))+'">'+sv('M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5')+'<span>'+esc(t(C.rnd))+'</span></button><button type="button" data-a="s" aria-expanded="false" aria-label="'+esc(t(C.sh))+'">'+sv('M4 13v6a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-6M16 7l-4-4-4 4M12 3v12')+'<span class="wsh-sh">'+esc(t(C.sh))+'</span></button><div class="wsh-menu" hidden></div></div></div></div>';
 var A=f.querySelector('.wsh-fig'),IM=A.querySelector('img'),its=f.querySelectorAll('.wsh-it'),lgs=f.querySelectorAll('.wsh-leg'),M=f.querySelector('.wsh-menu'),bs=f.querySelector('[data-a=s]'),vez=0;
 function foto(x){return W+'leves-h/'+x.f+'-800.webp'}
 function mostra(){var x=L[i],n=++vez;[its,lgs].forEach(function(g){[].forEach.call(g,function(e,k){e.classList.toggle('on',k===i);if(k===i)e.removeAttribute('aria-hidden');else e.setAttribute('aria-hidden','true')})});
  A.href=url(x);A.classList.add('troca');IM.onload=IM.onerror=function(){if(n===vez)A.classList.remove('troca')};IM.src=foto(x);IM.alt=x.alt;IM.style.objectPosition=x.p||'50% 50%';if(IM.complete)A.classList.remove('troca');
  f.querySelector('.wsh-cont').textContent=(i+1)+' / '+N;M.hidden=true;bs.setAttribute('aria-expanded','false')}
 function ir(k){i=(k+N)%N;mostra()}
 f.querySelector('.wsh-nav').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var a=b.getAttribute('data-a'),x=L[i],u=location.origin+url(x),eu=encodeURIComponent(u),en=encodeURIComponent(x.n);
  if(a==='r'){var k=Math.floor(Math.random()*(N-1));ir(k>=i?k+1:k)}else if(a==='1'||a==='-1')ir(i+ +a);
  else if(a==='s'){if(navigator.share){navigator.share({title:x.n,text:x.r,url:u}).catch(function(){});return}
   M.innerHTML='<a target="_blank" rel="noopener" href="https://wa.me/?text='+en+'%20'+eu+'">WhatsApp</a><a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u='+eu+'">Facebook</a><a target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?text='+en+'&url='+eu+'">X</a><a href="mailto:?subject='+en+'&body='+eu+'">'+esc(t(C.mail))+'</a><button type="button" data-a="c">'+esc(t(C.cop))+'</button>';M.hidden=!M.hidden;bs.setAttribute('aria-expanded',String(!M.hidden))}
  else if(a==='c'){var ok=function(){b.textContent=t(C.ok)};if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok,function(){window.prompt(t(C.cop),u)});else window.prompt(t(C.cop),u)}});
 var x0=null;A.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});A.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>50){e.preventDefault();ir(i+(d<0?1:-1))}});
 mostra();f.classList.remove('wsh-vz')}).catch(some(f))})}
/* ---------- O Tribunal da História (1.3.0): 3 casos com foto, 6 só de texto e a ligação para todos ----------
   A lista vem da própria página de entrada (/court-of-history, do mais novo para o mais velho): caso novo entra sozinho.
   Se a página não responder, valem os 6 casos do series-home-*.json; se nem ele, a faixa some. */
var TRIB={c:'tribunal',id:'faixa-tribunal',path:'/court-of-history',ic:'icones-cabecalho/tribunal-1.svg',k:['O Tribunal da História','The Court of History','El Tribunal de la Historia','Le Tribunal de l’Histoire'],sub:['Quem tem razão?','Who’s right?','¿Quién tiene razón?','Qui a raison\u00a0?'],
 ler:['Ler o caso','Read the case','Leer el caso','Lire l’affaire'],all:['Todos os casos','All cases','Todos los casos','Toutes les affaires'],ant:['Caso anterior','Previous case','Caso anterior','Affaire précédente'],prox:['Próximo caso','Next case','Siguiente caso','Affaire suivante']},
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
/* ---------- serviços: só texto e desenho, sem baixar nada ---------- */
function servicos(){var f=faixa('faixa-servicos','wsh-servicos',t(X.srvH));if(!f)return;f.innerHTML='<div class="wsh"><div class="wsh-top"><div><h2>'+esc(t(X.srvH))+'</h2><p>'+esc(t(X.srvP))+'</p></div></div><ul class="wsh-sv">'+SRV.map(function(s){return '<li><a href="'+PF+s[0]+'"><i>'+sv('',s[1])+'</i><span><b>'+esc(t(s[2]))+'</b><span>'+esc(t(s[3]))+'</span></span></a></li>'}).join('')+'</ul></div>'}
/* ---------- para onde ir no mês + próximas datas do calendário ---------- */
function planeje(){var f=faixa('faixa-planeje','wsh-plano wsh-vz',t(X.pl));if(!f)return;perto(f,function(){Promise.all([pega('quando/meses-3-'+LG+'.json'),pega('calendario/eventos-2027-1.json')]).then(function(r){
 var h=new Date(),m=(h.getMonth()+(h.getDate()>15?1:0))%12,nm=new Date(2027,m,15).toLocaleDateString(LOC,{month:'long'}),R={},P={},hoje=h.getFullYear()+'-'+('0'+(h.getMonth()+1)).slice(-2)+'-'+('0'+h.getDate()).slice(-2);
 var bons=sorteia(r[0].d.filter(function(d){return d.f&&!d.a&&d.m[m]==='h'})).sort(function(a,b){return (b.t?1:0)-(a.t?1:0)}),D=bons.filter(function(d){if(R[d.r]||P[d.p[0]])return false;R[d.r]=P[d.p[0]]=1;return true}).slice(0,4);
 bons.forEach(function(d){if(D.length<4&&D.indexOf(d)<0)D.push(d)});
 var E=r[1].e.filter(function(e){return e.b>=hoje}).sort(function(a,b){return a.a<b.a?-1:1}).slice(0,7);if(!D.length)throw 'sem lugares';
 var dt=function(s,o){return new Date(s+'T12:00:00').toLocaleDateString(LOC,o)};
 f.innerHTML='<div class="wsh wsh-pl"'+(E.length?'':' style="grid-template-columns:minmax(0,1fr)"')+'><div><div class="wsh-top"><h2>'+esc(t(X.quH).replace('%m',nm))+'</h2><a class="wsh-all" href="'+PF+'/when-to-go">'+esc(t(X.quA))+'&nbsp;→</a></div><ul class="wsh-qu">'+D.map(function(d){var x=d.t||d.k;return '<li><a href="'+PF+'/destinations/'+d.s+'"><span class="f"><img src="'+W+'quando/f/'+d.s+'.webp" alt="" width="480" height="300" loading="lazy" decoding="async"></span><span class="x"><span>'+esc(d.p.slice(0,2).join(', '))+'</span><b>'+esc(d.n)+'</b>'+(x?'<span>'+esc(cap(x))+'</span>':'')+'</span></a></li>'}).join('')+'</ul><p class="wsh-n">'+esc(t(X.quN))+'</p></div>'+
 (E.length?'<div><div class="wsh-top"><h2>'+esc(t(X.caH))+'</h2></div><ul class="wsh-ca">'+E.map(function(e){return '<li><time datetime="'+e.a+'"><b>'+(+e.a.slice(8))+'</b>'+esc(dt(e.a,{month:'short'}).replace('.',''))+'</time><div><b>'+esc(t(e.n))+'</b><span>'+esc(t(e.l))+'</span></div></li>'}).join('')+'</ul><a class="wsh-all" href="'+PF+'/adventure-calendar">'+esc(t(X.caA))+'&nbsp;→</a><p class="wsh-n" style="margin-top:4px">'+esc(t(X.caN).replace('%d',dt(r[1].conferido,{day:'numeric',month:'long',year:'numeric'})))+'</p></div>':'')+'</div>';
 f.classList.remove('wsh-vz')}).catch(some(f))})}
/* ---------- filmes ---------- */
function filmes(){var f=faixa('faixa-filmes','wsh-filmes wsh-vz',t(X.fiH));if(!f)return;perto(f,function(){dados().then(function(j){
 f.innerHTML='<div class="wsh"><div class="wsh-top"><div><h2>'+esc(t(X.fiH))+'</h2><p>'+esc(t(X.fiP))+'</p></div><a class="wsh-all" href="'+PF+'/content/film-library">'+esc(t(X.fiA))+'&nbsp;→</a></div><ul class="wsh-fi">'+sorteia(j.filmes).slice(0,5).map(function(x){return '<li><a href="'+PF+'/films/'+x.s+'"><span class="f"><img src="'+W+'filmes/capas/'+x.s+'-480.webp" alt="'+esc(x.alt)+'" width="480" height="300" loading="lazy" decoding="async"></span><span class="x"><span>'+esc(x.a)+'</span><b>'+esc(x.n)+'</b></span></a></li>'}).join('')+'</ul></div>';
 f.classList.remove('wsh-vz')}).catch(some(f))})}
function go(){servicos();tribunal();SER.forEach(serie);planeje();filmes()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
