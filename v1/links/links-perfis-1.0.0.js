/* WAS · links-perfis 1.0.0 (13/12/2026): links e correções de texto em perfis e destinos, feitos no navegador
   (sem regravar o corpo do CMS). Carregado no rodapé dos templates Grandes exploradores e Destinos.
   - auguste-piccard: "Jacques Piccard" e "Don Walsh" viram links + botão "conheça Jacques" (EN/ES/FR; o PT já tem no CMS)
   - fabian-von-bellingshausen: link para Lazarev
   - vasco-nunez-de-balboa, francisco-de-orellana: link para Pizarro
   - destino torres-strait: link para Luís Vaz de Torres
   - sacadura-cabral: legenda, alt e crédito da foto = busto de bronze (EN/ES/FR)
   Só mexe em texto fora de links, na 1ª menção. Desfazer: tirar a linha do rodapé dos templates. */
(function(){
var m=location.pathname.match(/^\/(en|es|fr)(?=\/)/),L=m?m[1]:'pt',P=m?'/'+m[1]:'';
var slug=location.pathname.replace(/\/$/,'').split('/').pop();
var LINKS={
 'auguste-piccard':[[/Jacques Piccard/,'jacques-piccard'],[/Don Walsh/,'don-walsh']],
 'fabian-von-bellingshausen':[[/Mikha[iï]l L[aá]zarev|Mija[ií]l L[aá]zarev|L[aá]zarev/,'mikhail-lazarev']],
 'vasco-nunez-de-balboa':[[/Francisco Pizarro|Pizarro/,'francisco-pizarro']],
 'francisco-de-orellana':[[/Francisco Pizarro|Gonzalo Pizarro|Pizarro/,'francisco-pizarro']],
 'torres-strait':[[/Lu[ií]s Vaz de Torres|Luis V[aá]ez de Torres|Vaz de Torres/,'luis-vaz-de-torres']]
};
var BTN={'auguste-piccard':{en:'Meet Jacques Piccard, his son',es:'Conoce a Jacques Piccard, su hijo',fr:'Découvrez Jacques Piccard, son fils',href:'jacques-piccard'}};
var REP={'sacadura-cabral':{"en": [["Old portrait of Sacadura Cabral in naval uniform, with a moustache", "Bronze bust of Sacadura Cabral at the Navy Museum in Lisbon"], ["Sacadura Cabral, Portuguese naval aviator. Public domain, via Wikimedia Commons.", "Bronze bust of Sacadura Cabral at the Navy Museum in Lisbon. Photo by Carlos Luis M. C. da Cruz, public domain, via Wikimedia Commons."], ["Portrait of Sacadura Cabral. Public domain. ", "Bust of Sacadura Cabral at the Navy Museum in Lisbon. Photo by Carlos Luis M. C. da Cruz, public domain. "]], "es": [["Retrato antiguo de Sacadura Cabral con uniforme de la Marina y bigote", "Busto de bronce de Sacadura Cabral en el Museo de Marina de Lisboa"], ["Sacadura Cabral, aviador naval portugués. Dominio público, vía Wikimedia Commons.", "Busto de bronce de Sacadura Cabral en el Museo de Marina de Lisboa. Foto de Carlos Luis M. C. da Cruz, dominio público, vía Wikimedia Commons."], ["Retrato de Sacadura Cabral. Dominio público. ", "Busto de Sacadura Cabral en el Museo de Marina de Lisboa. Foto de Carlos Luis M. C. da Cruz, dominio público. "]], "fr": [["Portrait ancien de Sacadura Cabral en uniforme de la Marine, avec une moustache", "Buste en bronze de Sacadura Cabral au Musée de la Marine de Lisbonne"], ["Sacadura Cabral, aviateur naval portugais. Domaine public, via Wikimedia Commons.", "Buste en bronze de Sacadura Cabral au Musée de la Marine de Lisbonne. Photo de Carlos Luis M. C. da Cruz, domaine public, via Wikimedia Commons."], ["Portrait de Sacadura Cabral. Domaine public. ", "Buste de Sacadura Cabral au Musée de la Marine de Lisbonne. Photo de Carlos Luis M. C. da Cruz, domaine public. "]]}};
function link(list){
  var ps=document.querySelectorAll('[data-rt-embed-type] p, .w-richtext p, [data-rt-embed-type] li');
  list.forEach(function(par){
    for(var i=0;i<ps.length;i++){
      if(par[1]==='francisco-pizarro'&&/Gonzalo/.test(ps[i].textContent)&&!/Francisco Pizarro/.test(ps[i].textContent))continue;
      var w=document.createTreeWalker(ps[i],NodeFilter.SHOW_TEXT,null),n,ok=false;
      while((n=w.nextNode())){
        if(n.parentNode.closest('a'))continue;
        var mm=n.nodeValue.match(par[0]);if(!mm)continue;
        if(/Gonzalo/.test(mm[0]))continue;
        var r=n.splitText(mm.index);r.splitText(mm[0].length);
        var a=document.createElement('a');a.className='dw-link';a.href=P+'/explorers/'+par[1];a.textContent=mm[0];
        r.parentNode.replaceChild(a,r);ok=true;break;
      }
      if(ok)break;
    }
  });
}
function run(){
  if(LINKS[slug])link(LINKS[slug]);
  var b=BTN[slug];
  if(b&&L!=='pt'&&!document.querySelector('a.dw-btn[href$="/'+b.href+'"]')){
    var box=document.querySelector('.dw-btns');
    if(box){var a=document.createElement('a');a.className='dw-btn';a.href=P+'/explorers/'+b.href;a.textContent=b[L];box.insertBefore(a,box.firstChild);}
  }
  var rp=REP[slug]&&REP[slug][L];
  if(rp){
    document.querySelectorAll('img[alt]').forEach(function(im){rp.forEach(function(x){if(im.alt.trim()===x[0].trim())im.alt=x[1];});});
    var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null),n,arr=[];
    while((n=w.nextNode()))arr.push(n);
    arr.forEach(function(n){rp.forEach(function(x){var o=x[0].trim();if(o&&n.nodeValue.indexOf(o)>-1)n.nodeValue=n.nodeValue.replace(o,x[1].trim());});});
  }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
