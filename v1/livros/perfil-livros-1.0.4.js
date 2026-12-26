/* perfil-livros 1.0.4 (25/12/2026) = 1.0.3 + mosaico 1.2.49 (Una Isi Kayawa sem as 2 fotos Huni Kuin). Desfazer: voltar para 1.0.3. */
/* perfil-livros 1.0.3 (25/12/2026, chat 77) = 1.0.2 + selos de idioma pelo wasidiomas 1.0.2 do Worker (com francês; antes, 1.0.0 do CDN do Webflow, sem francês). Desfazer: voltar para perfil-livros-1.0.2.js. Nunca editar: fazer versão nova. */
/* perfil-livros 1.0.2 (20/12/2026, chat WAS Inicial 55) = versão anterior com o mosaico wasmosaicolivros 1.2.48 do Worker (era 1.2.47 do CDN do Webflow). Tráfego. Desfazer: voltar para a versão anterior. */
/* perfil-livros 1.0.1 (14/12/2026, 12h50: pede os dados com ?v=4, para não usar resposta antiga guardada no navegador). Base 1.0.0 (14/12/2026, 12h20, pedido do Alberto às 11h56): perfis de aventureiros (/aventureiros-e-exploradores/<slug>).
   Duas seções de livros, com o mesmo card das seções "Para ler" dos perfis de exploradores:
   1) "Livros de <nome>": livros em que o perfilado é autor (até 4, sorteados a cada carregamento);
   2) "Para ler": livros de temas ligados ao perfil (estantes dos livros dele e temas do perfil; os ligados ao perfil de explorador vêm primeiro), 4 sorteados.
   Dados: Worker /v1/cms/livros-perfil-1.json?s=<slug>&l=<língua>. Sem livros, nada aparece.
   Desfazer: tirar a linha deste script do rodapé do template Aventureiros e publicar só o espelho. */
(function(){
if(window.__wasPerfilLivros)return;window.__wasPerfilLivros=1;
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/livros-perfil-1.json',
MOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/wasmosaicolivros-1.2.49.js',
IDI='https://was-mapa-dados.albertoandrich.workers.dev/v1/site/wasidiomas-1.0.2.js',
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
function alterna(pai){var k=[].filter.call(pai.children,function(e){return /(^| )(dw-section|dw-alt)( |$)/.test(e.className)});k.forEach(function(e,i){if(i===0)return;var alt=k[i-1].classList.contains('dw-alt');e.classList.toggle('dw-alt',!alt);e.classList.toggle('dw-section',alt)})}
function go(){
 var cred=document.getElementById('creditos');if(!cred)return;
 fetch(W+'?v=4&s='+encodeURIComponent(SLUG)+'&l='+LG).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  if(!j||(!j.autor.length&&!j.rel.length))return;
  if(!document.getElementById('was-perfil-livros-css')){var st=document.createElement('style');st.id='was-perfil-livros-css';st.textContent=CSS;document.head.appendChild(st)}
  var pai=cred.parentNode,ref=document.getElementById('siga')||cred;
  if(j.autor.length){var a=secao('livros-do-autor',T[0]+j.n,sorteia(j.autor).slice(0,4)),liv=document.getElementById('livros');if(liv&&liv.parentNode===pai)liv.after(a);else pai.insertBefore(a,ref)}
  if(j.rel.length){var lig=sorteia(j.rel.filter(function(x){return x.lg})),out=sorteia(j.rel.filter(function(x){return !x.lg}));pai.insertBefore(secao('para-ler-temas',T[1],lig.concat(out).slice(0,4)),cred)}
  alterna(pai);
  [MOS,IDI].forEach(function(u){var s=document.createElement('script');s.src=u;document.body.appendChild(s)});
  document.documentElement.setAttribute('data-perfil-livros',(j.autor.length?1:0)+(j.rel.length?1:0));
 }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
