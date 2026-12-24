/* WAS livros-foto 1.0.0 (24/12/2026): foto do Worker nos cards de livro sem foto no CMS do Webflow.
   Lê data-foto no link do card (campo de texto foto-de-compartilhamento-worker) e, nos perfis, data-foto-cred (crédito).
   Não toca em card que já tem mosaico (.was-mos) ou foto. Usa a cópia de 800 px; se faltar, a de 1600; se faltar também, o card volta a ficar sem foto.
   Páginas: Biblioteca e modelo Grandes exploradores. Nunca editar: fazer versão nova. Desfazer: tirar o script das duas páginas. */
(function(){
function poe(a){
 var u=a.getAttribute('data-foto'),im=a.querySelector('img.dw-card-img'),nova=!im,bib=a.classList.contains('bib-sem-foto')||!nova;
 if(a.querySelector('.was-mos'))return;
 if(im&&im.getAttribute('src')&&!im.classList.contains('w-dyn-bind-empty'))return;
 if(nova){var h=a.querySelector('h3,.dw-card-h');im=document.createElement('img');im.className='dw-card-img';im.alt=h?h.textContent.trim():''}
 im.loading='lazy';
 im.onerror=function(){if(im.getAttribute('src')!==u){im.src=u;return}im.onerror=null;im.classList.add('w-dyn-bind-empty');im.removeAttribute('src');if(nova)im.parentNode.removeChild(im);if(bib)a.classList.add('bib-sem-foto')};
 im.src=u.replace(/-1600\.webp(?=$|\?)/,'-800.webp');
 im.classList.remove('w-dyn-bind-empty');a.classList.remove('bib-sem-foto');
 if(nova)a.insertBefore(im,a.firstChild);
 var c=a.getAttribute('data-foto-cred');
 if(c&&!a.querySelector('[data-bib=cred],.was-mos-cred')){var k=document.createElement('div');k.className='was-mos-cred';k.textContent=c;var z=a.querySelector('.dw-card-more');if(z)a.insertBefore(k,z);else a.appendChild(k)}
}
function go(){[].forEach.call(document.querySelectorAll('a[data-livro][data-foto^="https://"]'),poe)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);
go();
})();
