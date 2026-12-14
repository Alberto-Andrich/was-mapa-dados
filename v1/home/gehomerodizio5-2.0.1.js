/* gehomerodizio5 2.0.1 (13/12/2026, 21h50): os 136 cards fixos sairam do HTML da home (trafego); se a caixa .dw-cards nao existir, o script cria; se o Worker falhar, esconde a secao. Base 2.0.0 (13/12/2026, pedido do Alberto 20h47/21h14): os 5 Grandes exploradores da home sao sorteados entre TODOS os
   exploradores publicados no CMS, lidos pelo Worker (/v1/cms/exploradores-home-1.json?l=), sem o limite de 100 do Webflow.
   Fotos: copia leve WebP do Worker (v1/leves, 480/960 px); se faltar, a foto do CMS. Creditos: v1/home/ge-creditos-1.0.0.json.
   Se o Worker falhar, faz o sorteio antigo entre os cards que ja estao na pagina (igual a 1.0.1). */
(function(){var N=5,W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',
m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',PF=m?'/'+m[1]:'',
MAIS={pt:'Ler a história',en:'Read the story',es:'Leer la historia',fr:'Lire l’histoire'}[L];
function mist(a){for(var j=a.length-1;j>0;j--){var r=Math.floor(Math.random()*(j+1)),t=a[j];a[j]=a[r];a[r]=t}return a}
function antigo(){var c=document.querySelectorAll('#grandes-exploradores-home .dw-card');if(!c.length)return;var p=c[0].parentNode,idx=[];for(var i=0;i<c.length;i++)idx.push(i);mist(idx);
 for(var k=0;k<idx.length;k++){var el=c[idx[k]];if(k<N){var im=el.querySelector('img');if(im){im.sizes='(max-width:479px) 78vw,(max-width:767px) 62vw,(max-width:991px) 40vw,20vw';im.loading='eager'}el.style.display='';p.appendChild(el)}else el.style.display='none'}}
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function chave(u){var b;try{b=decodeURIComponent(u.split('/').pop())}catch(e){return ''}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
function card(it,cred){var d=document.createElement('div');d.className='dw-card';var k=chave(it.f);
 d.innerHTML='<a href="'+PF+'/explorers/'+esc(it.s)+'" class="dw-card-link w-inline-block"><img class="dw-card-img ge-quadrada" loading="lazy" alt="'+esc(it.alt||it.n)+'">'+(cred?'<div class="ge-cred">'+esc(cred)+'</div>':'')+'<div class="dw-kicker">'+esc(it.k)+'</div><h3 class="dw-card-h">'+esc(it.n)+'</h3><p class="dw-card-p">'+esc(it.r)+'</p><div class="dw-card-more">'+esc(MAIS)+'</div></a>';
 var im=d.querySelector('img'),fs=k?[W+'leves/'+k+'-480.webp',W+'leves/'+k+'-960.webp',it.f]:[it.f],i=0;
 im.onerror=function(){i++;if(i<fs.length)im.src=fs[i];else im.onerror=null};im.src=fs[0];return d}
function go(){var sec=document.querySelector('#grandes-exploradores-home');if(!sec)return;var box=sec.querySelector('.dw-cards');if(!box){box=document.createElement('div');box.className='dw-cards ge-4col';var w=sec.querySelector('.ge-wrap')||sec,rp=w.querySelector('.ge-rodape');w.insertBefore(box,rp||null)}
 var to=new Promise(function(_,rej){setTimeout(function(){rej('tempo')},3000)});
 Promise.race([Promise.all([fetch(W+'cms/exploradores-home-1.json?l='+L).then(function(r){if(!r.ok)throw r.status;return r.json()}),fetch(W+'home/ge-creditos-1.0.0.json').then(function(r){return r.ok?r.json():{}}).catch(function(){return {}})]),to]).then(function(res){
  var it=(res[0]&&res[0].itens)||[];if(it.length<N)throw 'poucos';var cr=res[1]||{};
  var esc5=mist(it.slice()).slice(0,N);
  [].forEach.call(box.querySelectorAll('.dw-card'),function(c){c.remove()});
  esc5.forEach(function(x){var c=cr[x.s];box.appendChild(card(x,(c&&(c[L]||c.pt))||x.cr))});
  box.setAttribute('data-ge-total',it.length)
 }).catch(function(){if(box.querySelector('.dw-card'))antigo();else sec.style.display='none'})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();
