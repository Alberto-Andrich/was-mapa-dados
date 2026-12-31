/* bib-complemento-1.0.6.js (31/12/2026) = bib-complemento-1.0.5.js + wasmosaicolivros-1.2.52.js. Desfazer: voltar para bib-complemento-1.0.5.js. */
/* bib-complemento 1.0.5 (28/12/2026, decisão do Alberto): = 1.0.4 + chama wasidiomas-1.0.3.js (selos dos livros na ordem inglês, português, espanhol, francês). Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: bib-complemento-1.0.4.js. */
/* bib-complemento (26/12/2026) = 1.0.3 + wasmosaicolivros-1.2.51.js (antes, wasmosaicolivros-1.2.49.js): créditos com a WAS por último. Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/. Desfazer: voltar para 1.0.3. */
/* bib-complemento 1.0.3 (25/12/2026) = 1.0.2 + mosaico 1.2.49 (Una Isi Kayawa sem as 2 fotos Huni Kuin). Desfazer: voltar para 1.0.2. */
/* bib-complemento 1.0.2 (25/12/2026, chat 77) = 1.0.1 + selos de idioma pelo wasidiomas 1.0.2 do Worker (com francês; antes, 1.0.0 do CDN do Webflow, sem francês). Desfazer: voltar para bib-complemento-1.0.1.js. Nunca editar: fazer versão nova. */
/* bib-complemento 1.0.1 (20/12/2026, chat WAS Inicial 55) = versão anterior com o mosaico wasmosaicolivros 1.2.48 do Worker (era 1.2.47 do CDN do Webflow). Tráfego. Desfazer: voltar para a versão anterior. */
/* bib-complemento 1.0.0 (14/12/2026, 09h30, pedido do Alberto, opção "Complemento"): página Biblioteca (/conteudo/literatura-recomendada).
   As 8 estantes são listas do Webflow, que mostram no máximo 100 livros cada. Este script só age quando alguma estante chega a 100 cards:
   aí busca a coleção inteira pelo Worker (/v1/cms/livros-bib-1.json?l=) e acrescenta, no fim da estante, os livros que ficaram de fora
   (mesmo modelo de card, copiado do primeiro card da estante), e reaplica o mosaico e os selos de idioma. Se nenhuma estante estiver em 100, não faz nada
   (nem baixa dados). Teste: ?bibteste=1 força o complemento em todas as estantes. Desfazer: tirar o script "bibcomplemento" da página. */
(function(){
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/livros-bib-1.json?l=',
LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',
EST={'autores-da-casa':'Autores da casa','polos-e-gelo':'Polos e gelo','oceanos-e-navegacao':'Oceanos e navegação','montanhas':'Montanhas','aviacao':'Aviação','sertao-e-povos-indigenas':'Sertão e povos indígenas','ciencia-e-natureza':'Ciência e natureza','desertos-e-grandes-travessias':'Desertos e grandes travessias'},
MOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/wasmosaicolivros-1.2.52.js',
IDI='https://was-mapa-dados.albertoandrich.workers.dev/v1/site/wasidiomas-1.0.3.js',
TESTE=/[?&]bibteste=1/.test(location.search);
function go(){
 var cheias=[];Object.keys(EST).forEach(function(id){var sec=document.getElementById(id),box=sec&&sec.querySelector('.w-dyn-items');if(!box)return;var n=box.querySelectorAll(':scope > .w-dyn-item').length;if(n>=100||(TESTE&&n>0))cheias.push({id:id,box:box})});
 if(!cheias.length)return;
 fetch(W+LG).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  var todos=(j&&j.itens)||[],add=0;
  cheias.forEach(function(c){
   var tem={};[].forEach.call(c.box.querySelectorAll('[data-livro]'),function(a){tem[a.getAttribute('data-livro')]=1});
   var falta=todos.filter(function(x){return x.e===EST[c.id]&&!tem[x.s]}).sort(function(a,b){return a.o-b.o});
   if(TESTE)falta=falta.slice(0,2).length?falta.slice(0,2):todos.filter(function(x){return x.e===EST[c.id]}).slice(0,1).map(function(x){var y={};for(var k in x)y[k]=x[k];y.s=x.s+'-teste';return y});
   var mod=c.box.querySelector(':scope > .w-dyn-item');if(!mod)return;
   falta.forEach(function(x){
    var d=mod.cloneNode(true);d.setAttribute('data-bib-cf','1');
    var a=d.querySelector('a');if(a){a.setAttribute('data-livro',x.s);if(x.h)a.setAttribute('data-href',x.h);else a.removeAttribute('data-href');a.setAttribute('href','#');[].forEach.call(a.querySelectorAll('.was-mos,.was-mos-cred'),function(e){e.parentNode.removeChild(e)})}
    var im=d.querySelector('img.dw-card-img');if(!im&&a){im=document.createElement('img');im.className='dw-card-img';im.loading='lazy';a.insertBefore(im,a.firstChild)}
    if(im){im.removeAttribute('srcset');im.removeAttribute('sizes');im.removeAttribute('data-orig');im.src=x.f;im.alt=x.n}
    var q=function(sel,v){var e=d.querySelector(sel);if(e){e.textContent=v;e.classList.remove('w-dyn-bind-empty')}return e};
    q('[data-bib="autor"]',x.a);q('[data-bib="ano"]',x.y);q('.dw-card-h',x.n);q('.dw-card-p',x.pq);
    var se=d.querySelector('[data-bib="selo"]');if(se){se.textContent=x.i;['data-idi','class','aria-label','data-tcok'].forEach(function(k){se.removeAttribute(k)})}
    var an=d.querySelector('[data-bib="ano"]');if(an&&!x.y)an.parentNode.removeChild(an);
    var cr=d.querySelector('[data-bib="cred"]');if(cr)cr.textContent=x.cr;
    c.box.appendChild(d);add++;
   });
  });
  if(add)[MOS,IDI].forEach(function(u){var s=document.createElement('script');s.src=u;document.body.appendChild(s)});
  document.documentElement.setAttribute('data-bib-complemento',add);
 }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
