/* WAS home-galerias 1.0.5 (31/12/2026) = 1.0.4 + capa da galeria alberto-andrich-marrakech (Alberto Andrich / WAS). Desfazer: voltar para home-galerias-1.0.4.js. */
/* WAS home-galerias 1.0.4 (27/12/2026) = 1.0.3 + capa da galeria thistlegorm (Gustavo Gerdel, CC BY-SA 4.0, cor ajustada pela WAS), no lugar da wrack4. Desfazer: voltar para home-galerias-1.0.3.js. */
/* WAS home-galerias 1.0.3 (27/12/2026) = 1.0.2 + CAPA: galerias sem campo de imagem no CMS têm a capa aqui, pelo endereço (primeira: leonardo-papini). Desfazer: voltar para home-galerias-1.0.2.js. */
/* WAS home-galerias 1.0.2 (21/12/2026 21h20, chat 70): = 1.0.1, mas le direito enderecos com parenteses no nome (ex. "(450x750px)"; antes caiam na foto original do Webflow). 1.0.1: = 1.0.0, mas a foto de fundo vem so da copia leve do Worker (960 px) com !important; a original do Webflow so entra se a copia faltar. Nunca editar: fazer versao nova. Desfazer: voltar para home-galerias-1.0.0.js. */
/* WAS home-galerias 1.0.0 (21/12/2026, chat 70): código que ficava escrito no rodapé da Home (código de página), agora no Worker para a página ficar mais leve. Conteúdo igual. Nunca editar: fazer versão nova. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/home/.
 * Histórico:

 */
/* WAS 26/11: sorteia as galerias da home a cada visita (a 1a lista traz todas; as 6 vagas recebem 6 sorteadas) */
(function(){
  var KEY=function(u){if(!u||u.indexOf('website-files.com')<0)return null;try{var b=decodeURIComponent(u.split('?')[0].split('/').pop())}catch(e){return null}b=b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_');return 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/'+b+'-960.webp'};
  var CAPA={'alberto-andrich-marrakech':'https://was-mapa-dados.albertoandrich.workers.dev/v1/galerias/marrakech/marrakech-capa-960.jpg','leonardo-papini':'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/lp-02-arco-iris-na-trindade-960.webp','thistlegorm':'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-800.webp'};
  var ws=[].slice.call(document.querySelectorAll('.home-galeria-wrapper'));
  if(!ws.length)return;
  var pool=[],seen={};
  ws.forEach(function(w){[].slice.call(w.querySelectorAll('.home-galeria-item')).forEach(function(it){
    var a=it.querySelector('a');if(!a)return;var h=a.getAttribute('href');if(seen[h])return;seen[h]=1;
    var t=it.querySelector('.home-galeria-title');
    var cs=/\/galerias\/([^\/?#]+)/.exec(h||''),cp=cs&&CAPA[cs[1]];pool.push({h:h,bg:cp?'url("'+cp+'")':it.style.backgroundImage,t:t?t.textContent:''});
  });});
  for(var i=pool.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=pool[i];pool[i]=pool[j];pool[j]=x;}
  ws.forEach(function(w,k){
    var items=w.querySelectorAll('.home-galeria-item');
    for(var n=1;n<items.length;n++)items[n].parentNode.removeChild(items[n]);
    var it=items[0],p=pool[k];if(!it||!p)return;
    (function(it,bg){var m=/url\(\s*(["']?)(.*?)\1\s*\)/.exec(bg||''),L=m&&KEY(m[2]);function put(v){if(v)it.style.setProperty('background-image',v,'important');else it.style.removeProperty('background-image')}
      if(!L){put(bg);return}put('url("'+L+'")');var t=new Image();t.onerror=function(){put(bg)};t.src=L;})(it,p.bg); /* leves */
    var a=it.querySelector('a');if(a)a.setAttribute('href',p.h);
    var t=it.querySelector('.home-galeria-title');if(t)t.textContent=p.t;
  });
})();
