/* WAS site-footer (scripts) 1.0.0 (21/12/2026, chat 70): código que ficava escrito no footer do site (Site settings > Custom code), agora num arquivo do Worker para cada página ficar mais leve (tráfego do Webflow). Conteúdo igual, na mesma ordem. Versões novas: nunca editar este arquivo; fazer 1.0.1. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/site-footer-antes.html.
 * Histórico (comentários que estavam no código):
 * 20/12 23h05 (Alberto 23h02): menu 3.37 = no menu do celular o texto de apoio desce para baixo do nome, alinhado à esquerda. Desfazer: voltar para menu-3.36.js.
 * 20/12 21h47 (Alberto 21h42): menu 3.36 = Plantão WAS em Serviços. Desfazer: voltar para menu-3.35.js (backup-webflow/menu-plantao-2026-12-20).
 * WAS 20/12/2026 19h10 (Alberto 17h54): animação do morcego e da mariposa (.was-eco, reportagem dos morcegos) com fundo de noite também no tema claro, e rótulos nas cores do tema escuro. 18h50 (Alberto 17h32 e 17h52): tema claro. (1) Controles do mini mapa (.wmm: + − globo centralizar e Globo/Plano) ficavam com ícones e texto escuros sobre fundo escuro. (2) Busca: o miolo do cabeçalho tinha um bege diferente da faixa larga (sombra rgb 239,236,229). Desfazer: apagar este bloco.
 * WAS 20/12/2026 19h10: aplicar 1.0.5 (imagens de fundo; zoom recorta a própria foto; desfazer: voltar para 1.0.3). 18h35: 1.0.3 (pastas antigas e novas valem igual). 18h05: 1.0.1. 17h55: enquadramentos da ferramenta Reenquadrar aplicados em todo o site (v1/reenquadrar/aplicar-*.js lê regras.json). Desfazer: apagar estas 2 linhas.
 * WAS menu v3.35 (20/12/2026 12h46: Alerta em /alerts e Burocracia em /travel-requirements; desfazer: voltar para menu-3.34.js).
 * WAS menu v3.34 (20/12/2026 12h05: pastas em inglês; desfazer: voltar para menu-3.33.js).
 * WAS menu v3.33 (20/12/2026 00h00: item Burocracia de viagem no menu Serviços; desfazer: voltar para menu-3.32.js). Antes: v3.32 (18/12/2026 16h05: itens dos painéis com tarja vermelha que abre do centro para cima e para baixo, no lugar da lateral fixa; desfazer = site-footer-antes-3.32.html em backup-webflow/menu-3.32-2026-12-18; 3.31 de 08h55: menu grande com o efeito A do Alberto, linha vermelha fina que cresce do centro, sem caixa; 3.30 de 08h05: rótulos ES/FR de Jornais e revistas; 3.29 de 06h45: telas < 420 px: botão do Mapa da aventura à direita; 3.28: Acervo › Jornais e revistas; 3.27: menu no Worker, v1/menu)
 * fim menu v2
 */
try{
/* WAS idiomas 26/11 (+ /fr em 30/11): em /en, /es e /fr, links internos fixos (href="/...") vao para a mesma pagina no idioma atual */
(function(){var m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/);if(!m)return;var P='/'+m[1];
function fix(){document.querySelectorAll('a[href^="/"]').forEach(function(a){var h=a.getAttribute('href');if(/^\/\//.test(h)||/^\/(en|es|fr)(\/|$|[?#])/.test(h)||a.hasAttribute('hreflang'))return;a.setAttribute('href',P+(h==='/'?'':h))})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fix);else fix();window.addEventListener('load',fix)})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
/* WAS 26/11: fecha o menu na hora (a animacao antiga segurava ~2 s) */
(function(){
  function aberto(m){var s=getComputedStyle(m);return s.display!=='none'&&parseFloat(s.opacity)>0.5;}
  document.addEventListener('click',function(e){
    var m=document.querySelector('.menu-masterdiv');if(!m||!e.target.closest)return;
    var t=e.target.closest('.menu-menutrigger');
    if(t){
      if(m.classList.contains('was-menu-fechado')){m.classList.remove('was-menu-fechado');return;}
      if(aberto(m)){setTimeout(function(){m.classList.add('was-menu-fechado');},60);}
      return;
    }
    if(e.target.closest('.menu-masterdiv a')&&aberto(m)){m.classList.add('was-menu-fechado');}
  },true);
})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
//populates url for lightbox
var scriptLightBox = document.getElementsByClassName("w-json");
var urlValue = document.querySelectorAll("img.lightbox_thumbnail_image");
for(j=0;j<urlValue.length;j++) {
  var jsonParse = JSON.parse(scriptLightBox[j].text);
  var url = urlValue[j].style.backgroundImage;
  actualUrl=url.replace('url(','').replace(')','').split("\"").join("");
  var obj=jsonParse.items[0];
  obj.url=actualUrl;
  scriptLightBox[j].text=JSON.stringify(jsonParse);
}
}catch(e){if(window.console)console.error("WAS site",e)}
