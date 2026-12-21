/* WAS home-galerias 1.0.0 (21/12/2026, chat 70): código que ficava escrito no rodapé da Home (código de página), agora no Worker para a página ficar mais leve. Conteúdo igual. Nunca editar: fazer versão nova. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/home/.
 * Histórico:

 */
/* WAS 26/11: sorteia as galerias da home a cada visita (a 1a lista traz todas; as 6 vagas recebem 6 sorteadas) */
(function(){
  var ws=[].slice.call(document.querySelectorAll('.home-galeria-wrapper'));
  if(!ws.length)return;
  var pool=[],seen={};
  ws.forEach(function(w){[].slice.call(w.querySelectorAll('.home-galeria-item')).forEach(function(it){
    var a=it.querySelector('a');if(!a)return;var h=a.getAttribute('href');if(seen[h])return;seen[h]=1;
    var t=it.querySelector('.home-galeria-title');
    pool.push({h:h,bg:it.style.backgroundImage,t:t?t.textContent:''});
  });});
  for(var i=pool.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=pool[i];pool[i]=pool[j];pool[j]=x;}
  ws.forEach(function(w,k){
    var items=w.querySelectorAll('.home-galeria-item');
    for(var n=1;n<items.length;n++)items[n].parentNode.removeChild(items[n]);
    var it=items[0],p=pool[k];if(!it||!p)return;
    it.style.backgroundImage=p.bg;
    (function(it,bg){var m=/url\(["']?([^"')]+)/.exec(bg||'');if(!m||!window.WASLEVE)return;var L=WASLEVE(m[1],960);if(L===m[1])return;it.style.backgroundImage='url("'+L+'")';var t=new Image();t.onerror=function(){it.style.backgroundImage=bg};t.src=L;})(it,p.bg); /* leves */
    var a=it.querySelector('a');if(a)a.setAttribute('href',p.h);
    var t=it.querySelector('.home-galeria-title');if(t)t.textContent=p.t;
  });
})();
