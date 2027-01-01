/* gp-complemento 1.0.3 (1/1/2027): = 1.0.2 + segunda leitura 15 s depois, quando ha perfil novo sem foto na lista guardada (logo apos publicar). Desfazer: 1.0.2. */
/* gp-complemento 1.0.2 (24/12/2026): igual a 1.0.1 + foto do Worker nos perfis de #gp-src sem foto no CMS do Webflow (lida do mesmo exploradores-home-1.json).
   Desfazer: voltar o script registrado "gpcomplemento" para 1.0.1. Base: */
/* gp-complemento 1.0.1 (14/12/2026, 10h10): igual a 1.0.0 + roda de novo tambem o "Ultimos publicados" (wasultimospublicados), que le #gp-src; e e onde os perfis novos aparecem primeiro. Base 1.0.0 (14/12/2026, 10h00, pedido do Alberto): página Grandes exploradores (/mundo-was/grandes-exploradores).
   A página guarda os perfis em listas escondidas do Webflow (#gp-src, hoje 100 + 94 = 194), lidas pelos scripts da página ("Explore por país" etc.).
   Cada lista do Webflow mostra no máximo 100 itens. Este script só age quando TODAS as listas #gp-src estão cheias (100 cada):
   aí busca todos os exploradores pelo Worker (/v1/cms/exploradores-home-1.json?l=), acrescenta na última lista os que ficaram de fora
   (mesmo formato .gp-d com data-*) e roda de novo os scripts da página que leem #gp-src. Se as listas não estiverem cheias, não faz nada.
   Teste: ?gpteste=1 força. Desfazer: tirar o script "gpcomplemento" da página. */
(function(){
var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',TESTE=/[?&]gpteste=1/.test(location.search);
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function go(vez){
 var boxes=[].slice.call(document.querySelectorAll('#gp-src .w-dyn-items'));if(!boxes.length)return;
 var cheias=boxes.every(function(b){return b.querySelectorAll(':scope > .w-dyn-item').length>=100});
 if(!cheias&&!TESTE)return;
 fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?l='+LG,vez===2?{cache:'reload'}:{}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  var tem={};[].forEach.call(document.querySelectorAll('#gp-src [data-slug]'),function(e){tem[e.getAttribute('data-slug')]=1});
  var falta=((j&&j.itens)||[]).filter(function(x){return !tem[x.s]});
  if(TESTE&&!falta.length)falta=((j&&j.itens)||[]).slice(0,1).map(function(x){var y={};for(var k in x)y[k]=x[k];y.s=x.s+'-teste';y.n=x.n+' (teste)';return y});
  var por={},trocou=0;((j&&j.itens)||[]).forEach(function(x){por[x.s]=x});
  [].forEach.call(document.querySelectorAll('#gp-src [data-slug]'),function(d){var im=d.querySelector('img'),x=por[d.getAttribute('data-slug')];
   if(!im||!x||!x.f||(im.getAttribute('src')&&!im.classList.contains('w-dyn-bind-empty')))return;
   im.classList.remove('w-dyn-bind-empty');im.setAttribute('src',x.f);im.setAttribute('alt',x.alt||x.n);trocou++});
  /* 1.0.3: perfil novo ainda fora da lista guardada no Worker (ela se refaz sozinha depois da primeira leitura): esconde a imagem vazia e le de novo 15 s depois, uma vez */
  var vazias=[].filter.call(document.querySelectorAll('#gp-src [data-slug] img'),function(i){return !i.getAttribute('src')||i.classList.contains('w-dyn-bind-empty')}).length;
  if(vazias&&vez!==2)setTimeout(function(){go(2)},15000);
  if(vazias&&vez!==2)setTimeout(function(){[].forEach.call(document.querySelectorAll('#ultimos img'),function(i){if(i.src.split(/[?#]/)[0]===location.href.split(/[?#]/)[0])i.style.visibility='hidden'})},1500);
  if(!falta.length&&!trocou)return;
  var box=boxes[boxes.length-1];
  falta.forEach(function(x){var d=document.createElement('div');d.setAttribute('role','listitem');d.className='w-dyn-item';d.setAttribute('data-gp-cf','1');
   d.innerHTML='<div class="gp-d" data-ordem="'+esc(x.o)+'" data-paises="'+esc(x.p)+'" data-slug="'+esc(x.s)+'" data-kicker="'+esc(x.k)+'" data-pub="'+esc(x.d)+'" data-resumo="'+esc(x.r)+'" data-nome="'+esc(x.n)+'"><img src="'+esc(x.f)+'" loading="lazy" alt="'+esc(x.alt||x.n)+'"></div>';box.appendChild(d)});
  /* roda de novo os scripts da pagina que leem #gp-src */
  [].forEach.call(document.querySelectorAll('script:not([src])'),function(s){if(s.textContent.indexOf('gp-src')<0||s.hasAttribute('data-gp-rerun'))return;var n=document.createElement('script');n.setAttribute('data-gp-rerun','1');n.textContent=s.textContent;s.parentNode.insertBefore(n,s.nextSibling)});
  [].forEach.call(document.querySelectorAll('script[src*="wasultimospublicados"]:not([data-gp-rerun])'),function(s){var n=document.createElement('script');n.setAttribute('data-gp-rerun','1');n.src=s.src;document.body.appendChild(n)});
  document.documentElement.setAttribute('data-gp-complemento',falta.length);
 }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){go(1)});else go(1);
})();
