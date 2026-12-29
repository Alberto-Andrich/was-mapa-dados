/* fora 1.0.1 (29/12/2026): perfis que estão fora do portal por enquanto. Tira os cartões que levam a eles e deixa só o texto onde o link está no meio de uma frase.
   1.0.1: tira o cartão inteiro (a 1.0.0 deixava a moldura). Lista: FORA. Desfazer: tirar o <script> do rodapé do site. */
(function(){
  var FORA=['oleg-and-sophie-belly'],S=FORA.map(function(s){return 'a[href*="/explorers/'+s+'"]'}).join(','),t=0;
  function nosso(h){return FORA.some(function(s){return h.indexOf('/explorers/'+s)>-1})}
  function limpa(a){
    if(!a.isConnected)return;
    var c=a.parentElement.closest('[class*="card"]:not([class*="cards"]),[class*="cartao"],.w-dyn-item,article,figure');
    if(c&&!c.contains(document.querySelector('h1'))&&[].every.call(c.querySelectorAll('a[href]'),function(x){return nosso(x.getAttribute('href')||'')||x.getAttribute('href')==='#'})){(c.closest('.w-dyn-item')||c).remove();return}
    var p=a.parentElement;
    if(p&&p.closest('.dw-cat-list')||/^\s*(conhe[cç]a|meet|conoce|d[ée]couvr)/i.test(a.textContent)){a.remove();return}
    if(p&&p.tagName==='LI'&&p.children.length===1&&p.textContent.trim()===a.textContent.trim()){p.remove();return}
    a.replaceWith(document.createTextNode(a.textContent));
  }
  function roda(){t=0;[].forEach.call(document.querySelectorAll(S),limpa)}
  function agenda(){if(!t)t=setTimeout(roda,60)}
  function comeca(){roda();new MutationObserver(function(m){for(var i=0;i<m.length;i++)if(m[i].addedNodes.length){agenda();return}}).observe(document.body,{childList:true,subtree:true})}
  if(document.body)comeca();else document.addEventListener('DOMContentLoaded',comeca);
})();
