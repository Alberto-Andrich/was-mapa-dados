/* WAS 04/12 v1.1.6 (Mundo por Terra: 4 livros novos + afinidades, 8 no sorteio do fim; mosaico 1.2.5 com FR e dados v8). v1.1.5 (observa o bloco do corpo E os créditos, para quem entra direto no fim). v1.1.4: francês (/fr) + livros DENTRO da reportagem (mapa A: seletor -> livros, cards iguais aos da Literatura; esses saem do bloco do fim). 1.1.3 (lote 3 + mosaico 1.2.4): sorteio de 4, "Veja outros" (Literatura ?tema=slug), compartilhar.
   Bloco "Para ler" no fim das grandes reportagens (pedido do Alberto, card de 28/11).
   Lista abaixo: slug da reportagem -> slugs dos livros (coleção de livros do CMS).
   Os cards são copiados da página Literatura recomendada no mesmo idioma; capa, fotos e créditos vêm do mosaico. */
(function(){
var R={
'pantanal':['the-pantanal-swarts','rondon-uma-biografia','through-the-brazilian-wilderness','o-rio-da-duvida','poesia-completa-manoel-de-barros'],
'incendios-do-pantanal-2020':['the-pantanal-swarts','ideias-para-adiar-o-fim-do-mundo','primavera-silenciosa','a-terra-inabitavel','poesia-completa-manoel-de-barros'],
'yellowstone':['yellowstone-and-the-great-west','undaunted-courage','my-first-summer-in-the-sierra','decade-of-the-wolf','death-in-yellowstone'],
'inuit':['across-arctic-america','arctic-adventure-freuchen','fatal-passage','arctic-dreams','kabloona'],
'socotra':['socotra-a-natural-history','o-livro-das-maravilhas','island-of-the-dragons-blood'],
'rota-polar':['rota-polar','rota-boreal','atlantico-travessias','fatal-passage','the-north-west-passage-amundsen','frozen-in-time','paratii-entre-dois-polos'],
'northwest-passage':['the-north-west-passage-amundsen','fatal-passage','frozen-in-time','rota-polar','weird-and-tragic-shores','fatal-journey','arctic-voyages-of-martin-frobisher'],
'cambridge-bay':['the-north-west-passage-amundsen','across-arctic-america','fatal-passage','frozen-in-time','rota-polar'],
'northeast-greenland':['two-against-the-ice','arctic-adventure-freuchen','alfred-wegener-greene','this-cold-heaven'],
'o-salto':['three-voyages-of-william-barents','farthest-north','a-woman-in-the-polar-night','the-ice-balloon'],
'mundo-por-terra':['mundo-por-terra','mundo-por-terra-cada-canto-do-mundo','mundo-por-terra-onde-terminam-as-estradas','lusage-du-monde','jupiters-travels','in-siberia','forbidden-journey','na-patagonia','o-livro-das-maravilhas','a-rihla','na-natureza-selvagem'],
'a-saga-da-navegacao-portuguesa':['os-lusiadas','peregrinacao','historia-tragico-maritima','a-carta-de-pero-vaz-de-caminha','alem-do-fim-do-mundo','a-primeira-viagem-ao-redor-do-mundo','verdadeira-informacao-preste-joao'],
'a-saga-da-aeropostale':['correio-sul','voo-noturno','terra-dos-homens','mermoz','o-pequeno-principe'],
'antarctica':['south-shackleton','a-pior-viagem-do-mundo','o-ultimo-lugar-da-terra','the-home-of-the-blizzard','a-incrivel-viagem-de-shackleton','the-south-pole','paratii-entre-dois-polos','alone-byrd'],
'huni-kuin':['a-queda-do-ceu','ideias-para-adiar-o-fim-do-mundo','tristes-tropicos','una-isi-kayawa'],
'costa-rica':['a-neotropical-companion','costa-rican-natural-history','half-mile-down','tropical-nature'],
'joias-vivas-da-costa-rica':['the-sixth-extinction','the-amphibians-and-reptiles-of-costa-rica','the-birds-of-costa-rica','the-quetzal-and-the-macaw','costa-rican-natural-history','tropical-nature'],
'morcegos':['the-secret-lives-of-bats','viagem-de-um-naturalista-ao-redor-do-mundo','ten-years-under-the-earth','morcegos-do-brasil']
};
var m=location.pathname.match(/^\/(en|es|fr)(?=\/)/),L=m?m[1]:'pt',pre=m?'/'+L:'';
var path=location.pathname.replace(/^\/(en|es|fr)(?=\/)/,'');
/* Livros mostrados no corpo da reportagem: slug -> [seletor do contêiner, livros] (pedido do Alberto 04/12) */
var A={'mundo-por-terra':['#livros-e-filme .dw-cards',['mundo-por-terra','mundo-por-terra-onde-terminam-as-estradas','mundo-por-terra-cada-canto-do-mundo']]};
var T={pt:['Para ler','Livros para ir mais fundo nesta história.','Sobre o livro','Veja outros','Compartilhar','Link copiado','Livros sobre esta reportagem','Voltar para a reportagem'],en:['Further reading','Books to go deeper into this story.','About the book','See more','Share','Link copied','Books about this story','Back to the story'],es:['Para leer','Libros para ir más a fondo en esta historia.','Sobre el libro','Ver otros','Compartir','Enlace copiado','Libros sobre este reportaje','Volver al reportaje'],fr:['À lire','Des livres pour aller plus loin dans cette histoire.','À propos du livre','Voir les autres','Partager','Lien copié','Livres sur ce reportage','Retour au reportage']}[L];
var C='https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef%2F689e5ba67671442434f3ca35%2F';
var JS=[C+'6b095c28e72928fe84a49808%2Fwasidiomascss-1.0.0.js',C+'6b095c288ab6cc6fb1061683%2Fwasidiomas-1.0.0.js','https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/6b12d4fdb60de64df0f23a7f_wasmosaicolivros-1.2.5.js'];
var LIT=pre+'/conteudo/literatura-recomendada';
var CSS='<style>#para-ler[data-xc=livros]{background-color:#0d1218;scroll-margin-top:90px}[data-xc=livros] .dw-cards{margin-top:24px}@media (min-width:1280px){[data-xc=livros] .dw-cards{grid-template-columns:repeat(4,1fr)}}[data-xc=livros] .dw-card{display:flex;flex-direction:column}[data-xc=livros] .dw-card-link{display:flex;flex-direction:column;flex:1 1 auto}[data-xc=livros] [data-bib=meta]{display:flex;flex-wrap:wrap;gap:0 6px;font-family:Lato,sans-serif;font-size:13px;line-height:1.4;color:#aeb8c3;margin-bottom:8px}[data-xc=livros] [data-bib=ano]:not(:empty)::before{content:"\\00b7";margin-right:6px}[data-xc=livros] .dw-card-h{font-size:19px}[data-xc=livros] [data-bib=selo]{align-self:flex-start;margin-top:14px;padding:3px 10px;border:1px solid rgba(255,255,255,.28);border-radius:999px;font-family:Lato,sans-serif;font-size:12px;line-height:1.4;color:#e8ecf0}[data-xc=livros] .dw-card-more{margin-top:auto;padding-top:14px}[data-xc=livros] [data-bib=cred]{font-family:Lato,sans-serif;font-size:11px;line-height:1.45;color:#8a96a3;margin-top:12px}[data-xc=livros] .w-dyn-bind-empty{display:none}[data-xc=livros] .pl-share{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;min-height:36px;margin:10px 0 0;padding:6px 12px;background:none;border:1px solid rgba(100,170,255,.45);border-radius:999px;color:#64aaff;font:600 13px/1.2 Lato,sans-serif;cursor:pointer}[data-xc=livros] .pl-share:hover,[data-xc=livros] .pl-share:focus-visible{background:rgba(100,170,255,.12);outline:none}[data-xc=livros] .pl-share svg{width:15px;height:15px}[data-xc=livros] .pl-more{text-align:center;margin-top:28px}[data-xc=livros] .pl-more a{display:inline-flex;align-items:center;min-height:44px;padding:0 6px;color:#64aaff;font:600 16px/1.3 Lato,sans-serif;text-decoration:none}[data-xc=livros] .pl-more a:hover{text-decoration:underline}@media (min-width:1280px){[data-pl=corpo] .dw-cards{grid-template-columns:repeat(3,1fr)}}[data-pl=corpo]{margin:8px 0 32px}[data-pl=corpo] .dw-cards{margin-top:16px}</style>';
var ICO='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>';
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function share(btn,title,url){
  if(navigator.share){navigator.share({title:title,url:url}).catch(function(){});return}
  var ok=function(){var o=btn.lastChild.textContent;btn.lastChild.textContent=T[5];setTimeout(function(){btn.lastChild.textContent=o},2000)};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(ok,function(){window.prompt('',url)});else window.prompt('',url);
}
function build(cards,h2,lead,moreHref,backHref){
  var sec=document.createElement('section');sec.id='para-ler';sec.className='dw-section';sec.setAttribute('data-xc','livros');
  sec.innerHTML=CSS+'<div class="dw-wrap"><h2 class="dw-h2"></h2><p class="dw-lead"></p><div data-bib-lista="reportagem"><div class="dw-cards" role="list"></div></div></div>';
  sec.querySelector('.dw-h2').textContent=h2;sec.querySelector('.dw-lead').textContent=lead;
  var box=sec.querySelector('.dw-cards');
  fill(box,cards);
  var lk=moreHref?[moreHref,T[3]+' →']:backHref?[backHref,'← '+T[7]]:null;
  if(lk){var p=document.createElement('p');p.className='pl-more';var a=document.createElement('a');a.href=lk[0];a.textContent=lk[1];p.appendChild(a);sec.querySelector('.dw-wrap').appendChild(p)}
  return sec;
}
function fill(box,cards){
  cards.forEach(function(a){
    var c=document.importNode(a,true),s=c.getAttribute('data-livro').trim(),href=pre+'/indicacoes-de-literatura/'+s;
    c.setAttribute('href',href);c.removeAttribute('aria-disabled');c.removeAttribute('tabindex');
    var t=c.querySelector('[data-bib=mais]');if(t)t.textContent=T[2];
    var ti=(c.querySelector('.dw-card-h,h3')||{}).textContent||document.title;
    var w=document.createElement('div');w.className='dw-card';w.setAttribute('role','listitem');w.appendChild(c);
    var b=document.createElement('button');b.type='button';b.className='pl-share';b.setAttribute('aria-label',T[4]+': '+ti.trim());b.innerHTML=ICO+'<span></span>';b.lastChild.textContent=T[4];
    b.addEventListener('click',function(){share(b,ti.trim(),location.origin+href)});
    w.appendChild(b);box.appendChild(w);
  });
}
function pick(doc,list){var out=[];list.forEach(function(s){var a=doc.querySelector('[data-livro="'+s+'"]');if(a)out.push(a)});return out}
function scripts(){JS.forEach(function(u){var e=document.createElement('script');e.src=u;e.async=false;document.body.appendChild(e)})}
/* 1) Reportagem: sorteia 4 e põe "Veja outros" quando há mais */
var slug=(path.match(/^\/mundo-was\/([^\/]+)/)||[])[1];
if(slug&&R[slug]&&!document.getElementById('para-ler')){
  var list=R[slug];
  var go=function(){
    fetch(LIT).then(function(r){return r.text()}).then(function(h){
      var doc=new DOMParser().parseFromString(h,'text/html'),cards;
      var ab=A[slug]&&document.querySelector(A[slug][0]);
      if(ab){var top=pick(doc,A[slug][1]);if(top.length){
        if(!document.getElementById('pl-css')){var st=document.createElement('div');st.innerHTML=CSS;st.firstChild.id='pl-css';document.head.appendChild(st.firstChild)}
        var wr=document.createElement('div');wr.setAttribute('data-xc','livros');wr.setAttribute('data-pl','corpo');
        var nb=document.createElement('div');nb.className='dw-cards';nb.setAttribute('role','list');wr.appendChild(nb);fill(nb,top);
        ab.parentNode.replaceChild(wr,ab);
        list=list.filter(function(x){return A[slug][1].indexOf(x)<0});
      }}
      cards=pick(doc,list);if(!cards.length){scripts();return}
      var more=cards.length>4?LIT+'?tema='+slug+'#para-ler':null;
      if(cards.length>4)cards=shuffle(cards).slice(0,4);
      var sec=build(cards,T[0],T[1],more,null);
      var ref=document.getElementById('creditos')||document.querySelector('footer');
      if(ref&&ref.parentNode)ref.parentNode.insertBefore(sec,ref);else document.body.appendChild(sec);
      scripts();
    }).catch(function(e){if(window.console)console.warn('paraler',e)});
  };
  var tg=[A[slug]&&document.querySelector(A[slug][0]),document.getElementById('creditos')||document.querySelector('footer')].filter(Boolean);
  if('IntersectionObserver' in window&&tg.length){var io=new IntersectionObserver(function(es){if(es.some(function(x){return x.isIntersecting})){io.disconnect();go()}},{rootMargin:'1200px 0px'});tg.forEach(function(e){io.observe(e)})}else go();
}
/* 2) Literatura recomendada com ?tema=<reportagem>: todos os livros daquela reportagem no topo */
var tema=(location.search.match(/[?&]tema=([a-z0-9-]+)/)||[])[1];
if(path.replace(/\/$/,'')==='/conteudo/literatura-recomendada'&&tema&&R[tema]){
  var run=function(){
    if(document.getElementById('para-ler'))return;
    var cards=pick(document,R[tema]);if(!cards.length)return;
    var story=pre+'/mundo-was/'+tema;
    var sec=build(cards,T[6],'',null,story);
    fetch(story).then(function(r){return r.text()}).then(function(h){var d=new DOMParser().parseFromString(h,'text/html'),t=d.querySelector('h1');if(t)sec.querySelector('.dw-lead').textContent=t.textContent.trim()}).catch(function(){});
    var main=document.querySelector('main')||document.body,first=document.querySelector('[data-livro]');
    var anchor=first&&first.closest('section');
    if(anchor&&anchor.parentNode)anchor.parentNode.insertBefore(sec,anchor);else main.insertBefore(sec,main.firstChild);
    sec.scrollIntoView();
  };
  if(document.readyState==='complete')setTimeout(run,1200);else window.addEventListener('load',function(){setTimeout(run,1200)});
}
})();
