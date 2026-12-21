/* wasmapatoque 1.0.12 - WAS 10/12/2026
   1.0.12: o (i) do MapLibre 5 e um <summary> (nao <button>); agora o toque nele com o mapa travado abre os creditos.
   1.0.11 (Alberto 10/12 10h37): o (i) dos creditos abria vazio. Causa: o Webflow zera a fonte de divs dentro de figuras de texto rico (.w-richtext figure div{font-size:0}); agora o texto dos creditos tem 11 px. E, com o mapa travado no toque, tocar em qualquer botao do mapa (i, tela cheia, zoom, Globo/Plano, vistas) ja aciona o botao na hora (o (i) abre sem destravar o mapa).
   1.0.10 (Alberto 10/12 10h15, perfil de Darwin): os botoes de vistas do mapa (ex.: A volta ao mundo / Darwin na America do Sul, .wmm-vs) ficavam embaixo a direita, por cima do botao (i) dos creditos. Agora, quando cabem, vao para o alto, a esquerda do botao de tela cheia (qualquer aparelho). Em mapa estreito (celular) ficam onde estavam, acima de Globo/Plano, longe do (i); ali o aviso de toque, quando volta embaixo, sobe acima deles.
   1.0.9 (Alberto 10/12 10h04): na PRIMEIRA vez o aviso aparece no centro do mapa; depois que a pessoa usou um mapa da pagina e ele travou de novo, o aviso volta embaixo, centralizado (em mapas estreitos, logo acima dos botoes Globo/Plano).
   1.0.8 (Alberto 10/12 09h45): creditos do mapa (NASA · Natural Earth · WAS, canto inferior direito) ficavam pretos no fundo escuro ao abrir; agora texto branco em fundo escuro, em qualquer aparelho (computador tambem).
   1.0.7: quando o mini mapa troca de rota ele cria um mapa novo na mesma figura; o mapa antigo (e seu veu) agora sai da lista, e o botao ativa sempre o mapa vivo.
   1.0.6 (Alberto 10/12, Rotas e caminhos): o aviso saiu do centro do mapa e foi para o alto, centralizado (o centro e onde o mapa pousa os pontos; embaixo ficam os botoes de projecao). Tocar num botao de partida, paradas ou chegada (.rc-par button, ou qualquer elemento com data-wmt-ativa) ja ativa o mapa da mesma secao, sem pedir outro toque; a rolagem suave ate o mapa nao o desativa (1,6 s de folga).
   1.0.5 (Alberto testou no iPad: voltava rapido demais): trava apos 8 s sem toque (era 3 s); o aviso reaparece com fade suave de 0,8 s.
   1.0.4 (Alberto 07/12): em tela de toque o mapa da pagina (fora da tela cheia) tem no maximo 60% da altura da tela (minimo 260 px), para sobrar faixa para rolar a pagina (iPad deitado: 82% -> 60%).
   1.0.3 (Alberto 07/12 04h): o mapa ativo volta a TRAVAR depois de 3 s sem toque nele (o aviso reaparece), alem de tocar fora e sair da tela.
   Original: (decisao do Alberto: "Tocar no mapa para ativar")
   1.0.2: com o mapa inativo, um VEU transparente fica por cima do mapa, FORA da caixa .wmm. Assim o toque nao passa
   pelos ouvintes de toque do mapa (nao passivos), e o Safari do iPad rola a pagina livre. Um toque (sem arrastar) no veu ativa o mapa.
   Tocar fora, ou o mapa sair da tela, desativa. Tela cheia: sempre ativo. Computador com mouse: nada muda. Diagnostico: ?wmtdiag */
(function(){
var toque=(navigator.maxTouchPoints||0)>0&&(matchMedia('(pointer:coarse)').matches||/Mac|iP/.test(navigator.platform||''));
var feitos=[],lg=[];
if(/wmtdiag/.test(location.search)){var pn=document.createElement('pre');pn.style.cssText='position:fixed;left:6px;bottom:6px;z-index:2147483647;background:rgba(0,0,0,.85);color:#7f7;font:12px/1.3 monospace;padding:6px;margin:0;max-width:96vw;white-space:pre-wrap;pointer-events:none';
 var poe=function(){if(document.body&&!pn.parentNode)document.body.appendChild(pn)};document.addEventListener('DOMContentLoaded',poe);poe();
 ['touchstart','touchmove','touchend'].forEach(function(k){window.addEventListener(k,function(e){var t=e.target,n=t&&t.className;n=(n&&n.baseVal===undefined)?String(n).split(' ')[0]:(t&&t.nodeName);lg.unshift(k+' '+n+' y='+Math.round(scrollY));if(lg.length>5)lg.length=5;},{passive:true,capture:true});});
 setInterval(function(){var M=feitos[0];pn.textContent='wmt 1.0.12 toque='+toque+' mapas='+(window.__wmm||[]).length+' prontos='+feitos.length+(M?' ativo='+M.__wmtOn+' veu='+(M.__veu&&M.__veu.style.display!=='none'):'')+'\n'+lg.join('\n');},400);}
(function(){var c=document.createElement('style');c.textContent='.wmm .maplibregl-ctrl.maplibregl-ctrl-attrib,.wmm .maplibregl-ctrl-attrib-inner,.wmm .maplibregl-ctrl-attrib a{color:#fff!important}.wmm .maplibregl-ctrl-attrib.maplibregl-compact-show{background:rgba(10,14,19,.85)!important}.wmm .maplibregl-ctrl-attrib-inner{font-size:11px!important;line-height:1.4!important}';(document.head||document.documentElement).appendChild(c);
 var c2=document.createElement('style');c2.textContent='.wmm.wmt-vs-topo .wmm-pj.wmm-vs{top:12px!important;bottom:auto!important;right:68px!important;left:auto!important}';(document.head||document.documentElement).appendChild(c2);
 function vsTopo(){var L=document.querySelectorAll('.wmm.tem-vs');for(var i=0;i<L.length;i++){var b=L[i],v=b.querySelector('.wmm-vs');if(!v)continue;var w=b.getBoundingClientRect().width;if(!w)continue;b.classList.toggle('wmt-vs-topo',w>=v.scrollWidth+140);}}
 setInterval(vsTopo,1000);addEventListener('resize',vsTopo);document.addEventListener('DOMContentLoaded',vsTopo);})();
if(!toque)return;
var p=location.pathname,L=(p.match(/^\/(en|es|fr)(\/|$)/)||[])[1]||'pt';
var TX={pt:'Toque no mapa para movê-lo',en:'Tap the map to move it',es:'Toca el mapa para moverlo',fr:'Touchez la carte pour la déplacer'}[L];
var st=document.createElement('style');
document.documentElement.classList.add('wmm-limita');
st.textContent='.wmm-limita .wmm:not(.wmm-cheia .wmm){max-height:max(260px,60svh)!important}'+
'.wmt-veu{position:absolute;z-index:9;background:transparent;touch-action:pan-x pan-y;-webkit-tap-highlight-color:transparent;cursor:pointer}'+
'.wmt-veu span{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:rgba(10,22,34,.82);color:#fff;font:600 14px/1.3 Lato,sans-serif;padding:8px 15px;border-radius:999px;border:1px solid rgba(255,255,255,.35);white-space:nowrap;pointer-events:none;animation:wmtfade .8s ease}@keyframes wmtfade{from{opacity:0}to{opacity:1}}'+
'@media (max-width:479px){.wmt-veu span{font-size:13px;padding:7px 13px}}'+
'.wmt-veu.wmt-baixo span{top:auto;bottom:12px;transform:translateX(-50%)}.wmt-veu.wmt-baixo.wmt-estreito span{bottom:58px}.wmt-veu.wmt-baixo.wmt-vsbaixo span{bottom:106px}';
document.head.appendChild(st);
var ultScroll=0,ESPERA=8000,jaUsou=false;
function arma(M){clearTimeout(M.__wmtT);if(!M.__wmtOn||cheia(M))return;M.__wmtT=setTimeout(function(){if(M.__dedos>0){arma(M);return;}if(!cheia(M))liga(M,false);},ESPERA);}
function cheia(M){return M.fig&&M.fig.classList.contains('wmm-cheia');}
function poeVeu(M){var v=M.__veu,b=M.box,pai=v.parentNode;if(!b||!pai)return;
 var rp=pai.getBoundingClientRect(),rb=b.getBoundingClientRect();
 v.style.left=(rb.left-rp.left+pai.scrollLeft-pai.clientLeft)+'px';v.style.top=(rb.top-rp.top+pai.scrollTop-pai.clientTop)+'px';
 v.style.width=rb.width+'px';v.style.height=rb.height+'px';v.classList.toggle('wmt-estreito',rb.width<480);v.classList.toggle('wmt-vsbaixo',b.classList.contains('tem-vs')&&!b.classList.contains('wmt-vs-topo'));}
function liga(M,on){
 var m=M.map;if(cheia(M))on=true;
 if(M.__wmtOn===on)return;M.__wmtOn=on;
 try{if(on){m.dragPan.enable();m.touchZoomRotate.enable();m.touchZoomRotate.disableRotation();}else{m.dragPan.disable();m.touchZoomRotate.disable();}}catch(e){}
 if(on)jaUsou=true;
 if(M.__veu){if(on)M.__veu.style.display='none';else{M.__veu.classList.toggle('wmt-baixo',jaUsou);M.__veu.style.display='block';poeVeu(M);}}
 if(on)arma(M);else clearTimeout(M.__wmtT);
}
function botaoSob(M,x,y){if(!document.elementsFromPoint)return null;var L=document.elementsFromPoint(x,y),dono=M.fig||M.box;for(var i=0;i<L.length;i++){var e=L[i];if(e===M.__veu||M.__veu.contains(e))continue;if(!dono.contains(e))return null;var b=e.closest('button,a,summary');if(b&&dono.contains(b))return b;}return null;}
var engole=0;document.addEventListener('click',function(e){if(Date.now()-engole<700&&e.isTrusted){for(var i=0;i<feitos.length;i++){var d=feitos[i].fig||feitos[i].box;if(d&&d.contains(e.target)){e.preventDefault();e.stopPropagation();engole=0;return;}}}},true);
function prepara(M){
 if(!M||!M.map||M.__wmt)return;
 var b=M.box||M.map.getContainer().closest('.wmm')||M.map.getContainer();M.box=M.box||b;
 var pai=b.parentNode;if(!pai)return;
 M.__wmt=1;feitos.push(M);
 if(getComputedStyle(pai).position==='static')pai.style.position='relative';
 var v=document.createElement('div');v.className='wmt-veu';v.setAttribute('aria-hidden','true');
 var s=document.createElement('span');s.textContent=TX;v.appendChild(s);pai.appendChild(v);M.__veu=v;
 var ini=0,moveu=false,rolava=false;
 v.addEventListener('touchstart',function(){ini=Date.now();moveu=false;rolava=(Date.now()-ultScroll)<700;},{passive:true});
 v.addEventListener('touchmove',function(){moveu=true;},{passive:true});
 v.addEventListener('touchend',function(e){if(e.touches.length===0&&!moveu&&!rolava&&(Date.now()-ini)<600&&(Date.now()-ultScroll)>300){var t=e.changedTouches&&e.changedTouches[0],bt=t?botaoSob(M,t.clientX,t.clientY):null;if(bt){var so=bt.closest('.maplibregl-ctrl-attrib');if(!so)liga(M,true);bt.click();engole=Date.now();M.__fwd=engole;return;}liga(M,true);}},{passive:true});
 v.addEventListener('click',function(e){if(Date.now()-(M.__fwd||0)<800)return;var bt=botaoSob(M,e.clientX,e.clientY);if(bt){if(!bt.closest('.maplibregl-ctrl-attrib'))liga(M,true);bt.click();return;}liga(M,true);});
 M.__dedos=0;var cx=M.box;
 ['touchstart','touchmove'].forEach(function(k){cx.addEventListener(k,function(e){M.__dedos=e.touches.length;if(M.__wmtOn)arma(M);},{passive:true,capture:true});});
 ['touchend','touchcancel'].forEach(function(k){cx.addEventListener(k,function(e){M.__dedos=e.touches.length;if(M.__wmtOn)arma(M);},{passive:true,capture:true});});
 try{M.map.on('move',function(){if(M.__wmtOn&&M.__dedos>0)arma(M);});}catch(e){}
 if('ResizeObserver' in window)new ResizeObserver(function(){if(!M.__wmtOn)poeVeu(M);}).observe(b);
 addEventListener('resize',function(){if(!M.__wmtOn)poeVeu(M);});
 if(M.fig&&'MutationObserver' in window)new MutationObserver(function(){liga(M,!!cheia(M));}).observe(M.fig,{attributes:true,attributeFilter:['class']});
 M.__wmtOn=null;liga(M,false);
}
addEventListener('scroll',function(){ultScroll=Date.now();feitos.forEach(function(M){if(!M.__wmtOn||cheia(M)||Date.now()<(M.__graca||0))return;var r=M.box.getBoundingClientRect();if(r.bottom<60||r.top>innerHeight-60)liga(M,false);});},{passive:true});
document.addEventListener('touchstart',function(e){feitos.forEach(function(M){if(!M.__wmtOn||cheia(M))return;if(!(M.fig||M.box).contains(e.target))liga(M,false);});},{passive:true,capture:true});
/* 1.0.6: botao que leva o mapa a um ponto (partida, paradas, chegada) ativa o mapa da mesma secao */
document.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('.rc-par button,[data-wmt-ativa]');if(!b)return;
 var raiz=b.closest('#was-rotas,[data-wmt-raiz],section,article')||document.body,alvo=null;
 limpa();for(var i=feitos.length-1;i>=0&&!alvo;i--){if(raiz.contains(feitos[i].box))alvo=feitos[i];}if(!alvo&&feitos.length)alvo=feitos[feitos.length-1];if(!alvo||cheia(alvo))return;
 alvo.__graca=Date.now()+1600;liga(alvo,true);arma(alvo);},true);
function vivo(M){var W=window.__wmm||[];return W.indexOf(M)>-1&&M.box&&M.box.isConnected;}
function limpa(){for(var i=feitos.length-1;i>=0;i--){var M=feitos[i];if(!vivo(M)){clearTimeout(M.__wmtT);if(M.__veu&&M.__veu.parentNode)M.__veu.parentNode.removeChild(M.__veu);feitos.splice(i,1);}}}
function varre(){limpa();(window.__wmm||[]).forEach(prepara);feitos.forEach(function(M){if(!M.__wmtOn)poeVeu(M);});}
varre();setInterval(varre,1000);
})();
