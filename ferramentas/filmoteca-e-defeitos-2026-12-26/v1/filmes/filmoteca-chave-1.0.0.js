/* WAS filmoteca-chave 1.0.0 (26/12/2026): tira SÓ o player de 3 filmes com direitos em avaliação, na Filmoteca (/content/film-library) e na página de cada filme (/films/...). Ficha, texto e capa ficam; o filme passa a "Em curadoria", nas 4 línguas.
 * Entra ANTES do código que monta a página, sem defer e sem async.
 * CHAVE: para ligar um filme de volta, escrever o nome dele em data-ligar, na própria linha do script no Webflow. Vários: separar por espaço. Não precisa de arquivo novo nem muda o integrity.
 *   <script src=".../filmoteca-chave-1.0.0.js" data-ligar="agricultural-explorations-ceylon-sumatra-java" ...></script>
 * Desfazer tudo: tirar a linha. Guia: ferramentas/filmoteca-e-defeitos-2026-12-26/LEIA.md. Nunca editar: fazer versão nova. */
(function(){
var FORA={
'preparativos-kon-tiki':'Preparativos_de_la_expedición_Kon_Tiki.webm',
'en-las-ruinas-de-chan-chan':'En_las_ruinas_de_Chan_Chan.webm',
'agricultural-explorations-ceylon-sumatra-java':'Agricultural_Explorations_in_Ceylon,_Sumatra,_and_Java_1925-1926.webm'
};
var d=document,cs=d.currentScript,on=((cs&&cs.getAttribute('data-ligar'))||'').split(/[\s,;]+/);
on.forEach(function(s){delete FORA[s]});
var nomes=Object.keys(FORA).map(function(k){return FORA[k]});if(!nomes.length)return;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0;
var TST=['Em teste','On test','En prueba','En test'][L],CUR=['Em curadoria','In curation','En curaduría','En curation'][L];
var U=/https?:\/\/upload\.wikimedia\.org\/[^\s"'<>\\]+/g;
function dec(u){try{u=decodeURIComponent(u)}catch(e){}return u.normalize?u.normalize('NFC'):u}
/* endereço do vídeo de um dos filmes desligados (as fotos .jpg do quadro não contam) */
function preso(u){if(!u||u.indexOf('upload.wikimedia.org')<0)return false;u=dec(u);if(/\.(jpe?g|png|webp)$/i.test(u))return false;return nomes.some(function(n){return u.indexOf(n)>=0})}
function limpa(t){return t.replace(U,function(u){return preso(u)?'':u})}
/* 1. antes de a página montar: apaga o endereço do vídeo dos dados */
function dados(r){
 var l=[].slice.call(r.querySelectorAll('*'));if(r.nodeType===1)l.unshift(r);
 l.forEach(function(e){if(/^(VIDEO|SOURCE|IFRAME)$/.test(e.tagName))return;for(var i=0;i<e.attributes.length;i++){var a=e.attributes[i];if(a.value.indexOf('upload.wikimedia.org')>=0){var n=limpa(a.value);if(n!==a.value){if(e.tagName==='A'&&a.name==='href')e.hidden=true;e.setAttribute(a.name,n)}}}});
 var w=d.createTreeWalker(r,4),t;while(t=w.nextNode()){if(t.nodeValue.indexOf('upload.wikimedia.org')<0)continue;var q=t.parentNode;if(q&&q.tagName==='SCRIPT'&&!/json/.test(q.type))continue;var m=limpa(t.nodeValue);if(m!==t.nodeValue)t.nodeValue=m}
}
/* 2. rede de segurança: se outro código ainda montar o player, tira o player e troca o rótulo do cartão */
function player(r){
 var l=[].slice.call(r.querySelectorAll('video,iframe'));if(r.nodeType===1&&/^(VIDEO|IFRAME)$/.test(r.tagName))l.push(r);
 l.forEach(function(v){
  var us=[v.getAttribute('src')].concat([].map.call(v.querySelectorAll('source'),function(s){return s.getAttribute('src')}));if(!us.some(preso))return;
  var c=v.closest('.w-dyn-item,[role=listitem],li,article,[role=dialog],[data-fm=pg]')||v.parentNode,f=v.closest('figure');
  if(v.pause)try{v.pause()}catch(e){}
  (f&&f!==c?f:v).remove();
  if(!c||c===d.body)return;var w=d.createTreeWalker(c,4),t;while(t=w.nextNode())if(t.nodeValue.replace('▶','').trim()===TST)t.nodeValue=CUR});
}
dados(d.body||d.documentElement);player(d.body||d.documentElement);
if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',function(){dados(d.body);player(d.body)});
if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='attributes'){var v=m.target.closest&&m.target.closest('video,iframe');if(v)player(v);return}[].forEach.call(m.addedNodes,function(n){if(n.nodeType!==1)return;var v=n.closest('video');player(v||n)})})}).observe(d.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['src']});
})();
