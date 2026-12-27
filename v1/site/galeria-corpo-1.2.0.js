/* WAS galeria-corpo 1.2.0 (27/12/2026) = 1.1.0 + modo SOMA, para galeria que já tem fotos no CMS e ganha fotos novas sem pôr imagem no Webflow. Primeira: /galerias/thistlegorm (18 do CMS + 7 do Worker = 25).
   No bloco: <div class="lpg" data-direitos="soma" data-ficam="18">; em cada figure: data-p = lugar na galeria (1 a 25), data-g = foto grande, data-l = licença, data-f = página da foto. A foto entra no lugar pedido, na mesma marcação do CMS, antes de o modelo montar o mosaico. "Por", "Sobre o fotógrafo" e o aviso de direitos ficam como estão.
   Sem data-direitos="soma", é igual ao 1.1.0 (Leonardo Papini continua no 1.1.0). Nunca editar: fazer versão nova. Desfazer: gravar de volta descricao-rte e fotos-da-galeria. */
/* WAS galeria-corpo 1.1.0 (27/12/2026): galeria no PADRÃO das outras (mosaico no topo, visor do modelo, "Por", "Sobre o fotógrafo"), com as fotos servidas pelo Worker, sem campo de imagem do CMS. Primeira: /galerias/leonardo-papini.
   As fotos estão no campo descricao-rte, em .lpg-fonte (figure com título, legenda, crédito e data-g = foto grande). Este script roda ANTES do DOMContentLoaded, leva cada uma para .gal-fotos-wrapper na mesma marcação do CMS, e o script do modelo monta o mosaico, o visor e a lista de créditos.
   Autor: data-nome, data-perfil, data-retrato, data-sobre, data-licenca e data-direitos do bloco .lpg. Nunca editar: fazer versão nova. Desfazer: voltar o campo descricao-rte da cópia de 27/12. */
(function(){
var d=document,g=d.querySelector('.lpg[data-direitos]'),w=d.querySelector('.gal-fotos-wrapper');if(!g||window.__wasGalCorpo)return;window.__wasGalCorpo=1;
var A=function(k){return g.getAttribute('data-'+k)||''},f=g.querySelector('.lpg-fonte');
function el(t,c,x){var e=d.createElement(t);e.className=c;if(x!=null)e.textContent=x;return e}
if(A('direitos')==='soma'){
 var ls=w&&w.querySelector('.gal-fotos-list');if(!f)return;if(!ls){f.style.display='block';return}
 var certo=ls.children.length===+A('ficam');
 [].slice.call(f.querySelectorAll('figure')).sort(function(x,y){return x.getAttribute('data-p')-y.getAttribute('data-p')}).forEach(function(q){
  var im=q.querySelector('img'),tx=function(s){var e=q.querySelector(s);return e?e.textContent:''},i=el('div','gal-fotos-item w-dyn-item'),c=el('div','gal-fotos-cap'),a=el('a','gal-fotos-credito',q.getAttribute('data-l')),h=d.createElement('img');
  i.setAttribute('role','listitem');i.setAttribute('data-was','worker');im.className='gal-fotos-img';im.setAttribute('data-mosaico',q.getAttribute('data-m')||'');im.loading='eager';i.appendChild(im);
  c.appendChild(el('div','gal-fotos-titulo',tx('strong')));c.appendChild(el('div','gal-fotos-legenda',tx('span')));c.appendChild(el('div','gal-fotos-credito',tx('small')));a.href=q.getAttribute('data-f');a.target='_blank';a.rel='noopener';c.appendChild(a);
  h.setAttribute('data-gx-full','1');h.loading='lazy';h.alt='';h.setAttribute('aria-hidden','true');h.src=q.getAttribute('data-g');c.appendChild(h);i.appendChild(c);
  ls.insertBefore(i,certo?ls.children[q.getAttribute('data-p')-1]||null:null)});
 f.parentNode.removeChild(f);return}
if(w&&f){
 var l=el('div','gal-fotos-list w-dyn-items');l.setAttribute('role','list');
 [].forEach.call(f.querySelectorAll('figure'),function(q){
  var im=q.querySelector('img'),tx=function(s){var e=q.querySelector(s);return e?e.textContent:''},i=el('div','gal-fotos-item w-dyn-item'),c=el('div','gal-fotos-cap'),a=el('a','gal-fotos-credito',A('licenca')),h=d.createElement('img');
  i.setAttribute('role','listitem');im.className='gal-fotos-img';im.setAttribute('data-mosaico',q.getAttribute('data-m')||'');im.loading='eager';i.appendChild(im);
  c.appendChild(el('div','gal-fotos-titulo',tx('strong')));c.appendChild(el('div','gal-fotos-legenda',tx('span')));c.appendChild(el('div','gal-fotos-credito',tx('small')));a.href='#';c.appendChild(a);
  h.setAttribute('data-gx-full','1');h.loading='lazy';h.alt='';h.setAttribute('aria-hidden','true');h.src=q.getAttribute('data-g');c.appendChild(h);i.appendChild(c);l.appendChild(i)});
 w.textContent='';w.appendChild(l);f.parentNode.removeChild(f)}
else if(f)f.style.display='block';
var p=d.querySelector('.cpg-galerias-fotografo-link'),n=p&&p.querySelector('.cpg-galerias-fotografo-nome');
if(n){p.setAttribute('href',A('perfil'));n.classList.remove('w-dyn-bind-empty');n.textContent=A('nome');p.style.display=''}
function caixa(){var b=d.querySelector('.cpg-galerias-sobreoautor-link');if(!b)return false;var r=b.querySelector('.cpg-galerias-sobreoautor-linksobreoautor-img'),s=b.querySelector('.cpg-galerias-sobreoautor-linksobreoautor-parag');if(!r||!s)return false;
 b.setAttribute('href',A('perfil'));r.classList.remove('w-dyn-bind-empty');r.src=A('retrato');r.alt=A('nome');r.style.objectFit='cover';s.classList.remove('w-dyn-bind-empty');s.textContent=A('sobre');var z=b.querySelector('.cpg-galerias-sobreoautor-linksobreoautor-title');if(z)z.style.display='';return true}
caixa();d.addEventListener('DOMContentLoaded',function(){caixa();setTimeout(caixa,1200)});
/* "Créditos e licenças": o aviso certo no lugar do geral */
var t=A('direitos'),k=0;function faz(){var q=d.querySelector('.was-cred>p:not(.was-cred-f)');if(!q)return false;if(q.textContent!==t)q.textContent=t;return true}
var iv=setInterval(function(){if(faz()||++k>80)clearInterval(iv)},150);
})();
