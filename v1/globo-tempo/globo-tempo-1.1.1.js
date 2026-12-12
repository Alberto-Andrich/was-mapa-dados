/* WAS · Globo do Tempo 1.1.1 (12/12/2026, pedido do Alberto)
   1.1.1: rótulos das pontas da régua (1500 a.C. e 2000) alinhados para dentro do quadro.
   1.1.0: legenda "o que está acontecendo" no alto, rota desenhada do início ao fim ao escolher, nomes no globo, toque mais fácil (área maior + lista quando há várias rotas no ponto).
   Modo "Tempo" do Mapa da aventura: o mapa vira globo e mostra as rotas e os fatos da Linha do tempo
   conforme o ano escolhido na régua. Só existe em globo (sem modo plano). Volta ao mapa normal com um botão.
   Funciona por cima do mapa-aventura (usa window.__wasmapa, a instância MapLibre do mapa), sem alterar o código dele.
   Entradas: botão "Tempo" ao lado de "Globo"; ou a URL ?modo=tempo[&fato=<id da Linha do tempo>][&ano=<ano>].
   Dados: globo-tempo-dados.json, na mesma pasta (gerado por ferramentas/globo_tempo.py). */
(function(){
'use strict';
if(window.__wasGloboTempo)return;window.__wasGloboTempo=1;
var SC=document.currentScript&&document.currentScript.src||'';
var BASE=SC?SC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/globo-tempo/';
var path=location.pathname,L=/^\/en(\/|$)/.test(path)?1:/^\/es(\/|$)/.test(path)?2:/^\/fr(\/|$)/.test(path)?3:0;
var PRE=['','/en','/es','/fr'][L];
var S={
  tempo:['Tempo','Time','Tiempo','Temps'],
  titulo:['Globo do Tempo','Globe of Time','Globo del Tiempo','Globe du Temps'],
  sair:['Voltar ao Mapa da aventura','Back to the Adventure Map','Volver al Mapa de la aventura','Retour à la Carte de l’aventure'],
  sairC:['Mapa','Map','Mapa','Carte'],
  play:['Assistir','Play','Reproducir','Lecture'],
  pausa:['Pausar','Pause','Pausa','Pause'],
  ate:['até','up to','hasta','jusqu’en'],
  n:[['viagem e fato','viagens e fatos'],['journey or event','journeys and events'],['viaje o hecho','viajes y hechos'],['voyage ou fait','voyages et faits']],
  linha:['Ler na Linha do tempo','Read on the Timeline','Leer en la Línea del tiempo','Lire dans la chronologie'],
  verMapa:['Ver no Mapa da aventura','See on the Adventure Map','Ver en el Mapa de la aventura','Voir sur la Carte de l’aventure'],
  fechar:['Fechar','Close','Cerrar','Fermer'],
  carregando:['Carregando o Globo do Tempo…','Loading the Globe of Time…','Cargando el Globo del Tiempo…','Chargement du Globe du Temps…'],
  falha:['Não foi possível carregar o Globo do Tempo.','The Globe of Time could not be loaded.','No se pudo cargar el Globo del Tiempo.','Impossible de charger le Globe du Temps.'],
  ac:['a.C.','BC','a. C.','av. J.-C.'],
  regua:['Ano na régua do tempo','Year on the time bar','Año en la barra del tiempo','Année sur la barre du temps'],
  dica:['Arraste a régua para viajar no tempo. Toque numa rota ou num nome para ler a história.','Drag the bar to travel through time. Tap a route or a name to read its story.','Arrastra la barra para viajar en el tiempo. Toca una ruta o un nombre para leer su historia.','Faites glisser la barre pour voyager dans le temps. Touchez une route ou un nom pour lire son histoire.'],
  qual:['Qual destas histórias?','Which of these stories?','¿Cuál de estas historias?','Laquelle de ces histoires ?'],
  agora:['Agora no globo','Now on the globe','Ahora en el globo','En ce moment sur le globe']
};
function s(k){return S[k][L]}
var CORES={RM:'#8cc4e0',RT:'#e3cb93',RA:'#e2a6bb',RH:'#cfa983'},CORP='#f2c14e';
var reduz=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

// régua não linear: antiguidade comprimida, era das navegações e século XX com mais espaço
var SEG=[[0,240,-1600,1400],[240,700,1400,1900],[700,1000,1900,2026]];
function p2y(p){for(var i=0;i<SEG.length;i++){var g=SEG[i];if(p<=g[1]||i==SEG.length-1){return g[2]+(Math.max(g[0],Math.min(g[1],p))-g[0])/(g[1]-g[0])*(g[3]-g[2])}}}
function y2p(y){for(var i=0;i<SEG.length;i++){var g=SEG[i];if(y<=g[3]||i==SEG.length-1){return g[0]+(Math.max(g[2],Math.min(g[3],y))-g[2])/(g[3]-g[2])*(g[1]-g[0])}}}
function anoTxt(y){y=Math.round(y);return y<0?(-y)+' '+s('ac'):String(y)}
function janela(p){return Math.max(8,p2y(Math.min(1000,p+1))-p2y(Math.max(0,p-45)))}

// ---------- estilo ----------
var css=document.createElement('style');css.textContent=[
'html.was-tempo .wasmapa .abrir-gaveta,html.was-tempo .wasmapa #projecao,html.was-tempo .was-tut-ajuda,html.was-tempo .was-tut,html.was-tempo-ini .was-tut{display:none!important}',
'.wt-bar{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);width:min(760px,calc(100% - 24px));z-index:30;background:rgba(10,14,22,.94);color:#eef2f7;border:1px solid rgba(255,255,255,.12);border-radius:10px;padding:10px 14px 8px;font:14px/1.35 Montserrat,system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)}',
'.wt-top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}',
'.wt-tit{font-size:12px;font-weight:600;color:#e8b04a;margin-right:auto;display:flex;align-items:center;gap:6px}',
'.wt-tit::before{content:"";width:9px;height:9px;border-radius:50%;background:#e8b04a;box-shadow:0 0 10px #e8b04a}',
'.wt-ano{font-size:28px;font-weight:700;line-height:1;letter-spacing:.5px;min-width:4.2em}',
'.wt-cnt{font-size:12px;color:#aab6c6}',
'.wt-b{min-height:40px;padding:6px 14px;border-radius:7px;border:1px solid rgba(255,255,255,.18);background:#1b2433;color:#fff;font:600 13px Montserrat,system-ui,sans-serif;cursor:pointer}',
'.wt-b.on{background:#c4372b;border-color:#c4372b}',
'.wt-b:focus-visible,.wt-r:focus-visible{outline:2px solid #e8b04a;outline-offset:2px}',
'.wt-r{width:100%;margin:10px 0 2px;accent-color:#e8b04a;height:28px;cursor:pointer}',
'.wt-esc{position:relative;height:16px;font-size:11px;color:#8d9aac}',
'.wt-esc span{position:absolute;transform:translateX(-50%);white-space:nowrap}',
'.wt-dica{font-size:12px;color:#aab6c6;margin-top:4px}',
'.wt-card{position:absolute;right:14px;top:14px;z-index:31;width:min(360px,calc(100% - 28px));max-height:calc(100% - 200px);overflow:auto;background:rgba(10,14,22,.96);color:#eef2f7;border:1px solid rgba(255,255,255,.14);border-left:4px solid #e8b04a;border-radius:10px;padding:14px 16px;font:14px/1.5 Montserrat,system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)}',
'.wt-card h3{margin:0 26px 4px 0;font-size:17px;line-height:1.3;color:#fff}',
'.wt-card .wt-per{color:#e8b04a;font-size:12px;font-weight:600;margin-bottom:8px}',
'.wt-card p{margin:0 0 10px}',
'.wt-card a{display:block;color:#9fd0ff;font-weight:600;margin-top:6px;text-decoration:none}',
'.wt-card a:hover{text-decoration:underline}',
'.wt-x{position:absolute;right:8px;top:6px;width:36px;height:36px;border:0;background:none;color:#cfd8e3;font-size:22px;cursor:pointer}',
'.wt-load{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:32;background:rgba(10,14,22,.94);color:#fff;padding:12px 18px;border-radius:8px;font:600 14px Montserrat,system-ui,sans-serif}',
'.wt-agora{position:absolute;left:0;right:0;margin:0 auto;width:max-content;top:46px;z-index:30;max-width:min(620px,calc(100% - 24px));display:flex;align-items:baseline;gap:10px;background:rgba(10,14,22,.9);color:#fff;border:1px solid rgba(255,255,255,.14);border-left:4px solid #e8b04a;border-radius:8px;padding:8px 14px;font:600 15px/1.35 Montserrat,system-ui,sans-serif;text-align:left;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.4);transition:opacity .25s}',
'.wt-agora[hidden]{display:none}.wt-agora b{color:#e8b04a;font-weight:700;white-space:nowrap}.wt-agora span{overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}',
'.wt-agora:focus-visible{outline:2px solid #e8b04a;outline-offset:2px}',
'.wt-card ul{list-style:none;margin:6px 0 0;padding:0}.wt-card li button{display:block;width:100%;text-align:left;min-height:44px;margin:0 0 6px;padding:8px 10px;border-radius:7px;border:1px solid rgba(255,255,255,.14);background:#1b2433;color:#fff;font:600 14px/1.3 Montserrat,system-ui,sans-serif;cursor:pointer}.wt-card li button small{display:block;color:#e8b04a;font-weight:600;font-size:12px;margin-top:2px}.wt-card li button:focus-visible{outline:2px solid #e8b04a}',
'@media(max-width:600px){.wt-bar{bottom:8px;padding:8px 10px 6px}.wt-ano{font-size:22px}.wt-dica{display:none}.wt-card{top:auto;bottom:150px;right:12px;max-height:34vh;padding:12px 14px}.wt-card h3{font-size:16px}.wt-card p{font-size:13.5px}.wt-b{padding:6px 10px}.wt-agora{font-size:13px;top:40px;padding:6px 10px;max-width:calc(100% - 90px)}.wt-tit{display:none}.wt-top{flex-wrap:nowrap}.wt-ano{margin-right:auto}}'
].join('\n');document.head.appendChild(css);

// ---------- estado ----------
var map=null,DATA=null,FEAT=null,ativo=false,ano=1500,pos=y2p(1500),tocando=false,raf=0,ultimoVoo=0,antesGlobo=false,visAntes={},ui={},sel=null,mexendo=false,ultimoAnoUrl=null,ROT=null,agoraI=-1,AN={raf:0,i:-1},TOQUE=!!(window.matchMedia&&matchMedia('(pointer:coarse)').matches);
var CONTEUDO=/^(cl|pt|nm)[A-Z]$|^mk|^rt-/;

function esperaMapa(cb){var n=0;(function t(){var m=window.__wasmapa;if(m&&m.getLayer&&(m.getLayer('fundo')||m.isStyleLoaded())&&document.getElementById('projecao')){map=m;cb()}else if(n++<600)setTimeout(t,100)})()}
function carrega(){if(DATA)return Promise.resolve(DATA);return fetch(BASE+'globo-tempo-dados.json').then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(j){DATA=j;monta();return j})}

function centro(it){if(it.p)return it.p;var l=it.g[Math.floor(it.g.length/2)];return l[Math.floor(l.length/2)]}
function caixa(it){var a=[180,90,-180,-90],ps=it.p?[it.p]:[].concat.apply([],it.g);ps.forEach(function(p){a[0]=Math.min(a[0],p[0]);a[1]=Math.min(a[1],p[1]);a[2]=Math.max(a[2],p[0]);a[3]=Math.max(a[3],p[1])});return a}
function monta(){
  FEAT={type:'FeatureCollection',features:DATA.itens.map(function(it,i){
    var g=it.p?{type:'Point',coordinates:it.p}:{type:'MultiLineString',coordinates:it.g};
    return {type:'Feature',id:i,geometry:g,properties:{ln:it.p?0:1,i:i,y:it.y,y2:it.y2,imp:it.imp,c:it.p?CORP:(CORES[it.c]||'#e3cb93')}}})};
}

// ---------- camadas ----------
function curto(t){if(t.length<=34)return t;var c=t.slice(0,34),k=c.lastIndexOf(' ');return (k>18?c.slice(0,k):c).replace(/[\s,;:–—-]+$/,'')+'…'}
function montaRot(){ROT={type:'FeatureCollection',features:DATA.itens.map(function(it,i){return {type:'Feature',id:i,geometry:{type:'Point',coordinates:centro(it)},properties:{i:i,y:it.y,y2:it.y2,imp:it.imp,n:curto(it.t[L]),c:it.p?CORP:(CORES[it.c]||'#e3cb93')}}})}}
function poeCamadas(){
  if(!ROT)montaRot();
  if(!map.getSource('wt'))map.addSource('wt',{type:'geojson',data:FEAT});
  if(!map.getSource('wt-an-s'))map.addSource('wt-an-s',{type:'geojson',data:vazioAn()});
  if(!map.getLayer('wt-brilho'))map.addLayer({id:'wt-brilho',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,6,6,12],'line-blur':6,'line-opacity':0}});
  if(!map.getLayer('wt-l'))map.addLayer({id:'wt-l',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,['+',0.8,['*',0.25,['get','imp']]],6,['+',2,['*',0.5,['get','imp']]]],'line-opacity':0.3}});
  if(!map.getLayer('wt-sel'))map.addLayer({id:'wt-sel',type:'line',source:'wt',filter:['==',['get','i'],-1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#ffffff','line-width':['interpolate',['linear'],['zoom'],1,3,6,6],'line-opacity':0.35}});
  if(!map.getLayer('wt-an'))map.addLayer({id:'wt-an',type:'line',source:'wt-an-s',filter:['==',['get','k'],'l'],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,4,6,8],'line-opacity':1}});
  if(!map.getLayer('wt-an-h'))map.addLayer({id:'wt-an-h',type:'circle',source:'wt-an-s',filter:['==',['get','k'],'h'],paint:{'circle-color':'#ffffff','circle-radius':6,'circle-stroke-color':['get','c'],'circle-stroke-width':3,'circle-blur':0.1}});
  if(!map.getLayer('wt-p'))map.addLayer({id:'wt-p',type:'circle',source:'wt',filter:['==',['get','ln'],0],paint:{'circle-color':CORP,'circle-radius':['+',3,['get','imp']],'circle-stroke-color':'#1a1205','circle-stroke-width':1.2,'circle-opacity':0.4,'circle-stroke-opacity':0.4}});
  var hw=TOQUE?26:14;
  if(!map.getLayer('wt-hit'))map.addLayer({id:'wt-hit',type:'line',source:'wt',filter:['==',['get','ln'],1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#000','line-width':hw,'line-opacity':0.01}});
  if(!map.getLayer('wt-phit'))map.addLayer({id:'wt-phit',type:'circle',source:'wt',filter:['==',['get','ln'],0],paint:{'circle-color':'#000','circle-radius':hw/2+4,'circle-opacity':0.01}});
  if(!map.getSource('wt-rot'))map.addSource('wt-rot',{type:'geojson',data:ROT});
  if(!map.getLayer('wt-nome'))map.addLayer({id:'wt-nome',type:'symbol',source:'wt-rot',filter:['==',['get','i'],-1],layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':['interpolate',['linear'],['zoom'],1,11,4,13,7,15],'text-max-width':9,'text-variable-anchor':['top','bottom','left','right'],'text-radial-offset':0.7,'text-justify':'auto','symbol-sort-key':['-',10,['get','imp']],'text-padding':4},paint:{'text-color':'#ffffff','text-halo-color':'rgba(8,11,15,.92)','text-halo-width':1.6}});
}
function vazioAn(){return {type:'FeatureCollection',features:[]}}
function partes(it){return it.p?[]:it.g}
function animaRota(i,dur){
  cancelAnimationFrame(AN.raf);AN.i=i;var src=map.getSource('wt-an-s');if(!src)return;
  var it=DATA.itens[i];if(!it||it.p){src.setData(vazioAn());return}
  var c=CORES[it.c]||'#e3cb93',ps=partes(it),seg=[],tot=0;
  ps.forEach(function(l,pi){for(var k=1;k<l.length;k++){var a=l[k-1],b=l[k],dx=(b[0]-a[0])*Math.cos((a[1]+b[1])*Math.PI/360),dy=b[1]-a[1],d=Math.sqrt(dx*dx+dy*dy);seg.push([pi,k,d]);tot+=d}});
  function quadro(f){var alvo=tot*f,acc=0,out=[],cab=null;
    for(var pi=0;pi<ps.length;pi++){out.push([ps[pi][0]])}
    for(var j=0;j<seg.length;j++){var g=seg[j],l=ps[g[0]],a=l[g[1]-1],b=l[g[1]];
      if(acc+g[2]<=alvo){out[g[0]].push(b);acc+=g[2];cab=b}
      else{var r=g[2]?(alvo-acc)/g[2]:0;if(r>0){cab=[a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r];out[g[0]].push(cab)}break}}
    out=out.filter(function(l){return l.length>1});
    var fs=[];if(out.length)fs.push({type:'Feature',geometry:{type:'MultiLineString',coordinates:out},properties:{k:'l',c:c}});
    if(cab&&f<1)fs.push({type:'Feature',geometry:{type:'Point',coordinates:cab},properties:{k:'h',c:c}});
    src.setData({type:'FeatureCollection',features:fs})}
  if(reduz||!tot){quadro(1);return}
  dur=dur||Math.min(4200,Math.max(1600,tot*25));var t0=performance.now();
  (function f(t){var x=Math.min(1,(t-t0)/dur);quadro(x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2);if(x<1&&AN.i===i)AN.raf=requestAnimationFrame(f)})(t0)}
function paraAn(){cancelAnimationFrame(AN.raf);AN.i=-1;var src=map&&map.getSource('wt-an-s');if(src)src.setData(vazioAn())}
function tiraCamadas(){cancelAnimationFrame(AN.raf);AN.i=-1;['wt-nome','wt-phit','wt-hit','wt-p','wt-an-h','wt-an','wt-sel','wt-l','wt-brilho'].forEach(function(id){if(map.getLayer(id))map.removeLayer(id)});['wt','wt-an-s','wt-rot'].forEach(function(id){if(map.getSource(id))map.removeSource(id)})}
function mantemOculto(){if(!ativo||mantemOculto.em)return;mantemOculto.em=true;try{map.getStyle().layers.forEach(function(l){if(CONTEUDO.test(l.id)){var v=map.getLayoutProperty(l.id,'visibility')||'visible';if(v!=='none'){visAntes[l.id]=v;map.setLayoutProperty(l.id,'visibility','none')}}})}catch(e){}mantemOculto.em=false}
function escondeConteudo(){visAntes={};map.getStyle().layers.forEach(function(l){if(CONTEUDO.test(l.id)){visAntes[l.id]=map.getLayoutProperty(l.id,'visibility')||'visible';map.setLayoutProperty(l.id,'visibility','none')}})}
function mostraConteudo(){Object.keys(visAntes).forEach(function(id){if(map.getLayer(id))map.setLayoutProperty(id,'visibility',visAntes[id])});visAntes={}}

function aplicaAno(){
  ano=p2y(pos);var w=janela(pos),y0=ano-w;
  var ate=['<=',['get','y'],ano],rec=['>=',['get','y2'],y0];
  map.setFilter('wt-l',['all',['==',['get','ln'],1],ate]);
  map.setFilter('wt-brilho',['all',['==',['get','ln'],1],ate,rec]);
  map.setFilter('wt-p',['all',['==',['get','ln'],0],ate]);
  map.setPaintProperty('wt-l','line-opacity',['case',rec,1,0.22]);
  map.setPaintProperty('wt-l','line-color',['case',rec,['get','c'],'#8095ab']);
  map.setPaintProperty('wt-l','line-width',['interpolate',['linear'],['zoom'],1,['case',rec,['+',1.4,['*',0.35,['get','imp']]],0.7],6,['case',rec,['+',3,['*',0.6,['get','imp']]],1.4]]);
  map.setPaintProperty('wt-brilho','line-opacity',0.6);
  map.setPaintProperty('wt-p','circle-opacity',['case',rec,1,0.35]);
  map.setPaintProperty('wt-p','circle-stroke-opacity',['case',rec,1,0.35]);
  var n=0;for(var i=0;i<DATA.itens.length;i++){if(DATA.itens[i].y<=ano)n++;else break}
  ui.ano.textContent=anoTxt(ano);ui.r.value=String(Math.round(pos));ui.r.setAttribute('aria-valuetext',anoTxt(ano));
  map.setFilter('wt-hit',['all',['==',['get','ln'],1],ate]);map.setFilter('wt-phit',['all',['==',['get','ln'],0],ate]);
  map.setFilter('wt-nome',['any',['==',['get','i'],sel==null?-1:sel],['all',ate,rec,['>=',['get','imp'],innerWidth<600?4:2]]]);
  ui.cnt.textContent=s('ate')+' '+anoTxt(ano)+': '+n+' '+S.n[L][n==1?0:1];
  legenda(w);
  if(ultimoAnoUrl!==Math.round(ano)){ultimoAnoUrl=Math.round(ano);clearTimeout(aplicaAno.t);aplicaAno.t=setTimeout(urlPoe,400)}
}
function legenda(w){if(!ui.agora)return;var y0=ano-w,best=-1,bi=null;
  for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(it.y>ano)break;if(it.y2>=y0){var sc=it.imp*1000+it.y;if(sc>best){best=sc;bi=i}}}
  if(bi==null){ui.agora.hidden=true;agoraI=-1;return}
  ui.agora.hidden=!!ui.card;
  if(bi===agoraI)return;agoraI=bi;var it=DATA.itens[bi];
  ui.agoraA.textContent=it.per?it.per[L]:anoTxt(it.y);ui.agoraT.textContent=it.t[L];
  ui.agora.setAttribute('aria-label',s('agora')+': '+ui.agoraA.textContent+', '+it.t[L]);
  if(sel==null&&tocando&&!it.p)animaRota(bi,2400)}
function urlPoe(){try{var u=new URL(location.href);u.searchParams.set('modo','tempo');u.searchParams.set('ano',String(Math.round(ano)));if(sel!=null)u.searchParams.set('fato',DATA.itens[sel].id);else u.searchParams.delete('fato');history.replaceState(history.state,'',u.pathname+u.search+u.hash)}catch(e){}}
function urlTira(){try{var u=new URL(location.href);['modo','ano','fato'].forEach(function(k){u.searchParams.delete(k)});history.replaceState(history.state,'',u.pathname+u.search+u.hash)}catch(e){}}

// ---------- interface ----------
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
function montaUI(){
  var alvo=document.querySelector('.wasmapa .mapa-area')||document.querySelector('.wasmapa .palco')||map.getContainer().parentElement;
  var bar=el('div','wt-bar');bar.setAttribute('role','region');bar.setAttribute('aria-label',s('titulo'));
  var top=el('div','wt-top');
  var tit=el('div','wt-tit',s('titulo'));
  ui.ano=el('div','wt-ano');ui.ano.setAttribute('aria-live','polite');
  ui.play=el('button','wt-b',s('play'));ui.play.type='button';ui.play.onclick=function(){tocando?para():toca()};
  var sair=el('button','wt-b',s('sairC'));sair.type='button';sair.title=s('sair');sair.setAttribute('aria-label',s('sair'));sair.onclick=function(){desliga()};
  top.append(tit,ui.ano,ui.play,sair);
  ui.r=el('input','wt-r');ui.r.type='range';ui.r.min='0';ui.r.max='1000';ui.r.step='1';ui.r.setAttribute('aria-label',s('regua'));
  ui.r.addEventListener('input',function(){para();pos=+ui.r.value;aplicaAno()});
  var esc=el('div','wt-esc');[-1500,0,1000,1500,1700,1800,1900,1950,2000].forEach(function(y){var sp=el('span',null,anoTxt(y));var pc=y2p(y)/10;sp.style.left=pc+'%';if(pc<5)sp.style.transform='none';else if(pc>95)sp.style.transform='translateX(-100%)';esc.appendChild(sp)});
  if(innerWidth<600)[].slice.call(esc.children).forEach(function(c,i){if([1,4,7].indexOf(i)>=0)c.remove()});
  ui.cnt=el('div','wt-cnt');
  var dica=el('div','wt-dica',s('dica'));
  bar.append(top,ui.r,esc,ui.cnt,dica);
  ui.agora=el('button','wt-agora');ui.agora.type='button';ui.agora.hidden=true;ui.agoraA=el('b');ui.agoraT=el('span');ui.agora.append(ui.agoraA,ui.agoraT);
  ui.agora.onclick=function(){if(agoraI>=0){para();card(agoraI,true)}};
  alvo.appendChild(ui.agora);
  alvo.appendChild(bar);ui.bar=bar;ui.alvo=alvo;
}
function fechaCard(){if(ui.card){ui.card.remove();ui.card=null}var tinha=sel!=null;sel=null;if(map.getLayer('wt-sel'))map.setFilter('wt-sel',['==',['get','i'],-1]);if(tinha)paraAn();if(ui.agora&&agoraI>=0)ui.agora.hidden=false;if(DATA&&ui.r)aplicaAno();urlPoe()}
function pad(){return innerWidth<600?{top:96,bottom:Math.round(158+innerHeight*0.34),left:24,right:24}:{top:60,bottom:190,left:40,right:innerWidth>700?400:40}}
function card(i,voa){
  fechaCard();sel=i;var it=DATA.itens[i];
  map.setFilter('wt-sel',['==',['get','i'],i]);animaRota(i);if(ui.agora)ui.agora.hidden=true;aplicaAno();
  var c=el('div','wt-card');c.setAttribute('role','dialog');c.setAttribute('aria-label',it.t[L]);
  var x=el('button','wt-x','×');x.type='button';x.setAttribute('aria-label',s('fechar'));x.onclick=fechaCard;
  c.append(x,el('h3',null,it.t[L]));
  var per=it.per?it.per[L]:it.d?it.d.split('-').reverse().join('/'):anoTxt(it.y);
  c.appendChild(el('div','wt-per',per));
  if(it.x&&it.x[L]&&it.x[L]!==it.t[L])c.appendChild(el('p',null,it.x[L]));
  var a1=el('a',null,s('linha'));a1.href=PRE+'/sobre-a-was/linha-do-tempo#lt-'+encodeURIComponent(it.id);c.appendChild(a1);
  var a2=el('a',null,s('verMapa'));a2.href='#';a2.onclick=function(e){e.preventDefault();var b=caixa(it);desliga(function(){map.fitBounds([[b[0],b[1]],[b[2],b[3]]],{padding:80,maxZoom:6,duration:reduz?0:1400})})};c.appendChild(a2);
  ui.alvo.appendChild(c);ui.card=c;if(ui.agora)ui.agora.hidden=true;urlPoe();
  if(voa){var bx=caixa(it);map.fitBounds([[bx[0],bx[1]],[bx[2],bx[3]]],{padding:pad(),maxZoom:3.2,duration:reduz?0:1400})}
}
function clique(e){var b=TOQUE?18:8,f=map.queryRenderedFeatures([[e.point.x-b,e.point.y-b],[e.point.x+b,e.point.y+b]],{layers:['wt-nome','wt-phit','wt-hit']});
  if(!f.length)return;var vis={},lista=[],y0=ano-janela(pos);
  f.forEach(function(x){var i=x.properties.i;if(vis[i])return;vis[i]=1;var it=DATA.itens[i];lista.push({i:i,r:(it.y2>=y0?100:0)+it.imp*10+(x.layer.id==='wt-nome'?50:0),y:it.y})});
  lista.sort(function(a,b){return b.r-a.r||b.y-a.y});para();
  var top=lista.filter(function(x){return x.r>=lista[0].r-60}).slice(0,6);
  if(top.length<2||lista[0].r-(top[1]?top[1].r:0)>=50){card(lista[0].i,true);return}
  escolhe(top.map(function(x){return x.i}))}
function escolhe(ids){fechaCard();var c=el('div','wt-card');c.setAttribute('role','dialog');c.setAttribute('aria-label',s('qual'));
  var x=el('button','wt-x','×');x.type='button';x.setAttribute('aria-label',s('fechar'));x.onclick=fechaCard;
  c.append(x,el('h3',null,s('qual')));var ul=el('ul');
  ids.forEach(function(i){var it=DATA.itens[i],li=el('li'),bt=el('button');bt.type='button';bt.textContent=it.t[L];var sm=el('small',null,it.per?it.per[L]:anoTxt(it.y));bt.appendChild(sm);bt.onclick=function(){card(i,true)};li.appendChild(bt);ul.appendChild(li)});
  c.appendChild(ul);ui.alvo.appendChild(c);ui.card=c;if(ui.agora)ui.agora.hidden=true;var p=c.querySelector('li button');if(p)p.focus()}
function cursorOn(){map.getCanvas().style.cursor='pointer'}function cursorOff(){map.getCanvas().style.cursor=''}

// ---------- reprodução ----------
function toca(){if(pos>=999)pos=0;tocando=true;ui.play.textContent=s('pausa');ui.play.classList.add('on');var t0=performance.now();
  (function f(t){if(!tocando)return;var dt=Math.min(100,t-t0);t0=t;var antes=ano;pos=Math.min(1000,pos+dt*1000/90000);aplicaAno();segue(antes,ano);if(pos>=1000){para();return}raf=requestAnimationFrame(f)})(t0)}
function para(){tocando=false;cancelAnimationFrame(raf);if(ui.play){ui.play.textContent=s('play');ui.play.classList.remove('on')}}
function segue(a,b){if(mexendo||reduz)return;var agora=Date.now();if(agora-ultimoVoo<3200)return;var melhor=null;
  for(var i=0;i<DATA.itens.length;i++){var it=DATA.itens[i];if(it.y>b)break;if(it.y>a&&it.imp>=4&&(!melhor||it.imp>melhor.imp))melhor=it}
  if(melhor){ultimoVoo=agora;map.easeTo({center:centro(melhor),duration:2600,essential:false})}}

// ---------- liga / desliga ----------
function liga(opc){
  if(ativo||liga.em)return;liga.em=true;opc=opc||{};document.documentElement.classList.add('was-tempo-ini');
  var ld=el('div','wt-load',s('carregando'));(document.querySelector('.wasmapa .mapa-area')||document.body).appendChild(ld);
  esperaMapa(function(){
    carrega().then(function(){
      ld.remove();liga.em=false;document.documentElement.classList.remove('was-tempo-ini');ativo=true;document.documentElement.classList.add('was-tempo');
      var bp=document.getElementById('projecao');antesGlobo=bp.getAttribute('aria-pressed')==='true';if(!antesGlobo)bp.click();
      var fg=document.querySelector('.wasmapa .fechar-gaveta');if(fg&&fg.offsetParent)fg.click();
      var pu=document.querySelector('.was-tut .pular');if(pu)try{pu.click()}catch(e){}
      escondeConteudo();poeCamadas();montaUI();map.on('styledata',mantemOculto);
      map.on('click',clique);
      ['wt-hit','wt-phit','wt-nome'].forEach(function(id){map.on('mouseenter',id,cursorOn);map.on('mouseleave',id,cursorOff)});
      map.on('dragstart',mexe);map.on('dragend',solta);
      if(ui.bt){ui.bt.setAttribute('aria-pressed','true');ui.bt.classList.add('on')}
      var idx=-1;if(opc.fato){for(var i=0;i<DATA.itens.length;i++)if(DATA.itens[i].id===opc.fato){idx=i;break}}
      if(idx>=0){var it=DATA.itens[idx],bx=caixa(it);pos=y2p(it.y+0.5);aplicaAno();card(idx);map.fitBounds([[bx[0],bx[1]],[bx[2],bx[3]]],{padding:pad(),maxZoom:3.2,duration:reduz?0:1800})}
      else{pos=y2p(opc.ano!=null&&!isNaN(opc.ano)?opc.ano:1500);aplicaAno();map.easeTo({center:[-25,20],zoom:map.getMinZoom(),duration:reduz?0:1500})}
    }).catch(function(){liga.em=false;document.documentElement.classList.remove('was-tempo-ini');ld.textContent=s('falha');setTimeout(function(){ld.remove()},4000)});
  });
}
function mexe(){mexendo=true}function solta(){mexendo=false;ultimoVoo=Date.now()}
function desliga(depois){
  if(!ativo)return;para();fechaCard();
  map.off('styledata',mantemOculto);map.off('click',clique);['wt-hit','wt-phit','wt-nome'].forEach(function(id){map.off('mouseenter',id,cursorOn);map.off('mouseleave',id,cursorOff)});map.off('dragstart',mexe);map.off('dragend',solta);
  tiraCamadas();mostraConteudo();if(ui.bar)ui.bar.remove();if(ui.agora){ui.agora.remove();ui.agora=null}agoraI=-1;cursorOff();
  document.documentElement.classList.remove('was-tempo');ativo=false;
  var bp=document.getElementById('projecao');if(!antesGlobo&&bp&&bp.getAttribute('aria-pressed')==='true')bp.click();
  if(ui.bt){ui.bt.setAttribute('aria-pressed','false');ui.bt.classList.remove('on');ui.bt.focus()}
  urlTira();if(typeof depois==='function')setTimeout(depois,60);
}
document.addEventListener('keydown',function(e){if(!ativo)return;if(e.key==='Escape'){if(ui.card)fechaCard();else desliga()}});

// ---------- botão "Tempo" ao lado de "Globo" ----------
function botao(){var bp=document.getElementById('projecao');if(!bp||document.getElementById('wt-botao'))return;
  var b=el('button',bp.className+' wt-botao',s('tempo'));b.id='wt-botao';b.type='button';b.setAttribute('aria-pressed','false');b.title=s('titulo');
  b.onclick=function(){ativo?desliga():liga({})};bp.parentNode.insertBefore(b,bp);ui.bt=b;
  var st=document.createElement('style');st.textContent='#wt-botao{margin-bottom:6px}#wt-botao.on{background:#c4372b;border-color:#c4372b;color:#fff}';document.head.appendChild(st);}

(function(){var q=new URLSearchParams(location.search);
  if(q.get('modo')==='tempo'){var go=function(){liga({fato:q.get('fato'),ano:q.has('ano')?parseFloat(q.get('ano')):null})};if(document.querySelector('.wasmapa'))go();else document.addEventListener('DOMContentLoaded',go)}})();
esperaMapa(function(){botao()});
window.wasGloboTempo={liga:liga,desliga:desliga};
})();
