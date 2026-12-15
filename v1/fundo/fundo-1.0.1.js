/* WAS fundo 1.0.1 (15/12/2026; 1.0.0 com seletor mais forte). iPhone (Safari 26): a faixa sob a barra do navegador ("queixo") pega a cor de fundo da pagina.
   Antes era o bege do tema claro e aparecia abaixo do rodape. Agora: html preto e body transparente (queixo preto, igual ao
   rodape e ao cabecalho); a cor do tema vai para uma camada atras do conteudo, do topo ate o inicio do rodape. O elastico continua.
   Desfazer: carregador sem este arquivo (wasrolagemmelhorar 1.0.39). */
(function(){
  if(window.__wasFundo)return;window.__wasFundo=1;
  var d=document,h=d.documentElement,st=d.createElement('style');
  st.textContent='html:not(#x1):not(#x2):not(#x3):not(#x4):not(#x5):not(#x6):not(#x7):not(#x8):not(#x9):not(#x10){background-color:#000!important}html.was-fundo:not(#x1):not(#x2):not(#x3):not(#x4):not(#x5):not(#x6):not(#x7):not(#x8):not(#x9):not(#x10) body:not(#x1){background-color:transparent!important;position:relative}'+
    '#was-fundo-camada{position:absolute;left:0;right:0;top:0;z-index:-1;pointer-events:none;background-color:var(--was-fundo-cor,transparent)}';
  d.head.appendChild(st);
  var cam,ft;
  function cor(){h.classList.remove('was-fundo');var c=getComputedStyle(d.body).backgroundColor;h.classList.add('was-fundo');h.style.setProperty('--was-fundo-cor',c);}
  function alt(){if(!cam)return;ft=ft&&ft.isConnected?ft:d.querySelector('footer.footer-section,footer');var b=ft?Math.max(0,d.body.scrollHeight-ft.offsetTop):0;cam.style.bottom=b+'px';}
  function ini(){if(!d.body)return;if(!cam){cam=d.createElement('div');cam.id='was-fundo-camada';cam.setAttribute('aria-hidden','true');d.body.insertBefore(cam,d.body.firstChild);}cor();alt();}
  if(d.body)ini();else d.addEventListener('DOMContentLoaded',ini);
  window.addEventListener('load',function(){ini();});
  window.addEventListener('resize',alt);
  try{new MutationObserver(function(){cor();}).observe(h,{attributes:true,attributeFilter:['data-tema','data-tema-modo','data-tema-pag']});}catch(e){}
  try{var ro=new ResizeObserver(alt);var w=function(){if(d.body){ro.observe(d.body);}};if(d.body)w();else d.addEventListener('DOMContentLoaded',w);}catch(e){}
})();
