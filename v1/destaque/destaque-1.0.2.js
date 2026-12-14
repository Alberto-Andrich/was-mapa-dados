/* destaque 1.0.2 (14/12/2026, 00h15): foto ocupa a largura toda do card; credito alinhado ao texto. Base 1.0.1 (14/12/2026, 00h05): creditos das fotos em letra pequena e fotos quadradas (o estilo da home nao vale nesta pagina); tema que nao e o do dia leva o selo "Grandes exploradores". Base 1.0.0 (13/12/2026, 23h50, pedido do Alberto 21h59): pagina "Destaque do dia" (/destaque-do-dia).
   Mostra o tema do dia (o mesmo da home, rodizio pela data de Brasilia) ou o tema de ?t=<id>, com TODOS os perfis do tema,
   e a lista dos outros temas. Dados: v1/home/destaques-1.0.0.json + Worker /v1/cms/exploradores-home-1.json?l=.
   Desenha dentro de #destaque-do-dia (se nao existir, cria no <main> ou no fim do body). Desfazer: tirar o script da pagina. */
(function(){var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/',
m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',PF=m?'/'+m[1]:'',
T={dd:{pt:'Destaque do dia',en:'Highlight of the day',es:'Destacado del día',fr:'À la une du jour'},
hoje:{pt:'Tema de hoje',en:'Today’s theme',es:'Tema de hoy',fr:'Thème du jour'},
out:{pt:'Outros temas',en:'Other themes',es:'Otros temas',fr:'Autres thèmes'},
mais:{pt:'Ler a história',en:'Read the story',es:'Leer la historia',fr:'Lire l’histoire'},
perf:{pt:'perfis',en:'profiles',es:'perfiles',fr:'profils'},
ge:{pt:'Grandes exploradores',en:'Great explorers',es:'Grandes exploradores',fr:'Grands explorateurs'},
pag:{pt:'Página do tema',en:'Theme page',es:'Página del tema',fr:'Page du thème'},
err:{pt:'Não foi possível carregar os perfis agora. Tente de novo em alguns minutos.',en:'The profiles could not be loaded right now. Please try again in a few minutes.',es:'No fue posible cargar los perfiles ahora. Inténtalo de nuevo en unos minutos.',fr:'Impossible de charger les profils pour le moment. Réessayez dans quelques minutes.'}};
function t(k){return T[k][L]}
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function chave(u){var b;try{b=decodeURIComponent(String(u).split('/').pop())}catch(e){return ''}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
function dia(){return Math.floor((Date.now()-3*3600e3)/864e5)}
function css(){var st=document.createElement('style');st.id='dd-pag-css';st.textContent='#destaque-do-dia{padding:8px 0 40px}#inicio .dw-wrap>*:not(#destaque-do-dia){display:none!important}.ddp-k{font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#c0281b}.ddp-h{font:700 clamp(28px,4vw,44px)/1.15 Montserrat,sans-serif;margin:10px 0 10px}.ddp-p{font-size:19px;line-height:1.5;max-width:760px;margin:0 0 8px;opacity:.85}.ddp-n{font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin:0 0 22px}.ddp-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px}.ddp-g .dw-card{width:auto;max-width:none}.ddp-g .dw-card-img{width:100%!important;max-width:none!important;height:auto;aspect-ratio:1/1;object-fit:cover;object-position:50% 20%;display:block}.ddp-g .ge-cred{font-size:11px;line-height:1.35;opacity:.7;margin:12px 0 0}.ddp-o{margin-top:48px}.ddp-o h2{font:700 22px/1.2 Montserrat,sans-serif;margin:0 0 14px}.ddp-c{display:flex;flex-wrap:wrap;gap:8px}.ddp-c a{border:1px solid rgba(127,127,127,.45);border-radius:999px;padding:7px 14px;font:600 14px/1.2 Montserrat,sans-serif;text-decoration:none;color:inherit}.ddp-c a:hover{border-color:#c0281b;color:#c0281b}.ddp-c a.on{background:#a3180f;border-color:#a3180f;color:#fff}.ddp-c small{opacity:.65;font-weight:500}';document.head.appendChild(st)}
function card(it,cred){var d=document.createElement('div');d.className='dw-card';var k=chave(it.f);
 d.innerHTML='<a href="'+PF+'/explorers/'+esc(it.s)+'" class="dw-card-link w-inline-block"><img class="dw-card-img ge-quadrada" loading="lazy" alt="'+esc(it.alt||it.n)+'">'+(cred?'<div class="ge-cred">'+esc(cred)+'</div>':'')+'<div class="dw-kicker">'+esc(it.k)+'</div><h3 class="dw-card-h">'+esc(it.n)+'</h3><p class="dw-card-p">'+esc(it.r)+'</p><div class="dw-card-more">'+esc(t('mais'))+'</div></a>';
 var im=d.querySelector('img'),fs=k?[W+'leves/'+k+'-480.webp',W+'leves/'+k+'-960.webp',it.f]:[it.f],i=0;
 im.onerror=function(){i++;if(i<fs.length)im.src=fs[i];else im.onerror=null};im.src=fs[0];return d}
function go(){var box=document.getElementById('destaque-do-dia'),w=document.querySelector('#inicio .dw-wrap');if(!box&&w){box=document.createElement('div');box.id='destaque-do-dia';w.insertBefore(box,w.firstChild)}var h1=document.querySelector('header.pg-avex-section h1');if(h1)h1.textContent=t('dd');if(!box){box=document.createElement('section');box.id='destaque-do-dia';var mn=document.querySelector('main')||document.body,ft=document.querySelector('footer');if(ft&&ft.parentNode===mn)mn.insertBefore(box,ft);else mn.appendChild(box)}
 css();Promise.all([fetch(W+'home/destaques-1.0.0.json').then(function(r){if(!r.ok)throw r.status;return r.json()}),fetch(W+'cms/exploradores-home-1.json?l='+L).then(function(r){if(!r.ok)throw r.status;return r.json()}),fetch(W+'home/ge-creditos-1.0.0.json').then(function(r){return r.ok?r.json():{}}).catch(function(){return {}})]).then(function(res){
  var ts=res[0].temas,it=res[1].itens||[],cr=res[2]||{},por={};it.forEach(function(x){por[x.s]=x});
  var hj=ts[dia()%ts.length],q=(location.search.match(/[?&]t=([a-z]+)/)||[])[1],tm=ts.filter(function(x){return x.id===q})[0]||hj;
  var lst=tm.s.filter(function(s){return por[s]}).map(function(s){return por[s]});lst.sort(function(a,b){return a.n.localeCompare(b.n,L)});
  var tit=tm.t[L]||tm.t.pt;document.title=tit+' · '+t('dd')+' · World Adventure Society';
  box.innerHTML='<div class="ddp-k">'+esc(tm===hj?t('dd'):t('ge'))+'</div><h2 class="ddp-h">'+esc(tit)+'</h2><p class="ddp-p">'+esc(tm.d[L]||tm.d.pt)+'</p><p class="ddp-n">'+lst.length+' '+t('perf')+(tm.p?' · <a style="color:#c0281b" href="'+PF+tm.p+'">'+esc(t('pag'))+' →</a>':'')+'</p><div class="ddp-g dw-cards"></div><div class="ddp-o"><h2>'+esc(t('out'))+'</h2><div class="ddp-c"></div></div>';
  var g=box.querySelector('.ddp-g');lst.forEach(function(x){var c=cr[x.s];g.appendChild(card(x,(c&&(c[L]||c.pt))||x.cr))});
  var ch=box.querySelector('.ddp-c');ts.forEach(function(x){var n=x.s.filter(function(s){return por[s]}).length,a=document.createElement('a');a.href=PF+'/mundo-was/destaque-do-dia?t='+x.id;if(x===tm)a.className='on';a.innerHTML=esc(x.t[L]||x.t.pt)+(x===hj?' · '+esc(t('hoje')):'')+' <small>('+n+')</small>';ch.appendChild(a)})
 }).catch(function(){box.innerHTML='<p class="ddp-p">'+esc(t('err'))+'</p>'})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();
