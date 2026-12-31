/* reportagem-livros-1.0.6.js (31/12/2026) = reportagem-livros-1.0.5.js + wasmosaicolivros-1.2.52.js. Desfazer: voltar para reportagem-livros-1.0.5.js. */
/* reportagem-livros 1.0.5 (28/12/2026, decisão do Alberto): = 1.0.4 + chama wasidiomas-1.0.3.js (selos dos livros na ordem inglês, português, espanhol, francês). Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: reportagem-livros-1.0.4.js. */
/* reportagem-livros (26/12/2026) = 1.0.3 + wasmosaicolivros-1.2.51.js (antes, wasmosaicolivros-1.2.49.js): créditos com a WAS por último. Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/. Desfazer: voltar para 1.0.3. */
/* reportagem-livros 1.0.3 (25/12/2026) = 1.0.2 + mosaico 1.2.49 (Una Isi Kayawa sem as 2 fotos Huni Kuin). Desfazer: voltar para 1.0.2. */
/* reportagem-livros 1.0.2 (25/12/2026, chat 77) = 1.0.1 + selos de idioma pelo wasidiomas 1.0.2 do Worker (com francês; antes, 1.0.0 do CDN do Webflow, sem francês). Desfazer: voltar para reportagem-livros-1.0.1.js. Nunca editar: fazer versão nova. */
/* reportagem-livros 1.0.1 (20/12/2026, chat WAS Inicial 55) = versão anterior com o mosaico wasmosaicolivros 1.2.48 do Worker (era 1.2.47 do CDN do Webflow). Tráfego. Desfazer: voltar para a versão anterior. */
/* reportagem-livros 1.0.0 (14/12/2026, 14h30, pedido do Alberto 10h40): seção de livros numa reportagem (ex.: Rota Polar), com os livros dos protagonistas, 4 sorteados.
   Configuração na tag do script: data-autores='slug1,slug2' (perfis de aventureiro/explorador) e data-antes='id da seção' (a seção nova entra antes dela).
   Usa a mesma rota do Worker e o mesmo card dos perfis. Desfazer: tirar o script da página.
   Base: perfil-livros 1.0.1 (14/12/2026, 12h50: pede os dados com ?v=4, para não usar resposta antiga guardada no navegador). Base 1.0.0 (14/12/2026, 12h20, pedido do Alberto às 11h56): perfis de aventureiros (/aventureiros-e-exploradores/<slug>).
   Duas seções de livros, com o mesmo card das seções "Para ler" dos perfis de exploradores:
   1) "Livros de <nome>": livros em que o perfilado é autor (até 4, sorteados a cada carregamento);
   2) "Para ler": livros de temas ligados ao perfil (estantes dos livros dele e temas do perfil; os ligados ao perfil de explorador vêm primeiro), 4 sorteados.
   Dados: Worker /v1/cms/livros-perfil-1.json?s=<slug>&l=<língua>. Sem livros, nada aparece.
   Desfazer: tirar a linha deste script do rodapé do template Aventureiros e publicar só o espelho. */
(function(){
var CS=document.currentScript;if(window.__wasRepLivros)return;window.__wasRepLivros=1;var AUT=((CS&&CS.getAttribute('data-autores'))||'').split(',').map(function(x){return x.trim()}).filter(Boolean),ANTES=(CS&&CS.getAttribute('data-antes'))||'creditos';
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/livros-perfil-1.json',
MOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/wasmosaicolivros-1.2.52.js',
IDI='https://was-mapa-dados.albertoandrich.workers.dev/v1/site/wasidiomas-1.0.3.js',
m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),LG=m?m[1]:'pt',PFX=m?'/'+LG:'',
SLUG=location.pathname.replace(/\/+$/,'').split('/').pop(),
T={pt:['Livros de ','Para ler','Sobre o livro'],en:['Books by ','Further reading','About the book'],es:['Libros de ','Para leer','Sobre el libro'],fr:['Livres de ','À lire','À propos du livre']}[LG];
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function sorteia(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function card(x){
 return '<div role="listitem" class="dw-card"><a data-livro="'+esc(x.s)+'"'+(x.h?' data-href="'+esc(x.h)+'"':'')+' href="'+PFX+'/indicacoes-de-literatura/'+esc(x.s)+'" class="dw-card-link w-inline-block">'+
  '<img class="dw-card-img" loading="lazy" src="'+esc(x.f)+'" alt="'+esc(x.n)+'">'+
  '<div data-bib="meta"><div data-bib="autor">'+esc(x.a)+'</div>'+(x.y?'<div data-bib="ano">'+esc(x.y)+'</div>':'')+'</div>'+
  '<h3 class="dw-card-h">'+esc(x.n)+'</h3>'+(x.pq?'<p class="dw-card-p">'+esc(x.pq)+'</p>':'')+
  (x.i?'<div data-bib="selo">'+esc(x.i)+'</div>':'')+
  (x.cr?'<div data-bib="cred" class="was-mos-cred">'+esc(x.cr)+'</div>':'')+
  '<div class="dw-card-more"><div data-bib="mais">'+esc(T[2])+'</div></div></a></div>';
}
function secao(id,titulo,lista){
 var d=document.createElement('div');d.id=id;d.className='dw-section';d.setAttribute('data-xc','livros');
 d.innerHTML='<div class="dw-wrap"><h2 class="dw-h2">'+esc(titulo)+'</h2><div data-bib-lista="perfil"><div role="list" class="dw-cards">'+lista.map(card).join('')+'</div></div></div>';
 return d;
}
var CSS='[data-xc=livros] [data-bib-lista] .dw-cards{margin-top:24px}@media (min-width:1280px){[data-xc=livros] [data-bib-lista] .dw-cards{grid-template-columns:repeat(4,1fr)}}[data-xc=livros] .dw-card{display:flex;flex-direction:column}[data-xc=livros] .dw-card-link{display:flex;flex-direction:column;height:100%}[data-xc=livros] [data-bib=meta]{display:flex;flex-wrap:wrap;gap:0 6px;font-family:Lato,sans-serif;font-size:13px;line-height:1.4;color:#aeb8c3;margin-bottom:8px}[data-xc=livros] [data-bib=ano]::before{content:"\\00b7";margin-right:6px}[data-xc=livros] .dw-card-h{font-size:19px}[data-xc=livros] [data-bib=selo]{align-self:flex-start;margin-top:14px;padding:3px 10px;border:1px solid rgba(255,255,255,.28);border-radius:999px;font-family:Lato,sans-serif;font-size:12px;line-height:1.4;color:#e8ecf0}[data-xc=livros] .dw-card-more{margin-top:auto;padding-top:14px}[data-xc=livros] .was-idi{flex-wrap:wrap;gap:5px;align-items:center;display:flex!important;border:0!important;padding:0!important;border-radius:0!important;background:none!important}[data-xc=livros] .was-idi-c{display:inline-flex;align-items:center;justify-content:center;min-width:30px;height:24px;padding:0 6px;border:1px solid rgba(255,255,255,.38);border-radius:4px;font:700 11px/1 Lato,sans-serif;letter-spacing:.05em;color:#e8ecf0;cursor:help;text-decoration:none!important}[data-xc=livros] .was-idi-c.o{background:#e8ecf0;border-color:#e8ecf0;color:#0b0f14}';
function go(){
 var ref=document.getElementById(ANTES);if(!ref||!AUT.length)return;
 Promise.all(AUT.map(function(a){return fetch(W+'?v=4&s='+encodeURIComponent(a)+'&l='+LG).then(function(r){return r.ok?r.json():null}).catch(function(){return null})})).then(function(js){
  var vis={},lista=[],nomes=[];js.forEach(function(j){if(!j||!j.autor)return;if(j.autor.length&&j.n)nomes.push(j.n);j.autor.forEach(function(x){if(!vis[x.s]){vis[x.s]=1;lista.push(x)}})});
  if(!lista.length)return;
  if(!document.getElementById('was-perfil-livros-css')){var st=document.createElement('style');st.id='was-perfil-livros-css';st.textContent=CSS;document.head.appendChild(st)}
  var tit=T[0]+(nomes.length>1?nomes.slice(0,-1).join(', ')+({pt:' e ',en:' and ',es:' y ',fr:' et '}[LG])+nomes[nomes.length-1]:nomes[0]);
  var sec=secao('livros-dos-protagonistas',tit,sorteia(lista).slice(0,4));var el=document.createElement('section');el.id=sec.id;el.setAttribute('data-xc','livros');el.innerHTML=sec.innerHTML;
  var alt=ref.classList.contains('ds-sec-alt');el.className=alt?'ds-sec-alt':'dw-section';ref.classList.toggle('ds-sec-alt',!alt);ref.classList.toggle('dw-section',alt);
  ref.parentNode.insertBefore(el,ref);
  [MOS,IDI].forEach(function(u){var s=document.createElement('script');s.src=u;document.body.appendChild(s)});
  document.documentElement.setAttribute('data-rep-livros',lista.length);
 });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
