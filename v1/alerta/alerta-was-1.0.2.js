/* Alerta WAS 1.0.2 (17/12/2026 22h20): 1.0.1 + ⚠ nos links de destinos de países com aviso de viagem ou alerta vermelho (tabela destinos-paises.json) e caixa de alerta no topo da página do destino (se ela ainda não tiver a caixa .ds-alerta); a página /alerta-was aceita ?p=xx (filtra por país). Carregado no site inteiro como script registrado (não no código livre). Desfazer: remover o script do site (remove_site_script) ou voltar a 1.0.1.
   Alerta WAS 1.0.1 (17/12/2026 21h50): 1.0.0 + na página /alerta-was troca o título e os textos herdados da página de Recordes (duplicada); na Home cria a faixa sozinha, logo antes do Radar, se não houver [data-alerta="home"]. Desfazer: voltar a 1.0.0.
   Alerta WAS 1.0.0 (17/12/2026, pedido do Alberto 12h34/13h44/17h45). Página /alerta-was e faixa da Home.
   Monta dentro de [data-alerta="pagina"] ou [data-alerta="home"]; na página /alerta-was, se não houver o marcador,
   usa [data-recordes="pagina"] (a página foi duplicada da de Recordes) ou cria um bloco logo depois do cabeçalho.
   Dados: alertas.json na mesma pasta, gerado a cada 3 horas pelo GitHub Actions (ferramentas/alerta/gerar_alertas.py),
   a partir de GDACS, USGS, NOAA/NHC, Smithsonian GVP, OMS e avisos de viagem dos EUA e do Reino Unido.
   Desfazer: tirar a linha do script do rodapé da página (e da Home). */
(function(){
if(window.__wasAlerta2)return;window.__wasAlerta2=1;var SO_MARCAS=!!window.__wasAlerta;window.__wasAlerta=1;
var SRC=(document.currentScript&&document.currentScript.src)||'';
if(!/alerta-was-/.test(SRC)){var ss=document.querySelectorAll('script[src*="alerta-was-"]');if(ss.length)SRC=ss[ss.length-1].src;}
var BASE=SRC?SRC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/';
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
var LOC=['pt-BR','en-GB','es-ES','fr-FR'][L];
var T={
h1:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
kick:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
h2:['Antes de embarcar, confira duas vezes','Before you set off, check twice','Antes de embarcar, compruébelo dos veces','Avant de partir, vérifiez deux fois'],
intro:['Guerras e conflitos, avisos de viagem de governos, terremotos, vulcões, furacões, inundações e epidemias: os lugares onde o viajante precisa de cuidado extra agora. A lista se atualiza sozinha várias vezes por dia, a partir de fontes oficiais, e cada alerta traz o link da fonte.',
 'Wars and conflicts, government travel advisories, earthquakes, volcanoes, hurricanes, floods and epidemics: the places where travellers need extra care right now. The list updates itself several times a day from official sources, and every alert links to its source.',
 'Guerras y conflictos, avisos de viaje de gobiernos, terremotos, volcanes, huracanes, inundaciones y epidemias: los lugares donde el viajero necesita un cuidado extra ahora. La lista se actualiza sola varias veces al día a partir de fuentes oficiales, y cada alerta lleva el enlace de su fuente.',
 'Guerres et conflits, avis aux voyageurs des gouvernements, séismes, volcans, ouragans, inondations et épidémies : les endroits où le voyageur doit redoubler de prudence en ce moment. La liste se met à jour d’elle-même plusieurs fois par jour à partir de sources officielles, et chaque alerte renvoie à sa source.'],
aviso:['A WAS não substitui os avisos oficiais. Antes de viajar, confira sempre o governo do seu país, as autoridades locais e um serviço de saúde do viajante.',
 'WAS does not replace official advice. Before travelling, always check your own government, the local authorities and a travel health service.',
 'La WAS no sustituye los avisos oficiales. Antes de viajar, consulte siempre al gobierno de su país, a las autoridades locales y a un servicio de salud del viajero.',
 'La WAS ne remplace pas les avis officiels. Avant de partir, consultez toujours le gouvernement de votre pays, les autorités locales et un service de santé du voyageur.'],
atual:['Atualizado em ','Updated ','Actualizado el ','Mis à jour le '],
todos:['Todos','All','Todos','Tous'],
busca:['Buscar país ou lugar','Search a country or place','Buscar país o lugar','Chercher un pays ou un lieu'],
nada:['Nenhum alerta com esse filtro.','No alerts match this filter.','Ninguna alerta con ese filtro.','Aucune alerte pour ce filtre.'],
fonte:['Fonte','Source','Fuente','Source'],fontes:['Fontes','Sources','Fuentes','Sources'],
rev:['Texto revisado pela WAS','Text reviewed by WAS','Texto revisado por la WAS','Texte relu par la WAS'],
auto:['Texto automático, a partir da fonte oficial','Automatic text, from the official source','Texto automático, a partir de la fuente oficial','Texte automatique, d’après la source officielle'],
g:[['','Atenção','Alerta','Alerta máximo'],['','Watch','Warning','Highest alert'],['','Atención','Alerta','Alerta máxima'],['','Vigilance','Alerte','Alerte maximale']],
ver:['Ver todos os alertas','See all alerts','Ver todas las alertas','Voir toutes les alertes'],
homeh:['Alerta WAS: confira antes de embarcar','WAS Alert: check before you set off','Alerta WAS: compruebe antes de embarcar','Alerte WAS : vérifiez avant de partir'],
nmax:[' países com aviso de viagem no nível máximo',' countries with a highest-level travel advisory',' países con aviso de viaje de nivel máximo',' pays avec un avis aux voyageurs de niveau maximal'],
marca:['Há aviso de viagem ou alerta para este país. Confira antes de ir.','There is a travel advisory or alert for this country. Check before you go.','Hay un aviso de viaje o una alerta para este país. Compruébelo antes de ir.','Il existe un avis aux voyageurs ou une alerte pour ce pays. Vérifiez avant de partir.'],
caixa:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
vejap:['Veja os alertas deste país','See the alerts for this country','Vea las alertas de este país','Voir les alertes de ce pays'],
erro:['Não foi possível carregar os alertas agora. Tente de novo em alguns minutos.','The alerts could not be loaded right now. Please try again in a few minutes.','No se pudieron cargar las alertas ahora. Inténtelo de nuevo en unos minutos.','Impossible de charger les alertes pour le moment. Réessayez dans quelques minutes.']
};
var TIPOS={conflito:['Conflitos e avisos de viagem','Conflicts and travel advisories','Conflictos y avisos de viaje','Conflits et avis aux voyageurs'],
terremoto:['Terremotos','Earthquakes','Terremotos','Séismes'],vulcao:['Vulcões','Volcanoes','Volcanes','Volcans'],
ciclone:['Furacões e tempestades','Hurricanes and storms','Huracanes y tormentas','Ouragans et tempêtes'],
inundacao:['Inundações','Floods','Inundaciones','Inondations'],epidemia:['Epidemias e surtos','Epidemics and outbreaks','Epidemias y brotes','Épidémies et flambées'],
outros:['Secas e incêndios','Droughts and wildfires','Sequías e incendios','Sécheresses et feux']};
var ICO={conflito:'⚠',aviso:'⚠',terremoto:'〰',vulcao:'▲',ciclone:'🌀',inundacao:'≈',epidemia:'✚',seca:'☀',incendio:'🔥'};
function grupo(t){return t==='aviso'?'conflito':(t==='seca'||t==='incendio')?'outros':t;}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function data(s,h){try{var d=new Date(s);if(isNaN(d))return '';return d.toLocaleDateString(LOC,{day:'numeric',month:'long',year:'numeric'})+(h?(L===1?', ':' ')+d.toLocaleTimeString(LOC,{hour:'2-digit',minute:'2-digit'}):'');}catch(e){return '';}}
function css(){if(document.getElementById('aw-css'))return;var s=document.createElement('style');s.id='aw-css';s.textContent=
'.aw{--aw-tx:#1a1d21;--aw-mu:#4a5361;--aw-bg:#fff;--aw-bd:#d9dde3;--aw-r3:#b3261e;--aw-r2:#a15c00;--aw-r1:#5f6873;--aw-ch:#eef0f3;font-family:inherit;color:var(--aw-tx);max-width:1100px;margin:0 auto;padding:40px 20px 56px}'+
'html[data-tema="escuro"] .aw{--aw-tx:#eef1f5;--aw-mu:#b4bcc8;--aw-bg:#161b22;--aw-bd:#2c3440;--aw-r3:#ff6b5e;--aw-r2:#f0a940;--aw-r1:#9aa4b2;--aw-ch:#222a35}'+
'.aw-k{font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--aw-r3);margin:0 0 8px}'+
'.aw h2{font-size:clamp(26px,4vw,38px);line-height:1.15;margin:0 0 14px;color:var(--aw-tx)}'+
'.aw-in{font-size:18px;line-height:1.6;margin:0 0 10px;color:var(--aw-tx);max-width:820px}'+
'.aw-av{font-size:15px;line-height:1.5;color:var(--aw-mu);margin:0 0 6px;max-width:820px}.aw-up{font-size:14px;color:var(--aw-mu);margin:0 0 22px}'+
'.aw-fl{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.aw-fl button{font:inherit;font-size:14px;border:1px solid var(--aw-bd);background:var(--aw-ch);color:var(--aw-tx);border-radius:999px;padding:7px 14px;cursor:pointer}'+
'.aw-fl button[aria-pressed="true"]{background:var(--aw-tx);color:var(--aw-bg);border-color:var(--aw-tx)}'+
'.aw-bu{font:inherit;font-size:16px;width:100%;max-width:420px;padding:10px 14px;border:1px solid var(--aw-bd);border-radius:10px;background:var(--aw-bg);color:var(--aw-tx);margin:0 0 20px;box-sizing:border-box}'+
'.aw-ls{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}'+
'.aw-c{background:var(--aw-bg);border:1px solid var(--aw-bd);border-left:6px solid var(--aw-r1);border-radius:12px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}'+
'.aw-c.g3{border-left-color:var(--aw-r3)}.aw-c.g2{border-left-color:var(--aw-r2)}'+
'.aw-tg{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}'+
'.aw-tg .n{color:var(--aw-r1)}.g3 .aw-tg .n{color:var(--aw-r3)}.g2 .aw-tg .n{color:var(--aw-r2)}.aw-tg .t{color:var(--aw-mu);font-weight:600}'+
'.aw-c h3{font-size:19px;line-height:1.3;margin:0;color:var(--aw-tx)}.aw-c p{font-size:15px;line-height:1.55;margin:0;color:var(--aw-tx)}'+
'.aw-ft{font-size:13px;color:var(--aw-mu);margin-top:auto}.aw-ft a{color:inherit;text-decoration:underline}.aw-nd{color:var(--aw-mu);font-size:16px}'+
'.aw-h{max-width:1100px;margin:0 auto;padding:18px 20px;box-sizing:border-box}.aw-hb{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;border:1px solid var(--aw-bd);border-left:6px solid var(--aw-r3);border-radius:12px;padding:14px 18px;background:var(--aw-bg)}'+
'.aw-h{--aw-tx:#1a1d21;--aw-mu:#4a5361;--aw-bg:#fff;--aw-bd:#d9dde3;--aw-r3:#b3261e;--aw-r2:#a15c00}html[data-tema="escuro"] .aw-h{--aw-tx:#eef1f5;--aw-mu:#b4bcc8;--aw-bg:#161b22;--aw-bd:#2c3440;--aw-r3:#ff6b5e;--aw-r2:#f0a940}'+
'.aw-hb strong{color:var(--aw-r3);font-size:15px}.aw-hb span{font-size:15px;color:var(--aw-tx)}.aw-hb a.aw-va{margin-left:auto;font-size:15px;font-weight:700;color:var(--aw-tx);text-decoration:underline}'+
'.aw-mk{display:inline-block;margin-left:.35em;font-size:.85em;line-height:1;color:#b3261e;cursor:help}.aw-mk.g2{color:#a15c00}html[data-tema="escuro"] .aw-mk{color:#ff6b5e}html[data-tema="escuro"] .aw-mk.g2{color:#f0a940}'+
'.aw-cx{border-left:4px solid #b3261e;padding:12px 16px;margin:16px 0;border-radius:4px;background:rgba(179,38,30,.08)}.aw-cx.g2{border-left-color:#d98e04;background:rgba(217,142,4,.10)}.aw-cx p{margin:0 0 6px}.aw-cx a{text-decoration:underline}'+
'.aw-hl{display:flex;flex-wrap:wrap;gap:6px 14px;width:100%;font-size:14px;color:var(--aw-mu)}';
document.head.appendChild(s);}
function carregar(cb){var urls=[BASE+'alertas.json','https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/alerta/alertas.json'],i=0;
(function tenta(){if(i>=urls.length){cb(null);return;}fetch(urls[i++],{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(cb).catch(tenta);})();}
function cartao(x){var g=x.g||1,tp=TIPOS[grupo(x.t)]||[x.t,x.t,x.t,x.t];
var fs=(x.f||[]).map(function(f){return '<a href="'+esc(f.u)+'" target="_blank" rel="noopener">'+esc(f.n)+'</a>';}).join(' · ');
var ex=(x.t==='aviso'||x.t==='conflito')?'<br>'+(x.rev?T.rev[L]:T.auto[L]):'';
var dt=(x.t!=='aviso'&&x.t!=='conflito'&&x.d)?' · '+esc(data(x.d)):'';
return '<article class="aw-c g'+g+'" data-g="'+grupo(x.t)+'" data-q="'+esc((x.tit[L]+' '+x.txt[L]+' '+(x.p||[]).join(' ')).toLowerCase())+'">'+
'<div class="aw-tg"><span class="n">'+(ICO[x.t]||'⚠')+' '+T.g[L][g]+'</span><span class="t">'+tp[L]+dt+'</span></div>'+
'<h3>'+esc(x.tit[L])+'</h3><p>'+esc(x.txt[L])+'</p><div class="aw-ft">'+((x.f||[]).length>1?T.fontes[L]:T.fonte[L])+': '+fs+ex+'</div></article>';}
function pagina(el,d){css();
var it=(d&&d.itens)||[];var gr={};it.forEach(function(x){gr[grupo(x.t)]=1;});
var ordem=['conflito','terremoto','vulcao','ciclone','inundacao','epidemia','outros'].filter(function(k){return gr[k];});
el.innerHTML='<section class="aw" id="alerta-was"><p class="aw-k">⚠ '+T.kick[L]+'</p><h2>'+T.h2[L]+'</h2><p class="aw-in">'+T.intro[L]+'</p><p class="aw-av">'+T.aviso[L]+'</p>'+
(d?'<p class="aw-up">'+T.atual[L]+esc(data(d.atualizado,1))+'</p>':'<p class="aw-nd">'+T.erro[L]+'</p>')+
(d?'<div class="aw-fl" role="group"><button type="button" data-f="" aria-pressed="true">'+T.todos[L]+' ('+it.length+')</button>'+ordem.map(function(k){var n=it.filter(function(x){return grupo(x.t)===k;}).length;return '<button type="button" data-f="'+k+'" aria-pressed="false">'+TIPOS[k][L]+' ('+n+')</button>';}).join('')+'</div>'+
'<input class="aw-bu" type="search" placeholder="'+T.busca[L]+'" aria-label="'+T.busca[L]+'"><div class="aw-ls">'+it.map(cartao).join('')+'</div><p class="aw-nd" hidden>'+T.nada[L]+'</p>':'')+'</section>';
if(!d)return;var f='',q='',bs=el.querySelectorAll('.aw-fl button'),cs=el.querySelectorAll('.aw-c'),nd=el.querySelector('.aw-ls+.aw-nd');
function aplica(){var n=0;cs.forEach(function(c){var ok=(!f||c.getAttribute('data-g')===f)&&(!q||c.getAttribute('data-q').indexOf(q)>=0);c.hidden=!ok;if(ok)n++;});nd.hidden=n>0;}
bs.forEach(function(b){b.addEventListener('click',function(){f=b.getAttribute('data-f');bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});aplica();});});
el.querySelector('.aw-bu').addEventListener('input',function(e){q=(e.target.value||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
cs.forEach(function(c){if(!c.__q)c.__q=1,c.setAttribute('data-q',c.getAttribute('data-q').normalize('NFD').replace(/[\u0300-\u036f]/g,''));});aplica();});
var qp=(location.search.match(/[?&]p=([a-z,]+)/)||[])[1];if(qp){var ps_=qp.split(',');cs.forEach(function(c){c.hidden=!ps_.some(function(x){return (' '+c.getAttribute('data-q')+' ').indexOf(' '+x+' ')>=0;});});}
if(location.hash&&location.hash.length>1){var a=document.getElementById(location.hash.slice(1));if(a)a.scrollIntoView();}}
function home(el,d){if(!d)return;css();var it=d.itens||[];
var nmax=Object.keys(d.paises||{}).filter(function(k){return d.paises[k]>=3;}).length;
var top=it.filter(function(x){return x.g>=2&&x.t!=='aviso'&&x.t!=='conflito';}).slice(0,3);
el.innerHTML='<div class="aw-h"><div class="aw-hb"><strong>⚠ '+T.homeh[L]+'</strong><span>'+nmax+T.nmax[L]+'</span><a class="aw-va" href="'+PRE+'/alerta-was">'+T.ver[L]+' →</a>'+
(top.length?'<div class="aw-hl">'+top.map(function(x){return '<span>'+(ICO[x.t]||'⚠')+' '+esc(x.tit[L])+'</span>';}).join('')+'</div>':'')+'</div></div>';}
function cabeca(){var h=document.querySelector('[role="banner"] h1, header h1, h1');if(h)h.textContent=T.h1[L];
var bt=null;document.querySelectorAll('button').forEach(function(b){if(!bt&&/Compartilh|Share|Compart|Partag/i.test(b.textContent||''))bt=b;});
var box=bt?bt.parentElement:null;while(box&&box.querySelectorAll('p').length<2&&box.parentElement&&box!==document.body)box=box.parentElement;
if(box){var ps=box.querySelectorAll(':scope > p, :scope > * > p');if(ps.length>=2){ps[0].textContent=T.intro[L];ps[ps.length-1].textContent=T.aviso[L];return true;}}return false;}
function niveis(d){var n={};(d.itens||[]).forEach(function(x){if(!(x.t==='aviso'||x.t==='conflito'||x.g>=3))return;(x.p||[]).forEach(function(c){n[c]=Math.max(n[c]||0,x.g);});});return n;}
function marcar(d,dp){var N=niveis(d),D=(dp&&dp.d)||{};
document.querySelectorAll('a[href*="/destinations/"]').forEach(function(a){if(a.__aw)return;a.__aw=1;var m=/\/destinations\/([^\/?#]+)/.exec(a.getAttribute('href')||'');if(!m)return;
var cs=D[m[1]]||[],g=0;cs.forEach(function(c){g=Math.max(g,N[c]||0);});if(g<2)return;
var alvo=a.querySelector('h3,h2,h4,[class*="title"],[class*="nome"]')||(a.textContent.trim().length<90?a:null);if(!alvo||a.closest('nav'))return;
var sp=document.createElement('span');sp.className='aw-mk g'+g;sp.textContent='⚠';sp.title=T.marca[L];sp.setAttribute('aria-label',T.marca[L]);alvo.appendChild(sp);});
var mm=/^(?:\/(?:en|es|fr))?\/destinations\/([^\/?#]+)/.exec(p);if(!mm)return;var cs=D[mm[1]]||[];var its=(d.itens||[]).filter(function(x){return (x.t==='aviso'||x.t==='conflito'||x.g>=3)&&(x.p||[]).some(function(c){return cs.indexOf(c)>=0;});});
if(!its.length||document.querySelector('.ds-alerta,.aw-cx'))return;var g=Math.max.apply(null,its.map(function(x){return x.g;}));
var box=document.createElement('div');box.className='aw-cx g'+g;box.setAttribute('role','note');
box.innerHTML='<p class="dw-p"><strong>⚠ '+T.caixa[L]+'.</strong> '+its.slice(0,2).map(function(x){return esc(x.txt[L]);}).join(' ')+'</p><p class="dw-small"><a class="dw-link" href="'+PRE+'/alerta-was?p='+esc(cs.join(','))+'">'+T.vejap[L]+' →</a></p>';
var lead=document.querySelector('.dw-lead');if(lead&&lead.parentNode)lead.parentNode.insertBefore(box,lead.nextSibling);}
function iniciar(){var pg=SO_MARCAS?null:document.querySelector('[data-alerta="pagina"]'),hm=SO_MARCAS?null:document.querySelector('[data-alerta="home"]');
if(!pg&&!SO_MARCAS&&/\/alerta-was\/?$/.test(p)){pg=document.querySelector('[data-recordes="pagina"]');
if(!pg){pg=document.createElement('div');var h=document.querySelector('main')||document.body;var ban=document.querySelectorAll('header,[role="banner"]');var ref=ban.length?ban[ban.length-1]:null;
if(ref&&ref.parentNode)ref.parentNode.insertBefore(pg,ref.nextSibling);else h.insertBefore(pg,h.firstChild);}
pg.setAttribute('data-alerta','pagina');pg.removeAttribute('data-recordes');if(cabeca())pg.setAttribute('data-sem-intro','1');}
if(!hm&&!SO_MARCAS&&/^\/(en|es|fr)?\/?$/.test(p)){var rd=document.querySelector('[data-radar-app],[data-rdh]');if(rd){var sec=rd.closest('section')||rd;hm=document.createElement('div');hm.setAttribute('data-alerta','home');sec.parentNode.insertBefore(hm,sec);}}
var temDest=/\/destinations\//.test(p)||document.querySelector('a[href*="/destinations/"]');
if(!pg&&!hm&&!temDest)return;carregar(function(d){if(pg)pagina(pg,d);if(hm)home(hm,d);if(d&&temDest){fetch(BASE+'destinos-paises.json').then(function(r){return r.json();}).then(function(dp){css();marcar(d,dp);setTimeout(function(){marcar(d,dp);},2500);setTimeout(function(){marcar(d,dp);},6000);}).catch(function(){});}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
