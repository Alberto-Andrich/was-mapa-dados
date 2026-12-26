/* WAS Laços de aventura __V__ (gerado por ferramentas/lacos/gerar.py). Troca o "Continue a aventura" pelos Laços de aventura nas páginas listadas em CFG.
   Regras (Alberto, 14/12): só exploradores com ligação real; sorteia até 6 a cada visita; com menos de 6 a linha fica centralizada;
   foto quadrada 1:1 com o rosto centralizado (op = object-position por foto); tipo de laço alinhado à esquerda.
   Páginas fora do CFG não mudam. Desfazer = tirar este arquivo do carregador (ajustes). */
(function(){
if(window.__wasLacos100)return;window.__wasLacos100=1;
var T={
 pt:{h:'Laços de aventura',sub:'Grandes exploradores ligados a ',e:' e '},
 en:{h:'Adventure ties',sub:'Great explorers linked to ',e:' and '},
 es:{h:'Lazos de aventura',sub:'Grandes exploradores vinculados a ',e:' y '},
 fr:{h:'Liens d’aventure',sub:'Grands explorateurs liés à ',e:' et '}
};
var K=__K__;
var CDN='https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/';
var CFG=__CFG__;
var m=location.pathname.match(/^\/(en|es|fr)(\/|$)/),lg=m?m[1]:'pt',pre=m?'/'+lg:'';
var slug=location.pathname.replace(/\/$/,'').split('/').pop(),cfg=CFG[slug];
if(!cfg)return;
var css=document.createElement('style');css.id='was-lacos-100';
var S='html:not(#l1):not(#l2):not(#l3):not(#l4):not(#l5):not(#l6) #continue-a-aventura.was-lacos ';
css.textContent=
 S+'.dw-cards.was-lacos-g{display:flex!important;flex-wrap:wrap!important;justify-content:center!important;gap:24px!important;grid-template-columns:none!important}'+
 S+'.was-lacos-g>.dw-card{flex:0 1 calc((100% - 48px)/3)!important;max-width:calc((100% - 48px)/3)!important;width:auto!important;margin:0!important}'+
 '@media (max-width:767px){'+S+'.was-lacos-g>.dw-card{flex-basis:calc((100% - 24px)/2)!important;max-width:calc((100% - 24px)/2)!important}'+S+'.dw-cards.was-lacos-g{gap:24px 24px!important}}'+
 '@media (max-width:479px){'+S+'.was-lacos-g>.dw-card{flex-basis:100%!important;max-width:100%!important}}'+
 S+'.was-lacos-g .dw-card-link{display:block!important;width:100%!important}'+
 S+'.was-lacos-g .dw-card-img{aspect-ratio:1/1!important;width:calc(100% + 52px)!important;max-width:none!important;height:auto!important;object-fit:cover!important;background:#0b1016}'+
 S+'.was-lacos-g .dw-kicker{align-self:flex-start!important;margin-left:0!important;margin-right:0!important;text-align:left!important}'+
 S+'.was-lacos-g .dw-card-cred{color:#fff!important}'+
 S+'.dw-h2{max-width:none!important;margin-left:0!important;margin-right:0!important}';
(document.head||document.documentElement).appendChild(css);
function nome(x,d){return x.n[lg]||(d&&d.n)||x.n.pt||x.s}
function sorteia(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a.slice(0,6)}
function monta(dados){
 var sec=document.getElementById('continue-a-aventura');if(!sec)return false;if(sec.classList.contains('was-lacos'))return true;
 var tpl=sec.querySelector('.dw-card');if(!tpl)return false;
 var grid=tpl.parentElement,mais=(tpl.querySelector('.dw-card-more')||{}).textContent||'';
 var lista=sorteia(cfg.lacos);
 var h=sec.querySelector('.dw-h2');if(h)h.textContent=T[lg].h;
 var sub=sec.querySelector('.was-ca-sub');if(sub)sub.textContent=T[lg].sub+cfg.nomes.join(T[lg].e);
 sec.querySelectorAll('.dw-cards').forEach(function(g){if(g!==grid){var u=g.previousElementSibling;if(u&&u!==sub&&u.classList.contains('was-ca-sub'))u.remove();g.remove()}});
 [].slice.call(grid.children).forEach(function(c){c.remove()});
 grid.classList.add('was-lacos-g');
 lista.forEach(function(x){
  var d=dados[x.s]||{},c=tpl.cloneNode(true),a=c.querySelector('a');
  a.href=pre+'/explorers/'+x.s;
  var img=c.querySelector('img');
  if(img){img.src=x.f||d.f||'';img.removeAttribute('srcset');img.loading='eager';img.removeAttribute('data-orig');img.removeAttribute('data-leve');img.alt=nome(x,d);img.style.objectPosition=x.op||'50% 25%'}
  var cr=c.querySelector('.dw-card-cred');if(cr){cr.textContent=(x.cr&&(x.cr[lg]||x.cr.pt))||d.cr||'';cr.removeAttribute('style');cr.title=cr.textContent}
  var k=c.querySelector('.dw-kicker');if(k)k.textContent=K[x.k][lg];
  var hh=c.querySelector('.dw-card-h');if(hh)hh.textContent=nome(x,d);
  var p=c.querySelector('.dw-card-p');if(!p){p=document.createElement('p');p.className='dw-card-p';hh&&hh.after(p)}
  p.textContent=x.t[lg]||x.t.pt;
  var mm=c.querySelector('.dw-card-more');if(mm)mm.textContent=mais;
  grid.appendChild(c);
 });
 sec.classList.add('was-lacos');
 return true;
}
/* 1.0.7: espera a faixa "Continue a aventura" nascer, demore o que demorar, olhando so a propria pagina (nenhum pedido a mais).
   Os dados sao pedidos uma vez; so se esse pedido falhar ha uma segunda e ultima tentativa, 10 s depois. Se falhar de novo, fica a faixa simples, completa. */
var dados={},pronto=false,feito=false,ob=null;
function tenta(){if(feito||!pronto)return;try{feito=monta(dados)}catch(e){feito=true}if(feito&&ob)ob.disconnect()}
function pede(resta){fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?c=3&l='+lg).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
 (j.itens||[]).forEach(function(i){dados[i.s]={f:i.f,cr:i.cr,n:i.n}});pronto=true;
 tenta();if(!feito){ob=new MutationObserver(tenta);ob.observe(document.documentElement,{childList:true,subtree:true})}
}).catch(function(){if(resta&&!pronto)setTimeout(function(){pede(0)},10000)})}
pede(1);
})();
