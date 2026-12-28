/* Exploradores da WAS 1.0.3 (28/12/2026; = 1.0.2 com o retrato do Chicco Mattos; retratos que moram no Worker, para o espelho: João Allievi e Leonardo Papini; no oficial o porteiro já troca): cartão de quem é explorador da WAS e tem o perfil em /explorers/. No domínio oficial o cartão já vem no código da página (porteiro, CARTOES_A_MAIS) e aqui nada muda; serve ao espelho. Desfazer: tirar a linha do rodapé da página. */
(function(){
var MAIS=[['Flávio Leão','/explorers/flavio-leao','https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/6b13f1a925a2f752e609a1c3_6b13f023d289021ffbb566a5_flavio-leao-retrato-960.webp']];
function ch(x){return x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().toLowerCase()}
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/',RET={'joao-allievi':'joao-allievi-retrato-960.webp','leonardo-papini':'lp-retrato-960.webp','chicco-mattos':'chicco-mattos-retrato-960.webp'};
function ret(){for(var k in RET){[].forEach.call(document.querySelectorAll('a[href$="/aventureiros-e-exploradores/'+k+'"] .pg-avex-img'),function(f){if(f.style.backgroundImage.indexOf(RET[k])<0)f.style.backgroundImage='url("'+W+RET[k]+'")'})}}
function vai(){
 ret();
 var it=[].slice.call(document.querySelectorAll('.pg-avex-item'));if(!it.length)return;
 var pre=(location.pathname.match(/^\/(en|es|fr)(?=\/)/)||[''])[0];
 MAIS.forEach(function(m){
  if(document.querySelector('.pg-avex-item a[href$="'+m[1]+'"]'))return;
  var n=it[0].cloneNode(true),a=n.querySelector('a'),f=n.querySelector('.pg-avex-img'),t=n.querySelector('.pg-avex-avexdiv-nome');if(!a||!f||!t)return;
  a.setAttribute('href',pre+m[1]);f.removeAttribute('data-orig');f.removeAttribute('style');f.style.backgroundImage='url("'+m[2]+'")';t.textContent=m[0];
  var d=null;it.some(function(x){var y=x.querySelector('.pg-avex-avexdiv-nome');if(y&&ch(y.textContent)>ch(m[0])){d=x;return true}});
  it[0].parentNode.insertBefore(n,d)});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
