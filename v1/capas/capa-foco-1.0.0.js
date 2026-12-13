/* WAS capa-foco 1.0.0 (13/12/2026): troca a foto de abertura (e legenda/alt) de destinos cuja capa foi substituída,
   sem regravar o corpo no CMS, e ajusta o ponto de foco do recorte largo. Substitui o bloco inline was-capa-foco-js
   do rodapé do template Destinos. Desfazer: backup-webflow/fotos-trocadas-2026-12-13/LEIA.md */
(function(){if(window.__wasCapaFoco)return;window.__wasCapaFoco=1;
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/',CM='https://commons.wikimedia.org/wiki/File:';
var s=location.pathname.replace(/\/$/,'').split('/').pop();
var L=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
var F={'pico-da-neblina-national-park':'50% 90%','ojos-del-salado':'50% 80%','santorini-volcano':'50% 75%','kilimanjaro-national-park':'50% 75%','bwindi-mountain-gorillas':'50% 30%','tijuca-national-park':'50% 35%','ometepe':'50% 55%','bering-strait':'50% 55%','tortuguero-national-park':'50% 55%'};
var C={
'bwindi-mountain-gorillas':{src:W+'Gorila_de_monta_a__Gorilla_beringei_beringei___parque_nacion-f51e6237-1600.webp',link:CM+'Gorila_de_monta%C3%B1a_(Gorilla_beringei_beringei),_parque_nacional_de_la_Selva_Impenetrable_de_Bwindi,_Uganda,_2024-02-02,_DD_05.jpg',
pt:['Um gorila-das-montanhas sentado entre a vegetação densa da floresta de Bwindi, olhando para o lado','Gorila-das-montanhas na floresta de Bwindi. Foto: Diego Delso, CC BY-SA 4.0, via '],
en:['A mountain gorilla sitting among the dense vegetation of the Bwindi forest, looking to one side','Mountain gorilla in the Bwindi forest. Photo: Diego Delso, CC BY-SA 4.0, via '],
es:['Un gorila de montaña sentado entre la vegetación densa del bosque de Bwindi, mirando hacia un lado','Gorila de montaña en el bosque de Bwindi. Foto: Diego Delso, CC BY-SA 4.0, via '],
fr:['Un gorille des montagnes assis dans la végétation dense de la forêt de Bwindi, regardant sur le côté','Gorille des montagnes dans la forêt de Bwindi. Photo : Diego Delso, CC BY-SA 4.0, via ']},
'tijuca-national-park':{src:W+'Tijuca_Mountains_with_Corcovado__the_Highest__and_Rio_de_Jan-7199a2d6-1600.webp',link:CM+'Tijuca_Mountains_with_Corcovado,_the_Highest,_and_Rio_de_Janeiro_City_Below.jpg',
pt:['O Corcovado, com o Cristo Redentor no alto, e as montanhas cobertas pela Floresta da Tijuca acima dos prédios do Rio de Janeiro','O Corcovado e as montanhas da Floresta da Tijuca, acima da cidade. Foto: Donatas Dabravolskas, CC BY-SA 4.0, via '],
en:['Corcovado, with Christ the Redeemer on top, and the mountains covered by the Tijuca Forest above the buildings of Rio de Janeiro','Corcovado and the mountains of the Tijuca Forest above the city. Photo: Donatas Dabravolskas, CC BY-SA 4.0, via '],
es:['El Corcovado, con el Cristo Redentor en la cima, y las montañas cubiertas por el Bosque de Tijuca sobre los edificios de Río de Janeiro','El Corcovado y las montañas del Bosque de Tijuca, sobre la ciudad. Foto: Donatas Dabravolskas, CC BY-SA 4.0, vía '],
fr:['Le Corcovado, avec le Christ Rédempteur au sommet, et les montagnes couvertes par la forêt de Tijuca au-dessus des immeubles de Rio de Janeiro','Le Corcovado et les montagnes de la forêt de Tijuca, au-dessus de la ville. Photo : Donatas Dabravolskas, CC BY-SA 4.0, via ']},
'ometepe':{src:W+'Concepci_n__volcano___Conceptcion__Ometepe_Island__Nicaragua-b9c61cdd-1600.webp',link:CM+'Concepci%C3%B3n_(volcano)._Conceptcion._Ometepe_Island,_Nicaragua_03.jpg',
pt:['O cone perfeito do vulcão Concepción, em Ometepe, visto do lago Nicarágua num dia de céu azul','O vulcão Concepción visto do lago Nicarágua. Foto: Ridiculopathy, CC0, via '],
en:['The perfect cone of Concepción volcano on Ometepe, seen from Lake Nicaragua on a clear blue day','Concepción volcano seen from Lake Nicaragua. Photo: Ridiculopathy, CC0, via '],
es:['El cono perfecto del volcán Concepción, en Ometepe, visto desde el lago de Nicaragua en un día despejado','El volcán Concepción visto desde el lago de Nicaragua. Foto: Ridiculopathy, CC0, vía '],
fr:['Le cône parfait du volcan Concepción, à Ometepe, vu du lac Nicaragua par un jour de ciel bleu','Le volcan Concepción vu du lac Nicaragua. Photo : Ridiculopathy, CC0, via ']},
'bering-strait':{src:W+'Little_Diomede_Island_2018_Drone_Photo-920f7866-1600.webp',link:CM+'Little_Diomede_Island_2018_Drone_Photo.jpg',
pt:['A aldeia de Diomede, na encosta nevada da Pequena Diomedes, à beira do mar no Estreito de Bering','A Pequena Diomedes e sua aldeia, no meio do Estreito de Bering. Foto: Walter Holt Rose, CC BY-SA 4.0, via '],
en:['The village of Diomede on the snowy slope of Little Diomede, by the sea in the Bering Strait','Little Diomede and its village, in the middle of the Bering Strait. Photo: Walter Holt Rose, CC BY-SA 4.0, via '],
es:['La aldea de Diomede, en la ladera nevada de la Pequeña Diómedes, junto al mar en el estrecho de Bering','La Pequeña Diómedes y su aldea, en medio del estrecho de Bering. Foto: Walter Holt Rose, CC BY-SA 4.0, vía '],
fr:['Le village de Diomede, sur la pente enneigée de la Petite Diomède, au bord de la mer dans le détroit de Béring','La Petite Diomède et son village, au milieu du détroit de Béring. Photo : Walter Holt Rose, CC BY-SA 4.0, via ']},
'tortuguero-national-park':{src:W+'Black_sand_beach_-_Tortuguero_-_Costa_Rica__50900624428_-b6ff6186-1600.webp',link:CM+'Black_sand_beach_-_Tortuguero_-_Costa_Rica_(50900624428).jpg',
pt:['A praia de areia escura de Tortuguero, com coqueiros e a floresta de um lado e o mar do Caribe do outro','A praia de desova de Tortuguero, entre o mar e a floresta. Foto: Rômulo Gama Ferreira, CC BY 2.0, via '],
en:['The dark-sand beach of Tortuguero, with palms and forest on one side and the Caribbean Sea on the other','Tortuguero’s nesting beach, between the sea and the forest. Photo: Rômulo Gama Ferreira, CC BY 2.0, via '],
es:['La playa de arena oscura de Tortuguero, con palmeras y el bosque de un lado y el mar Caribe del otro','La playa de anidación de Tortuguero, entre el mar y el bosque. Foto: Rômulo Gama Ferreira, CC BY 2.0, vía '],
fr:['La plage de sable sombre de Tortuguero, avec les palmiers et la forêt d’un côté et la mer des Caraïbes de l’autre','La plage de ponte de Tortuguero, entre la mer et la forêt. Photo : Rômulo Gama Ferreira, CC BY 2.0, via ']}
};
function go(){var p=F[s],c=C[s];[].forEach.call(document.querySelectorAll('.ds-hero-img'),function(i){if(c){i.removeAttribute('data-leve');i.removeAttribute('data-orig');i.removeAttribute('srcset');if(i.getAttribute('src')!==c.src)i.src=c.src;i.alt=c[L][0];var f=i.closest('figure'),fc=f&&f.querySelector('figcaption');if(fc&&!fc.getAttribute('data-capa')){fc.setAttribute('data-capa','1');fc.innerHTML='';fc.appendChild(document.createTextNode(c[L][1]));var a=document.createElement('a');a.href=c.link;a.className='dw-link';a.target='_blank';a.rel='noopener';a.textContent='Wikimedia Commons';fc.appendChild(a);fc.appendChild(document.createTextNode('.'))}}if(p)i.style.objectPosition=p})}
go();document.addEventListener('DOMContentLoaded',go);window.addEventListener('load',go);setTimeout(go,2500)})();
