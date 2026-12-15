/* WAS trocas de texto 1.0.0 (15/12/2026): troca frases do corpo no navegador, sem regravar o corpo no CMS.
   T[slug][idioma] = lista de [texto antigo, texto novo] (só em h2/h3/p do corpo). Desfazer: tirar a linha do rodapé.
   Nordeste da Groenlândia: "Dois mapas" -> "O mapa da WAS" (regra: um mapa da WAS por página). */
(function(){
var T={
 'northeast-greenland-national-park':{
  pt:[['Mapas da WAS','Mapa da WAS'],['Dois mapas feitos pela WAS: o parque inteiro,','O mapa da WAS mostra o parque inteiro,'],['e a região dos fiordes do sul,','e, nas vistas, a região dos fiordes do sul,']],
  en:[['WAS maps','WAS map'],['Two maps made by WAS: the whole park,','The WAS map shows the whole park,'],['and the southern fjord region,','and, in its views, the southern fjord region,']],
  es:[['Mapas de la WAS','Mapa de la WAS'],['Dos mapas hechos por la WAS: el parque entero,','El mapa de la WAS muestra el parque entero,'],['y la región de los fiordos del sur,','y, en sus vistas, la región de los fiordos del sur,']],
  fr:[['Cartes de la WAS','Carte de la WAS'],['Deux cartes réalisées par la WAS : le parc entier,','La carte de la WAS montre le parc entier,'],['et la région des fjords du sud,','et, dans ses vues, la région des fjords du sud,']]}
};
var p=location.pathname.replace(/\/+$/,''),s=p.split('/').pop(),L=(p.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt',R=T[s]&&T[s][L];if(!R)return;
function go(){[].forEach.call(document.querySelectorAll('.dw-h2,.dw-h3,.dw-p,.ds-h2,.ds-p,h2,p'),function(e){if(e.children.length)return;var t=e.textContent,n=t;R.forEach(function(r){n=n.split(r[0]).join(r[1])});if(n!==t)e.textContent=n})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
