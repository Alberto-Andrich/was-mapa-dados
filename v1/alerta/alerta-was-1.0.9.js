/* Alerta WAS 1.0.9 (18/12/2026 00h40, pedido do Alberto 23h13): = 1.0.7 + troca do texto de abertura e da nota de rodape herdados da pagina de Recordes mais robusta: acha o bloco logo abaixo do cabecalho e tenta de novo por ate 10 s (o botao Compartilhar e criado depois pelo livros-1.3.0.js, e a 1.0.7 desistia antes; ficava o texto dos Recordes). Desfazer: voltar a 1.0.7. (A 1.0.8 tentou so uma vez e falhou no celular.)
   Alerta WAS 1.0.7 (17/12/2026): = 1.0.5 + regras do minimapa e do nivel com prioridade maior que as do passe automatico do tema claro (a 1.0.6 usou a classe was-tema-solto, que e do botao do tema, e quebrou o layout): o tema pintava de #1a1d21 o mar e a terra claros do minimapa; texto do nivel medio/minimo com cor de contraste no claro. */
/* Alerta WAS 1.0.5 (17/12/2026 23h25) = 1.0.4 + cores do minimapa por tema sem variáveis CSS (os primeiros cards saíam com as cores do tema escuro no claro) e minimapas desenhados só depois do load da página. Desfazer: voltar a 1.0.4.
   Alerta WAS 1.0.4 (17/12/2026 23h10) = 1.0.3 + cores do minimapa à prova de outros estilos do site (classes aw-o, aw-l, aw-k, aw-r e !important): na 1.0.3 o mar e as terras saíam escuros no tema claro. Desfazer: voltar a 1.0.3.
   Alerta WAS 1.0.3 (17/12/2026 23h00, pedido do Alberto 21h45): seção "Alerta WAS" na Home com 6 cards, logo antes da Linha do tempo
   (no lugar da faixa curta no alto do Radar), e cards novos na página /alerta-was. Cada card: minimapa do país (Natural Earth),
   bandeira (flagcdn.com), 3 barrinhas de gravidade como as do Radar (nível mínimo, médio, máximo), tipo, data, texto e fontes.
   Mantém o que a 1.0.2 fazia: ⚠ nos links de destinos de países com aviso e caixa de alerta na página do destino (agora com o nome do país).
   Dados (mesma pasta): alertas.json (a cada 3 horas, GitHub Actions), mapas/<iso>.svg, mapas/mundo.svg, bandeiras/<iso>.png,
   paises-geo.json e destinos-paises.json. Desfazer: voltar a página e os scripts registrados para 1.0.2 (e o rodapé da página para 1.0.1). */
(function(){
if(window.__wasAlerta9)return;window.__wasAlerta9=1;window.__wasAlerta8=1;window.__wasAlerta7=1;window.__wasAlerta6=1;window.__wasAlerta5=1;window.__wasAlerta4=1;window.__wasAlerta3=1;window.__wasAlerta=1;window.__wasAlerta2=1;
var SRC=(document.currentScript&&document.currentScript.src)||'';
if(!/alerta-was-/.test(SRC)){var ss=document.querySelectorAll('script[src*="alerta-was-1.0.9"]');if(ss.length)SRC=ss[ss.length-1].src;}
var BASE=/alerta-was-/.test(SRC)?SRC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/';
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
var LOC=['pt-BR','en-GB','es-ES','fr-FR'][L];
var T={
h1:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
kick:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
h2:['Antes de embarcar, confira duas vezes','Before you set off, check twice','Antes de embarcar, compruébelo dos veces','Avant de partir, vérifiez deux fois'],
h2home:['Onde o viajante precisa de cuidado extra agora','Where travellers need extra care right now','Dónde el viajero necesita un cuidado extra ahora','Là où le voyageur doit redoubler de prudence en ce moment'],
inhome:['Conflitos, avisos de viagem, terremotos, vulcões, furacões e epidemias, reunidos de fontes oficiais e atualizados várias vezes por dia.','Conflicts, travel advisories, earthquakes, volcanoes, hurricanes and epidemics, gathered from official sources and updated several times a day.','Conflictos, avisos de viaje, terremotos, volcanes, huracanes y epidemias, reunidos de fuentes oficiales y actualizados varias veces al día.','Conflits, avis aux voyageurs, séismes, volcans, ouragans et épidémies, réunis à partir de sources officielles et mis à jour plusieurs fois par jour.'],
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
nv:[['','Nível mínimo','Nível médio','Nível máximo'],['','Low level','Medium level','Highest level'],['','Nivel mínimo','Nivel medio','Nivel máximo'],['','Niveau minimal','Niveau moyen','Niveau maximal']],
gravidade:['Gravidade do alerta','Alert severity','Gravedad de la alerta','Gravité de l’alerte'],
ver:['Ver todos os alertas','See all alerts','Ver todas las alertas','Voir toutes les alertes'],
vermais:['Ver o alerta','See the alert','Ver la alerta','Voir l’alerte'],
marca:['Há aviso de viagem ou alerta para este país. Confira antes de ir.','There is a travel advisory or alert for this country. Check before you go.','Hay un aviso de viaje o una alerta para este país. Compruébelo antes de ir.','Il existe un avis aux voyageurs ou une alerte pour ce pays. Vérifiez avant de partir.'],
caixa:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
vejap:['Veja os alertas deste país','See the alerts for this country','Vea las alertas de este país','Voir les alertes de ce pays'],
creditos:['Mapas: WAS, sobre Natural Earth (domínio público). Bandeiras: Flagpedia (flagcdn.com).','Maps: WAS, based on Natural Earth (public domain). Flags: Flagpedia (flagcdn.com).','Mapas: WAS, sobre Natural Earth (dominio público). Banderas: Flagpedia (flagcdn.com).','Cartes : WAS, d’après Natural Earth (domaine public). Drapeaux : Flagpedia (flagcdn.com).'],
erro:['Não foi possível carregar os alertas agora. Tente de novo em alguns minutos.','The alerts could not be loaded right now. Please try again in a few minutes.','No se pudieron cargar las alertas ahora. Inténtelo de nuevo en unos minutos.','Impossible de charger les alertes pour le moment. Réessayez dans quelques minutes.']
};
var TIPOS={conflito:['Conflitos e avisos de viagem','Conflicts and travel advisories','Conflictos y avisos de viaje','Conflits et avis aux voyageurs'],
terremoto:['Terremotos','Earthquakes','Terremotos','Séismes'],vulcao:['Vulcões','Volcanoes','Volcanes','Volcans'],
ciclone:['Furacões e tempestades','Hurricanes and storms','Huracanes y tormentas','Ouragans et tempêtes'],
inundacao:['Inundações','Floods','Inundaciones','Inondations'],epidemia:['Epidemias e surtos','Epidemics and outbreaks','Epidemias y brotes','Épidémies et flambées'],
outros:['Secas e incêndios','Droughts and wildfires','Sequías e incendios','Sécheresses et feux']};
var TIPO1={aviso:['Aviso de viagem','Travel advisory','Aviso de viaje','Avis aux voyageurs'],conflito:['Conflito','Conflict','Conflicto','Conflit'],
terremoto:['Terremoto','Earthquake','Terremoto','Séisme'],vulcao:['Vulcão','Volcano','Volcán','Volcan'],ciclone:['Furacão ou tempestade','Hurricane or storm','Huracán o tormenta','Ouragan ou tempête'],
inundacao:['Inundação','Flood','Inundación','Inondation'],epidemia:['Epidemia ou surto','Epidemic or outbreak','Epidemia o brote','Épidémie ou flambée'],seca:['Seca','Drought','Sequía','Sécheresse'],incendio:['Incêndio florestal','Wildfire','Incendio forestal','Feu de forêt']};
var ICO={conflito:'⚠',aviso:'⚠',terremoto:'〰',vulcao:'▲',ciclone:'◎',inundacao:'≈',epidemia:'✚',seca:'☀',incendio:'♨'};
function grupo(t){return t==='aviso'?'conflito':(t==='seca'||t==='incendio')?'outros':t;}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function data(s,h){try{var d=new Date(s);if(isNaN(d))return '';return d.toLocaleDateString(LOC,{day:'numeric',month:'long',year:'numeric'})+(h?(L===1?', ':' ')+d.toLocaleTimeString(LOC,{hour:'2-digit',minute:'2-digit'}):'');}catch(e){return '';}}
function dcurta(s){try{var d=new Date(s+'T12:00:00Z');if(isNaN(d))return '';return d.toLocaleDateString(LOC,{day:'numeric',month:'short'});}catch(e){return '';}}
function css(){if(document.getElementById('aw-css3'))return;var s=document.createElement('style');s.id='aw-css3';s.textContent=
/* variáveis por tema */
'.aw,.aw-home,.aw-cx,.aw-mk{--aw-tx:#1a1d21;--aw-mu:#4a5361;--aw-bg:#fff;--aw-bd:#d9dde3;--aw-ch:#eef0f3;--aw-oc:#d6e4ec;--aw-ld:#f3efe6;--aw-lb:#b9c3cb;--aw-s3:#c62828;--aw-s2:#d97706;--aw-s1:#a88400;--aw-off:rgba(26,29,33,.14);--aw-sh:0 1px 2px rgba(0,0,0,.06),0 6px 18px rgba(0,0,0,.06)}'+
'html[data-tema="escuro"] .aw,html[data-tema="escuro"] .aw-home,html[data-tema="escuro"] .aw-cx,html[data-tema="escuro"] .aw-mk{--aw-tx:#eef1f5;--aw-mu:#b4bcc8;--aw-bg:#161b22;--aw-bd:#2c3440;--aw-ch:#222a35;--aw-oc:#0d1822;--aw-ld:#2a3541;--aw-lb:#46525f;--aw-s3:#ff6b5e;--aw-s2:#f0a940;--aw-s1:#e2c35a;--aw-off:rgba(255,255,255,.18);--aw-sh:0 1px 2px rgba(0,0,0,.4),0 8px 22px rgba(0,0,0,.35)}'+
/* página */
'.aw{color:var(--aw-tx);max-width:1200px;margin:0 auto;padding:40px 20px 56px;box-sizing:border-box}'+
'.aw-k{font:700 13px/1.2 Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--aw-s3);margin:0 0 8px}'+
'.aw h2,.aw-home h2{font:700 clamp(26px,4vw,38px)/1.15 Montserrat,sans-serif;margin:0 0 14px;color:var(--aw-tx)}'+
'.aw-in{font:300 18px/1.6 Lato,sans-serif;margin:0 0 10px;color:var(--aw-tx);max-width:820px}'+
'.aw-av{font:400 15px/1.5 Lato,sans-serif;color:var(--aw-mu);margin:0 0 6px;max-width:820px}.aw-up{font:400 14px/1.4 Lato,sans-serif;color:var(--aw-mu);margin:0 0 22px}'+
'.aw-fl{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.aw-fl button{font:600 14px/1 Montserrat,sans-serif;border:1px solid var(--aw-bd);background:var(--aw-ch);color:var(--aw-tx);border-radius:999px;padding:9px 14px;cursor:pointer}'+
'.aw-fl button[aria-pressed="true"]{background:var(--aw-tx);color:var(--aw-bg);border-color:var(--aw-tx)}'+
'.aw-bu{font:400 16px/1.3 Lato,sans-serif;width:100%;max-width:420px;padding:10px 14px;border:1px solid var(--aw-bd);border-radius:10px;background:var(--aw-bg);color:var(--aw-tx);margin:0 0 22px;box-sizing:border-box}'+
'.aw-ls{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}'+
/* card */
'.aw-c{position:relative;display:flex;flex-direction:column;background:var(--aw-bg);border:1px solid var(--aw-bd);border-radius:14px;overflow:hidden;box-shadow:var(--aw-sh);color:var(--aw-tx);text-decoration:none;transition:transform .18s ease,box-shadow .18s ease}'+
'a.aw-c:hover,a.aw-c:focus-visible{transform:translateY(-3px);box-shadow:0 2px 4px rgba(0,0,0,.08),0 14px 30px rgba(0,0,0,.14)}'+
'.aw-c.g3{--aw-sv:var(--aw-s3)}.aw-c.g2{--aw-sv:var(--aw-s2)}.aw-c.g1{--aw-sv:var(--aw-s1)}'+
'.aw-c:before{content:"";position:absolute;left:0;top:0;right:0;height:4px;background:var(--aw-sv);z-index:2}'+
'.aw-mp{position:relative;aspect-ratio:240/140;background:var(--aw-oc);overflow:hidden}.aw-mp svg{display:block;width:100%;height:100%}'+
'html:not([data-tema="escuro"]) .aw-mp .aw-o{fill:#d6e4ec!important;stroke:none!important}html[data-tema="escuro"] .aw-mp .aw-o{fill:#0d1822!important;stroke:none!important}'+
'html:not([data-tema="escuro"]) .aw-mp .aw-l{fill:#f3efe6!important;stroke:#b9c3cb!important}html[data-tema="escuro"] .aw-mp .aw-l{fill:#2a3541!important;stroke:#46525f!important}.aw-mp .aw-l{stroke-width:.6px!important;stroke-linejoin:round}'+
'html:not([data-tema="escuro"]) .g3 .aw-mp .aw-k{fill:#c62828!important;stroke:#c62828!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-k{fill:#d97706!important;stroke:#d97706!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-k{fill:#a88400!important;stroke:#a88400!important}'+
'html[data-tema="escuro"] .g3 .aw-mp .aw-k{fill:#ff6b5e!important;stroke:#ff6b5e!important}html[data-tema="escuro"] .g2 .aw-mp .aw-k{fill:#f0a940!important;stroke:#f0a940!important}html[data-tema="escuro"] .g1 .aw-mp .aw-k{fill:#e2c35a!important;stroke:#e2c35a!important}.aw-mp .aw-k{stroke-width:.8px!important;fill-opacity:.9!important}'+
'html:not([data-tema="escuro"]) .g3 .aw-mp .aw-r{stroke:#c62828!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-r{stroke:#d97706!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-r{stroke:#a88400!important}html[data-tema="escuro"] .aw-mp .aw-r{stroke:#ff6b5e!important}.aw-mp .aw-r{fill:none!important;stroke-width:2px!important}'+
'.aw-pt{position:absolute;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--aw-sv);box-shadow:0 0 0 2px var(--aw-bg)}'+
'.aw-pt:after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid var(--aw-sv);opacity:.7;animation:awpulso 2.2s ease-out infinite}'+
'@keyframes awpulso{0%{transform:scale(.5);opacity:.8}100%{transform:scale(1.8);opacity:0}}@media (prefers-reduced-motion:reduce){.aw-pt:after{animation:none}}'+
'.aw-fg{position:absolute;left:10px;bottom:10px;display:flex;gap:5px;z-index:2}.aw-fg img{display:block;height:24px;width:auto;border-radius:3px;box-shadow:0 0 0 1px rgba(0,0,0,.15),0 2px 6px rgba(0,0,0,.25)}'+
'.aw-cb{display:flex;flex-direction:column;gap:8px;padding:14px 16px 16px;flex:1}'+
'.aw-tg{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--aw-mu)}.aw-tg b{color:var(--aw-sv);font-weight:700}'+
'.aw-c h3{font:700 18px/1.3 Montserrat,sans-serif;margin:0;color:var(--aw-tx)}.aw-c p{font:400 15px/1.5 Lato,sans-serif;margin:0;color:var(--aw-tx)}'+
'.aw-home .aw-c p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'+
'.aw-nv{display:flex;align-items:center;gap:8px;margin-top:auto;padding-top:6px;font:600 13px/1 Montserrat,sans-serif;color:var(--aw-sv)}html:not([data-tema="escuro"]) .aw-c.g2 .aw-nv span{color:#b45309}html:not([data-tema="escuro"]) .aw-c.g1 .aw-nv span{color:#7a6200}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-o{fill:#d6e4ec!important;stroke:none!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-l{fill:#f3efe6!important;stroke:#b9c3cb!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-k{fill:#c62828!important;stroke:#c62828!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-k{fill:#d97706!important;stroke:#d97706!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-k{fill:#a88400!important;stroke:#a88400!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g3 .aw-nv span{color:#c62828!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g2 .aw-nv span{color:#b45309!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g1 .aw-nv span{color:#7a6200!important}'+
'.aw-bars{display:inline-flex;align-items:flex-end;gap:3px}.aw-bars i{display:block;width:6px;border-radius:1px;background:var(--aw-off)}.aw-bars i.on{background:var(--aw-sv)}'+
'.aw-ft{font:400 13px/1.45 Lato,sans-serif;color:var(--aw-mu)}.aw-ft a{color:inherit;text-decoration:underline}.aw-nd{font:400 16px/1.4 Lato,sans-serif;color:var(--aw-mu)}.aw-cr{font:400 13px/1.4 Lato,sans-serif;color:var(--aw-mu);margin:26px 0 0}'+
/* home */
'.aw-home{color:var(--aw-tx);padding:64px 0 72px}.aw-hw{max-width:1200px;margin:0 auto;padding:0 20px;box-sizing:border-box}'+
'.aw-hh{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px 24px;margin:0 0 24px}.aw-hh p.aw-in{margin:0;max-width:640px;font-size:17px}'+
'.aw-hg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}'+
'.aw-bt{display:inline-block;font:600 15px/1 Montserrat,sans-serif;background:#b90000;color:#fff!important;text-decoration:none;border-radius:6px;padding:14px 20px;white-space:nowrap}.aw-bt:hover{background:#930000}'+
'.aw-hp{margin:22px 0 0;font:400 13px/1.4 Lato,sans-serif;color:var(--aw-mu)}'+
'@media (max-width:991px){.aw-hg{grid-template-columns:repeat(2,minmax(0,1fr))}}'+
'@media (max-width:640px){.aw-hg{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding:4px 20px 10px;margin:0 -20px}.aw-hg>.aw-c{flex:0 0 82%;scroll-snap-align:center}.aw-home{padding:44px 0 52px}}'+
/* destinos */
'.aw-mk{display:inline-block;margin-left:.35em;font-size:.85em;line-height:1;color:var(--aw-s3);cursor:help}.aw-mk.g2{color:var(--aw-s2)}'+
'.aw-cx{border-left:4px solid var(--aw-s3);padding:12px 16px;margin:16px 0;border-radius:4px;background:rgba(198,40,40,.08)}.aw-cx.g2{border-left-color:var(--aw-s2);background:rgba(217,119,6,.10)}.aw-cx p{margin:0 0 6px}.aw-cx a{text-decoration:underline}';
document.head.appendChild(s);}
var CACHE={};
function jget(u){if(!CACHE[u])CACHE[u]=fetch(u,{cache:'no-cache'}).then(function(r){if(!r.ok)throw r.status;return r.json();});return CACHE[u];}
function tget(u){if(!CACHE[u])CACHE[u]=fetch(u).then(function(r){if(!r.ok)throw r.status;return r.text();});return CACHE[u];}
function carregar(cb){jget(BASE+'alertas.json').then(cb).catch(function(){jget('https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/alerta/alertas.json').then(cb).catch(function(){cb(null);});});}
function bars(g){var h='';for(var j=0;j<3;j++)h+='<i'+(j<g?' class="on"':'')+' style="height:'+(7+5*j)+'px"></i>';return '<span class="aw-bars" role="img" aria-label="'+T.gravidade[L]+': '+T.nv[L][g]+'">'+h+'</span>';}
/* minimapa: inline SVG do país; sem mapa do país, o mapa-múndi com um ponto */
var GEO=null;function geo(){if(!GEO)GEO=jget(BASE+'paises-geo.json').catch(function(){return {p:{}};});return GEO;}
function cls(t){return t.replace(/class="(o|l|c|r)"/g,function(m,k){return 'class="aw-'+({o:'o',l:'l',c:'k',r:'r'})[k]+'"';});}
function mundo(el,ll){tget(BASE+'mapas/mundo.svg').then(function(t){el.insertAdjacentHTML('afterbegin',cls(t));solta(el);if(ll){var d=document.createElement('span');d.className='aw-pt';d.style.left=((ll[0]+180)/360*100)+'%';
var y=Math.max(0,Math.min(1,(90-ll[1])/180));d.style.top=((10+y*120)/140*100)+'%';el.appendChild(d);}}).catch(function(){});}
function solta(el){[].forEach.call(el.querySelectorAll('[data-tcf],[data-tcs],[data-tct]'),function(k){k.removeAttribute('data-tcf');k.removeAttribute('data-tcs');k.removeAttribute('data-tct');});}
function desenhar(el){if(el.__aw)return;el.__aw=1;var c=el.getAttribute('data-p'),ll=el.getAttribute('data-ll');ll=ll?ll.split(',').map(Number):null;
if(c){tget(BASE+'mapas/'+c+'.svg').then(function(t){el.insertAdjacentHTML('afterbegin',cls(t));solta(el);}).catch(function(){geo().then(function(g){mundo(el,(g.p||{})[c]||ll);});});}
else mundo(el,ll);}
var IO=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){IO.unobserve(e.target);desenhar(e.target);}});},{rootMargin:'300px'}):null;
var CARREGOU=document.readyState==='complete';window.addEventListener('load',function(){setTimeout(function(){CARREGOU=true;FILA.forEach(function(f){f();});FILA=[];},300);});var FILA=[];
function observar(raiz){function vai(){raiz.querySelectorAll('.aw-mp').forEach(function(m){if(IO)IO.observe(m);else desenhar(m);});}if(CARREGOU)vai();else FILA.push(vai);}
function cartao(x,home){var g=x.g||1,ps=x.p||[],c=ps[0]||'';
var fl=ps.slice(0,3).map(function(k){return '<img src="'+BASE+'bandeiras/'+k+'.png" alt="" loading="lazy" onerror="this.remove()">';}).join('');
var ll=(x.lat!=null&&x.lon!=null)?(x.lon+','+x.lat):'';
var tipo=(TIPO1[x.t]||[x.t,x.t,x.t,x.t])[L];var dt=(x.t!=='aviso'&&x.t!=='conflito'&&x.d)?' · '+esc(dcurta(x.d)):'';
var mapa='<div class="aw-mp" data-p="'+c+'" data-ll="'+ll+'">'+(fl?'<div class="aw-fg">'+fl+'</div>':'')+'</div>';
var corpo='<div class="aw-cb"><div class="aw-tg"><b>'+(ICO[x.t]||'⚠')+'</b>'+esc(tipo)+dt+'</div><h3>'+esc(x.tit[L])+'</h3><p>'+esc(x.txt[L])+'</p>'+
'<div class="aw-nv">'+bars(g)+'<span>'+T.nv[L][g]+'</span></div>';
if(home)return '<a class="aw-c g'+g+'" href="'+PRE+'/alerta-was#a-'+esc(x.id)+'">'+mapa+corpo+'</div></a>';
var fs=(x.f||[]).map(function(f){return '<a href="'+esc(f.u)+'" target="_blank" rel="noopener">'+esc(f.n)+'</a>';}).join(' · ');
var ex=(x.t==='aviso'||x.t==='conflito')?'<br>'+(x.rev?T.rev[L]:T.auto[L]):'';
return '<article class="aw-c g'+g+'" id="a-'+esc(x.id)+'" data-g="'+grupo(x.t)+'" data-q="'+esc((x.tit[L]+' '+x.txt[L]+' '+ps.join(' ')).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''))+' '+ps.join(' ')+'">'+mapa+corpo+
'<div class="aw-ft">'+(((x.f||[]).length>1)?T.fontes[L]:T.fonte[L])+': '+fs+ex+'</div></div></article>';}
function pagina(el,d){css();
var it=(d&&d.itens)||[];var gr={};it.forEach(function(x){gr[grupo(x.t)]=1;});
var ordem=['conflito','terremoto','vulcao','ciclone','inundacao','epidemia','outros'].filter(function(k){return gr[k];});
el.innerHTML='<section class="aw" id="alerta-was"><p class="aw-k">⚠ '+T.kick[L]+'</p><h2>'+T.h2[L]+'</h2>'+(el.getAttribute('data-sem-intro')?'':'<p class="aw-in">'+T.intro[L]+'</p><p class="aw-av">'+T.aviso[L]+'</p>')+
(d?'<p class="aw-up">'+T.atual[L]+esc(data(d.atualizado,1))+'</p>':'<p class="aw-nd">'+T.erro[L]+'</p>')+
(d?'<div class="aw-fl" role="group"><button type="button" data-f="" aria-pressed="true">'+T.todos[L]+' ('+it.length+')</button>'+ordem.map(function(k){var n=it.filter(function(x){return grupo(x.t)===k;}).length;return '<button type="button" data-f="'+k+'" aria-pressed="false">'+TIPOS[k][L]+' ('+n+')</button>';}).join('')+'</div>'+
'<input class="aw-bu" type="search" placeholder="'+T.busca[L]+'" aria-label="'+T.busca[L]+'"><div class="aw-ls">'+it.map(function(x){return cartao(x,0);}).join('')+'</div><p class="aw-nd" hidden>'+T.nada[L]+'</p><p class="aw-cr">'+T.creditos[L]+'</p>':'')+'</section>';
if(!d)return;observar(el);var f='',q='',bs=el.querySelectorAll('.aw-fl button'),cs=el.querySelectorAll('.aw-ls>.aw-c'),nd=el.querySelector('.aw-ls+.aw-nd');
function aplica(){var n=0;cs.forEach(function(c){var ok=(!f||c.getAttribute('data-g')===f)&&(!q||c.getAttribute('data-q').indexOf(q)>=0);c.hidden=!ok;if(ok)n++;});nd.hidden=n>0;}
bs.forEach(function(b){b.addEventListener('click',function(){f=b.getAttribute('data-f');bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});aplica();});});
el.querySelector('.aw-bu').addEventListener('input',function(e){q=(e.target.value||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim();aplica();});
var qp=(location.search.match(/[?&]p=([a-z,]+)/)||[])[1];if(qp){var ps_=qp.split(',');cs.forEach(function(c){c.hidden=!ps_.some(function(x){return (' '+c.getAttribute('data-q')+' ').indexOf(' '+x+' ')>=0;});});}
if(location.hash&&location.hash.length>1){var a=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(a){a.hidden=false;setTimeout(function(){a.scrollIntoView({block:'center'});a.style.outline='3px solid var(--aw-sv)';},60);}}}
function embaralha(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function escolher(it){var out=[],tipos={};
var nat=it.filter(function(x){return x.t!=='aviso'&&x.t!=='conflito'&&x.g>=2&&((x.p||[]).length||x.lat!=null);}).sort(function(a,b){return (b.g-a.g)||((b.d||'')>(a.d||'')?1:-1);});
nat.forEach(function(x){if(out.length<3&&!tipos[x.t]){out.push(x);tipos[x.t]=1;}});
nat.forEach(function(x){if(out.length<3&&out.indexOf(x)<0)out.push(x);});
var rev=embaralha(it.filter(function(x){return x.t==='conflito'&&x.g>=3;})),av=embaralha(it.filter(function(x){return x.t==='aviso'&&x.g>=3;}));
rev.concat(av).forEach(function(x){if(out.length<6)out.push(x);});
embaralha(it.filter(function(x){return out.indexOf(x)<0&&(x.t==='aviso'||x.t==='conflito'||x.novo)&&x.g>=1;})).forEach(function(x){if(out.length<6)out.push(x);});
return out.slice(0,6);}
function secaoHome(){var box=document.getElementById('materias-home');if(!box||!box.parentNode)return null;
document.querySelectorAll('[data-alerta="home"]').forEach(function(e){e.remove();});
var sec=document.createElement('section');sec.className='aw-home';sec.id='alerta-was-home';sec.setAttribute('data-alerta','home3');sec.style.minHeight='420px';
sec.innerHTML='<div class="aw-hw"><p class="aw-k">⚠ '+T.kick[L]+'</p><div class="aw-hh"><div><h2>'+T.h2home[L]+'</h2><p class="aw-in">'+T.inhome[L]+'</p></div><a class="aw-bt" href="'+PRE+'/alerta-was">'+T.ver[L]+' →</a></div><div class="aw-hg"></div><p class="aw-hp"></p></div>';
box.parentNode.insertBefore(sec,box.nextSibling);return sec;}
function home(sec,d){if(!sec)return;if(!d){sec.remove();return;}css();var it=escolher(d.itens||[]);
sec.querySelector('.aw-hg').innerHTML=it.map(function(x){return cartao(x,1);}).join('');
sec.querySelector('.aw-bt').textContent=T.ver[L]+' ('+(d.itens||[]).length+') →';
sec.querySelector('.aw-hp').textContent=T.atual[L]+data(d.atualizado,1)+'. '+T.creditos[L];sec.style.minHeight='';observar(sec);}
/* ⚠ nos destinos */
function niveis(d){var n={};(d.itens||[]).forEach(function(x){if(!(x.t==='aviso'||x.t==='conflito'||x.g>=3))return;(x.p||[]).forEach(function(c){n[c]=Math.max(n[c]||0,x.g);});});return n;}
function marcar(d,dp){var N=niveis(d),D=(dp&&dp.d)||{};
document.querySelectorAll('a[href*="/destinations/"]').forEach(function(a){if(a.__aw)return;a.__aw=1;var m=/\/destinations\/([^\/?#]+)/.exec(a.getAttribute('href')||'');if(!m)return;
var cs=D[m[1]]||[],g=0;cs.forEach(function(c){g=Math.max(g,N[c]||0);});if(g<2)return;
var alvo=a.querySelector('h3,h2,h4,[class*="title"],[class*="nome"]')||(a.textContent.trim().length<90?a:null);if(!alvo||a.closest('nav'))return;
var sp=document.createElement('span');sp.className='aw-mk g'+g;sp.textContent='⚠';sp.title=T.marca[L];sp.setAttribute('aria-label',T.marca[L]);alvo.appendChild(sp);});
var mm=/^(?:\/(?:en|es|fr))?\/destinations\/([^\/?#]+)/.exec(p);if(!mm)return;var cs=D[mm[1]]||[];var its=(d.itens||[]).filter(function(x){return (x.t==='aviso'||x.t==='conflito'||x.g>=3)&&(x.p||[]).some(function(c){return cs.indexOf(c)>=0;});});
if(!its.length||document.querySelector('.ds-alerta,.aw-cx'))return;var g=Math.max.apply(null,its.map(function(x){return x.g;}));
var box=document.createElement('div');box.className='aw-cx g'+g;box.setAttribute('role','note');
box.innerHTML=its.slice(0,2).map(function(x,i){return '<p class="dw-p">'+(i?'':'<strong>⚠ '+T.caixa[L]+'.</strong> ')+'<strong>'+esc(x.tit[L])+'.</strong> '+esc(x.txt[L])+'</p>';}).join('')+'<p class="dw-small"><a class="dw-link" href="'+PRE+'/alerta-was?p='+esc(cs.join(','))+'">'+T.vejap[L]+' →</a></p>';
var lead=document.querySelector('.dw-lead');if(lead&&lead.parentNode)lead.parentNode.insertBefore(box,lead.nextSibling);}
function cabeca(){var h=document.querySelector('[role="banner"] h1, header h1, h1');if(h)h.textContent=T.h1[L];
function boas(el){return [].filter.call(el.querySelectorAll('p'),function(x){return !x.closest('[data-alerta],.aw-c,.aw-cx,footer,nav,[role="region"]')&&(x.textContent||'').trim().length>20;});}
var ps=null,ban=document.querySelectorAll('header,[role="banner"]'),c=ban.length?ban[ban.length-1].nextElementSibling:null;
while(c&&!ps){if(!c.hasAttribute('data-alerta')&&!c.querySelector('[data-alerta]')){var q=boas(c);if(q.length>=2)ps=q;}c=c.nextElementSibling;}
if(!ps){var bt=null;document.querySelectorAll('button,[role="button"],a').forEach(function(b){if(!bt&&/Compartilh|Share|Compart|Partag/i.test(b.textContent||''))bt=b;});
var bx=bt?bt.parentElement:null;while(bx&&boas(bx).length<2&&bx.parentElement&&bx!==document.body)bx=bx.parentElement;if(bx&&bx!==document.body){var q2=boas(bx);if(q2.length>=2)ps=q2;}}
if(ps){ps[0].textContent=T.intro[L];ps[ps.length-1].textContent=T.aviso[L];return true;}return false;}
function cabecaDepois(pg){var n=0;(function tenta(){if(cabeca()){pg.setAttribute('data-sem-intro','1');if(!document.getElementById('aw-si')){var st=document.createElement('style');st.id='aw-si';st.textContent='[data-alerta="pagina"][data-sem-intro] .aw-in,[data-alerta="pagina"][data-sem-intro] .aw-av{display:none!important}';document.head.appendChild(st);}return;}if(++n<25)setTimeout(tenta,400);})();}
function iniciar(){css();var pg=null,hm=null;
if(/\/alerta-was\/?$/.test(p)){pg=document.querySelector('[data-alerta="pagina"],[data-recordes="pagina"]');
if(!pg){pg=document.createElement('div');var ban=document.querySelectorAll('header,[role="banner"]');var ref=ban.length?ban[ban.length-1]:null;var h=document.querySelector('main')||document.body;
if(ref&&ref.parentNode)ref.parentNode.insertBefore(pg,ref.nextSibling);else h.insertBefore(pg,h.firstChild);}
pg.setAttribute('data-alerta','pagina');pg.removeAttribute('data-recordes');cabecaDepois(pg);}
if(/^\/(en|es|fr)?\/?$/.test(p))hm=secaoHome();
var temDest=/\/destinations\//.test(p)||document.querySelector('a[href*="/destinations/"]');
if(!pg&&!hm&&!temDest)return;
carregar(function(d){if(pg)pagina(pg,d);if(hm)home(hm,d);
if(d&&temDest){jget(BASE+'destinos-paises.json').then(function(dp){marcar(d,dp);setTimeout(function(){marcar(d,dp);},2500);setTimeout(function(){marcar(d,dp);},6000);}).catch(function(){});}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
