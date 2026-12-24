/* Guias de destino 1.0.0 (24/12/2026, pedido do Alberto: "Guias disponíveis hoje").
   Página /guias-de-destino: número total de guias (cada guia conta uma vez) e a contagem certa nos 12 cartões.
   Páginas de categoria: contagem no alto e os guias depois do 100º (uma lista do Webflow mostra no máximo 100).
   Nas duas: foto dos guias cuja foto está no Worker (sem Foto principal no CMS, o cartão saía sem imagem).
   Dados: v1/guias/*-1.json, refeitos por .github/workflows/guias-totais.yml. Se um arquivo falhar, a página fica como o Webflow a entregou.
   Desfazer: tirar o embed da página (ver dossies/GUIAS-TOTAL-E-CATEGORIAS-2026-12-24.md). */
(function(){
if(window.__wasGuias)return;window.__wasGuias=1;
var D=document,m=location.pathname.match(/^(?:\/(en|es|fr))?\/guias-de-destino(?:\/([a-z0-9-]+))?\/?$/);if(!m)return;
var L=m[1]||'pt',PRE=m[1]?'/'+m[1]:'',CAT=m[2]||'';
var src=(D.currentScript&&D.currentScript.src)||'',W=/\/v1\/guias\//.test(src)?src.replace(/\/v1\/guias\/.*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev';
var FMT={pt:'pt-BR',en:'en-US',es:'es-ES',fr:'fr-FR'}[L];
var PAL={pt:['guia','guias'],en:['guide','guides'],es:['guía','guías'],fr:['guide','guides']}[L];
var LER={pt:'Ler o guia',en:'Read the guide',es:'Leer la guía',fr:'Lire le guide'}[L];
function num(n){try{return n.toLocaleString(FMT)}catch(e){return String(n)}}
function pega(f){return fetch(W+'/v1/guias/'+f+'-1.json').then(function(r){if(!r.ok)throw 0;return r.json()})}
function pronto(f){D.readyState==='loading'?D.addEventListener('DOMContentLoaded',f):f()}
var tot=pega('totais'),fot=pega('fotos');tot.catch(function(){});fot.catch(function(){});

/* o número vem logo abaixo do texto de abertura; o botão de compartilhar (livros-1.3.0) entra depois dele */
function lugar(){
 var g=D.getElementById('gd-total'),c=g&&(g.closest('.w-embed')||g),ld=D.querySelector('.dw-lead');if(!c||!ld||c.parentNode!==ld.parentNode)return;
 function arruma(){var s=ld.nextElementSibling;if(s&&s!==c&&s.classList.contains('wl-shp-t'))ld.parentNode.insertBefore(c,s)}
 arruma();if(window.MutationObserver){var o=new MutationObserver(arruma);o.observe(ld.parentNode,{childList:true});setTimeout(function(){o.disconnect()},15000)}
}
function conta(t){
 if(!t||!(t.total>0))return;var c=t.cats||{};
 if(!CAT){
  var b=D.querySelector('#gd-total b');if(b&&b.textContent!==num(t.total))b.textContent=num(t.total);
  D.querySelectorAll('#gd-hcats [data-gd=cat][data-slug]').forEach(function(a){var n=c[a.getAttribute('data-slug')],k=a.querySelector('[data-gd=k]');if(k&&n>0)k.textContent=num(n)+' '+PAL[n===1?0:1]});
 }else if(c[CAT]>0){
  var k=D.querySelector('.dw-kicker');if(k&&/\d/.test(k.textContent))k.textContent=k.textContent.replace(/\d[\d.,\s\u00a0\u202f]*\S+\s*$/,num(c[CAT])+' '+PAL[c[CAT]===1?0:1]);
 }
}
function foto(a,f){
 var s=a.getAttribute('data-foto')||f[a.getAttribute('data-slug')],i=a.querySelector('img[data-gd=img]');if(!s)return;
 if(i&&i.getAttribute('src')&&!i.classList.contains('w-dyn-bind-empty'))return;
 var h=a.querySelector('[data-gd=h]'),n=D.createElement('img');n.setAttribute('data-gd','img');n.loading='lazy';n.decoding='async';n.alt=h?(h.firstChild&&h.firstChild.nodeType===3?h.firstChild.data:h.textContent).trim():'';n.width=800;n.height=600;n.style.height='auto';
 n.src=/^https:/.test(s)?s:W+'/v1/'+(s.indexOf('leves/')===0?'':'leves-h/')+s;i?i.parentNode.replaceChild(n,i):a.insertBefore(n,a.firstChild);
}
function fotos(f){D.querySelectorAll('#gd-ult [data-gd=link][data-slug],#gd-lista [data-gd=link][data-slug]').forEach(function(a){foto(a,f)})}
function el(t,g,x){var e=D.createElement(t);e.setAttribute('data-gd',g);if(x)e.textContent=x;return e}
/* categoria com mais de 100 guias: põe no fim da lista os que o Webflow não mostrou */
function resto(l){
 var ul=D.querySelector('#gd-lista .w-dyn-items');if(!ul||!l||!l.length)return;
 var ja={};D.querySelectorAll('[id^=gd-lista] [data-gd=link][data-slug]').forEach(function(a){ja[a.getAttribute('data-slug')]=1});
 l=l.filter(function(x){return !ja[x[0]]});try{l.sort(function(a,b){return a[1].localeCompare(b[1],FMT)})}catch(e){}
 var fr=D.createDocumentFragment();
 l.forEach(function(x){var it=D.createElement('div');it.className='w-dyn-item';it.setAttribute('role','listitem');
  var a=el('a','link');a.setAttribute('data-slug',x[0]);if(x[2])a.setAttribute('data-foto',x[2]);a.className='w-inline-block';a.href=PRE+'/destinations/'+x[0];
  var b=el('div','body');b.appendChild(el('h3','h',x[1]));b.appendChild(el('div','mais',LER));a.appendChild(b);it.appendChild(a);fr.appendChild(it)});
 ul.appendChild(fr);
}
/* ⚠ de aviso de viagem: a página principal já tem o script do alerta; as de categoria, não */
function alerta(){if(!CAT||window.__wasAlerta||D.querySelector('script[src*="/alerta-was-"]'))return;var s=D.createElement('script');s.src=W+'/v1/alerta/alerta-was-1.1.8.js';s.defer=true;D.head.appendChild(s)}
pronto(function(){
 if(!CAT)lugar();
 tot.then(function(t){conta(t);
  var n=CAT&&t.cats&&t.cats[CAT],v=D.querySelectorAll('[id^=gd-lista] .w-dyn-item').length;
  return n>100&&v<n?pega('mais-'+L).then(function(x){resto(x[CAT])}):0;
 }).catch(function(){}).then(function(){fot.then(fotos).catch(function(){});alerta()});
});
})();
