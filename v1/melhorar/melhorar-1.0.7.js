/* melhorar-1.0.7 (26/12/2026): = 1.0.6 com "conferimos por amostragem", 4 línguas (decisão do Alberto, 21h59). Desfazer: 1.0.6. */
/* melhorar-1.0.6 (26/12/2026): = 1.0.5 + o aviso de IA sai das páginas em que ele era falso ou não tem prova. Três textos novos (relato de autor, galeria assinada, neutro) nas 4 línguas; nas outras páginas nada muda. Lista e provas: ferramentas/consertos-2026-12-26-tarde2/LEIA.md. Desfazer: 1.0.5. */
/* melhorar-1.0.5 (23/12/2026, chat 73, decisão do Alberto 13h12): = 1.0.4 + texto exato: IA com fontes citadas e revisão do Conselho por amostragem. Desfazer: 1.0.4. */
/* melhorar 1.0.4 (17/12 11h11, pedido do Alberto 11h08): "correção" vira "colaboração" no botão e no convite, que agora também chama quem tem algo a acrescentar (EN contribution, ES colaboración, FR contribution). Base 1.0.3. Desfazer: loader de volta para melhorar-1.0.3.js. */
/* melhorar 1.0.3 (13/12 20h): texto 2 palavras mais curto (3 linhas) e sem as "orelhas" de fundo na secao no tema claro. Base 1.0.2. */
/* WAS · "Ajude a melhorar este conteúdo" 1.0.2 (13/12/2026; 1.0.2 = novo texto do convite nas 4 línguas, pedido do Alberto 18h31; 1.0.1 = 10/12/2026, pedido do Alberto; 1.0.1 = sem a linha divisória entre o convite e o Compartilhe)
   No fim das páginas de conteúdo, um convite para mandar uma correção. O botão abre, por cima da página,
   o formulário da página Reporte um erro (/contato/reportar-erro), já com o endereço da página preenchido
   e, se a pessoa tiver selecionado um trecho do texto, com esse trecho na mensagem.
   O envio é o do próprio formulário do Webflow (mesmo destino de e-mail e mesma proteção contra spam).
   Idiomas: pt, en, es, fr. */
(function(){
'use strict';
if(window.__wasMelhorar)return;window.__wasMelhorar=1;
var M=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=M?M[1]:'pt',PF=L==='pt'?'':'/'+L;
var P=location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'')||'/';
/* onde aparece: páginas de conteúdo; fora dos formulários, do mapa em tela cheia, dos roteiros e da busca */
if(/^\/(contato|membros|search|checkout|order-confirmation|paypal-checkout|404|401)(\/|$)/.test(P))return;
if(/^\/mundo-was\/(mapa-da-aventura|roteiros)$/.test(P)||P==='/')return;
var T={
 pt:{t:'Ajude a melhorar este conteúdo',p:'Este conteúdo é redigido com inteligência artificial, a partir de fontes citadas, e nós conferimos por amostragem. Algo pode escapar. Viu um erro, um dado desatualizado ou tem algo a acrescentar? Envie sua colaboração: ajuda a manter o acervo da World Adventure Society mais preciso.',b:'Enviar uma colaboração',f:'Fechar',s:'O endereço desta página já vai junto com a mensagem.',tr:'Trecho selecionado',car:'Carregando o formulário…',erro:'Não foi possível abrir o formulário aqui.',abrir:'Abrir a página Reporte um erro'},
 en:{t:'Help improve this content',p:'This content is written with artificial intelligence from cited sources, and we check a sample of the pages. Mistakes can slip through. Spotted an error or outdated information, or have something to add? Send us a contribution: it helps keep the World Adventure Society archive accurate.',b:'Send a contribution',f:'Close',s:'The address of this page is sent along with your message.',tr:'Selected text',car:'Loading the form…',erro:'The form could not be opened here.',abrir:'Open the Report an error page'},
 es:{t:'Ayuda a mejorar este contenido',p:'Este contenido se redacta con inteligencia artificial, a partir de fuentes citadas, y revisamos una muestra de las páginas. Algo puede escaparse. ¿Viste un error o un dato desactualizado, o tienes algo que añadir? Envíanos tu colaboración: ayuda a mantener más preciso el acervo de la World Adventure Society.',b:'Enviar una colaboración',f:'Cerrar',s:'La dirección de esta página se envía junto con el mensaje.',tr:'Texto seleccionado',car:'Cargando el formulario…',erro:'No fue posible abrir el formulario aquí.',abrir:'Abrir la página Reporta un error'},
 fr:{t:'Aidez à améliorer ce contenu',p:'Ce contenu est rédigé avec l’intelligence artificielle, à partir de sources citées, et nous relisons un échantillon des pages. Une erreur peut nous échapper. Vous avez repéré une erreur ou une information obsolète, ou vous avez quelque chose à ajouter ? Envoyez-nous votre contribution : elle aide à garder plus précises les archives de la World Adventure Society.',b:'Envoyer une contribution',f:'Fermer',s:'L’adresse de cette page est envoyée avec votre message.',tr:'Passage sélectionné',car:'Chargement du formulaire…',erro:'Impossible d’ouvrir le formulaire ici.',abrir:'Ouvrir la page Signaler une erreur'}
}[L];
/* 1.0.6: que texto vai em cada página. Página que não está aqui continua com o aviso de IA. */
var N={pt:'Viu um erro, um dado desatualizado ou tem algo a acrescentar? Envie sua colaboração: ajuda a manter o acervo da World Adventure Society mais preciso.',
 en:'Spotted an error or outdated information, or have something to add? Send us a contribution: it helps keep the World Adventure Society archive accurate.',
 es:'¿Viste un error o un dato desactualizado, o tienes algo que añadir? Envíanos tu colaboración: ayuda a mantener más preciso el acervo de la World Adventure Society.',
 fr:'Vous avez repéré une erreur ou une information obsolète, ou vous avez quelque chose à ajouter ? Envoyez-nous votre contribution : elle aide à garder plus précises les archives de la World Adventure Society.'}[L];
var H=[
 /* cada história: o mesmo texto que uma-foto/historia já põe nesta caixa */
 [/^\/historias\/[^\/]+$/,{pt:'Relato do autor, revisado com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'Written by the author, edited and translated with the help of artificial intelligence. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'Relato del autor, revisado y traducido con apoyo de inteligencia artificial. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Récit de l’auteur, relu et traduit avec l’aide de l’intelligence artificielle. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 [/^\/world\/one-photo-one-story$/,{pt:'Relatos e fotos são dos autores. Os textos foram revisados com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'The stories and photos are the authors’ own. The texts were edited and translated with the help of artificial intelligence. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'Los relatos y las fotos son de los autores. Los textos se revisaron y tradujeron con apoyo de inteligencia artificial. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Les récits et les photos sont des auteurs. Les textes ont été relus et traduits avec l’aide de l’intelligence artificielle. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 /* galerias com texto em primeira pessoa, assinado pelo fotógrafo */
 [/^\/galerias\/(salar-de-uyuni|campanha-adventure-sports-fair-2013|monte-aconcagua-aereo|jalapao|arthur-simoes-pedal-pelo-mundo|arthur-simoes-pedal-pelo-mundo-ii|roy-rudnick-e-michelle-weiss-russia|roy-rudnick-e-michelle-weiss-afeganistao|roy-rudnick-e-michelle-weiss-manguistau)$/,{pt:'Texto e fotos são de quem assina a galeria. O texto foi revisado com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'The original text and the photos are by the photographers credited in this gallery. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'El texto original y las fotos son de quienes firman la galería. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Le texte original et les photos sont des photographes crédités dans cette galerie. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 /* sem prova de quem escreveu: convite neutro, sem falar de IA nem de autoria */
 [/^\/galerias\/(alberto-andrich-a-beleza-oculta-da-natureza|alberto-andrich-santorini|alexandre-socci-caiaques-no-artico|alexandre-socci-svalbard|mike-oshea-explorador-polar|ruver-bandeira-abismo-anhumas|valter-patrial|valter-patrial-onca-pintada|valter-patrial-patagonia)$/,0],
 [/^\/(autores|historico-de-atividades|waslives|staff|parceiros-institucionais|paises|expedicoes|departamentos|especialidades-do-staff|conteudo-geral|videos|galerias-de-videos)(\/|$)/,0],
 [/^\/about\/(activity-history|meet-the-was|presidents-message|what-we-do|where-we-are|who-we-are)$/,0],
 [/^\/(world\/explorers-and-adventurers|content\/photo-galleries|downloads\/was-logo|indicacoes-de-literatura\/(mundo-por-terra|o-mundo-ao-lado)|aventureiros-e-exploradores\/(silvio-martins|fernando-barros))$/,0]
];
/* a ponte do tema mostra o endereço antigo em português enquanto a página carrega (/mundo-was/..., /sobre-a-was/...): aqui vale o endereço de verdade */
var Q=(window.__wasPonte&&window.__wasPonte.novo||location.pathname).replace(/^\/(en|es|fr)(?=\/|$)/,'').replace(/\/$/,'');
for(var hi=0;hi<H.length;hi++)if(H[hi][0].test(Q)){T.p=H[hi][1]?H[hi][1][L]:N;break}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var st=document.createElement('style');st.textContent=
'.wm-melhorar{box-sizing:border-box;max-width:1100px;margin:48px auto 8px;padding:0 24px}'+
'.wm-melhorar .in{display:flex;align-items:center;gap:18px;flex-wrap:wrap;border:1px solid #262d37;border-left:3px solid #b90000;background:#11161d;padding:18px 20px}'+
'.wm-melhorar .ic{flex:none;width:44px;height:44px;background:#b90000;display:flex;align-items:center;justify-content:center}'+
'.wm-melhorar .ic svg{width:24px;height:24px;stroke:#fff;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}'+
'.wm-melhorar .tx{flex:1 1 320px;min-width:0}'+
'.wm-melhorar h2{margin:0 0 4px;font:700 18px/1.3 Montserrat,system-ui,sans-serif;color:#fff;letter-spacing:0;text-transform:none}'+
'.wm-melhorar p{margin:0;font:400 15px/1.5 Lato,system-ui,sans-serif;color:#b8c0c8}'+
'.wm-melhorar button{all:unset;box-sizing:border-box;min-height:44px;padding:0 18px;border:1.5px solid #b90000;border-radius:5px;font:600 15px/41px Montserrat,system-ui,sans-serif;color:#fff;cursor:pointer;white-space:nowrap;transition:background-color .15s}'+
'.wm-melhorar button:hover{background:#b90000}.wm-melhorar button:focus-visible{outline:2px solid #fff;outline-offset:2px}'+
'@media (max-width:600px){.wm-melhorar{padding:0 16px;margin-top:36px}.wm-melhorar button{width:100%;text-align:center}}'+
'.wm-modal{position:fixed;inset:0;z-index:2147482500;background:rgba(3,6,10,.78);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);display:flex;align-items:center;justify-content:center;padding:16px}'+
'.wm-modal .cx{position:relative;width:min(720px,100%);height:min(820px,calc(100dvh - 32px));display:flex;flex-direction:column;background:#0b0f14;border:1px solid rgba(255,255,255,.14);border-radius:14px;box-shadow:0 30px 80px rgba(0,0,0,.6);overflow:hidden}'+
'.wm-modal .cab{flex:none;padding:18px 60px 14px 22px;border-bottom:1px solid #262d37}'+
'.wm-modal .cab h2{margin:0;font:800 clamp(18px,2.2vw,22px)/1.25 Montserrat,system-ui,sans-serif;color:#fff}'+
'.wm-modal .cab p{margin:4px 0 0;font:400 14px/1.45 Lato,system-ui,sans-serif;color:#9aa3ad}'+
'.wm-modal iframe{flex:1 1 auto;width:100%;border:0;background:#0b0f14}'+
'.wm-modal .car{position:absolute;left:0;right:0;top:50%;text-align:center;color:#9aa3ad;font:400 15px Lato,system-ui,sans-serif}'+
'.wm-modal .car a{color:#64aaff}'+
'.wm-modal .x{all:unset;position:absolute;top:12px;right:12px;width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#fff;font-size:24px;line-height:1;background:rgba(255,255,255,.06)}'+
'.wm-modal .x:hover{background:rgba(255,255,255,.16)}.wm-modal .x:focus-visible{outline:2px solid #fff;outline-offset:2px}'+
'@media (max-width:600px){.wm-modal{padding:0}.wm-modal .cx{height:100dvh;border-radius:0}}'+
'.wm-melhorar+.wl-shb{border-top:0!important;padding-top:28px!important}'+
'@media print{.wm-melhorar,.wm-modal{display:none!important}}';
document.head.appendChild(st);

var ICO='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/></svg>';
function trecho(){try{var s=window.getSelection();if(!s||s.isCollapsed)return '';var t=String(s).replace(/\s+/g,' ').trim();
  var n=s.anchorNode&&(s.anchorNode.nodeType===1?s.anchorNode:s.anchorNode.parentElement);if(n&&n.closest&&n.closest('.wn,.wm-melhorar,footer,header'))return '';
  return t.length>400?t.slice(0,400)+'…':t}catch(e){return ''}}
var sel='';document.addEventListener('selectionchange',function(){var t=trecho();if(t)sel=t});

function abrir(){
  var tx=sel||trecho();
  var pag=location.pathname+location.hash;
  var url=PF+'/contato/reportar-erro?pagina='+encodeURIComponent(pag);
  var foco=document.activeElement;
  var m=document.createElement('div');m.className='wm-modal';
  m.innerHTML='<div class="cx" role="dialog" aria-modal="true" aria-labelledby="wm-h"><button type="button" class="x" aria-label="'+esc(T.f)+'">×</button>'+
    '<div class="cab"><h2 id="wm-h">'+esc(T.t)+'</h2><p>'+esc(T.s)+'</p></div><div class="car">'+esc(T.car)+'</div><iframe title="'+esc(T.t)+'" src="'+esc(url)+'"></iframe></div>';
  document.body.appendChild(m);document.documentElement.style.overflow='hidden';
  var fr=m.querySelector('iframe'),car=m.querySelector('.car');
  function fechar(){document.removeEventListener('keydown',tk,true);m.remove();document.documentElement.style.overflow='';if(foco&&foco.focus)foco.focus({preventScroll:true})}
  function tk(e){if(e.key==='Escape'){e.preventDefault();fechar()}}
  document.addEventListener('keydown',tk,true);
  m.querySelector('.x').onclick=fechar;m.addEventListener('click',function(e){if(e.target===m)fechar()});
  setTimeout(function(){m.querySelector('.x').focus()},50);
  var tent=0;
  fr.addEventListener('load',function(){
    var d;try{d=fr.contentDocument}catch(e){}
    if(!d||!d.body){car.innerHTML=esc(T.erro)+'<br><a href="'+esc(url)+'">'+esc(T.abrir)+'</a>';return}
    (function arruma(){
      var f=d.getElementById('wf-form-Contato-do-Site');
      if(!f||!f.getAttribute('data-re')){if(++tent<40)return setTimeout(arruma,100);car.innerHTML=esc(T.erro)+'<br><a href="'+esc(url)+'">'+esc(T.abrir)+'</a>';return}
      // mostra só o formulário: esconde menu, cabeçalho, rodapé e o resto da página
      var bloco=f.closest('.w-form')||f;var css=d.createElement('style');
      css.textContent='html,body{background:#0b0f14!important;overflow-x:hidden}[data-wm-esc]{display:none!important}.wn,.wn-bar,.wn-mega,.wn-dr,.wrt-ajuda,.wl-shb{display:none!important}'+
        '[data-wm-cam]{margin:0!important;padding-top:0!important;padding-bottom:0!important;min-height:0!important;border:0!important;max-width:none!important}'+
        '[data-wm-blo]{padding:18px 22px 28px!important;margin:0!important;max-width:none!important;width:auto!important}';
      d.head.appendChild(css);
      var el=bloco;while(el&&el!==d.body){var pai=el.parentElement;if(!pai)break;[].forEach.call(pai.children,function(c){if(c!==el&&!/^(SCRIPT|STYLE|LINK)$/.test(c.tagName))c.setAttribute('data-wm-esc','')});if(pai!==d.body)pai.setAttribute('data-wm-cam','');el=pai}
      bloco.setAttribute('data-wm-blo','');
      // fora do formulário, a área do reCAPTCHA (se estiver fora) continua visível porque fica dentro do bloco
      if(tx){var ms=d.getElementById('Mensagem');if(ms&&!ms.value)ms.value=T.tr+' — "'+tx+'"\n\n'}
      d.documentElement.scrollTop=0;car.remove();
      // depois de enviar, rola para a mensagem de agradecimento
      var ok=bloco.querySelector('.w-form-done');if(ok&&window.MutationObserver){new MutationObserver(function(){if(ok.offsetParent){ok.scrollIntoView({block:'center'})}}).observe(ok,{attributes:true,attributeFilter:['style','class']})}
    })();
  });
}

function inserir(){
  if(document.querySelector('.wm-melhorar'))return true;
  var fim=document.querySelector('.wl-shb.wl-shp-f');
  var alvo=fim||document.querySelector('footer.footer-section');if(!alvo||!alvo.parentNode)return false;
  var s=document.createElement('section');s.className='wm-melhorar';s.setAttribute('aria-labelledby','wm-mh');
  s.innerHTML='<div class="in"><div class="ic">'+ICO+'</div><div class="tx"><h2 id="wm-mh">'+esc(T.t)+'</h2><p>'+esc(T.p)+'</p></div><button type="button">'+esc(T.b)+'</button></div>';
  s.querySelector('button').addEventListener('mousedown',function(){var t=trecho();if(t)sel=t});
  s.querySelector('button').addEventListener('click',abrir);
  alvo.parentNode.insertBefore(s,alvo);return !!fim;
}
function iniciar(){
  // o bloco de compartilhar do fim é criado por outro script; espera até 3 s por ele
  var k=0;(function vez(){if(document.querySelector('.wl-shb.wl-shp-f')||++k>20){inserir();return}setTimeout(vez,150)})();
  // se o bloco de compartilhar aparecer depois, o convite vai para logo antes dele
  setTimeout(function(){var w=document.querySelector('.wm-melhorar'),f=document.querySelector('.wl-shb.wl-shp-f');if(w&&f&&w.nextElementSibling!==f)f.parentNode.insertBefore(w,f)},6000);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();

;(function(){var st=document.createElement('style');st.id='wm-melhorar-103';st.textContent='html[data-tema="claro"]:not(#w1):not(#w2):not(#w3):not(#w4) .wm-melhorar{background-color:transparent!important;box-shadow:none!important}';(document.head||document.documentElement).appendChild(st)})();
