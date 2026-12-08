/* wasfauna 1.0.6 - WAS 08/12/2026 (1.0.6: painel e galeria de fotos vêm do wasespecies (window.WASesp); clicar na foto abre a galeria dentro da WAS; espécies sem foto livre saem do painel; 1.0.5: 1.0.5: painel dentro do palco do mapa; especies sem foto livre buscam foto livre do taxon; 1.0.4: "Ver todas" abre painel da WAS com todas as especies, ao vivo da API do iNaturalist, filtro por grupo, so fotos livres; 1.0.3: tambem nas fichas dos Destaques WAS (div.corpo; q tirado da foto mapa-destaque-<q>); 1.0.2: foto sem autor (CC0) mostra so iNaturalist; 1.0.1: dados compactos: foto = "id.ext" da iNaturalist Open Data, tamanho small; atribuicao = nome; licenca by/by-sa/cc0). Bloco "Especies registradas" nas fichas das areas protegidas do Mapa da aventura.
   Dados: <BASE>fauna/indice.json ({"BR":[q,...]}) e <BASE>fauna/BR.json ({q:{p,n,s:[[taxon,cientifico,grupo,pt,en,es,fr,foto,atribuicao,licenca,obs]]}}).
   Fonte: iNaturalist (registros com grau de pesquisa; so fotos CC BY, CC BY-SA ou CC0). */
(function(){
 if(window.__wasFauna)return;window.__wasFauna=1;
 var BASE=window.__wasFichasBase||'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
 function L(){var l=((window.__wasI18n||{}).L||document.documentElement.lang||'pt').slice(0,2);return /^(en|es|fr)$/.test(l)?l:'pt';}
 var T={pt:{h:'Espécies registradas',t:' espécies com registro confirmado no iNaturalist, plataforma de ciência cidadã.',v:'Ver todas',f:'Foto',li:'pt-BR'},
  en:{h:'Recorded species',t:' species with confirmed records on iNaturalist, a citizen science platform.',v:'See all',f:'Photo',li:'en'},
  es:{h:'Especies registradas',t:' especies con registro confirmado en iNaturalist, plataforma de ciencia ciudadana.',v:'Ver todas',f:'Foto',li:'es'},
  fr:{h:'Espèces observées',t:' espèces aux observations confirmées sur iNaturalist, plateforme de science participative.',v:'Tout voir',f:'Photo',li:'fr'}};
 var LIC={'cc-by':'CC BY','cc-by-sa':'CC BY-SA','cc0':'CC0','by':'CC BY','by-sa':'CC BY-SA'};
 function foto(f){return /^https?:/.test(f)?f:'https://inaturalist-open-data.s3.amazonaws.com/photos/'+String(f).replace('.','/small.');}
 var IDX=null,ARQ={};
 function j(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.json();});}
 function indice(){if(!IDX)IDX=j(BASE+'fauna/indice.json').then(function(x){var m={};for(var k in x)x[k].forEach(function(q){m[q]=k;});return m;}).catch(function(e){IDX=null;throw e;});return IDX;}
 function arq(k){if(!ARQ[k])ARQ[k]=j(BASE+'fauna/'+k+'.json').catch(function(e){delete ARQ[k];throw e;});return ARQ[k];}
 function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
 function autor(a){if(/^\s*no rights reserved/i.test(a||''))return '';var m=String(a||'').match(/^\(c\)\s*(.+?),\s*(some|no) rights/i);return m?m[1]:String(a||'').replace(/^\(c\)\s*/,'').split(',')[0];}
 function bloco(d,l){var X=T[l],i={pt:3,en:4,es:5,fr:6}[l];
  var h='<h3>'+X.h+'</h3><ul class="wf-esp">';
  d.s.forEach(function(s){var nm=s[i]||(l!=='pt'?s[4]:'')||'';
   h+='<li><a href="https://www.inaturalist.org/taxa/'+s[0]+'?locale='+X.li+'" target="_blank" rel="noopener"><img src="'+esc(foto(s[7]))+'" alt="'+esc(nm||s[1])+'" loading="lazy" width="72" height="72"></a><div><b>'+esc(nm||s[1])+'</b>'+(nm?'<i>'+esc(s[1])+'</i>':'')+
    '<small>'+X.f+': <a href="https://www.inaturalist.org/observations/'+s[10]+'" target="_blank" rel="noopener">'+(autor(s[8])?esc(autor(s[8]))+'</a>, iNaturalist, ':'iNaturalist</a>, ')+(LIC[s[9]]||s[9])+'</small></div></li>';});
  h+='</ul><p class="wf-tot">'+(d.n?new Intl.NumberFormat(l==='en'?'en-US':l==='pt'?'pt-BR':l).format(d.n)+X.t+' ':'')+'<a href="https://www.inaturalist.org/observations?place_id='+d.p+'&quality_grade=research&view=species&locale='+X.li+'" target="_blank" rel="noopener">'+X.v+'</a></p>';
  var b=document.createElement('div');b.className='wf-bloco';b.innerHTML=h;return b;}
 function qDe(cp){var c=cp.classList.contains('fc-corpo')&&(cp.closest('[data-fq]')||cp.parentNode);if(c&&c.dataset&&+c.dataset.fq)return [c,function(){return +c.dataset.fq;}];if(cp.classList.contains('fc-corpo'))return null;
  var fc=cp.parentNode,im=fc&&fc.querySelector('figure img'),m=im&&String(im.getAttribute('src')||'').match(/mapa-destaque-(\d+)\./);if(!m)return null;var v=+m[1];
  return [fc,function(){var i=fc.querySelector('figure img'),k=i&&String(i.getAttribute('src')||'').match(/mapa-destaque-(\d+)\./);return k?+k[1]:0;}];}
 function poe(cp){if(cp.querySelector('.wf-bloco'))return;var r=qDe(cp);if(!r)return;var c=r[0],qf=r[1],q=qf();if(!q)return;var l=L();
  indice().then(function(m){var k=m[q];return k?arq(k):null;}).then(function(x){var d=x&&x[q];if(!d||!d.s||d.s.length<4||!cp.isConnected||qf()!==q||cp.querySelector('.wf-bloco'))return;
   var b=bloco(d,l),va=b.querySelector('.wf-tot a');if(va)va.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();var h2=c.querySelector('h2.nome')||document.querySelector('#fichaConteudo h2.nome, .fc-nome, h2');if(window.WASesp)window.WASesp.painel(d.p,h2?h2.textContent:'');});[].forEach.call(b.querySelectorAll('.wf-esp li'),function(li3,n){var a3=li3.querySelector('a'),sp=d.s[n];if(!a3||!sp)return;a3.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button||!window.WASesp)return;e.preventDefault();var E=window.WASesp,i={pt:3,en:4,es:5,fr:6}[l],nm=sp[i]||(l!=='pt'?sp[4]:'')||'';E.abre({t:sp[0],n:nm,s:sp[1],p:d.p,f:[{u:foto(sp[7]).replace('/small.','/large.'),a:autor(sp[8]),l:LIC[sp[9]]||sp[9],h:'https://www.inaturalist.org/observations/'+sp[10],id:'i'+String(sp[7]).split('.')[0]}]});});});var hs=cp.querySelectorAll('h3'),ff=null;for(var n=0;n<hs.length;n++)if(/^(Fauna|Wildlife|Faune)/.test(hs[n].textContent))ff=hs[n].nextElementSibling;
   var ref=ff?ff.nextSibling:(cp.querySelector('.fc-links')||cp.querySelector('.fc-fonte'));if(ref)cp.insertBefore(b,ref);else cp.appendChild(b);}).catch(function(){});}
 var st=document.createElement('style');st.textContent='.wf-esp{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px 14px}.wf-esp li{display:flex;gap:10px;align-items:flex-start;margin:0}.wf-esp img{width:72px;height:72px;object-fit:cover;border-radius:4px;flex:none;display:block;background:#111}.wf-esp div{min-width:0;font-size:13px;line-height:1.35}.wf-esp b{display:block;font-weight:600}.wf-esp i{display:block;opacity:.75;font-size:12px}.wf-esp small{display:block;opacity:.6;font-size:11px;margin-top:2px}.wf-esp small a,.wf-tot a{color:inherit;text-decoration:underline}.wf-tot{font-size:12px;opacity:.75;margin-top:10px}';
 document.head.appendChild(st);
 new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.classList&&(n.classList.contains('fc-corpo')||(n.classList.contains('corpo')&&n.closest('#fichaConteudo'))))poe(n);else if(n.querySelectorAll)n.querySelectorAll('.fc-corpo,#fichaConteudo .corpo').forEach(poe);});});}).observe(document.documentElement,{childList:true,subtree:true});
 document.querySelectorAll('.fc-corpo,#fichaConteudo .corpo').forEach(poe);
})();
