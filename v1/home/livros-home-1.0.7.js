/* livros-home 1.0.7 (29/12/2026, 10h34, pedido do Alberto): = 1.0.6 + o destaque sai de TODOS os livros com capa, um diferente a cada abertura, sem repetir ate passar por todos (lista guardada no navegador da pessoa). Antes o sorteio era so entre os 3 marcados "Destaque na home": Rota Polar, South e Mundo por Terra. Desfazer: livros-home-1.0.6.js. */
/* livros-home 1.0.6 (28/12/2026, decisão do Alberto): = 1.0.5 + chama wasidiomas-1.0.3.js (selos dos livros na ordem inglês, português, espanhol, francês). Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: livros-home-1.0.5.js. */
/* livros-home (26/12/2026) = 1.0.4 + mosaico wasmosaicolivros-1.2.6.js (Alexandre Socci com a WAS). Gerador e guia: ferramentas/respostas-2159-2026-12-26/. Desfazer: voltar para livros-home-1.0.4.js. */
/* livros-home (26/12/2026) = 1.0.3 + mosaico wasmosaicolivros-1.2.5.js (WAS por último no crédito). Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/. Desfazer: voltar para livros-home-1.0.3.js. */
/* livros-home 1.0.3 (25/12/2026, chat 77) = 1.0.2 + selos de idioma pelo wasidiomas 1.0.2 do Worker (com francês; antes, 1.0.0 do CDN do Webflow, sem francês). Desfazer: voltar para livros-home-1.0.2.js. Nunca editar: fazer versão nova. */
/* livros-home 1.0.2 (25/12/2026, chat 77) = 1.0.1 + nome da estante em ingles e espanhol (saia em portugues). Desfazer: voltar para livros-home-1.0.1.js. */
/* livros-home 1.0.1 (20/12/2026, chat 54) = 1.0.0 + mosaico 1.2.4 do Worker (tráfego). Desfazer: voltar para livros-home-1.0.0.js. */
/* livros-home 1.0.0 (14/12/2026, pedido do Alberto 13/12 20h47 e 14/12 00h33): Biblioteca da home com TODOS os livros com capa,
   lidos pelo Worker (/v1/cms/livros-home-1.json?l=), em vez da lista do Webflow (que so trazia 100 de ~465 e deixava de fora os livros "Destaque na home").
   Mesma regra de antes (era o script inline was-livros-home-js de 27/11): destaque sorteado entre os livros com "Destaque na home"; outros 4 de estantes diferentes;
   imagem = mosaico da biblioteca (wasmosaicolivros) e selos de idioma (wasidiomas), os dois reaplicados depois de montar. Se o Worker falhar, usa os 100 da lista do Webflow, como antes.
   Desfazer: no rodape da home, voltar o bloco was-livros-home-js (copia em backup-webflow/home-biblioteca-2026-12-14). */
(function(){
var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',PF=LG==='pt'?'':'/'+LG;
var T={pt:{feat:'Em destaque',more:'Leia a análise'},en:{feat:'Featured',more:'Read the review'},es:{feat:'Destacado',more:'Lee el análisis'},fr:{feat:'À la une',more:'Lire l’analyse'}}[LG];
var EST_X={en:{'Autores da casa':'WAS authors','Polos e gelo':'Poles and ice','Sertão e povos indígenas':'Backlands and Indigenous peoples','Desertos e grandes travessias':'Deserts and great crossings','Oceanos e navegação':'Oceans and navigation','Ciência e natureza':'Science and nature','Aviação':'Aviation','Montanhas':'Mountains','Expedições':'Expeditions','Aventura':'Adventure','Natureza':'Nature','História':'History'},es:{'Autores da casa':'Autores de la casa','Polos e gelo':'Polos y hielo','Sertão e povos indígenas':'Sertón y pueblos indígenas','Desertos e grandes travessias':'Desiertos y grandes travesías','Oceanos e navegação':'Océanos y navegación','Ciência e natureza':'Ciencia y naturaleza','Aviação':'Aviación','Montanhas':'Montañas','Expedições':'Expediciones','Natureza':'Naturaleza','História':'Historia'}};
var EST_FR={'Autores da casa':'Auteurs de la maison','Polos e gelo':'Pôles et glaces','Sertão e povos indígenas':'Sertão et peuples autochtones','Desertos e grandes travessias':'Déserts et grandes traversées','Oceanos e navegação':'Océans et navigation','Ciência e natureza':'Science et nature','Aviação':'Aviation','Montanhas':'Montagnes','Expedições':'Expéditions','Aventura':'Aventure','Natureza':'Nature','História':'Histoire'};
var MOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/wasmosaicolivros-1.2.6.js';
var IDI='https://was-mapa-dados.albertoandrich.workers.dev/v1/site/wasidiomas-1.0.3.js';
var root=document.getElementById('livros-home');if(!root)return;
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function vis(el){return el&&!el.classList.contains('w-condition-invisible')&&!el.classList.contains('w-dyn-bind-empty')}
function item(x){var d=document.createElement('div');d.setAttribute('role','listitem');d.className='lvh-item w-dyn-item';
 d.innerHTML='<a data-slug="'+esc(x.s)+'" href="'+PF+'/indicacoes-de-literatura" class="lvh-link w-inline-block"><div class="lvh-fig"><img src="'+esc(x.c)+'" loading="lazy" alt="'+esc(x.n)+'" class="lvh-capa"></div><div class="lvh-txt"><div class="lvh-meta">'+esc(x.e)+'</div><h3 class="lvh-nome">'+esc(x.n)+'</h3><div class="lvh-autor">'+esc(x.a)+'</div><p class="lvh-pq">'+esc(x.pq)+'</p><div data-idiomas="'+esc(x.i)+'" class="lvh-idiomas"></div>'+(x.cr?'<div data-lvh="cred">'+esc(x.cr)+'</div>':'')+(x.d?'<div class="lvh-mais"></div>':'')+'</div></a>';return d}
function montar(){
 var EST=LG==='fr'?EST_FR:EST_X[LG];if(EST)[].forEach.call(root.querySelectorAll('.lvh-meta'),function(e){var k=e.textContent.trim();if(EST[k])e.textContent=EST[k]});
 var items=[].slice.call(root.querySelectorAll('.lvh-item'));
 if(!items.length){var f=document.getElementById('faixa-livros');(f||root).style.display='none';return}
 var main=root.querySelector('.lvh-main'),list=root.querySelector('.lvh-list');
 items.forEach(function(it){
  var a=it.querySelector('.lvh-link'),s=a&&a.getAttribute('data-slug');
  if(a&&s){var b=(a.getAttribute('href')||'').replace(/\/$/,'');if(!b||b==='#'||b.charAt(0)!=='/')b=PF+'/indicacoes-de-literatura';if(b.slice(-s.length-1)!=='/'+s)b+='/'+s;a.setAttribute('href',b);a.setAttribute('data-livro',s)}
  var fo=it.querySelector('.lvh-foto'),ca=it.querySelector('.lvh-capa');
  if(!fo||!vis(fo)||!fo.getAttribute('src')){if(fo)fo.parentNode.removeChild(fo);fo=null;it.classList.add('is-capa')}
  var tgt=fo||(vis(ca)?ca:null);if(tgt)tgt.classList.add('dw-card-img');
  [].forEach.call(it.querySelectorAll('img'),function(im){im.removeAttribute('sizes');if(window.WASLEVEIMG)WASLEVEIMG(im,960)});
  var id=it.querySelector('.lvh-idiomas'),v=id&&(id.getAttribute('data-idiomas')||'').trim();
  if(id){if(v){id.textContent=v;id.setAttribute('data-bib','selo')}else id.parentNode.removeChild(id)}
  var cr=it.querySelector('[data-lvh=cred]');if(cr){cr.setAttribute('data-bib','cred');cr.classList.remove('w-dyn-bind-empty')}
  var m=it.querySelector('.lvh-mais');it._feat=vis(m);if(m)m.textContent=T.more+' →';
 });
 var feats=shuffle(items.filter(function(it){return it._feat})),pick=feats[0]||shuffle(items.slice())[0];
 var rest=shuffle(items.filter(function(it){return it!==pick})),out=[],shelves={},shelf=function(it){var e=it.querySelector('.lvh-meta');return e?e.textContent.trim():''};
 shelves[shelf(pick)]=1;
 rest.forEach(function(it){if(out.length<4&&!shelves[shelf(it)]){shelves[shelf(it)]=1;out.push(it)}});
 rest.forEach(function(it){if(out.length<4&&out.indexOf(it)<0)out.push(it)});
 pick.classList.add('is-main');
 var me=pick.querySelector('.lvh-meta');if(me){var bb=document.createElement('b');bb.textContent=T.feat;me.insertBefore(document.createTextNode('  ·  '),me.firstChild);me.insertBefore(bb,me.firstChild)}
 main.appendChild(pick);out.forEach(function(it){list.appendChild(it)});
 items.forEach(function(it){if(it!==pick&&out.indexOf(it)<0&&it.parentNode)it.parentNode.removeChild(it)});
 root.classList.add('lvh-ready');root.setAttribute('data-lvh-total',items.length);
 [MOS,IDI].forEach(function(u){var sc=document.createElement('script');sc.src=u;document.body.appendChild(sc)});
}
var to=new Promise(function(_,rej){setTimeout(function(){rej('tempo')},9000)});
Promise.race([fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/livros-home-1.json?l='+LG).then(function(r){if(!r.ok)throw r.status;return r.json()}),to]).then(function(j){
 var L=(j&&j.itens)||[];if(L.length<5)throw 'poucos';
 var old=[].slice.call(root.querySelectorAll('.lvh-item')),par=old.length?old[0].parentNode:root.querySelector('.lvh-items');if(!par)throw 'sem lista';
 old.forEach(function(e){e.parentNode.removeChild(e)});
 /* so o destaque e 4 vao para a tela: sorteia antes para nao criar 400 elementos */
 var K='was-livros-vistos',ja=[];try{ja=JSON.parse(localStorage.getItem(K)||'[]');if(!Array.isArray(ja))ja=[]}catch(e){ja=[]}
 var livre=L.filter(function(x){return x.pq&&x.c&&ja.indexOf(x.s)<0});if(!livre.length){var ult=ja[ja.length-1];ja=[];livre=L.filter(function(x){return x.pq&&x.c&&x.s!==ult})}
 var f=shuffle(livre)[0]||L[0];ja.push(f.s);try{localStorage.setItem(K,JSON.stringify(ja))}catch(e){}
 var r=shuffle(L.filter(function(x){return x!==f})),sel=[Object.assign({},f,{d:true})].concat(r.slice(0,60).map(function(x){return Object.assign({},x,{d:false})}));
 sel.forEach(function(x){par.appendChild(item(x))});montar();root.setAttribute('data-lvh-total',L.length);
}).catch(function(){montar()});
})();
