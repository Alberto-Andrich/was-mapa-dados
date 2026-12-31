/* perfil-livros-1.0.10.js (31/12/2026) = perfil-livros-1.0.9.js + wasmosaicolivros-1.2.52.js. Desfazer: voltar para perfil-livros-1.0.9.js. */
/* perfil-livros 1.0.9 (28/12/2026, decisão do Alberto): = 1.0.8 + chama wasidiomas-1.0.3.js (selos dos livros na ordem inglês, português, espanhol, francês). Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: perfil-livros-1.0.8.js. */
/* perfil-livros 1.0.8 (26/12/2026) = 1.0.7 + lista perfil-para-ler-2.json (entra Leonardo Papini; as outras listas iguais). Desfazer: voltar para 1.0.7. */
/* perfil-livros (26/12/2026) = 1.0.6 + wasmosaicolivros-1.2.51.js (antes, wasmosaicolivros-1.2.49.js): créditos com a WAS por último. Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/. Desfazer: voltar para 1.0.6. */
/* perfil-livros 1.0.6 (26/12/2026) = 1.0.5 + (a) autores com dois nomes na língua da página: "Reinhold Messner e Thomas Hüetlin" vira "and", "y" (ou "e" antes de som de i) e "et"; nome próprio com "e" (Costa e Silva) fica como está; (b) faixa com um livro só: cartão deitado, na largura e no alinhamento do título, em vez de um cartão solto no meio; (c) tema claro: o cartão de quem abre no escuro e troca para o claro fica igual ao de quem abre já no claro (antes, sem o fundo branco). Guia: ferramentas/perfil-livros-2026-12-26/LEIA-106.md. Desfazer: voltar para 1.0.5. */
/* perfil-livros 1.0.5 (26/12/2026) = 1.0.4 + "Para ler" só com livros de relação clara com a pessoa (autor, tema ou lugar do perfil), da lista conferida perfil-para-ler-1.json. Perfil fora da lista: a faixa "Para ler" não aparece. Antes, o Worker contava palavras comuns ("brasil", "depois") e sorteava 4 de 16. A faixa só pede os dados quando a pessoa chega perto dela. "Livros de <nome>" não muda. Guia: ferramentas/perfil-livros-2026-12-26/LEIA.md. Desfazer: voltar para 1.0.4. */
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
REL='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/perfil-para-ler-2.json',
BIB='https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/livros-bib-1.json',
MOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/wasmosaicolivros-1.2.52.js',
IDI='https://was-mapa-dados.albertoandrich.workers.dev/v1/site/wasidiomas-1.0.3.js',
m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),LG=m?m[1]:'pt',PFX=m?'/'+LG:'',
SLUG=location.pathname.replace(/\/+$/,'').split('/').pop(),
T={pt:['Livros de ','Para ler','Sobre o livro'],en:['Books by ','Further reading','About the book'],es:['Libros de ','Para leer','Sobre el libro'],fr:['Livres de ','À lire','À propos du livre']}[LG];
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
/* igual em v1/livros/autores-lingua-1.0.0.js: só troca o "e" entre duas pessoas, isto é, quando depois dele vem nome e sobrenome */
var E={en:'and',es:'y',fr:'et'}[LG];
function aut(s){s=String(s==null?'':s);if(!E||s.indexOf(' e ')<0)return s;
 return s.replace(/ e (outros|outras)(?=$|[\s,;.)])/gi,' '+E+' '+{en:'others',es:'otros',fr:'autres'}[LG]).replace(/ e (?=([^,;()\/&]+))/g,function(tudo,resto){
  var d=resto.split(/ (?:e|and|y|et) /)[0].trim(),w=d.split(/\s+/).filter(function(x){return!/^(Neto|Filho|Júnior|Junior|Jr\.?|Sobrinho)$/.test(x)});
  if(w.length<2||!/[A-ZÀ-ÖØ-Þ]/.test(d)||!/^([A-ZÀ-ÖØ-Þ]|(de|da|do|von|van|der|den|di|del|la|le)\s|d['’])/.test(d))return tudo;
  return' '+(LG=='es'&&/^(h?[iíî](?![eé])|y(?![aeiouáéíóú]))/i.test(d)?'e':E)+' '})}
function sorteia(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function card(x){
 return '<div role="listitem" class="dw-card"><a data-livro="'+esc(x.s)+'"'+(x.h?' data-href="'+esc(x.h)+'"':'')+' href="'+PFX+'/indicacoes-de-literatura/'+esc(x.s)+'" class="dw-card-link w-inline-block">'+
  '<img class="dw-card-img" loading="lazy" src="'+esc(x.f)+'" alt="'+esc(x.n)+'">'+
  '<div data-bib="meta"><div data-bib="autor">'+esc(aut(x.a))+'</div>'+(x.y?'<div data-bib="ano">'+esc(x.y)+'</div>':'')+'</div>'+
  '<h3 class="dw-card-h">'+esc(x.n)+'</h3>'+(x.pq?'<p class="dw-card-p">'+esc(x.pq)+'</p>':'')+
  (x.i?'<div data-bib="selo">'+esc(x.i)+'</div>':'')+
  (x.cr?'<div data-bib="cred" class="was-mos-cred">'+esc(x.cr)+'</div>':'')+
  '<div class="dw-card-more"><div data-bib="mais">'+esc(T[2])+'</div></div></a></div>';
}
function secao(id,titulo,lista){
 var d=document.createElement('div');d.id=id;d.className='dw-section';d.setAttribute('data-xc','livros');
 d.innerHTML='<div class="dw-wrap"><h2 class="dw-h2">'+esc(titulo)+'</h2><div data-bib-lista="perfil"><div role="list" class="dw-cards'+(lista.length==1?' was-um':'')+'">'+lista.map(card).join('')+'</div></div></div>';
 return d;
}
var CSS='[data-xc=livros] [data-bib-lista] .dw-cards{margin-top:24px}@media (min-width:1280px){[data-xc=livros] [data-bib-lista] .dw-cards{grid-template-columns:repeat(4,1fr)}}[data-xc=livros] .dw-card{display:flex;flex-direction:column}[data-xc=livros] .dw-card-link{display:flex;flex-direction:column;height:100%}[data-xc=livros] [data-bib=meta]{display:flex;flex-wrap:wrap;gap:0 6px;font-family:Lato,sans-serif;font-size:13px;line-height:1.4;color:#aeb8c3;margin-bottom:8px}[data-xc=livros] [data-bib=ano]::before{content:"\\00b7";margin-right:6px}[data-xc=livros] .dw-card-h{font-size:19px}[data-xc=livros] [data-bib=selo]{align-self:flex-start;margin-top:14px;padding:3px 10px;border:1px solid rgba(255,255,255,.28);border-radius:999px;font-family:Lato,sans-serif;font-size:12px;line-height:1.4;color:#e8ecf0}[data-xc=livros] .dw-card-more{margin-top:auto;padding-top:14px}[data-xc=livros] .was-idi{flex-wrap:wrap;gap:5px;align-items:center;display:flex!important;border:0!important;padding:0!important;border-radius:0!important;background:none!important}[data-xc=livros] .was-idi-c{display:inline-flex;align-items:center;justify-content:center;min-width:30px;height:24px;padding:0 6px;border:1px solid rgba(255,255,255,.38);border-radius:4px;font:700 11px/1 Lato,sans-serif;letter-spacing:.05em;color:#e8ecf0;cursor:help;text-decoration:none!important}[data-xc=livros] .was-idi-c.o{background:#e8ecf0;border-color:#e8ecf0;color:#0b0f14}'+
/* 1.0.6: um livro só: largura e margem do título, capa à esquerda e texto à direita; no celular nada muda */
'@media (min-width:768px){[data-xc=livros] [data-bib-lista] .dw-cards.was-um{max-width:820px;margin-left:auto;margin-right:auto;grid-template-columns:minmax(0,1fr)!important}[data-xc=livros] .was-um .dw-card-link{display:grid;grid-template-columns:260px minmax(0,1fr);grid-template-rows:repeat(5,auto) 1fr;column-gap:28px}[data-xc=livros] .was-um .dw-card-link>*{grid-column:2}[data-xc=livros] .was-um .dw-card-link>.was-mos,[data-xc=livros] .was-um .dw-card-link>.dw-card-img{grid-column:1;grid-row:1/7;width:100%;margin:0;align-self:start}[data-xc=livros] .was-um .dw-card-h{font-size:22px}[data-xc=livros] .was-um .dw-card-more{align-self:end;padding-right:48px}}'+
/* 1.0.6: no claro, as mesmas cores para quem abriu no claro e para quem trocou de escuro para claro (o tema marca o cartão pela cor que viu primeiro) */
['.dw-card{background-color:#fff','.dw-card-p{color:#5f6873','.dw-card-more [data-bib=mais]{color:#a3180f'].map(function(r){return'html[data-tema=claro]:not(#pl_a):not(#pl_b):not(#pl_c) [data-xc=livros] '+r+'!important}'}).join('');
function alterna(pai){var k=[].filter.call(pai.children,function(e){return /(^| )(dw-section|dw-alt)( |$)/.test(e.className)});k.forEach(function(e,i){if(i===0)return;var alt=k[i-1].classList.contains('dw-alt');e.classList.toggle('dw-alt',!alt);e.classList.toggle('dw-section',alt)})}
function pega(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()})}
function estilo(){if(document.getElementById('was-perfil-livros-css'))return;var st=document.createElement('style');st.id='was-perfil-livros-css';st.textContent=CSS;document.head.appendChild(st)}
function extras(){[MOS,IDI].forEach(function(u){var s=document.createElement('script');s.src=u;document.body.appendChild(s)})}
function marca(){var h=document.documentElement;h.setAttribute('data-perfil-livros',(+h.getAttribute('data-perfil-livros')||0)+1)}
function perto(el,fn){if(!('IntersectionObserver' in window))return fn();var o=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){o.disconnect();fn()}},{rootMargin:'1500px 0px'});o.observe(el)}
function go(){
 var cred=document.getElementById('creditos');if(!cred)return;
 var pai=cred.parentNode,base=pega(W+'?v=4&s='+encodeURIComponent(SLUG)+'&l='+LG),lista=pega(REL).then(function(d){return (d.p||{})[SLUG]||[]});
 var feito=base.then(function(j){
  if(!j||!j.autor||!j.autor.length)return;
  estilo();var a=secao('livros-do-autor',T[0]+j.n,sorteia(j.autor).slice(0,4)),liv=document.getElementById('livros');
  if(liv&&liv.parentNode===pai)liv.after(a);else pai.insertBefore(a,document.getElementById('siga')||cred);
  alterna(pai);extras();marca();
 }).catch(function(){});
 Promise.all([base,lista,feito]).then(function(r){
  var meus=(r[0].autor||[]).map(function(b){return b.s}),quer=r[1].filter(function(s){return meus.indexOf(s)<0});if(!quer.length)return;
  perto(cred,function(){pega(BIB+'?l='+LG).then(function(b){
   var ok=(b.itens||[]).filter(function(x){return x.f&&quer.indexOf(x.s)>=0});if(!ok.length)return;
   estilo();pai.insertBefore(secao('para-ler-temas',T[1],sorteia(ok).slice(0,4)),cred);
   alterna(pai);extras();marca();
  }).catch(function(){})});
 }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
