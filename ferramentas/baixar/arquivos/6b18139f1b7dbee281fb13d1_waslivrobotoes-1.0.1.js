/* waslivrobotoes 1.0.0 - WAS 07/12/2026 (itens 160, 162, 163)
   Pagina de livro: "Voltar" so quando o leitor veio da Literatura, senao "Ver a Biblioteca";
   "Conheca o explorador / a exploradora / os exploradores" conforme o perfil; textos FR.
   Perfis com bloco Para ler: botao "Ver a Biblioteca da WAS" (08/12: Literatura recomendada virou Biblioteca). */
(function(){
var p=location.pathname,m=p.match(/^\/(en|es|fr)(\/|$)/),L=m?m[1]:'pt',pre=m?'/'+L:'';
var LIT=pre+'/conteudo/literatura-recomendada';
var F=' amelia-earhart ella-maillart florence-dixie gertrude-bell isabelle-eberhardt jane-goodall junko-tabei mary-kingsley sylvia-earle valentina-tereshkova wanda-rutkiewicz ';
var P=' harper-and-stuck hillary-and-tenzing lewis-and-clark villas-boas-brothers oleg-and-sophie-belly ';
var N=' ',A='’';
var T={
pt:{lit:'Biblioteca',an:'Análise',mais:'Saiba mais',rep:'Leia a reportagem',m:'Conheça o explorador',f:'Conheça a exploradora',p:'Conheça os exploradores',volta:'Voltar à Biblioteca',ver:'Ver a Biblioteca',perfil:'Ver a Biblioteca da WAS'},
en:{lit:'Library',an:'Review',mais:'Learn more',rep:'Read the story',m:'Meet the explorer',f:'Meet the explorer',p:'Meet the explorers',volta:'Back to the Library',ver:'See the Library',perfil:'See the WAS Library'},
es:{lit:'Biblioteca',an:'Análisis',mais:'Más información',rep:'Lee el reportaje',m:'Conoce al explorador',f:'Conoce a la exploradora',p:'Conoce a los exploradores',volta:'Volver a la Biblioteca',ver:'Ver la Biblioteca',perfil:'Ver la Biblioteca de la WAS'},
fr:{lit:'Bibliothèque',an:'Analyse',mais:'En savoir plus',rep:'Lire le reportage',m:'Découvrez l'+A+'explorateur',f:'Découvrez l'+A+'exploratrice',p:'Découvrez les explorateurs',volta:'Retour à la Bibliothèque',ver:'Voir la Bibliothèque',perfil:'Voir la Bibliothèque de la WAS'}}[L];
function veioDaLit(){try{var r=document.referrer;if(!r)return false;var u=new URL(r);return u.host===location.host&&/^\/((en|es|fr)\/)?conteudo\/literatura-recomendada\/?$/.test(u.pathname);}catch(e){return false;}}
function livro(R){
 function q(s){return R.querySelector('[data-lv="'+s+'"]');}
 var vt=q('voltar-topo'),vb=q('voltar'),ha=q('h-analise'),mm=q('mais');
 if(vt){vt.textContent=T.lit;vt.setAttribute('href',LIT);}
 if(ha)ha.textContent=T.an;
 if(vb){vb.setAttribute('href',LIT);
  if(veioDaLit()){vb.textContent=T.volta;
   if(!vb.getAttribute('data-wlb')){vb.setAttribute('data-wlb','1');vb.addEventListener('click',function(e){if(history.length>1){e.preventDefault();history.back();}});}}
  else vb.textContent=T.ver;}
 if(mm){var h=(mm.getAttribute('data-href')||'').trim();
  if(h){var s=(h.match(/\/explorers\/([a-z0-9-]+)/)||[])[1];
   mm.textContent=s?(P.indexOf(' '+s+' ')>=0?T.p:F.indexOf(' '+s+' ')>=0?T.f:T.m):/\/mundo-was\//.test(h)?T.rep:T.mais;
   if(h.charAt(0)==='/'&&pre&&h.indexOf(pre+'/')!==0)h=pre+h;mm.setAttribute('href',h);}}
}
function perfil(s){
 if(s.querySelector('[data-wlb-perfil]')||!s.querySelector('.dw-card-link'))return;
 var w=s.querySelector('.dw-wrap')||s;
 var d=document.createElement('div');d.setAttribute('data-wlb-perfil','1');
 d.style.cssText='display:flex;justify-content:center;margin-top:32px';
 var a=document.createElement('a');a.className='dw-btn';a.href=LIT;a.textContent=T.perfil;
 d.appendChild(a);w.appendChild(d);
}
function run(){
 var R=document.querySelector('[data-lv="pagina"]');if(R)livro(R);
 var s=document.querySelector('#para-ler[data-xc="livros"]');if(s&&s.style.display!=='none')perfil(s);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
window.addEventListener('load',run);
})();
