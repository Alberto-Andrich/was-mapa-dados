/* wasguiafauna 1.1.0 - WAS 08/12/2026. Bloco "O que você pode ver aqui" nos guias /destinations/: as espécies mais registradas no iNaturalist (ao vivo, grau de pesquisa), só com foto de licença livre (CC BY, CC BY-SA, CC0; NC fica fora). Clicar abre a galeria de fotos da espécie dentro da WAS; "Ver mais espécies" abre o painel. Precisa de wasespecies (window.WASesp).
   Dados: <BASE>fauna/guias.json = {"<slug>": place_id_inaturalist}. Slug fora do arquivo = sem bloco. */
(function(){
 if(window.__wasGuiaFauna)return;window.__wasGuiaFauna=1;
 var BASE=window.__wasFichasBase||'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
 var m=location.pathname.match(/\/destinations\/([^\/?#]+)/);if(!m)return;var SLUG=m[1];
 var G={pt:{h:'O que você pode ver aqui',i1:'Já foram registradas aqui ',i2:' espécies por quem visitou o lugar e fotografou, no iNaturalist, plataforma de ciência cidadã; cada registro foi confirmado por outros observadores. Estas são as mais registradas. Toque numa foto para ver mais imagens.',v:'Ver mais espécies',dica:'Viu um bicho ou uma planta? Fotografe e registre no iNaturalist: o seu registro ajuda a ciência e pode aparecer aqui.'},
  en:{h:'What you can see here',i1:'',i2:' species have been recorded here by visitors who took photos, on iNaturalist, a citizen science platform; each record was confirmed by other observers. These are the most recorded. Tap a photo to see more images.',v:'See more species',dica:'Spotted an animal or a plant? Take a photo and post it on iNaturalist: your record helps science and may show up here.'},
  es:{h:'Lo que puede ver aquí',i1:'Ya se registraron aquí ',i2:' especies por quienes visitaron el lugar y las fotografiaron, en iNaturalist, plataforma de ciencia ciudadana; cada registro fue confirmado por otros observadores. Estas son las más registradas. Toque una foto para ver más imágenes.',v:'Ver más especies',dica:'¿Vio un animal o una planta? Fotografíelo y regístrelo en iNaturalist: su registro ayuda a la ciencia y puede aparecer aquí.'},
  fr:{h:'Ce que vous pouvez voir ici',i1:'',i2:' espèces ont déjà été observées ici par des visiteurs qui les ont photographiées, sur iNaturalist, plateforme de science participative ; chaque observation a été confirmée par d’autres observateurs. Voici les plus observées. Touchez une photo pour voir d’autres images.',v:'Voir plus d’espèces',dica:'Vous avez vu un animal ou une plante ? Photographiez-le et publiez-le sur iNaturalist : votre observation aide la science et peut apparaître ici.'}};
 function j(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.json();});}
 function lugar(){var s=document.getElementById('natureza');if(s){var w=s.querySelector('.dw-wrap')||s;var d=document.createElement('div');d.className='wgf';w.appendChild(d);return d;}
  var ref=document.getElementById('historia')||document.getElementById('creditos');if(!ref)return null;var sec=document.createElement('section');sec.id='o-que-ver';sec.className='dw-section';sec.innerHTML='<div class="dw-wrap"></div>';ref.parentNode.insertBefore(sec,ref);var d2=document.createElement('div');d2.className='wgf';sec.firstChild.appendChild(d2);return d2;}
 function monta(pid){var E=window.WASesp;if(!E)return;var l=E.L(),X=G[l],li=E.LI[l],esc=E.esc;
  j('https://api.inaturalist.org/v1/observations/species_counts?quality_grade=research&per_page=60&place_id='+pid+'&locale='+li).then(function(sc){
   var tot=sc.total_results||0,cand=[];(sc.results||[]).forEach(function(x){var t=x.taxon||{};if(!t.id||t.id===43584||t.rank!=='species')return;cand.push({t:t,c:x.count});});
   if(cand.length<4)return;cand=cand.slice(0,30);
   return E.fotos(cand.map(function(x){return x.t.id;}),li).then(function(F){var out=[],g={};
    cand.forEach(function(x){if(out.length>=12||!F[x.t.id])return;var k=x.t.iconic_taxon_name||'?';if((g[k]||0)>=3)return;g[k]=(g[k]||0)+1;out.push(x);});
    if(out.length<4)return;var d=lugar();if(!d)return;
    var h='<h3 class="wgf-h">'+esc(X.h)+'</h3><p class="dw-p wgf-i">'+esc(X.i1+E.nf(tot,l)+X.i2)+'</p><ul class="wgf-l">';
    out.forEach(function(o,n){var t=o.t,f=F[t.id],nm=E.cap(t.preferred_common_name||'');
     h+='<li><button type="button" class="wgf-b" data-n="'+n+'"><img src="'+esc(f.o?E.tam(f.u,'medium'):f.u)+'" alt="'+esc(nm||t.name)+'" loading="lazy" width="300" height="300"></button><b>'+esc(nm||t.name)+'</b>'+(nm?'<i>'+esc(t.name)+'</i>':'')+'<span>'+esc(E.reg(o.c,l))+'</span><small>'+esc(E.cred(f,l))+'</small></li>';});
    h+='</ul><p class="wgf-pe"><button type="button" class="wgf-v">'+esc(X.v)+'</button></p><p class="wgf-d">'+esc(X.dica)+'</p>';
    d.innerHTML=h;var nome=((document.querySelector('h1')||{}).textContent||'').trim();
    [].forEach.call(d.querySelectorAll('.wgf-b'),function(b){b.onclick=function(){var o=out[+b.dataset.n],t=o.t;E.abre({t:t.id,n:E.cap(t.preferred_common_name||''),s:t.name,c:o.c,p:pid,f:[F[t.id]]});};});
    d.querySelector('.wgf-v').onclick=function(){E.painel(pid,nome);};});
  }).catch(function(){});}
 var st=document.createElement('style');st.textContent='.wgf{margin-top:40px}.wgf-h,.wgf-pe,.wgf-d{max-width:820px;margin-left:auto;margin-right:auto}.wgf-h{font-size:26px;line-height:1.25;margin-top:0;margin-bottom:8px}.wgf-l{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:22px 18px}@media(max-width:991px){.wgf-l{grid-template-columns:repeat(4,minmax(0,1fr))}}@media(max-width:479px){.wgf-l{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 12px}}.wgf-l li{margin:0;min-width:0;font-size:14px;line-height:1.35}.wgf-b{display:block;width:100%;padding:0;border:0;background:none;cursor:pointer;margin-bottom:8px}.wgf-l img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:4px;display:block;background:#1a222c;transition:opacity .2s}.wgf-b:hover img{opacity:.85}.wgf-l b{display:block;font-weight:600}.wgf-l i{display:block;opacity:.75;font-size:13px}.wgf-l span{display:block;opacity:.75;font-size:12px;margin-top:2px}.wgf-l small{display:block;opacity:.55;font-size:11px;margin-top:2px}.wgf-pe{margin-top:24px;margin-bottom:0}.wgf-v{background:#b90000;color:#fff;border:0;border-radius:4px;padding:11px 18px;font-weight:600;font-size:15px;cursor:pointer}.wgf-v:hover{background:#d40000}.wgf-d{font-size:13px;opacity:.65;margin-top:14px}';
 document.head.appendChild(st);
 function go(){j(BASE+'fauna/guias.json').then(function(x){var pid=x&&x[SLUG];if(pid)monta(pid);}).catch(function(){});}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
