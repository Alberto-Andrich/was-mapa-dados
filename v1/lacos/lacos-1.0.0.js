/* WAS Laços de aventura 1.0.0 (14/12/2026). Troca o "Continue a aventura" pelos Laços de aventura nas páginas listadas em CFG.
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
var K={
 lugar:{pt:'Mesmo lugar',en:'Same place',es:'Mismo lugar',fr:'Même lieu'},
 lugararea:{pt:'Mesmo lugar e mesma área',en:'Same place and same field',es:'Mismo lugar y misma área',fr:'Même lieu et même domaine'},
 objetivo:{pt:'Mesmo objetivo',en:'Same goal',es:'Mismo objetivo',fr:'Même objectif'},
 area:{pt:'Mesma área',en:'Same field',es:'Misma área',fr:'Même domaine'},
 barcopais:{pt:'Mesmo barco e mesmo país',en:'Same boat and same country',es:'Mismo barco y mismo país',fr:'Même bateau et même pays'}
};
var CDN='https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/';
var CFG={
 'alcides-falanghe-e-tatiana-zanardi':{nomes:['Alcides','Tatiana'],lacos:[
  {s:'robert-fitzroy',k:'lugar',n:{pt:'Robert FitzRoy'},f:'',op:'50% 18%',
   t:{pt:'Comandou o Beagle, que parou em Fernando de Noronha em 1832 e em Galápagos em 1835, dois lugares que estão no trabalho de Alcides e Tatiana.',
      en:'He commanded the Beagle, which called at Fernando de Noronha in 1832 and at the Galápagos in 1835, two places in Alcides and Tatiana’s work.',
      es:'Comandó el Beagle, que hizo escala en Fernando de Noronha en 1832 y en Galápagos en 1835, dos lugares presentes en el trabajo de Alcides y Tatiana.',
      fr:'Il commandait le Beagle, qui fit escale à Fernando de Noronha en 1832 et aux Galápagos en 1835, deux lieux présents dans le travail d’Alcides et Tatiana.'}},
  {s:'christopher-columbus',k:'lugar',n:{pt:'Cristóvão Colombo',en:'Christopher Columbus',es:'Cristóbal Colón',fr:'Christophe Colomb'},f:'',op:'50% 12%',
   t:{pt:'Na segunda viagem, em 1493, deu às Ilhas Virgens o nome que elas têm até hoje. Tatiana produziu vídeos submarinos para o turismo das Ilhas Virgens Britânicas.',
      en:'On his second voyage, in 1493, he gave the Virgin Islands the name they still bear. Tatiana made underwater videos for British Virgin Islands tourism.',
      es:'En su segundo viaje, en 1493, dio a las Islas Vírgenes el nombre que aún llevan. Tatiana produjo videos submarinos para el turismo de las Islas Vírgenes Británicas.',
      fr:'Lors de son deuxième voyage, en 1493, il donna aux îles Vierges le nom qu’elles portent encore. Tatiana a réalisé des vidéos sous-marines pour le tourisme des îles Vierges britanniques.'}},
  {s:'william-beebe',k:'lugararea',n:{pt:'William Beebe'},f:'',op:'50% 4%',
   t:{pt:'Levou uma expedição a Galápagos em 1925 e desceu 923 metros no mar, na batisfera, para registrar a vida que via lá embaixo.',
      en:'He led an expedition to the Galápagos in 1925 and went 923 metres down in the bathysphere to record the life he saw below.',
      es:'Llevó una expedición a Galápagos en 1925 y descendió 923 metros en el mar, en la batisfera, para registrar la vida que veía allá abajo.',
      fr:'Il mena une expédition aux Galápagos en 1925 et descendit à 923 mètres dans la bathysphère pour décrire la vie qu’il voyait en bas.'}},
  {s:'sylvia-earle',k:'objetivo',n:{pt:'Sylvia Earle'},f:'',op:'50% 30%',
   t:{pt:'Criou a Mission Blue para proteger o oceano. O Projeto Oceano Vivo procura e mostra projetos com esse mesmo fim.',
      en:'She founded Mission Blue to protect the ocean. Projeto Oceano Vivo seeks out and shows projects with the same aim.',
      es:'Creó Mission Blue para proteger el océano. El Projeto Oceano Vivo busca y muestra proyectos con ese mismo fin.',
      fr:'Elle a créé Mission Blue pour protéger l’océan. Le Projeto Oceano Vivo cherche et fait connaître des projets ayant le même but.'}},
  {s:'jacques-cousteau',k:'area',n:{pt:'Jacques-Yves Cousteau'},f:'',op:'50% 18%',
   t:{pt:'Pioneiro das imagens submarinas, levou o mundo para debaixo d’água com filmes e fotos, o ofício de Alcides e de Tatiana.',
      en:'A pioneer of underwater imagery, he took the world beneath the surface with films and photos, the craft of Alcides and Tatiana.',
      es:'Pionero de las imágenes submarinas, llevó al mundo bajo el agua con películas y fotos, el oficio de Alcides y Tatiana.',
      fr:'Pionnier de l’image sous-marine, il a emmené le monde sous l’eau avec ses films et ses photos, le métier d’Alcides et de Tatiana.'}},
  {s:'beto-pandiani',k:'barcopais',n:{pt:'Beto Pandiani'},f:CDN+'6b08acb559c1ec41a0cb111e_6b08ac3b664a553b2c39bda1_bp-retrato-2.jpeg',cr:{pt:'Foto: acervo pessoal.',en:'Photo: personal archive.',es:'Foto: archivo personal.',fr:'Photo : archives personnelles.'},op:'50% 25%',
   t:{pt:'Velejador brasileiro que cruza oceanos em catamarãs, o mesmo tipo de barco em que o casal vive desde 2011.',
      en:'A Brazilian sailor who crosses oceans in catamarans, the same kind of boat the couple has lived on since 2011.',
      es:'Navegante brasileño que cruza océanos en catamaranes, el mismo tipo de barco en el que la pareja vive desde 2011.',
      fr:'Navigateur brésilien qui traverse les océans en catamaran, le même type de bateau sur lequel le couple vit depuis 2011.'}}
 ]}
};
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
function nome(x,d){return x.n[lg]||(d&&d.n)||x.n.pt}
function sorteia(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a.slice(0,6)}
function monta(dados){
 var sec=document.getElementById('continue-a-aventura');if(!sec||sec.classList.contains('was-lacos'))return true;
 var tpl=sec.querySelector('.dw-card');if(!tpl)return false;
 var grid=tpl.parentElement,mais=(tpl.querySelector('.dw-card-more')||{}).textContent||'';
 var lista=sorteia(cfg.lacos);
 var h=sec.querySelector('.dw-h2');if(h)h.textContent=T[lg].h;
 var sub=sec.querySelector('.was-ca-sub');if(sub)sub.textContent=T[lg].sub+cfg.nomes.join(T[lg].e);
 sec.querySelectorAll('.dw-cards').forEach(function(g){if(g!==grid)g.remove()});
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
var dados={},pronto=false,n=0;
fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/exploradores-home-1.json?c=3&l='+lg).then(function(r){return r.json()}).then(function(j){(j.itens||[]).forEach(function(i){dados[i.s]={f:i.f,cr:i.cr,n:i.n}})}).catch(function(){}).then(function(){pronto=true});
var iv=setInterval(function(){n++;if(pronto&&monta(dados)||n>60)clearInterval(iv)},250);
})();
