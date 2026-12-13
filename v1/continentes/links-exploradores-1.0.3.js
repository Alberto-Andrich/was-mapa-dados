/* WAS · reportagem /mundo-was/continentes · 1.0.3 (13/12/2026): 1.0.2 + Heróis Invisíveis (Eratóstenes, Ptolomeu, Pei Xiu, Al-Idrisi, Piri Reis, Waldseemüller, Mercator) e Pizarro, Torres
   Liga ao perfil, na primeira menção dentro do texto (.dw-p), exploradores que ganharam página depois da reportagem:
   Dejnev, Bransfield e Palmer. Só mexe em texto fora de links. Desfazer: tirar a linha do rodapé da página. */
(function(){
var L=[[/Semi[oó]n Dejnev|Semyon Dezhnev|Semi[oó]n Dezhni?ov|Semion Dejnev|S[ée]m[iy]on Dejnev|Dejnev|Dezhnev|Dezhniov/, 'semyon-dezhnev'],
       [/Edward Bransfield/, 'edward-bransfield'], [/Nathaniel Palmer/, 'nathaniel-palmer'], [/Mikha[iï]l L[aá]zarev|Mija[ií]l L[aá]zarev|Lazarev|Lázarev/, 'mikhail-lazarev'],
       [/Erat[oó]stenes|Eratosthenes|[ÉE]ratosth[eè]ne/, 'eratosthenes'], [/Ptolomeu|Ptolemy|Ptolomeo|Ptol[ée]m[ée]e/, 'ptolemy'],
       [/Pei Xiu/, 'pei-xiu'], [/Al-Idrisi|al-Idrisi|Al Idrisi|Idrisi/, 'al-idrisi'], [/Piri Reis/, 'piri-reis'],
       [/Martin Waldseem[üu]ller|Waldseem[üu]ller/, 'martin-waldseemuller'], [/Gerardus Mercator|Gerhard Mercator|Mercator/, 'gerardus-mercator'],
       [/Francisco Pizarro/, 'francisco-pizarro'], [/Lu[ií]s Vaz de Torres|Luis V[aá]ez de Torres/, 'luis-vaz-de-torres']];
function pref(){var m=location.pathname.match(/^\/(en|es|fr)(\/|$)/);return m?'/'+m[1]:'';}
function run(){
  var ps=document.querySelectorAll('.dw-p');
  L.forEach(function(par){
    for(var i=0;i<ps.length;i++){
      var w=document.createTreeWalker(ps[i],NodeFilter.SHOW_TEXT,null),n,feito=false;
      while((n=w.nextNode())){
        if(n.parentNode.closest('a'))continue;
        var m=n.nodeValue.match(par[0]);if(!m)continue;
        var r=n.splitText(m.index);r.splitText(m[0].length);
        var a=document.createElement('a');a.className='dw-link';a.href=pref()+'/explorers/'+par[1];a.textContent=m[0];
        r.parentNode.replaceChild(a,r);feito=true;break;
      }
      if(feito)break;
    }
  });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
