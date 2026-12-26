/* autores-lingua 1.0.0 (26/12/2026): nas páginas em inglês, espanhol e francês, o "e" entre dois autores de livro sai na língua da página: "and", "y" ("e" antes de som de i) e "et". Vale onde o nome vem do CMS: cartões da Biblioteca e das faixas "Para ler" ([data-bib=autor]), página do livro ([data-lv=autor]) e livros da home (.lvh-autor). Só muda quando depois do "e" vem nome e sobrenome, então "Costa e Silva" fica como está. Em português não faz nada. Não pede nenhum dado. É um remendo na tela: o definitivo é o campo autor-es certo em cada língua no CMS; quando estiver, este arquivo não acha nada para trocar e pode sair.
   Guia: ferramentas/perfil-livros-2026-12-26/LEIA-106.md. Desfazer: tirar a linha do script. */
(function(){
var m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),LG=m&&m[1];if(!LG||window.__wasAutLg)return;window.__wasAutLg=1;
var E={en:'and',es:'y',fr:'et'}[LG];
function aut(s){s=String(s==null?'':s);if(!E||s.indexOf(' e ')<0)return s;
 return s.replace(/ e (outros|outras)(?=$|[\s,;.)])/gi,' '+E+' '+{en:'others',es:'otros',fr:'autres'}[LG]).replace(/ e (?=([^,;()\/&]+))/g,function(tudo,resto){
  var d=resto.split(/ (?:e|and|y|et) /)[0].trim(),w=d.split(/\s+/).filter(function(x){return!/^(Neto|Filho|Júnior|Junior|Jr\.?|Sobrinho)$/.test(x)});
  if(w.length<2||!/[A-ZÀ-ÖØ-Þ]/.test(d)||!/^([A-ZÀ-ÖØ-Þ]|(de|da|do|von|van|der|den|di|del|la|le)\s|d['’])/.test(d))return tudo;
  return' '+(LG=='es'&&/^(h?[iíî](?![eé])|y(?![aeiouáéíóú]))/i.test(d)?'e':E)+' '})}
var Q='[data-bib=autor],[data-lv=autor],.lvh-autor',tm;
function vai(){[].forEach.call(document.querySelectorAll(Q),function(e){[].forEach.call(e.childNodes,function(n){if(n.nodeType!==3)return;var v=aut(n.nodeValue);if(v!==n.nodeValue)n.nodeValue=v})})}
function liga(){vai();if(window.MutationObserver)new MutationObserver(function(){clearTimeout(tm);tm=setTimeout(vai,150)}).observe(document.body,{childList:true,subtree:true})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',liga);else liga();
})();
