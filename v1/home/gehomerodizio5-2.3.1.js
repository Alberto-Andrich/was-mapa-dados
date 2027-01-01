/* gehomerodizio5 2.3.1 (31/12/2026, 21h44, pedido do Alberto): retratos com a cabeça inteira, um pequeno respiro em cima e o rosto enchendo mais o quadro. Medidas: ferramentas/cortes/exploradores-home.py. Desfazer: voltar para 2.2.0. */
/* gehomerodizio5 2.2.0 (18/12/2026, 23h40, item técnico "Home: Grandes exploradores some quando o carregamento falha"):
   a 2.1.0 esperava só 3 s pelo Worker e, sem cards fixos no HTML, escondia a seção. Agora: espera até 8 s, tenta de novo 1 vez
   (depois de 1,5 s) e, se ainda falhar, usa a última lista boa guardada no navegador (localStorage, por língua). Só esconde se não houver nada.
   Desfazer: voltar o script da home para 2.1.0. Base 2.1.0: */
/* gehomerodizio5 2.1.0 (13/12/2026, 23h40, pedido do Alberto 21h59): abaixo dos 5 Grandes exploradores sorteados, linha "Destaque do dia":
   um tema por dia (rodizio pela data de Brasilia, v1/home/destaques-1.0.0.json: Herois Invisiveis, Polos, Oceanos, Desertos, Ciencia,
   Montanhas, Aviacao, Sertao, Rios, Cavernas, Espaco), 5 perfis do tema escolhidos pelo dia, sem repetir os da linha de cima.
   Link "Ver todos" vai para a pagina do tema (/mundo-was/grandes-exploradores-<tema>; Herois: /mundo-was/herois-invisiveis); o titulo "Destaque do dia" leva a /mundo-was/destaque-do-dia. Fora do dia dos Herois, link fixo
   "Conheca tambem os Herois Invisiveis". Se o JSON de temas falhar, a home fica igual a 2.0.1. Desfazer: voltar o script da home para 2.0.1.
   Base 2.0.1: */
/* gehomerodizio5 2.0.1 (13/12/2026, 21h50): os 136 cards fixos sairam do HTML da home (trafego); se a caixa .dw-cards nao existir, o script cria; se o Worker falhar, esconde a secao. Base 2.0.0 (13/12/2026, pedido do Alberto 20h47/21h14): os 5 Grandes exploradores da home sao sorteados entre TODOS os
   exploradores publicados no CMS, lidos pelo Worker (/v1/cms/exploradores-home-1.json?l=), sem o limite de 100 do Webflow.
   Fotos: copia leve WebP do Worker (v1/leves, 480/960 px); se faltar, a foto do CMS. Creditos: v1/home/ge-creditos-1.0.0.json.
   Se o Worker falhar, faz o sorteio antigo entre os cards que ja estao na pagina (igual a 1.0.1). */
(function(){var N=5,W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',
m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',PF=m?'/'+m[1]:'',
MAIS={pt:'Ler a história',en:'Read the story',es:'Leer la historia',fr:'Lire l’histoire'}[L],
DD={pt:'Destaque do dia',en:'Highlight of the day',es:'Destacado del día',fr:'À la une du jour'}[L],VT={pt:'Ver todos',en:'See all',es:'Ver todos',fr:'Voir tous'}[L],
HI={pt:'Conheça também os Heróis Invisíveis',en:'Meet the Invisible Heroes too',es:'Conoce también a los Héroes Invisibles',fr:'Découvrez aussi les Héros invisibles'}[L];
function dia(){return Math.floor((Date.now()-3*3600e3)/864e5)}
function rnd(seed){return function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648}}
function mistS(a,r){for(var j=a.length-1;j>0;j--){var q=Math.floor(r()*(j+1)),t=a[j];a[j]=a[q];a[q]=t}return a}
function css(){if(document.getElementById('ge-dd-css'))return;var st=document.createElement('style');st.id='ge-dd-css';st.textContent='.ge-dd{margin:48px 0 18px}.ge-dd-k{font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#c0281b}.ge-dd-h{font:700 28px/1.2 Montserrat,sans-serif;margin:8px 0 6px}.ge-dd-p{margin:0 0 8px;opacity:.82;max-width:760px}.ge-dd-a,.ge-hi-a{font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#c0281b;text-decoration:none}.ge-dd-a:hover,.ge-hi-a:hover{color:#e0503f}.ge-hi{margin:26px 0 0;text-align:center}';document.head.appendChild(st)}
function linkT(t){return PF+(t.p||'/mundo-was/destaque-do-dia?t='+t.id)}
function mist(a){for(var j=a.length-1;j>0;j--){var r=Math.floor(Math.random()*(j+1)),t=a[j];a[j]=a[r];a[r]=t}return a}
function antigo(){var c=document.querySelectorAll('#grandes-exploradores-home .dw-card');if(!c.length)return;var p=c[0].parentNode,idx=[];for(var i=0;i<c.length;i++)idx.push(i);mist(idx);
 for(var k=0;k<idx.length;k++){var el=c[idx[k]];if(k<N){var im=el.querySelector('img');if(im){im.sizes='(max-width:479px) 78vw,(max-width:767px) 62vw,(max-width:991px) 40vw,20vw';im.loading='eager'}el.style.display='';p.appendChild(el)}else el.style.display='none'}}
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function chave(u){var b;try{b=decodeURIComponent(u.split('/').pop())}catch(e){return ''}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
/* 2.3.0: recorte medido pelo rosto (ge-cortes): [x0, y0, largura] em fração da foto, quadro 1:1 */
var CO={};
function recorta(im,c){var q=document.createElement('span');q.className='dw-card-img ge-quadrada ge-q';q.setAttribute('data-rosto','nao');q.style.cssText='position:relative;display:block;overflow:hidden';im.className='';im.parentNode.insertBefore(q,im);q.appendChild(im);
 im.style.cssText='position:absolute;display:block;max-width:none;margin:0;aspect-ratio:auto;object-fit:fill;width:'+(100/c[2])+'%;height:auto;left:'+(-100*c[0]/c[2])+'%;top:0;transform:translateY('+(-100*c[1])+'%)'}
function card(it,cred){var d=document.createElement('div');d.className='dw-card';var k=chave(it.f);
 d.innerHTML='<a href="'+PF+'/explorers/'+esc(it.s)+'" class="dw-card-link w-inline-block"><img class="dw-card-img ge-quadrada" loading="lazy" alt="'+esc(it.alt||it.n)+'">'+(cred?'<div class="ge-cred">'+esc(cred)+'</div>':'')+'<div class="dw-kicker">'+esc(it.k)+'</div><h3 class="dw-card-h">'+esc(it.n)+'</h3><p class="dw-card-p">'+esc(it.r)+'</p><div class="dw-card-more">'+esc(MAIS)+'</div></a>';
 var im=d.querySelector('img'),fs=k?[W+'leves/'+k+'-480.webp',W+'leves/'+k+'-960.webp',it.f]:[it.f],i=0;
 im.onerror=function(){i++;if(i<fs.length)im.src=fs[i];else im.onerror=null};if(CO[it.s]&&k){fs=[W+'leves/'+k+'-960.webp',W+'leves/'+k+'-480.webp',it.f];recorta(im,CO[it.s])}im.src=fs[0];return d}
var LS='ge-home-'+L;function guarda(it){try{localStorage.setItem(LS,JSON.stringify(it))}catch(e){}}function guardada(){try{return JSON.parse(localStorage.getItem(LS)||'null')}catch(e){return null}}
function go(tent){tent=tent||0;var sec=document.querySelector('#grandes-exploradores-home');if(!sec)return;var box=sec.querySelector('.dw-cards');if(!box){box=document.createElement('div');box.className='dw-cards ge-4col';var w=sec.querySelector('.ge-wrap')||sec,rp=w.querySelector('.ge-rodape');w.insertBefore(box,rp||null)}
 var to=new Promise(function(_,rej){setTimeout(function(){rej('tempo')},8000)});
 Promise.race([Promise.all([fetch(W+'cms/exploradores-home-1.json?l='+L).then(function(r){if(!r.ok)throw r.status;return r.json()}),fetch(W+'home/ge-creditos-1.0.0.json').then(function(r){return r.ok?r.json():{}}).catch(function(){return {}}),fetch(W+'home/destaques-1.0.0.json').then(function(r){return r.ok?r.json():null}).catch(function(){return null}),fetch(W+'home/ge-cortes-1.0.0.json').then(function(r){return r.ok?r.json():{}}).catch(function(){return {}})]),to]).then(function(res){
  var it=(res[0]&&res[0].itens)||[];if(it.length<N)throw 'poucos';guarda(it);var cr=res[1]||{};CO=res[3]||{};
  var dd=res[2],tema=null,dest=[],usa={};
  if(dd&&dd.temas&&dd.temas.length){var d=dia();tema=dd.temas[d%dd.temas.length];var por={};it.forEach(function(x){por[x.s]=x});
   dest=mistS(tema.s.filter(function(s){return por[s]}),rnd(d+7)).slice(0,N).map(function(s){usa[s]=1;return por[s]})}
  var esc5=mist(it.filter(function(x){return !usa[x.s]})).slice(0,N);
  [].forEach.call(box.querySelectorAll('.dw-card'),function(c){c.remove()});
  esc5.forEach(function(x){var c=cr[x.s];box.appendChild(card(x,(c&&(c[L]||c.pt))||x.cr))});
  box.setAttribute('data-ge-total',it.length);
  if(tema&&dest.length>=3&&!sec.querySelector('.ge-dd')){css();var n=tema.s.filter(function(s){return it.some(function(x){return x.s===s})}).length;
   var hd=document.createElement('div');hd.className='ge-dd';hd.innerHTML='<a class="ge-dd-k" style="text-decoration:none" href="'+PF+'/mundo-was/destaque-do-dia">'+esc(DD)+'</a><h3 class="ge-dd-h">'+esc(tema.t[L]||tema.t.pt)+'</h3><p class="ge-dd-p">'+esc(tema.d[L]||tema.d.pt)+'</p><a class="ge-dd-a" href="'+linkT(tema)+'">'+esc(VT)+' ('+n+') →</a>';
   var b2=document.createElement('div');b2.className=box.className+' ge-dd-cards';dest.forEach(function(x){var c=cr[x.s];b2.appendChild(card(x,(c&&(c[L]||c.pt))||x.cr))});
   box.parentNode.insertBefore(hd,box.nextSibling);hd.parentNode.insertBefore(b2,hd.nextSibling);
   if(tema.id!=='herois'){var hi=document.createElement('div');hi.className='ge-hi';hi.innerHTML='<a class="ge-hi-a" href="'+PF+'/mundo-was/herois-invisiveis">'+esc(HI)+' →</a>';b2.parentNode.insertBefore(hi,b2.nextSibling)}}
 }).catch(function(){if(tent<1){setTimeout(function(){go(tent+1)},1500);return}var g=guardada();if(g&&g.length>=N&&!box.querySelector('.dw-card')){var esc5=mist(g.slice()).slice(0,N);esc5.forEach(function(x){box.appendChild(card(x,x.cr))});return}if(box.querySelector('.dw-card'))antigo();else sec.style.display='none'})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){go(0)});else go(0);})();
