/* categorias-exploradores 1.0.4 (27/12/2026): = 1.0.3, lendo v1/exploradores/cat-6 (Karl Weyprecht e o ano de nascimento de Beto Pandiani). Desfazer: voltar para 1.0.3. */
/* categorias-exploradores 1.0.0 (20/12/2026 19h30, Alberto 19h01): as paginas de categoria de Grandes exploradores passam a ler o campo "Categorias" do CMS (colecao Grandes exploradores). Os cartoes que ja estao na pagina ficam; os exploradores que tem a categoria no CMS e faltavam na pagina entram no fim, em ordem alfabetica, e o numero do titulo e corrigido. Dados: v1/exploradores/cat/<categoria>.json, gerados do CMS por ferramentas/exploradores/categorias/gerar_cat.py. Desfazer: tirar o script das paginas de categoria. */
(function(){
  var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var P={'poles':'polos','oceans-and-navigation':'oceanos-e-navegacao','aviation':'aviacao','mountains':'montanhas','backlands-and-indigenous-peoples':'sertao-e-povos-indigenas','science':'ciencia','deserts-and-great-crossings':'desertos-e-grandes-travessias','jungles-and-rainforests':'selvas-e-florestas-tropicais','rivers-and-great-descents':'rios-e-grandes-descidas','caves-and-underground':'cavernas-e-mundo-subterraneo','space-and-stratosphere':'espaco-e-estratosfera'};
  var path=location.pathname, LG=(path.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
  var m=path.match(/great-explorers-([a-z-]+)|grandes-exploradores-([a-z-]+)/); if(!m) return;
  var key=P[m[1]]||m[2]; if(!key) return;
  function leve(u){if(!u||u.indexOf('website-files.com')<0)return u;try{var b=decodeURIComponent(u.split('?')[0].split('/').pop())}catch(e){return u}b=b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_');return W+'leves/'+b+'-960.webp'}
  function go(D){
    var box=document.querySelector('#exploradores .dw-cards'); if(!box||!D||!D.itens) return;
    var tpl=box.querySelector('.dw-card'); if(!tpl) return;
    var tem={}; [].forEach.call(box.querySelectorAll('a[href*="/explorers/"]'),function(a){var s=a.getAttribute('href').split('/explorers/')[1];if(s)tem[s.split(/[?#/]/)[0]]=1});
    var falta=D.itens.filter(function(x){return !tem[x.s]});
    falta.sort(function(a,b){var A=a.L[LG]||a.L.pt,B=b.L[LG]||b.L.pt;return ((A.o||A.n)+'').localeCompare((B.o||B.n)+'',LG)});
    falta.forEach(function(x){
      var T=x.L[LG]||x.L.pt, c=tpl.cloneNode(true);
      c.setAttribute('data-categoria',key); c.setAttribute('data-categorias',(x.c||[]).join(' ')); c.setAttribute('data-wascat','1');
      var a=c.querySelector('a'); if(a){a.setAttribute('href',(LG==='pt'?'':'/'+LG)+'/explorers/'+x.s);a.classList.remove('wcc-on')}
      var im=c.querySelector('img');
      if(im){['srcset','sizes','data-leve','data-wfoco','style'].forEach(function(k){im.removeAttribute(k)});
        if(x.f){var l=leve(x.f);im.setAttribute('data-orig',x.f);im.onerror=function(){im.onerror=null;im.src=x.f};im.setAttribute('src',l)}else im.removeAttribute('src');
        im.setAttribute('alt',T.a||T.n)}
      var cr=c.querySelector('.dw-card-cred'); if(cr){cr.removeAttribute('style'); if(T.cr){cr.textContent=T.cr;cr.setAttribute('title',T.cr)}else cr.parentNode.removeChild(cr)}
      var k=c.querySelector('.dw-kicker'); if(k) k.textContent=T.k||'';
      var h=c.querySelector('.dw-card-h'); if(h) h.textContent=T.n;
      var p=c.querySelector('.dw-card-p'); if(p) p.textContent=T.r||'';
      box.appendChild(c);
    });
    var h2=document.querySelector('#exploradores .dw-h2'), n=box.querySelectorAll('.dw-card').length;
    if(h2&&falta.length) h2.textContent=h2.textContent.replace(/\d+/,n);
    window.__wasCatExp={cat:key,antes:n-falta.length,novos:falta.map(function(x){return x.s})};
  }
  function run(){fetch(W+'exploradores/cat-6/'+key+'.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(go).catch(function(e){window.__wasCatExpErr=String(e)})}
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',run); else run();
})();
