/* WAS explorador-foto 1.0.0 (24/12/2026): foto do Worker nos cartões de Grandes exploradores sem foto no CMS do Webflow.
   Lê data-foto no link do cartão (campo de texto foto-de-compartilhamento-worker). Não toca em cartão que já tem foto.
   Usa a cópia de 800 px; se faltar, a de 1600; se faltar também, o cartão fica sem foto.
   Página: modelo Destinos, lista "Exploradores que passaram por aqui". Nunca editar: fazer versão nova. Desfazer: tirar o script da página. */
(function(){
function poe(a){
 var u=a.getAttribute('data-foto'),im=a.querySelector('img.dw-card-img');
 if(!im||(im.getAttribute('src')&&!im.classList.contains('w-dyn-bind-empty')))return;
 var h=a.querySelector('.dw-card-h');
 if(!im.getAttribute('alt'))im.alt=h?h.textContent.trim():'';
 im.removeAttribute('srcset');im.loading='lazy';
 im.onerror=function(){if(im.getAttribute('src')!==u){im.src=u;return}im.onerror=null;im.removeAttribute('src');im.classList.add('w-dyn-bind-empty')};
 im.classList.remove('w-dyn-bind-empty');im.src=u.replace(/-1600\.webp(?=$|\?)/,'-800.webp');
}
function go(){[].forEach.call(document.querySelectorAll('#exploradores-que-passaram-por-aqui a[data-foto^="https://"]'),poe)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);
go();
})();
