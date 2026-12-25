/* home-plantao-1.0.8 (25/12/2026, chat 77): = 1.0.7 + barra de rolagem da fileira de cartões na cor do tema (antes branca no escuro). Só cor: tamanho e layout iguais. Desfazer: voltar para 1.0.7. */
/* home-plantao-1.0.7 (25/12/2026, chat 76): = 1.0.6 + corte da foto pelo rosto (campo "foco" de notas.json). Desfazer: voltar para 1.0.6. */
/* Plantão WAS na home 1.0.6 (21/12/2026, chat "WAS Inicial 64"): = 1.0.5 + os 2 destaques grandes não usam notas de História (as automáticas "Há X anos" ficam no card História). Desfazer: voltar o script registrado wasplantaohome para 1.0.5.
 Plantão WAS na home 1.0.5 (20/12/2026 22h32, chat "WAS Inicial 62", pedido do Alberto 22h32): = 1.0.4 sem a faixa colorida no alto dos cards (a cor fica só no nome da categoria). Desfazer: voltar o script registrado wasplantaohome para 1.0.4.
   Plantão WAS na home 1.0.4 (20/12/2026 21h57, chat "WAS Inicial 62", pedido do Alberto 21h56): = 1.0.3 + selo "Ao vivo" todo vermelho, 28 px de altura, texto branco menor (10 px) e bolinha branca piscando. Desfazer: voltar o script registrado wasplantaohome para 1.0.3.
   Plantão WAS na home 1.0.3 (20/12/2026 21h55, chat "WAS Inicial 62", pedido do Alberto 21h55): = 1.0.2 + o painel nunca passa da largura do Mapa da aventura: mede a imagem do Mapa (.wascapa-img, 1440 px em telas largas, centralizada) e usa a mesma largura e posição (em telas largas antes esticava até a borda). Quando o Mapa ocupa a tela toda, deixa 16 px de respiro dos lados. Desfazer: voltar o script registrado wasplantaohome para 1.0.2.
   Plantão WAS na home 1.0.2 (20/12/2026 21h42, chat "WAS Inicial 62", pedidos do Alberto 21h39): = 1.0.1 + largura igual à do Mapa e da grande reportagem logo abaixo (margem de 40 px de cada lado, sem limite de largura) e selo "Ao vivo" menor (22 px, nunca mais alto que o título). Desfazer: voltar o script registrado wasplantaohome para 1.0.0.
   Plantão WAS na home 1.0.1 (20/12/2026 21h35, chat "WAS Inicial 62", pedido do Alberto 21h34): = 1.0.0 + categoria Ciência e 6 cards embaixo (Terra, Oceanos, Espaço, Aventura, História, Ciência). Desfazer: voltar o script registrado wasplantaohome para 1.0.0.
   Plantão WAS na home 1.0.0 (20/12/2026 21h30, chat "WAS Inicial 62", pedido do Alberto 21h14): painel logo abaixo do Mapa da aventura (2º item da home, antes de #materias-home, fora do rodízio).
   2 destaques grandes (as 2 notas mais recentes com foto, de qualquer tema) + fileira de 5 cards pequenos, um de cada tema (Terra, Oceanos, Espaço, Aventura, História), sem repetir os de cima.
   Cada card leva à nota na página /news-now (#n-id). Dados: v1/plantao/notas.json. Cor de fundo 3 da home (diferente do Mapa e da 1ª seção do rodízio). Temas claro e escuro com regras de 3 IDs.
   Desfazer: apagar a linha deste script no rodapé da Home. */
(function(){
if(window.__wasHomePlantao105)return;window.__wasHomePlantao105=1;window.__wasHomePlantao104=1;window.__wasHomePlantao103=1;window.__wasHomePlantao102=1;window.__wasHomePlantao101=1;window.__wasHomePlantao1=1;
var BASE='https://was-mapa-dados.albertoandrich.workers.dev/v1/plantao/';
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0;
var LG=['pt','en','es','fr'],LOC=['pt-BR','en-GB','es-ES','fr-FR'],PRE=['','/en','/es','/fr'];
var T={h:['Plantão WAS','WAS Newswire','Plantão WAS','Fil WAS'],vivo:['Ao vivo','Live','En vivo','En direct'],
ver:['Ver o plantão completo','See the full newswire','Ver el plantão completo','Voir tout le fil'],
cat:{terra:['Terra','Earth','Tierra','Terre'],oceanos:['Oceanos','Oceans','Océanos','Océans'],espaco:['Espaço','Space','Espacio','Espace'],aventura:['Aventura','Adventure','Aventura','Aventure'],historia:['História','History','Historia','Histoire'],ciencia:['Ciência','Science','Ciencia','Science']}};
var CATS=['terra','oceanos','espaco','aventura','historia','ciencia'];
var ICO={
terra:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 19 9 8l4 6 3-4 5 9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="17" cy="6" r="2" fill="currentColor"/></svg>',
oceanos:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 9c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 14c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
espaco:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/><ellipse cx="12" cy="12" rx="10.5" ry="3.6" transform="rotate(-20 12 12)" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
aventura:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M12 4l7 3-7 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M5 21h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
ciencia:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="1.8" fill="currentColor"/><ellipse cx="12" cy="12" rx="10" ry="4" fill="none" stroke="currentColor" stroke-width="1.6"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)" fill="none" stroke="currentColor" stroke-width="1.6"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(-60 12 12)" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
historia:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'};
var K='html:not(#hp_a):not(#hp_b):not(#hp_c)';
function css(){if(document.getElementById('hp-css1'))return;var s=document.createElement('style');s.id='hp-css1';
var claro='--hp-sb:#857f72;--hp-bg:#efece5;--hp-card:#fffdf8;--hp-tx:#1a1d21;--hp-mu:#4a5361;--hp-bd:#d6d0c2;--hp-red:#b90000;--pl-terra:#2f6b3f;--pl-oceanos:#0a5e8f;--pl-espaco:#4b3bc4;--pl-aventura:#b33c00;--pl-historia:#7a5214;--pl-ciencia:#8a2c6d;--hp-sh:0 1px 2px rgba(0,0,0,.06),0 8px 24px rgba(40,30,10,.08)';
var escuro='--hp-sb:#647080;--hp-bg:#080b0f;--hp-card:#161b22;--hp-tx:#eef1f5;--hp-mu:#b4bcc8;--hp-bd:#2c3440;--hp-red:#ff4d42;--pl-terra:#6fcf88;--pl-oceanos:#5cc2ff;--pl-espaco:#a99cff;--pl-aventura:#ff9a5c;--pl-historia:#e3bd6e;--pl-ciencia:#f08ac8;--hp-sh:0 1px 2px rgba(0,0,0,.4),0 10px 28px rgba(0,0,0,.35)';
s.textContent='.hp{'+claro+'}html[data-tema="escuro"] .hp{'+escuro+'}'+K+'[data-tema="claro"] .hp{'+claro+'}'+K+'[data-tema="escuro"] .hp{'+escuro+'}'+
K+' .hp{background:var(--hp-bg)!important;color:var(--hp-tx)!important;padding:44px 0 48px}'+
K+' .hp *{box-sizing:border-box}'+K+' .hp :where(h2,h3,p,span,time){color:inherit;background:none}'+
K+' .hp-in{max-width:var(--hp-w,1440px);margin:0 auto;padding:0 var(--hp-p,16px)}'+
K+' .hp-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 18px;margin:0 0 20px}'+
K+' .hp-t{display:flex;align-items:center;gap:14px;margin:0}'+K+' .hp-t img{width:46px;height:46px;display:block;border-radius:4px}'+
K+' .hp-t h2{margin:0;font-size:clamp(26px,3vw,36px);line-height:1.1;font-weight:800;color:var(--hp-tx)!important}'+
K+' .hp .hp-live{display:inline-flex;align-items:center;align-self:center;gap:7px;height:28px;min-height:0;max-height:28px;box-sizing:border-box;margin:0;font:800 10px/1 inherit;letter-spacing:.1em;text-transform:uppercase;color:#fff!important;background:#c8102e!important;border:0;border-radius:999px;padding:0 12px 0 10px}'+
K+' .hp-live i{flex:none;width:7px;height:7px;border-radius:50%;background:#fff;animation:hpp 1.6s infinite}'+
'@keyframes hpp{0%{box-shadow:0 0 0 0 rgba(255,255,255,.75);opacity:1}50%{opacity:.35}70%{box-shadow:0 0 0 6px rgba(255,255,255,0)}100%{box-shadow:0 0 0 0 rgba(255,255,255,0);opacity:1}}@media (prefers-reduced-motion:reduce){.hp-live i{animation:none!important}}'+
K+' .hp a.hp-ver{display:inline-flex;align-items:center;gap:6px;min-height:42px;padding:0 18px;border-radius:999px;border:1.5px solid var(--hp-tx);color:var(--hp-tx)!important;background:transparent!important;font:700 14.5px/1 inherit;text-decoration:none!important;transition:background .2s,color .2s}'+
K+' .hp a.hp-ver:hover,'+K+' .hp a.hp-ver:focus-visible{background:var(--hp-tx)!important;color:var(--hp-bg)!important}'+
K+' .hp-big{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin:0 0 18px}'+'@media (min-width:820px){'+K+' .hp-big{grid-template-columns:1fr 1fr}}'+
K+' .hp-row{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px}'+'@media (max-width:1060px){'+K+' .hp-row{grid-template-columns:repeat(6,minmax(210px,1fr));overflow-x:auto;scrollbar-color:var(--hp-sb) transparent;scroll-snap-type:x mandatory;padding-bottom:6px}'+K+' .hp-row>a{scroll-snap-align:start}}'+
K+' .hp a.hp-c{display:flex;flex-direction:column;background:var(--hp-card)!important;border:1px solid var(--hp-bd);border-radius:12px;overflow:hidden;box-shadow:var(--hp-sh);color:var(--hp-tx)!important;text-decoration:none!important;transition:transform .25s,box-shadow .25s}'+
K+' .hp a.hp-c:hover{transform:translateY(-3px);box-shadow:0 0 0 2px var(--c),var(--hp-sh)}'+K+' .hp a.hp-c:focus-visible{outline:3px solid var(--c);outline-offset:3px}'+
K+' .hp-c figure{margin:0;background:#0b0f14;aspect-ratio:16/9;overflow:hidden}'+K+' .hp-c figure img{width:100%;height:100%;object-fit:cover;display:block}'+
K+' .hp-big .hp-c figure{aspect-ratio:16/8.5}'+
K+' .hp-b{padding:14px 16px 16px;display:flex;flex-direction:column;gap:7px;flex:1}'+K+' .hp-big .hp-b{padding:18px 20px 20px}'+
K+' .hp-k{display:inline-flex;align-items:center;gap:6px;font:800 11.5px/1 inherit;letter-spacing:.1em;text-transform:uppercase;color:var(--c)!important}'+K+' .hp-k svg{width:15px;height:15px;color:var(--c)!important}'+
K+' .hp-c h3{margin:0;font-size:16px;line-height:1.28;font-weight:800;color:var(--hp-tx)!important;display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden}'+
K+' .hp-big .hp-c h3{font-size:clamp(20px,2.1vw,25px);line-height:1.2}'+
K+' .hp-big .hp-c p{margin:0;font-size:15px;line-height:1.5;color:var(--hp-tx)!important;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'+
K+' .hp-c time{margin-top:auto;font:700 12.5px/1.2 inherit;color:var(--hp-mu)!important}'+
'@media (max-width:640px){'+K+' .hp{padding:32px 0 36px}'+K+' .hp-t img{width:38px;height:38px}}';
document.head.appendChild(s);}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function txt(n){return n.t[LG[L]]||n.t.en||n.t.pt;}
function rel(d){var s=(Date.now()-d)/1e3;try{var r=new Intl.RelativeTimeFormat(LOC[L],{numeric:'auto'});if(s<3600)return r.format(-Math.max(1,Math.round(s/60)),'minute');if(s<86400)return r.format(-Math.round(s/3600),'hour');return r.format(-Math.round(s/86400),'day');}catch(e){return new Date(d).toLocaleDateString(LOC[L]);}}
function card(n,big){var x=txt(n),d=new Date(n.data);var im=n.img?'<figure><img src="'+BASE+'img/'+esc(n.img)+'-'+(big?960:480)+'.webp" srcset="'+BASE+'img/'+esc(n.img)+'-480.webp 480w,'+BASE+'img/'+esc(n.img)+'-960.webp 960w" sizes="'+(big?'(min-width:820px) 600px,100vw':'(min-width:1060px) 200px,220px')+'" alt="'+esc(x.alt||x.titulo)+'" loading="lazy" decoding="async"'+(n.foco!=null?' style="object-position:50% '+(+n.foco)+'%"':'')+'></figure>':'';
return'<a class="hp-c" href="'+PRE[L]+'/news-now#n-'+esc(n.id)+'" style="--c:var(--pl-'+n.cat+')" lang="'+LG[L]+'">'+im+'<div class="hp-b"><span class="hp-k">'+ICO[n.cat]+esc(T.cat[n.cat][L])+'</span><h3>'+esc(x.titulo)+'</h3>'+(big&&x.resumo&&x.resumo[0]?'<p>'+esc(x.resumo[0])+'</p>':'')+'<time datetime="'+esc(n.data)+'">'+esc(rel(d))+'</time></div></a>';}
function monta(D){var box=document.getElementById('materias-home');if(!box||!box.parentNode||document.querySelector('[data-plantao="home"]'))return;css();
var ns=(D.notas||[]).filter(function(n){return n.t&&CATS.indexOf(n.cat)>=0;}).sort(function(a,b){return new Date(b.data)-new Date(a.data);});
var big=ns.filter(function(n){return n.img&&n.cat!=='historia';}).slice(0,2);if(big.length<2)big=big.concat(ns.filter(function(n){return big.indexOf(n)<0;}).slice(0,2-big.length));
var row=CATS.map(function(c){var cs=ns.filter(function(n){return n.cat===c&&big.indexOf(n)<0;});return cs.filter(function(n){return n.img;})[0]||cs[0];}).filter(Boolean);
var sec=document.createElement('section');sec.className='hp';sec.setAttribute('data-plantao','home');sec.setAttribute('aria-labelledby','hp-h');
sec.innerHTML='<div class="hp-in"><div class="hp-top"><div class="hp-t"><img src="'+BASE+'icone-plantao-1.svg" alt="" width="46" height="46"><h2 id="hp-h">'+esc(T.h[L])+'</h2><span class="hp-live"><i></i>'+esc(T.vivo[L])+'</span></div><a class="hp-ver" href="'+PRE[L]+'/news-now">'+esc(T.ver[L])+' <span aria-hidden="true">→</span></a></div>'+
'<div class="hp-big">'+big.map(function(n){return card(n,1);}).join('')+'</div><div class="hp-row">'+row.map(function(n){return card(n,0);}).join('')+'</div></div>';
box.parentNode.insertBefore(sec,box);
function mede(){var m=document.querySelector('.wascapa-img')||document.querySelector('.wascapa');var w=m?Math.round(m.getBoundingClientRect().width):1440;if(!w||w<300)w=Math.min(1440,innerWidth);var cheio=w>=document.documentElement.clientWidth-2;sec.style.setProperty('--hp-w',w+'px');sec.style.setProperty('--hp-p',cheio?'16px':'0px');}
mede();window.addEventListener('resize',mede);window.addEventListener('load',mede);setTimeout(mede,1500);}
function iniciar(){fetch(BASE+'notas.json?h='+Math.floor(Date.now()/36e5),{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(D){
if(document.getElementById('materias-home'))monta(D);else{var n=0,iv=setInterval(function(){if(document.getElementById('materias-home')||++n>20){clearInterval(iv);monta(D);}},300);}}).catch(function(){});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
