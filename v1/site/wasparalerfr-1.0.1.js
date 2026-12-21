/* wasparalerfr 1.0.1 (07/12/2026): rotulos e links FR dos blocos Para ler / Lugares nos perfis (so em /fr/) */
(function(){if(!/^\/fr(\/|$)/.test(location.pathname))return;
var M={'Para ler':'À lire','Conheça o explorador':'Découvrez l’explorateur','Conheça a exploradora':'Découvrez l’exploratrice','Leia a reportagem':'Lisez le reportage','Conheça o autor':'Découvrez l’auteur','Ver na biblioteca':'Voir dans la bibliothèque','Saiba mais':'En savoir plus','Sobre o livro':'À propos du livre','Lugares por onde passou':'Lieux parcourus','Conhecer o lugar':'Découvrir le lieu'};
function fx(){document.querySelectorAll('[data-xc]').forEach(function(s){
s.querySelectorAll('h2,div,span,a,p').forEach(function(e){if(e.children.length)return;var t=e.textContent.trim();if(M[t])e.textContent=M[t]});
s.querySelectorAll('a[href^="/"]').forEach(function(a){var h=a.getAttribute('href');if(!/^\/(fr|en|es)(\/|$)/.test(h))a.setAttribute('href','/fr'+h)})})}
function go(){fx();setTimeout(fx,1200);setTimeout(fx,3500)}
if(document.readyState!='loading')go();else document.addEventListener('DOMContentLoaded',go)})();