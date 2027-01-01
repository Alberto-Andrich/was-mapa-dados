/* catgaleria 1.0.14 (2027-01-01): = 1.0.13, lendo v1/exploradores/cat-16 em vez da cat-15 (35 perfis novos). Desfazer: voltar para 1.0.13. */
/* catgaleria 1.0.8 (2026-12-29): = 1.0.7, lendo v1/exploradores/cat-10 (22 perfis novos). Desfazer: voltar para 1.0.7. */
/* catgaleria 1.0.0 (21/12/2026 00h30, pedido do Alberto 20/12 21h15: Beto Pandiani e Igor Bely na galeria de Grandes exploradores).
   Página Grandes exploradores (/mundo-was/grandes-exploradores e EN/ES/FR): completa cada card de "Explore por categoria"
   (#categorias .dw-cards .dw-card) com os exploradores que têm a categoria no CMS e faltavam na lista. Mesma fonte das 11 páginas
   de categoria (categorias-exploradores 1.0.0): v1/exploradores/cat/<categoria>.json, gerado do CMS por
   ferramentas/exploradores/categorias/gerar_cat.py. Os links que já estão ficam; os novos entram em ordem alfabética e o número
   do card é corrigido. O card Heróis Invisíveis (cartela-herois) não é tocado. Se a página refizer os cards (gp-complemento),
   completa de novo. Desfazer: tirar o script registrado "wascatgaleria" da página e publicar o espelho. */
(function(){
  var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/cat-16/';
  var P={'poles':'polos','oceans-and-navigation':'oceanos-e-navegacao','aviation':'aviacao','mountains':'montanhas','backlands-and-indigenous-peoples':'sertao-e-povos-indigenas','science':'ciencia','deserts-and-great-crossings':'desertos-e-grandes-travessias','jungles-and-rainforests':'selvas-e-florestas-tropicais','rivers-and-great-descents':'rios-e-grandes-descidas','caves-and-underground':'cavernas-e-mundo-subterraneo','space-and-stratosphere':'espaco-e-estratosfera'};
  var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt', R=LG==='pt'?'':'/'+LG;
  var K={pt:' exploradores',en:' explorers',es:' exploradores',fr:' explorateurs'}[LG];
  var D={}, ob=null, tm=0;
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function chave(card){
    var dc=card.getAttribute('data-categoria'); if(dc==='herois-invisiveis') return '';
    var a=card.querySelector('a.dw-card-more,a[href*="grandes-exploradores-"],a[href*="great-explorers-"]'); if(!a) return '';
    var h=a.getAttribute('href')||'', m=h.match(/great-explorers-([a-z-]+)|grandes-exploradores-([a-z-]+)/); if(!m) return '';
    return P[m[1]]||m[2]||'';
  }
  function slugDe(a){var h=a.getAttribute('href')||'';var s=h.split('/explorers/')[1];return s?s.split(/[?#/]/)[0]:''}
  function completa(card,key){
    var d=D[key]; if(!d||!d.itens) return;
    var lista=card.querySelector('.dw-cat-list'); if(!lista) return;
    var links=[].slice.call(lista.querySelectorAll('a[href*="/explorers/"]')), tem={};
    links.forEach(function(a){var s=slugDe(a);if(s)tem[s]=1});
    var novos=d.itens.filter(function(x){return !tem[x.s]});
    if(!novos.length){card.setAttribute('data-catgaleria','0');return}
    var cls=(links[0]&&links[0].className)||'dw-link';
    novos.forEach(function(x){
      var T=x.L[LG]||x.L.pt, a=document.createElement('a');
      a.href=R+'/explorers/'+x.s; a.className=cls; a.setAttribute('data-catgaleria','1'); a.innerHTML=esc(T.n);
      links.push(a);
    });
    links.sort(function(a,b){return a.textContent.trim().localeCompare(b.textContent.trim(),LG)});
    links.forEach(function(a){lista.appendChild(a)});
    var k=card.querySelector('.dw-kicker'); if(k&&/^\s*\d+/.test(k.textContent)) k.textContent=links.length+K;
    card.setAttribute('data-catgaleria',String(novos.length));
  }
  function roda(){
    var g=document.querySelector('#categorias .dw-cards'); if(!g) return;
    if(ob) ob.disconnect();
    var pedir=[];
    [].forEach.call(g.querySelectorAll(':scope > .dw-card'),function(card){
      var key=chave(card); if(!key) return;
      if(D[key]) completa(card,key); else if(!(key in D)){D[key]=null;pedir.push(key)}
    });
    observa(g);
    pedir.forEach(function(key){
      fetch(W+key+'.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){D[key]=j;agenda()}).catch(function(){D[key]=0});
    });
  }
  function agenda(){clearTimeout(tm);tm=setTimeout(roda,60)}
  function observa(g){
    if(!window.MutationObserver) return;
    if(!ob) ob=new MutationObserver(function(ms){
      for(var i=0;i<ms.length;i++){var n=ms[i].addedNodes;for(var j=0;j<n.length;j++){if(n[j].nodeType===1&&!n[j].hasAttribute('data-catgaleria')){agenda();return}}}
    });
    ob.observe(document.querySelector('#categorias')||g,{childList:true,subtree:true});
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',roda); else roda();
  setTimeout(agenda,2500);
})();
