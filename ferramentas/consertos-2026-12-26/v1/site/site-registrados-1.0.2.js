/* WAS site-registrados 1.0.2 (26/12/2026) = 1.0.1 + o criador de links (xclinks2) não liga mais nomes iguais de lugares diferentes: a cidade de Perito Moreno ia para a geleira, San Salvador (capital de El Salvador) para a ilha das Bahamas, "El Salvador" para Salvador da Bahia, Kingston (Jamaica) para a Ilha Norfolk, San Basilio de Palenque para Palenque (México), San Luis Potosí para Potosí (Bolívia), "Le Cap-Haïtien" para a Cidade do Cabo, o verbo "Fez" para a medina de Fez. Só muda esse bloco. Desfazer: voltar para site-registrados-1.0.1.js. Nunca editar: fazer versão nova. */
/* WAS site-registrados 1.0.1 (25/12/2026, chat 77) = 1.0.0 + francês em was_galeria_autor_data: nas galerias em /fr, a data e o "Por" saíam em português e o link do fotógrafo ia para a página em português. Só muda esse bloco. Desfazer: voltar para site-registrados-1.0.0.js. Nunca editar: fazer versão nova. */
/* WAS site-registrados 1.0.0 (21/12/2026, chat 70; pedido do Alberto: economia de trafego do Webflow). Scripts do site inteiro (rodape). Mesmo conteudo dos scripts registrados que vinham do CDN do Webflow, um apos o outro, na mesma ordem, cada um isolado em try/catch: wasseletoridioma-1.0.0.js, was_galeria_autor_data-1.0.1.js, was_setas_lightbox-1.2.0.js, was_tela_cheia_fotos-1.1.0.js, xclinks2-1.0.1.js, xcfotografos-1.2.1.js, wassugestao-1.0.13.js, xcparecidos1-1.0.2.js, xcparecidos2-1.0.2.js, waslinkfix-1.0.0.js, xclinks1-1.0.4.js. Nunca editar: fazer versao nova. Desfazer: backup-webflow/scripts-registrados-2026-12-21/LEIA.md */
/* ---- wasseletoridioma-1.0.0.js ---- */
try{
/* WAS 26/11: seletor de idioma do menu v2 nao fecha sozinho ao levar o mouse ate a lista (so fecha com clique fora, Esc ou novo clique). */
(function(){function op(){var u=document.querySelector('.wn-lang ul');return u&&!u.hidden}
function g(ev){var t=ev.target;if(!op()||!t.matches)return;if(t.matches('.wn-bar,.wn-mega,.wn-i'))ev.stopImmediatePropagation()}
document.addEventListener('mouseleave',g,true);document.addEventListener('mouseenter',g,true);
var s=document.createElement('style');s.textContent='.wn-lang ul::before{content:"";position:absolute;left:0;right:0;top:-14px;height:14px}';document.head.appendChild(s)})();
}catch(e){if(window.console)console.error("WAS wasseletoridioma-1.0.0.js",e)}
/* ---- was_galeria_autor_data-1.0.1.js ---- */
try{
(function(){function go(){
var L=(location.pathname.match(/^\/(en|es|fr)\//)||[])[1]||'pt';
var s=document.createElement('style');s.textContent='@media (max-width:767px){.cpg-galerias-authorcopyright{text-align:center!important;padding-left:16px!important;padding-right:16px!important}}.cpg-galerias-fotografo-link.was-azul .cpg-galerias-fotografo-nome{color:#64aaff!important;text-decoration:underline;text-decoration-color:rgba(100,170,255,.55);text-underline-offset:3px}';document.body.appendChild(s);
var a=document.querySelector('.cpg-galerias-fotografo-link'),n=a&&a.querySelector('.cpg-galerias-fotografo-nome');
if(a){var po=a.querySelector('.cpg-galerias-fotografo-por');if(po&&L==='en')po.textContent='By ';if(po&&L==='fr')po.textContent='Par ';if(!n||!n.textContent.trim()){a.style.display='none'}else{var h=a.getAttribute('href')||'',m=h.match(/\/autores\/([^\/?#]+)/);
if(m&&!/varios/.test(m[1])){var p=(L==='pt'?'':'/'+L)+'/aventureiros-e-exploradores/'+m[1];fetch(p,{method:'HEAD'}).then(function(r){if(r.ok){a.setAttribute('href',p);a.classList.add('was-azul')}}).catch(function(){})}}}
var d=document.querySelector('.cpg-galerias-datadepublicacao'),t=d&&d.textContent.trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
if(t){var dt=new Date(Date.UTC(+t[1],+t[2]-1,+t[3]));d.textContent=new Intl.DateTimeFormat({pt:'pt-BR',en:'en-US',es:'es-ES',fr:'fr-FR'}[L],{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}).format(dt);if(L==='fr')d.textContent=d.textContent.replace(/^1 /,'1er ')}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
}catch(e){if(window.console)console.error("WAS was_galeria_autor_data-1.0.1.js",e)}
/* ---- was_setas_lightbox-1.2.0.js ---- */
try{
(function(){var css='.ds-lb button,.galx button{background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;outline:none!important;color:rgba(255,255,255,.8)!important;transition:color .2s}.ds-lb button{width:76px!important;height:76px!important;display:flex!important;align-items:center;justify-content:center;font-size:0!important;line-height:0!important}.ds-lb .ds-lb-x{width:52px!important;height:52px!important}.ds-lb-p,.ds-lb-nx{margin-top:-38px!important}.ds-lb button svg,.galx button svg{transition:transform .2s;pointer-events:none}.ds-lb button svg{width:60px;height:60px}.ds-lb .ds-lb-x svg{width:34px;height:34px}.ds-lb button:hover,.galx button:hover{color:#fff!important;background:none!important}.ds-lb button:hover svg,.galx button:hover svg{transform:scale(1.18)}@media (max-width:767px){.ds-lb-p,.ds-lb-nx{margin-top:0!important;bottom:4px!important}}.galx figure{flex:1 1 0;min-height:0;width:100%;justify-content:center}.galx.galx.galx img,.ds-lb.ds-lb .ds-lb-img{flex:0 1 auto;min-height:0;max-height:100%!important;max-width:100%!important;object-fit:contain;margin:auto 0!important}.galx figcaption,.ds-lb-cap{flex:none;max-height:40%;overflow-y:auto;margin-top:0!important}.ds-lb-n{flex:none}';
var P={'ds-lb-x':'M6 6l12 12M18 6L6 18','ds-lb-p':'M15.5 5l-7 7 7 7','ds-lb-nx':'M8.5 5l7 7-7 7'};
function go(){if(!document.getElementById('was-setas')){var s=document.createElement('style');s.id='was-setas';s.textContent=css;document.body.appendChild(s);}
document.querySelectorAll('.ds-lb button').forEach(function(b){if(b.querySelector('svg'))return;for(var k in P)if(b.classList.contains(k))b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+P[k]+'" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';});}
if(document.readyState==='complete')go();else window.addEventListener('load',go);setTimeout(go,2000);})();
}catch(e){if(window.console)console.error("WAS was_setas_lightbox-1.2.0.js",e)}
/* ---- was_tela_cheia_fotos-1.1.0.js ---- */
try{
(function(){var T='.ds-lb-n,.gx-c,button';var css=T.split(',').map(function(s){return '.was-fs '+s}).join(',')+'{transition:opacity .35s}'+T.split(',').map(function(s){return '.was-fs.was-idle '+s}).join(',')+'{opacity:0!important;pointer-events:none}.was-fs.was-idle{cursor:none}.was-fs{background:#000!important}.was-fs .ds-lb-img,.was-fs.galx img{max-height:calc(100vh - 96px)!important}';
var fine=matchMedia('(hover:hover) and (pointer:fine)').matches,tm;
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement}
function idle(el,on){el.classList.toggle('was-idle',on)}
function wake(el){if(!fine)return;idle(el,false);clearTimeout(tm);tm=setTimeout(function(){idle(el,true)},2500)}
function prep(el){if(el.__fs)return;el.__fs=1;
new MutationObserver(function(){var on=el.classList.contains('on');
if(on&&!fsEl()){var r=el.requestFullscreen||el.webkitRequestFullscreen;if(r){try{var p=r.call(el);if(p&&p.catch)p.catch(function(){})}catch(e){}}}
if(!on&&fsEl()===el){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}}).observe(el,{attributes:true,attributeFilter:['class']});
function ch(){var f=fsEl()===el;el.classList.toggle('was-fs',f);if(f)wake(el);else{idle(el,false);if(el.classList.contains('on')){var x=el.querySelector('.ds-lb-x,.gx-x');if(x)x.click()}}}
document.addEventListener('fullscreenchange',ch);document.addEventListener('webkitfullscreenchange',ch);
el.addEventListener('mousemove',function(){wake(el)});
document.addEventListener('keydown',function(e){if(el.classList.contains('was-fs')&&/Arrow/.test(e.key)){clearTimeout(tm);idle(el,true)}})}
function go(){if(!document.getElementById('was-fs-css')){var s=document.createElement('style');s.id='was-fs-css';s.textContent=css;document.body.appendChild(s)}document.querySelectorAll('.ds-lb,.galx').forEach(prep)}
if(document.readyState==='complete')go();else window.addEventListener('load',go);setTimeout(go,2500)})();
}catch(e){if(window.console)console.error("WAS was_tela_cheia_fotos-1.1.0.js",e)}
/* ---- xclinks2-1.0.2.js (= 1.0.1 + homônimos) ---- */
try{
(function(){
/* 1.0.2: homônimos. hom() diz "não ligar" quando o nome é de outra coisa: b = texto antes, a = depois, p = parágrafo inteiro, e = página atual. */
var HM={
'Perito Moreno':function(b,a,p,e){return e=='/destinations/cueva-de-las-manos'||/(cidade|ciudad|localidade|localidad|munic[ií]pio|town|city|ville|village|pueblo)\s+(de|of)\s+$/i.test(b)||/(Parque Nacional|Parc national|National Park)\s+$/i.test(b)||/^\s+National Park/.test(a)||/Francisco|Pascasio/.test(p)},
'San Salvador':function(b,a,p,e){return e=='/destinations/santa-ana-volcano'||/^\s+de Jujuy/.test(a)||/El Salvador|Santa Ana|Jujuy|Cabrilh?l?o|Ruta de las Flores|alca[il]?[dl]e|1\s?h\s?30/i.test(p)},
'Salvador':function(b,a){return /(^|[^\p{L}])(El|[Ll]e|[Dd]u|[Aa]u|San|S[aã]o|Saint|Jos[eé]|Llu[ií]s|Lu[ií]s)\s+$/u.test(b)||/^\s+\p{Lu}/u.test(a)||/^,\s+(Honduras|Guatemala|Nicaragua|Nicar[aá]gua)/.test(a)},
'Kingston':function(b,a,p){return !/Norfolk/.test(p)},
'Palenque':function(b,a,p,e){return e=='/destinations/cartagena-de-indias'||/San Basilio de\s+$/.test(b)||/Cartagena|Ros[aá]rio/.test(p)},
'Potosí':function(b){return /San Luis\s+$/.test(b)},
'Le Cap':function(b,a){return /^(-|\s+(Horn|Vert|Nord)(?!\p{L}))/u.test(a)},
'Churchill':function(b,a){return /(Winston|Randolph|Lord|Lady|Beaumont)\s+$/.test(b)||/^\s+\p{Lu}/u.test(a)},
'Fez':function(b){return L=='pt'&&/(^|[.!?:;…"”»–—)])\s*$/.test(b)},
'The Baths':function(b,a){return /^\s+of\s/.test(a)},
'Killarney':function(b,a){return /^\s+fern/.test(a)},
'Ilha Grande':function(b,a,p,e){return e=='/destinations/sao-luis-maranhao'||/Upaon/.test(p)},
'Saba':function(b,a,p,e){return e=='/destinations/yemen'||/Marib/.test(p)||/(kingdom of|reino de|royaume de|queen of|rainha de|reina de|reine de)\s+$/i.test(b)}
},VU=function(b,a,p){return /Haw[aá]|Hava|Santa Ana|El Salvador/.test(p)},L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
['Volcanoes National Park','Parque Nacional dos Vulcões','Parque Nacional de los Volcanes','Parque Nacional Volcanes','Parc national des Volcans'].forEach(function(n){HM[n]=VU});
function hom(n,t,i,el,me){var h=Object.prototype.hasOwnProperty.call(HM,n)&&HM[n];if(!h)return false;var r=document.createRange();r.setStart(el,0);r.setEnd(t,i);var b=r.toString(),p=el.textContent;return h(b,p.slice(b.length+n.length),p,me)}
function go(){var X=window.xcL;if(!X)return;var me=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'');
X.D().then(function(d){d=d.filter(function(r){return r[1]!=me});if(!d.length)return;
var mp={};d.sort(function(a,b){return b[0].length-a[0].length}).forEach(function(r){mp[r[0]]=r[1]});
var re=new RegExp('(?<![\\p{L}\\p{N}-])('+d.map(function(r){return r[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('|')+')(?![\\p{L}\\p{N}])','gu'),
gb=X.gb,ga=X.ga,G=/[a-z]{2}-(e|and)-[a-z]{2}|brothers$/,
no=X.no,used=new Map();
document.querySelectorAll('main p,main li,main .dw-tl-t,section p,section li,section .dw-tl-t,.w-richtext p,.w-richtext li').forEach(function(el){if(el.closest(no))return;
var sec=el.closest('section,.dw-section,.ds-sec-alt')||document.body,u=used.get(sec);if(!u){u={};used.set(sec,u)}
var w=document.createTreeWalker(el,4,null),ns=[],n;while(n=w.nextNode())if(!n.parentNode.closest('a'))ns.push(n);
ns.forEach(function(t){var s=t.nodeValue,o=0,f=document.createDocumentFragment(),hit=0,m;re.lastIndex=0;
while(m=re.exec(s)){var url=mp[m[1]];var key=G.test((url||'').split('/').pop())?url+'|'+m[1]:url;if(!url||u[key]||gb.test(s.slice(Math.max(0,m.index-30),m.index))||ga.test(s.slice(m.index+m[1].length))||hom(m[1],t,m.index,el,me))continue;
u[key]=1;hit=1;f.appendChild(document.createTextNode(s.slice(o,m.index)));var a=document.createElement('a');a.className='dw-link xc-in';a.href=X.P+url;a.textContent=m[1];f.appendChild(a);o=m.index+m[1].length}
if(hit){f.appendChild(document.createTextNode(s.slice(o)));t.parentNode.replaceChild(f,t)}})})}).catch(function(){})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
}catch(e){if(window.console)console.error("WAS xclinks2-1.0.2.js",e)}
/* ---- xcfotografos-1.2.1.js ---- */
try{
(function(){function go(){var X=window.xcL;if(!X)return;var me=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'');
X.D().then(function(d){var FX=['/explorers/frank-hurley'];d=d.filter(function(r){return (r[1].indexOf('/aventureiros-e-exploradores/')==0||FX.indexOf(r[1])>=0)&&r[1]!=me});if(!d.length)return;
var mp={};d.sort(function(a,b){return b[0].length-a[0].length}).forEach(function(r){mp[r[0]]=r[1]});
var re=new RegExp('(?<![\\p{L}\\p{N}-])('+d.map(function(r){return r[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('|')+')(?![\\p{L}\\p{N}])','gu'),
mk=/(fotos?|photos?|fotograf[ií]as?|photograph(y|s)?|cr[eé]ditos?|credits?|imagens?|images?|im[aá]gen(es)?|©)/gi;
document.querySelectorAll('figcaption,.dw-cap,.gx-cap,.dw-small,.dw-fact-v,#creditos p,#creditos li,.gx-credito').forEach(function(el){if(el.closest('a,nav,header,.wn,.ds-card,.dw-card'))return;
var cap=el.matches('figcaption,.dw-cap,.gx-cap'),st=0;
if(cap){var full=el.textContent,mm,lastEnd=-1;mk.lastIndex=0;while(mm=mk.exec(full))lastEnd=mm.index;if(lastEnd<0)return;st=lastEnd}
var w=document.createTreeWalker(el,4,null),ns=[],n,pos=0;while(n=w.nextNode()){if(!n.parentNode.closest('a'))ns.push([n,pos]);pos+=n.nodeValue.length}
ns.forEach(function(p){var t=p[0],base=p[1],s=t.nodeValue,o=0,f=document.createDocumentFragment(),hit=0,m;re.lastIndex=0;
while(m=re.exec(s)){if(base+m.index<st)continue;hit=1;f.appendChild(document.createTextNode(s.slice(o,m.index)));var a=document.createElement('a');a.className='dw-link xc-foto';a.href=X.P+mp[m[1]];a.textContent=m[1];f.appendChild(a);o=m.index+m[1].length}
if(hit){f.appendChild(document.createTextNode(s.slice(o)));t.parentNode.replaceChild(f,t)}})})}).catch(function(){})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
}catch(e){if(window.console)console.error("WAS xcfotografos-1.2.1.js",e)}
/* ---- wassugestao-1.0.13.js ---- */
try{
/* wassugestao 1.0.13 (04/12/2026): igual a 1.0.12, mas carrega sugestao-1.0.11.js (sem o desvio de /on-this-day). Desfazer: voltar a 1.0.12. */
(function(){var P='/v1/sugestao/sugestao-1.0.11.js',U=['https://was-mapa-dados.albertoandrich.workers.dev'+P,'https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@060f2fb735f3aaa32d79f3174469dfec262c7b23'+P,'https://was-mapa-dados.albertoandrich.workers.dev/v1/sugestao/sugestao-1.0.10.js'],
R=[["es:'Este día en la aventura'}",",fr:'Ce jour-là dans l’aventure'}"],["es:'Récords y extremos'}",",fr:'Records et extrêmes'}"],["es:'Percances de la Aventura'}",",fr:'Galères de l’aventure'}"],["es:'Descubrimientos por Casualidad'}",",fr:'Découvertes par hasard'}"],["es:'nuevo'}",",fr:'nouveau'}"],["porque:'Relacionada con lo que viste en el sitio'}}","},fr:{h:'Suggestion pour vous',mundo:'Reportage',explorers:'Explorateur',destinations:'Destination',porque:'En lien avec ce que vous avez vu sur le site'}}"]];
function fr(t){t=t.split('(en|es)').join('(en|es|fr)');R.forEach(function(r){t=t.split(r[0]).join(r[0].slice(0,-(r[1].charAt(0)==='}'?2:1))+r[1])});return t}
function go(i){fetch(U[i]).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){if(t.indexOf('__wasSugestao')<0)throw 0;t=fr(t);var s=document.createElement('script');s.src=URL.createObjectURL(new Blob([t],{type:'text/javascript'}));document.body.appendChild(s)}).catch(function(){if(i+1<U.length)go(i+1)})}go(0)})();
}catch(e){if(window.console)console.error("WAS wassugestao-1.0.13.js",e)}
/* ---- xcparecidos1-1.0.2.js ---- */
try{
!function(){var e=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||"",t=e?"/"+e:"",a=/ (parque|parc|national|nacional|natural|estadual|state|park|reserva|reserve|game|marinho|marine|monte|mount|mont|vulcao|volcan|volcano|do|da|de|dos|das|del|di|du|e|y|and|of|the|o|a|el|la|los|las) /g;function r(e){return(e=" "+(e||"").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/[^a-z0-9]+/g," ")+" ").replace(a," ").replace(a," ").replace(/\s+/g," ").trim()}window.xcP={P:t,N:r,T:{"":["Conhe\xe7a o destino ›","A WAS ainda n\xe3o produziu material sobre este lugar."],en:["Discover the place ›","WAS has not yet published anything about this place."],es:["Conoce el destino ›","La WAS todav\xeda no ha publicado material sobre este lugar."],fr:["D\xe9couvrir la destination\xa0›","La WAS n’a encore rien publi\xe9 sur ce lieu."]}[e],D:function(){var a="xcl2"+e,n=null;try{n=JSON.parse(sessionStorage.getItem(a))}catch(e){}return n?Promise.resolve(n):fetch(t+"/dados-lugares").then((function(e){if(!e.ok)throw 0;return e.text()})).then((function(e){var t=(new DOMParser).parseFromString(e,"text/html");n=[].map.call(t.querySelectorAll("[data-xs]"),(function(e){var t=e.querySelector("img");return[e.getAttribute("data-xs"),[e.getAttribute("data-xn")].concat((e.getAttribute("data-xa")||"").split(/[,;]/)).map(r).filter(Boolean),t&&!/placeholder/.test(t.src)?t.getAttribute("src"):""]}));var o={};try{o=JSON.parse(t.getElementById("xc-var").textContent)}catch(e){}n.forEach((function(e){(o["/destinations/"+e[0]]||[]).forEach((function(t){e[1].push(r(t))}))}));try{sessionStorage.setItem(a,JSON.stringify(n))}catch(e){}return n}))}}}();
}catch(e){if(window.console)console.error("WAS xcparecidos1-1.0.2.js",e)}
/* ---- xcparecidos2-1.0.2.js ---- */
try{
!function(){function e(){var e=window.xcP;if(e){var t=e.N,n=e.T,a=[].find.call(document.querySelectorAll("h2"),(function(e){return/parecid|similar|similaire/i.test(e.textContent)}));if(a){var r=(a.closest(".dw-wrap")||a.parentNode).querySelectorAll(".ds-card");if(r.length){var c=document.createElement("style");c.textContent=".xc-nota{font-size:13px;line-height:1.45;color:#8a929c;margin:12px 0 0;font-style:italic}",document.head.appendChild(c),e.D().then((function(a){var c=location.pathname.split("/").pop();r.forEach((function(r){var i=r.querySelector(".ds-card-body")||r,o=r.querySelector("h3"),d=t(o&&o.textContent),l=((r.getAttribute("href")||"").match(/\/destinations\/([^\/?#]+)/)||[])[1],s=null;if(a.forEach((function(e){!s&&l&&e[0]==l&&(s=e)})),!s&&d&&a.forEach((function(e){s||e[1].forEach((function(t){!s&&(t==d||t.length>4&&(" "+d+" ").indexOf(" "+t+" ")>=0)&&(s=e)}))})),s&&s[0]!=c){if(s[2]&&!r.querySelector("img")){var f=document.createElement("img");f.className="ds-card-img",f.src=s[2],f.loading="lazy",f.alt=o?o.textContent:"",r.insertBefore(f,r.firstChild)}if(!r.matches("a")){var m=document.createElement("a");for(m.className=r.className+" ds-card-link",m.href=e.P+"/destinations/"+s[0];r.firstChild;)m.appendChild(r.firstChild);r.parentNode.replaceChild(m,r),m.querySelector(".ds-more")||i.insertAdjacentHTML("beforeend",'<div class="ds-more">'+n[0]+"</div>")}}else{if(l&&!s){var h=document.createElement("div");for(h.className=r.className.replace(/\s*ds-card-link/,"");r.firstChild;)h.appendChild(r.firstChild);r.parentNode.replaceChild(h,r);var u=(r=h).querySelector(".ds-more");u&&u.remove()}r.matches("a")||i.insertAdjacentHTML("beforeend",'<p class="xc-nota">'+n[1]+"</p>")}}))})).catch((function(){}))}}}}"loading"==document.readyState?document.addEventListener("DOMContentLoaded",e):e()}();
}catch(e){if(window.console)console.error("WAS xcparecidos2-1.0.2.js",e)}
/* ---- waslinkfix-1.0.0.js ---- */
try{
(function(){var D={"cristovao-colombo":"christopher-columbus","fernao-de-magalhaes":"ferdinand-magellan","marechal-rondon":"candido-rondon"},X={'/mundo-was/grandes-reportagens':'#materias-home','/aventureiros-e-exploradores':'/mundo-was/exploradores-e-aventureiros','/explorers/robert-mcclure':'/destinations/northwest-passage'};'john-franklin roald-amundsen marco-polo zheng-he bartolomeu-dias vasco-da-gama pedro-alvares-cabral abel-tasman james-cook charles-darwin thor-heyerdahl ibn-battuta fridtjof-nansen robert-falcon-scott ernest-shackleton robert-peary jacques-cartier alexander-von-humboldt david-livingstone richard-burton henry-morton-stanley umberto-nobile charles-lindbergh richard-byrd amelia-earhart'.split(' ').forEach(function(s){D[s]=s});var L=(location.pathname.match(/^\/(en|es|fr)(\/|$)/)||[])[1];function f(){var as=document.querySelectorAll('a[href^="/"]');for(var i=0;i<as.length;i++){var a=as[i],m=a.getAttribute('href').match(/^(\/(?:en|es|fr))?(\/[^#?]*)(.*)$/);if(!m)continue;var p=m[1]||(L?'/'+L:''),n=X[m[2]],k=m[2].match(/^\/mundo-was\/([^\/]+)$/);if(!n&&k&&D[k[1]])n='/explorers/'+D[k[1]];if(n)a.setAttribute('href',(n.charAt(0)=='#'?(p||'/')+n:p+n+m[3]))}}if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',f);else f();setTimeout(f,2500)})();
}catch(e){if(window.console)console.error("WAS waslinkfix-1.0.0.js",e)}
/* ---- xclinks1-1.0.4.js ---- */
try{
(function(){var L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'',P=L?'/'+L:'';window.xcL={P:P,gb:/(corrente|estreito|mar|aeroporto|marechal|ba[ií]a|cabo|ilhas?|rio|geleira|terra|canal|monte|pico|lago|fiorde|vale|passagem|current|strait|sea|bay|cape|islands?|glacier|river|land|channel|mount|lake|fjord|valley|corriente|estrecho|aeropuerto|glaciar|isla|r[ií]o|tierra|lago|valle)\s+((de|do|da|del|of|the)\s+)?$/i,ga:/^\s+(Current|Glacier|Strait|Sea|Bay|River|Islands?|Airport|Land|Channel|Mountains?|Lake|Fjord|Range|Peak)\b/,no:'a,h1,h2,h3,h4,h5,h6,nav,header,footer,button,figcaption,.wn,.dw-cap,.dw-small,.ds-card,.dw-card,.dw-facts,.dw-stats,.dw-nav,.w-dyn-item,[data-xc],#creditos,.xc-nota,.w-condition-invisible',D:function(){var k='xclx5'+L,d;try{d=JSON.parse(sessionStorage.getItem(k))}catch(e){}if(d)return Promise.resolve(d);return fetch(P+'/dados-lugares').then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){var x=new DOMParser().parseFromString(t,'text/html'),ok={},m={};function add(u,n){n=(n||'').trim();if(n.length>3&&!m[n])m[n]=u}x.querySelectorAll('[data-xs]').forEach(function(e){var u='/destinations/'+e.getAttribute('data-xs');ok[u]=1;add(u,e.getAttribute('data-xn'))});x.querySelectorAll('[data-xe]').forEach(function(e){var u='/explorers/'+e.getAttribute('data-xe');ok[u]=1;add(u,e.getAttribute('data-xn'))});var v={};try{v=JSON.parse(x.getElementById('xc-var').textContent)}catch(e){}return fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/links/grupos.json').then(function(r){return r.json()}).catch(function(){return{}}).then(function(G){var g=G.v||{},o=G.o||{};Object.keys(g).forEach(function(u){v[u]=(v[u]||[]).concat(g[u])});Object.keys(v).forEach(function(u){if(ok[u]||/^\/(mundo-was|aventureiros-e-exploradores)\//.test(u))v[u].forEach(function(n){add(u,n)})});for(var n in o)if(ok[o[n]])m[n]=o[n];d=Object.keys(m).map(function(n){return[n,m[n]]});try{sessionStorage.setItem(k,JSON.stringify(d))}catch(e){}return d})})}}})();
}catch(e){if(window.console)console.error("WAS xclinks1-1.0.4.js",e)}
