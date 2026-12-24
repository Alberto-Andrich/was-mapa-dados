/* 2.0.1 (24/12/2026): mais de 10 mil lugares. Base: 2.0.0 */
/* WAS · Mapa da aventura · tutorial guiado 2.0.0 (12/12/2026, pedido do Alberto)
   Dois tutoriais no mesmo motor: 'geografico' (o do v92, + passo do comutador Geográfico | Cronológico) e 'cronologico' (novo).
   Carregar ANTES de mapa-aventura-v92.js: marca window.__wasTut=1 e o v92 pula o tutorial antigo dele.
   API: window.wasTutorial.abrir(modo), .fechar(), .auto(modo). Chaves: wasMapaTut1 (geográfico), wasMapaTut2c (cronológico).
   Base: tutorial guiado v1 (item 138, 04/12/2026)
   Painel do tutorial (75% no início e no fim; na lateral oposta ao recurso nos passos), linha elástica até o recurso,
   Próximo/Anterior, "Não mostrar mais" (localStorage wasMapaTut1=nunca). Ao fechar: painel de camadas e busca aberto, ficha fechada.
   Botão "?" reabre. 4 idiomas. */
(function(){
if(window.__wasTut)return;window.__wasTut=1;
const p=location.pathname,L=/^\/en(\/|$)/.test(p)?'en':/^\/es(\/|$)/.test(p)?'es':/^\/fr(\/|$)/.test(p)?'fr':'pt';
const NB=' ';
const TXG={
pt:{k:'Mapa da aventura',ti:'Como explorar o mapa',tx:'Parques, cumes, mergulhos, naufrágios, rotas históricas e muito mais, em mais de 10 mil lugares no mundo todo. Em poucos passos, veja como achar o que você procura.',
 ir:'Começar',pular:'Pular o tutorial',prox:'Próximo',ant:'Anterior',fechar:'Fechar o tutorial',nunca:'Não mostrar mais este tutorial',passo:'Passo {n} de {t}',ajuda:'Como usar o mapa',fimb:'Começar a explorar',
 s:[['Camadas e busca','Este botão abre o painel de camadas e busca. Ele fica sempre aqui, no canto do mapa.'],
    ['Buscar','Digite o nome de um lugar, de um animal ou de uma atividade: Iguaçu, gorilas, rafting. Toque no resultado para ir até ele.'],
    ['Filtrar','Ligue e desligue as camadas: aventuras, rotas e expedições, áreas protegidas. Algumas têm filtros por tipo, animal ou região.'],
    ['A ficha do lugar','Toque em qualquer ponto do mapa para abrir a ficha, com fotos, história, o que fazer e a melhor época.'],
    ['De um lugar a outro','Anterior e Próximo passam pelos lugares da mesma camada, sem voltar ao mapa.'],
    ['Aproximar e afastar','Arraste esta barra ou use + e −. A roda do mouse e dois dedos na tela também funcionam.'],
    ['Globo ou mapa plano','Veja a Terra como um globo. “Mapa plano” volta à visão de antes.'],
    ['Geográfico ou cronológico','O Mapa da aventura tem dois modos. Geográfico mostra os lugares; Cronológico mostra as viagens e os fatos da história no globo, em ordem, como um filme.'],
    ['Rever o tutorial','Este botão fica sempre no mapa. Toque nele quando quiser rever estes passos.'],
    ['Voltar ao site','O × fecha o mapa e leva você de volta ao site da WAS.']],
 fti:'Bom passeio!',ftx:'O painel de camadas e busca vai abrir à esquerda. Escolha um lugar e comece a explorar.'},
en:{k:'Adventure Map',ti:'How to explore the map',tx:'Parks, summits, dives, shipwrecks, historic routes and much more, in over 10,000 places around the world. In a few steps, see how to find what you are looking for.',
 ir:'Start',pular:'Skip the tutorial',prox:'Next',ant:'Back',fechar:'Close the tutorial',nunca:'Don’t show this tutorial again',passo:'Step {n} of {t}',ajuda:'How to use the map',fimb:'Start exploring',
 s:[['Layers and search','This button opens the layers and search panel. It always stays here, in the corner of the map.'],
    ['Search','Type the name of a place, an animal or an activity: Iguazu, gorillas, rafting. Tap a result to fly to it.'],
    ['Filter','Turn layers on and off: adventures, routes and expeditions, protected areas. Some have filters by type, animal or region.'],
    ['The place card','Tap any point on the map to open its card, with photos, history, things to do and the best season.'],
    ['From place to place','Back and Next move through the places of the same layer, without returning to the map.'],
    ['Zoom in and out','Drag this bar or use + and −. The mouse wheel and two fingers on the screen work too.'],
    ['Globe or flat map','See the Earth as a globe. “Flat map” takes you back to the previous view.'],
    ['Geographic or chronological','The Adventure Map has two modes. Geographic shows the places; Chronological shows the journeys and events of history on the globe, in order, like a film.'],
    ['See the tutorial again','This button always stays on the map. Tap it whenever you want to see these steps again.'],
    ['Back to the site','The × closes the map and takes you back to the WAS website.']],
 fti:'Enjoy the journey!',ftx:'The layers and search panel will open on the left. Pick a place and start exploring.'},
es:{k:'Mapa de la aventura',ti:'Cómo explorar el mapa',tx:'Parques, cumbres, buceos, naufragios, rutas históricas y mucho más, en más de 10 000 lugares de todo el mundo. En pocos pasos, vea cómo encontrar lo que busca.',
 ir:'Empezar',pular:'Saltar el tutorial',prox:'Siguiente',ant:'Anterior',fechar:'Cerrar el tutorial',nunca:'No volver a mostrar este tutorial',passo:'Paso {n} de {t}',ajuda:'Cómo usar el mapa',fimb:'Empezar a explorar',
 s:[['Capas y búsqueda','Este botón abre el panel de capas y búsqueda. Siempre está aquí, en la esquina del mapa.'],
    ['Buscar','Escriba el nombre de un lugar, de un animal o de una actividad: Iguazú, gorilas, rafting. Toque el resultado para ir hasta él.'],
    ['Filtrar','Active y desactive las capas: aventuras, rutas y expediciones, áreas protegidas. Algunas tienen filtros por tipo, animal o región.'],
    ['La ficha del lugar','Toque cualquier punto del mapa para abrir su ficha, con fotos, historia, qué hacer y la mejor época.'],
    ['De un lugar a otro','Anterior y Siguiente recorren los lugares de la misma capa, sin volver al mapa.'],
    ['Acercar y alejar','Arrastre esta barra o use + y −. La rueda del ratón y dos dedos en la pantalla también funcionan.'],
    ['Globo o mapa plano','Vea la Tierra como un globo. “Mapa plano” vuelve a la vista anterior.'],
    ['Geográfico o cronológico','El Mapa de la aventura tiene dos modos. Geográfico muestra los lugares; Cronológico muestra los viajes y los hechos de la historia en el globo, en orden, como una película.'],
    ['Volver a ver el tutorial','Este botón está siempre en el mapa. Tóquelo cuando quiera volver a ver estos pasos.'],
    ['Volver al sitio','La × cierra el mapa y lo lleva de vuelta al sitio de la WAS.']],
 fti:'¡Buen viaje!',ftx:'El panel de capas y búsqueda se abrirá a la izquierda. Elija un lugar y empiece a explorar.'},
fr:{k:'Carte de l’aventure',ti:'Comment explorer la carte',tx:'Parcs, sommets, plongées, épaves, itinéraires historiques et bien plus, dans plus de 10'+NB+'000 lieux du monde entier. En quelques étapes, découvrez comment trouver ce que vous cherchez.',
 ir:'Commencer',pular:'Passer le tutoriel',prox:'Suivant',ant:'Précédent',fechar:'Fermer le tutoriel',nunca:'Ne plus afficher ce tutoriel',passo:'Étape {n} sur {t}',ajuda:'Comment utiliser la carte',fimb:'Commencer à explorer',
 s:[['Couches et recherche','Ce bouton ouvre le panneau des couches et de la recherche. Il reste toujours ici, dans le coin de la carte.'],
    ['Rechercher','Tapez le nom d’un lieu, d’un animal ou d’une activité'+NB+': Iguaçu, gorilles, rafting. Touchez un résultat pour vous y rendre.'],
    ['Filtrer','Activez et désactivez les couches'+NB+': aventures, itinéraires et expéditions, aires protégées. Certaines ont des filtres par type, animal ou région.'],
    ['La fiche du lieu','Touchez n’importe quel point de la carte pour ouvrir sa fiche, avec photos, histoire, choses à faire et meilleure saison.'],
    ['D’un lieu à l’autre','Précédent et Suivant parcourent les lieux de la même couche, sans revenir à la carte.'],
    ['Zoomer et dézoomer','Faites glisser cette barre ou utilisez + et −. La molette de la souris et deux doigts sur l’écran fonctionnent aussi.'],
    ['Globe ou carte plane','Voyez la Terre comme un globe. «'+NB+'Carte plane'+NB+'» revient à la vue précédente.'],
    ['Géographique ou chronologique','La Carte de l’aventure a deux modes. Géographique montre les lieux'+NB+'; Chronologique montre les voyages et les faits de l’histoire sur le globe, dans l’ordre, comme un film.'],
    ['Revoir le tutoriel','Ce bouton reste toujours sur la carte. Touchez-le quand vous voulez revoir ces étapes.'],
    ['Retour au site','Le × ferme la carte et vous ramène au site de la WAS.']],
 fti:'Bon voyage'+NB+'!',ftx:'Le panneau des couches et de la recherche va s’ouvrir à gauche. Choisissez un lieu et commencez à explorer.'}}[L];

const TXC={
pt:{k:'Mapa cronológico',ti:'Como assistir à história no globo',tx:'Mais de 800 viagens e fatos da Linha do tempo da aventura aparecem no globo, em ordem, como um filme. Em poucos passos, veja como assistir, pausar e escolher o que ver.',
 ir:'Começar',pular:'Pular o tutorial',prox:'Próximo',ant:'Anterior',fechar:'Fechar o tutorial',nunca:'Não mostrar mais este tutorial',passo:'Passo {n} de {t}',ajuda:'Como usar este mapa',fimb:'Começar a assistir',
 s:[['Camadas','Escolha uma camada de cada vez: Rotas, Primeiras jornadas, Polos e gelo e outras. A régua do tempo se ajusta ao período daquela camada.'],
    ['Período','Escolha o ano de início e o de fim, como numa passagem de ida e volta. Só os fatos desse intervalo entram na animação.'],
    ['Velocidade','De 0,25× a 3×. Em 1×, cada fato fica alguns segundos na tela, com tempo para ler.'],
    ['Assistir','Mostra os fatos em ordem: o globo gira até cada um e desenha as rotas. A barra de espaço também dá play e pausa.'],
    ['Anterior e próximo','Passe de um fato a outro no seu ritmo. As setas ← e → do teclado fazem o mesmo.'],
    ['A régua do tempo','Arraste para viajar no tempo. A escala muda de passo conforme a época, dos ancestrais até hoje.'],
    ['O quadro do fato','Mostra a data, o título e a camada do fato. A linha vermelha aponta o lugar no globo. Toque no quadro para ler a ficha completa.'],
    ['O globo','Arraste para girar; use a pinça ou a roda do mouse para aproximar. Toque numa rota ou num nome para ler a história.'],
    ['Linha do tempo','Abre a Linha do tempo da aventura, na página inicial. De lá, um botão traz você de volta a este mapa.'],
    ['Voltar ao mapa geográfico','Toque em Geográfico para voltar aos lugares do Mapa da aventura.']],
 fti:'Bom passeio pela história!',ftx:'Toque em Assistir ou aperte a barra de espaço para começar. Se quiser rever estes passos, use “Como usar este mapa”, no painel da esquerda.'},
en:{k:'Chronological map',ti:'How to watch history on the globe',tx:'More than 800 journeys and events from the Adventure Timeline appear on the globe, in order, like a film. In a few steps, see how to play, pause and choose what to watch.',
 ir:'Start',pular:'Skip the tutorial',prox:'Next',ant:'Back',fechar:'Close the tutorial',nunca:'Don’t show this tutorial again',passo:'Step {n} of {t}',ajuda:'How to use this map',fimb:'Start watching',
 s:[['Layers','Choose one layer at a time: Routes, First journeys, Poles and ice and more. The time ruler adjusts to that layer’s period.'],
    ['Period','Choose a start year and an end year, like a return ticket. Only the events in that range are played.'],
    ['Speed','From 0.25× to 3×. At 1×, each event stays on screen for a few seconds, with time to read.'],
    ['Play','Shows the events in order: the globe turns to each one and draws the routes. The space bar also plays and pauses.'],
    ['Back and next','Move from one event to the next at your own pace. The ← and → keys do the same.'],
    ['The time ruler','Drag to travel through time. The scale changes its steps with the era, from our ancestors to today.'],
    ['The event box','Shows the date, title and layer of the event. The red line points to the place on the globe. Tap the box to read the full card.'],
    ['The globe','Drag to turn it; pinch or use the mouse wheel to zoom. Tap a route or a name to read its story.'],
    ['Timeline','Opens the Adventure Timeline on the home page. From there, a button brings you back to this map.'],
    ['Back to the geographic map','Tap Geographic to return to the places of the Adventure Map.']],
 fti:'Enjoy your journey through history!',ftx:'Tap Play or press the space bar to begin. To see these steps again, use “How to use this map” in the left panel.'},
es:{k:'Mapa cronológico',ti:'Cómo ver la historia en el globo',tx:'Más de 800 viajes y hechos de la Línea del tiempo de la aventura aparecen en el globo, en orden, como una película. En pocos pasos, vea cómo reproducir, pausar y elegir qué ver.',
 ir:'Empezar',pular:'Saltar el tutorial',prox:'Siguiente',ant:'Anterior',fechar:'Cerrar el tutorial',nunca:'No volver a mostrar este tutorial',passo:'Paso {n} de {t}',ajuda:'Cómo usar este mapa',fimb:'Empezar a ver',
 s:[['Capas','Elija una capa a la vez: Rutas, Primeros viajes, Polos y hielo y otras. La regla del tiempo se ajusta al período de esa capa.'],
    ['Período','Elija el año de inicio y el de fin, como un billete de ida y vuelta. Solo entran en la animación los hechos de ese intervalo.'],
    ['Velocidad','De 0,25× a 3×. En 1×, cada hecho queda unos segundos en pantalla, con tiempo para leer.'],
    ['Reproducir','Muestra los hechos en orden: el globo gira hasta cada uno y dibuja las rutas. La barra espaciadora también reproduce y pausa.'],
    ['Anterior y siguiente','Pase de un hecho a otro a su ritmo. Las flechas ← y → del teclado hacen lo mismo.'],
    ['La regla del tiempo','Arrástrela para viajar en el tiempo. La escala cambia de paso según la época, de los ancestros a hoy.'],
    ['El cuadro del hecho','Muestra la fecha, el título y la capa del hecho. La línea roja señala el lugar en el globo. Toque el cuadro para leer la ficha completa.'],
    ['El globo','Arrástrelo para girarlo; pellizque o use la rueda del ratón para acercar. Toque una ruta o un nombre para leer la historia.'],
    ['Línea del tiempo','Abre la Línea del tiempo de la aventura, en la página de inicio. Desde allí, un botón lo trae de vuelta a este mapa.'],
    ['Volver al mapa geográfico','Toque Geográfico para volver a los lugares del Mapa de la aventura.']],
 fti:'¡Buen viaje por la historia!',ftx:'Toque Reproducir o pulse la barra espaciadora para empezar. Para volver a ver estos pasos, use “Cómo usar este mapa”, en el panel de la izquierda.'},
fr:{k:'Carte chronologique',ti:'Comment regarder l’histoire sur le globe',tx:'Plus de 800 voyages et faits de la Chronologie de l’aventure apparaissent sur le globe, dans l’ordre, comme un film. En quelques étapes, découvrez comment lire, mettre en pause et choisir ce que vous voulez voir.',
 ir:'Commencer',pular:'Passer le tutoriel',prox:'Suivant',ant:'Précédent',fechar:'Fermer le tutoriel',nunca:'Ne plus afficher ce tutoriel',passo:'Étape {n} sur {t}',ajuda:'Comment utiliser cette carte',fimb:'Commencer à regarder',
 s:[['Couches','Choisissez une couche à la fois'+NB+': Itinéraires, Premiers voyages, Pôles et glaces et d’autres. La règle du temps s’adapte à la période de cette couche.'],
    ['Période','Choisissez une année de début et une année de fin, comme un billet aller-retour. Seuls les faits de cet intervalle sont animés.'],
    ['Vitesse','De 0,25× à 3×. À 1×, chaque fait reste quelques secondes à l’écran, le temps de le lire.'],
    ['Lecture','Montre les faits dans l’ordre'+NB+': le globe tourne vers chacun et trace les itinéraires. La barre d’espace lance et met aussi en pause.'],
    ['Précédent et suivant','Passez d’un fait à l’autre à votre rythme. Les flèches ← et → du clavier font de même.'],
    ['La règle du temps','Faites-la glisser pour voyager dans le temps. L’échelle change de pas selon l’époque, des ancêtres à aujourd’hui.'],
    ['Le cadre du fait','Il montre la date, le titre et la couche du fait. La ligne rouge indique le lieu sur le globe. Touchez le cadre pour lire la fiche complète.'],
    ['Le globe','Faites-le glisser pour le tourner'+NB+'; pincez ou utilisez la molette pour zoomer. Touchez un itinéraire ou un nom pour lire son histoire.'],
    ['Chronologie','Ouvre la Chronologie de l’aventure, sur la page d’accueil. De là, un bouton vous ramène à cette carte.'],
    ['Retour à la carte géographique','Touchez Géographique pour revenir aux lieux de la Carte de l’aventure.']],
 fti:'Bon voyage dans l’histoire'+NB+'!',ftx:'Touchez Lecture ou appuyez sur la barre d’espace pour commencer. Pour revoir ces étapes, utilisez «'+NB+'Comment utiliser cette carte'+NB+'» dans le panneau de gauche.'}}[L];
let MODO='geografico',TX=TXG;
const CHG='wasMapaTut1',CHC='wasMapaTut2c';let CH=CHG;
const cron=()=>MODO==='cronologico';
const $=s=>document.querySelector(s);
const espera=ms=>new Promise(r=>setTimeout(r,ms));
const palco=()=>$('.wasmapa .palco');
const gavetaAberta=()=>{const g=palco();return !!(g&&g.classList.contains('gaveta'))};
const fichaAberta=()=>{const f=$('.wasmapa .ficha.janela');return !!(f&&!f.hidden&&f.offsetWidth)};
async function abrirGaveta(){if(!gavetaAberta()){const b=$('.wasmapa .abrir-gaveta');b&&b.click();await espera(350)}const a=$('#aba-camadas');a&&a.click()}
async function fecharGaveta(){if(gavetaAberta()){const b=$('.wasmapa .fechar-gaveta');b&&b.click();await espera(300)}}
async function fecharFicha(){if(fichaAberta()){const b=$('.wasmapa .ficha.janela .fechar');b&&b.click();await espera(300)}}
async function abrirFicha(){if(fichaAberta())return;await abrirGaveta();const i=$('#busca');if(!i)return;
  i.value='Iguaçu';i.dispatchEvent(new Event('input',{bubbles:true}));
  for(let k=0;k<20&&!$('.resultados button');k++)await espera(100);
  const b=[...document.querySelectorAll('.resultados button')].find(x=>/Igua/.test(x.textContent))||$('.resultados button');b&&b.click();
  i.value='';i.dispatchEvent(new Event('input',{bubbles:true}));
  for(let k=0;k<30&&!fichaAberta();k++)await espera(100);await fecharGaveta();await espera(500)}
function globo(){return document.getElementById('projecao')||[...document.querySelectorAll('.wasmapa .ctrl button')].find(b=>!b.classList.contains('was-tut-ajuda')&&/Glob|plan/i.test(b.textContent))}
function visivel(r){const pr=palco().getBoundingClientRect();const top=Math.max(r.top,pr.top),bot=Math.min(r.bottom,pr.bottom);return {left:r.left,right:r.right,top,bottom:Math.max(top+20,bot),width:r.width,height:Math.max(20,bot-top)}}
const PASSOSG=[
 {alvo:()=>$('.wasmapa .abrir-gaveta'),antes:async()=>{await fecharFicha();await fecharGaveta()}},
 {alvo:()=>$('.wasmapa .busca'),antes:async()=>{await fecharFicha();await abrirGaveta()}},
 {alvo:()=>{const e=$('#camadasAv')||$('.wasmapa .col-esq .grupo');if(!e)return null;const r=e.getBoundingClientRect();return {getBoundingClientRect:()=>({left:r.left,right:r.right,top:r.top-30,bottom:Math.min(r.bottom,r.top+260),width:r.width,height:Math.min(r.height,260)+30})}},antes:async()=>{await fecharFicha();await abrirGaveta()}},
 {alvo:()=>{const f=$('.wasmapa .ficha.janela');if(!f)return null;const c=f.querySelector('.fc-car,figure,img');return c||f},antes:abrirFicha},
 {alvo:()=>$('.wasmapa .ficha.janela .fnav'),antes:abrirFicha},
 {alvo:()=>$('.wasmapa .was-zb')||$('#zoomMais'),antes:async()=>{await fecharFicha();await fecharGaveta()}},
 {alvo:globo,antes:async()=>{await fecharFicha();await fecharGaveta()}},
 {alvo:()=>$('#wt-botao'),antes:async()=>{await fecharFicha();await fecharGaveta()}},
 {alvo:()=>$('.wasmapa .was-tut-ajuda'),antes:async()=>{await fecharFicha();await fecharGaveta()}},
 {alvo:()=>$('.wasmapa .sair'),antes:async()=>{await fecharFicha();await fecharGaveta()}}];

// passos do tutorial cronológico (globo-tempo 1.6.7+). Sem gaveta nem fichas do mapa geográfico.
const uniao=(a,b)=>{if(!a)return b;if(!b)return a;return {getBoundingClientRect:()=>{const r=a.getBoundingClientRect(),s=b.getBoundingClientRect();const l=Math.min(r.left,s.left),t=Math.min(r.top,s.top),rr=Math.max(r.right,s.right),bb=Math.max(r.bottom,s.bottom);return {left:l,top:t,right:rr,bottom:bb,width:rr-l,height:bb-t}}}};
const per=()=>$('.wt-lp button.wt-perb')||$('button.wt-perb')||[...document.querySelectorAll('.wt-lp button')].find(b=>/Per[ií]od|Period/i.test(b.textContent));
const centroGlobo=()=>{const a=$('.wasmapa .mapa-area canvas')||$('.wasmapa .mapa-area');if(!a)return null;return {getBoundingClientRect:()=>{const r=a.getBoundingClientRect(),lp=$('.wt-lp'),br=$('.wt-bar');const l0=lp&&lp.offsetWidth?Math.max(r.left,lp.getBoundingClientRect().right):r.left,b0=br&&br.offsetHeight?Math.min(r.bottom,br.getBoundingClientRect().top):r.bottom;const s=Math.min(r.right-l0,b0-r.top)*.4,cx0=(l0+r.right)/2,cy0=(r.top+b0)/2;return {left:cx0-s/2,top:cy0-s/2,right:cx0+s/2,bottom:cy0+s/2,width:s,height:s}}}};
const nada=async()=>{};
const PASSOSC=[
 {alvo:()=>$('.wt-cams')||$('.wt-lp'),antes:nada},
 {alvo:per,antes:nada},
 {alvo:()=>$('label.wt-velL'),antes:nada},
 {alvo:()=>$('button.wt-play'),antes:nada},
 {alvo:()=>uniao($('button.wt-pv'),$('button.wt-nx')),antes:nada},
 {alvo:()=>$('.wt-bar'),antes:nada},
 {alvo:()=>{const a=$('.wt-agora');return a&&!a.hidden&&a.offsetWidth?a:null},antes:nada},
 {alvo:centroGlobo,antes:nada},
 {alvo:()=>$('a.wt-irl'),antes:nada},
 {alvo:()=>$('#wt-botao'),antes:nada}];
let PASSOS=PASSOSG;
let T=PASSOS.length;
// ---- estilo ----
const st=document.createElement('style');st.textContent=
'.was-tut{position:fixed;z-index:2147483000;inset:0;pointer-events:none;font-family:Montserrat,system-ui,-apple-system,"Segoe UI",sans-serif}'+
'.was-tut svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:auto}'+
'.was-tut .vu{fill:rgba(3,6,10,.62);fill-rule:evenodd;transition:d .45s ease}'+
'.was-tut .anel{fill:none;stroke:#fff;stroke-width:2;rx:10}'+
'.was-tut .anel2{fill:none;stroke:#b90000;stroke-width:6;opacity:.55}'+
'.was-tut .elastico{fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round;filter:drop-shadow(0 1px 3px rgba(0,0,0,.8))}'+
'.was-tut .ponta{fill:#b90000;stroke:#fff;stroke-width:2.5}'+
'.was-tut .base{fill:#fff}'+
'.was-tut .cx{position:absolute;pointer-events:auto;box-sizing:border-box;display:flex;flex-direction:column;background:rgba(11,17,25,.94);-webkit-backdrop-filter:blur(14px) saturate(1.2);backdrop-filter:blur(14px) saturate(1.2);color:#e6e6e6;border:1px solid rgba(255,255,255,.14);border-radius:16px;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(0,0,0,.4);transition:left .5s cubic-bezier(.2,.8,.2,1),top .5s cubic-bezier(.2,.8,.2,1),width .5s cubic-bezier(.2,.8,.2,1),height .5s cubic-bezier(.2,.8,.2,1);overflow:hidden}'+
'.was-tut .cx:focus{outline:none}'+
'.was-tut .corpo{flex:1 1 auto;overflow:auto;padding:26px 28px 8px;display:flex;flex-direction:column;gap:12px;min-height:0}'+
'.was-tut .k{margin:0;font-weight:700;font-size:12px;line-height:1.2;letter-spacing:.14em;text-transform:uppercase;color:#ff4d4d;display:flex;align-items:center;gap:8px}.was-tut .k:before{content:"";width:9px;height:9px;background:#b90000;display:inline-block}'+
'.was-tut h2{margin:0;font:800 clamp(22px,2.2vw,34px)/1.12 Montserrat,system-ui,sans-serif;color:#fff;letter-spacing:-.01em}'+
'.was-tut .lado h2{font-size:clamp(19px,1.5vw,24px)}'+
'.was-tut p.t{margin:0;font:400 15px/1.6 "Open Sans",Lato,system-ui,sans-serif;color:#d7dde3;max-width:62ch}'+
'.was-tut .centro p.t{font-size:clamp(15px,1.2vw,18px)}'+
'.was-tut ol.mapa-passos{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}'+
'.was-tut ol.mapa-passos li{display:flex;gap:10px;align-items:center;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:10px 12px;font-weight:600;font-size:13.5px;line-height:1.3;color:#fff}'+
'.was-tut ol.mapa-passos b{flex:none;width:26px;height:26px;border-radius:50%;background:#b90000;color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:12px;line-height:1}'+
'.was-tut .pe{flex:none;display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;padding:14px 20px 16px 28px;border-top:1px solid rgba(255,255,255,.1);background:rgba(0,0,0,.25)}'+
'.was-tut .lado .pe label{order:3;width:100%;margin:0;min-height:36px}.was-tut .lado .pe .n{order:1}.was-tut .lado .pe .bts{order:2}'+
'.was-tut .pe label{display:flex;align-items:center;gap:8px;font-weight:500;font-size:13px;line-height:1.3;color:#9aa3ad;cursor:pointer;margin-right:auto;min-height:44px}'+
'.was-tut .pe input{width:18px;height:18px;margin:0;accent-color:#b90000;flex:none}'+
'.was-tut .pe .n{font-weight:600;font-size:12px;line-height:1;color:#9aa3ad;font-variant-numeric:tabular-nums;white-space:nowrap}'+
'.was-tut .bts{display:flex;gap:8px;margin-left:auto}'+
'.was-tut button.b{all:unset;box-sizing:border-box;min-height:44px;padding:0 18px;border-radius:6px;font-weight:700;font-size:14px;line-height:44px;cursor:pointer;white-space:nowrap;text-align:center}'+
'.was-tut button.b.pri{background:#b90000;color:#fff}.was-tut button.b.pri:hover{background:#d40000}'+
'.was-tut button.b.sec{background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.16)}.was-tut button.b.sec:hover{background:rgba(255,255,255,.16)}'+
'.was-tut button.b:focus-visible,.was-tut .x:focus-visible{outline:2px solid #fff;outline-offset:2px}'+
'.was-tut .x{all:unset;position:absolute;top:10px;right:10px;width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#fff;font-weight:400;font-size:26px;line-height:1;background:rgba(255,255,255,.06)}.was-tut .x:hover{background:rgba(255,255,255,.16)}'+
'.was-tut .barra{height:3px;background:rgba(255,255,255,.08);flex:none}.was-tut .barra i{display:block;height:100%;background:#b90000;transition:width .45s ease}'+
'.was-tut .centro .corpo{padding:clamp(22px,2.2vw,32px) clamp(22px,3vw,40px) 14px;justify-content:flex-start}'+
'@media (max-width:699px){.was-tut .corpo{padding:20px 20px 6px}.was-tut .pe{padding:10px 14px 12px 20px}.was-tut .pe label{width:100%;margin:0}.was-tut .bts{width:100%}.was-tut .bts .b{flex:1}.was-tut ol.mapa-passos{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.was-tut ol.mapa-passos li{flex-direction:column;align-items:flex-start;gap:6px;font-size:12px;padding:8px}}'+
'@media (prefers-reduced-motion:reduce){.was-tut .cx{transition:none}}'+'.was-tut .corpo{padding:14px 44px 6px 16px;gap:6px}.was-tut .centro .corpo{padding:16px 44px 8px 18px}.was-tut .k{font-size:10px;letter-spacing:.12em}.was-tut .k:before{width:7px;height:7px}.was-tut h2{font-size:clamp(16px,1.3vw,20px);line-height:1.2}.was-tut .lado h2{font-size:15px}.was-tut p.t,.was-tut .centro p.t{font-size:13px;line-height:1.45}.was-tut ol.mapa-passos{display:none}.was-tut .pe{padding:6px 10px 8px 16px;gap:4px 10px}.was-tut .lado .pe label{min-height:28px}.was-tut .pe label{font-size:11.5px;min-height:30px;gap:6px}.was-tut .pe input{width:15px;height:15px}.was-tut .pe .n{font-size:11px}.was-tut button.b{min-height:34px;line-height:34px;padding:0 14px;font-size:13px;border-radius:5px}.was-tut .x{top:6px;right:6px;width:34px;height:34px;font-size:21px}.was-tut button.b.pular{background:none;border:0;color:#8d96a0;font-weight:500;font-size:11.5px;padding:0 4px;min-height:30px;line-height:30px;text-decoration:underline;text-underline-offset:3px}.was-tut button.b.pular:hover{background:none;color:#fff}@media (max-width:699px){.was-tut .corpo{padding:12px 42px 4px 14px}.was-tut .pe{padding:4px 10px 8px 14px}.was-tut .pe label{width:auto;margin-right:auto}.was-tut .bts{width:auto}.was-tut .bts .b{flex:none}}'+
'.wasmapa .was-tut-ajuda{all:unset;box-sizing:border-box;position:absolute;z-index:5;left:50%;bottom:20px;transition:left .3s;min-width:44px;height:44px;padding:0 16px 0 6px;border-radius:22px;background:rgba(5,8,12,.82);border:1px solid rgba(255,255,255,.22);color:#fff;display:inline-flex;align-items:center;gap:9px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.45);white-space:nowrap}'+'.wasmapa .was-tut-ajuda .ic{flex:none;width:30px;height:30px;border-radius:50%;background:#b90000;display:inline-flex;align-items:center;justify-content:center;font:700 17px/1 Montserrat,system-ui,sans-serif}'+'.wasmapa .was-tut-ajuda .tx{font:600 13px/1 Montserrat,system-ui,sans-serif;letter-spacing:.01em}'+'@media (max-width:699px){.wasmapa .was-tut-ajuda{padding:0;width:44px;justify-content:center}.wasmapa .was-tut-ajuda .tx{display:none}}'+
'.wasmapa .was-tut-ajuda:hover,.wasmapa .was-tut-ajuda:focus-visible{background:#b90000;outline:none}';
document.head.appendChild(st);
// ---- montagem ----
let raiz,cx,svg,vu,el,pt,bs,an,an2,i=-1,fim=false,alvoAtual=null,rafAte=0,raf=0;
const NS='http://www.w3.org/2000/svg';
function mk(t,c){const e=document.createElementNS(NS,t);if(c)e.setAttribute('class',c);return e}
function montar(){
  raiz=document.createElement('div');raiz.className='was-tut';
  svg=mk('svg');vu=mk('path','vu');an2=mk('rect','anel2');an=mk('rect','anel');el=mk('path','elastico');bs=mk('circle','base');pt=mk('circle','ponta');
  bs.setAttribute('r','4');pt.setAttribute('r','7');svg.append(vu,an2,an,el,bs,pt);
  cx=document.createElement('div');cx.className='cx centro';cx.setAttribute('role','dialog');cx.setAttribute('aria-modal','true');cx.tabIndex=-1;
  raiz.append(svg,cx);document.body.appendChild(raiz);
  svg.addEventListener('click',e=>e.stopPropagation());
  document.addEventListener('keydown',tecla,true);
  addEventListener('resize',agenda);
}
function tecla(e){if(!raiz)return;if(e.key===' '||e.code==='Space'){e.stopPropagation();return}if(e.key==='ArrowRight'||e.key==='ArrowLeft')e.stopPropagation();if(e.key==='Escape'){e.preventDefault();e.stopPropagation();fechar()}else if(e.key==='ArrowRight'&&!/INPUT/.test(e.target.tagName)){e.preventDefault();ir(i+1)}else if(e.key==='ArrowLeft'&&!/INPUT/.test(e.target.tagName)){e.preventDefault();ir(i-1)}}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function html(){
  const nunca=localStorage.getItem(CH)==='nunca';
  const pe=(ant,prox,n)=>'<div class="barra"><i style="width:'+(n==null?(fim?100:0):Math.round((n+1)/T*100))+'%"></i></div><div class="pe"><label><input type="checkbox" class="nunca"'+(nunca?' checked':'')+'> '+esc(TX.nunca)+'</label>'+
    (n!=null?'<span class="n">'+esc(TX.passo.replace('{n}',n+1).replace('{t}',T))+'</span>':'')+'<span class="bts">'+(ant?'<button type="button" class="b sec ant">'+esc(ant)+'</button>':'')+'<button type="button" class="b pri prox">'+esc(prox)+'</button></span></div>';
  if(i<0&&!fim)return '<button type="button" class="x" aria-label="'+esc(TX.fechar)+'">×</button><div class="corpo"><p class="k">'+esc(TX.k)+'</p><h2 id="was-tut-h">'+esc(TX.ti)+'</h2><p class="t">'+esc(TX.tx)+'</p><ol class="mapa-passos">'+TX.s.map((s,k)=>'<li><b>'+(k+1)+'</b>'+esc(s[0])+'</li>').join('')+'</ol></div>'+pe(TX.pular,TX.ir,null).replace('class="b sec ant"','class="b sec pular"');
  if(fim)return '<button type="button" class="x" aria-label="'+esc(TX.fechar)+'">×</button><div class="corpo"><p class="k">'+esc(TX.k)+'</p><h2 id="was-tut-h">'+esc(TX.fti)+'</h2><p class="t">'+esc(TX.ftx)+'</p></div>'+pe(TX.ant,TX.fimb,null);
  const s=TX.s[i];return '<button type="button" class="x" aria-label="'+esc(TX.fechar)+'">×</button><div class="corpo"><p class="k">'+esc(TX.k)+'</p><h2 id="was-tut-h">'+esc(s[0])+'</h2><p class="t">'+esc(s[1])+'</p></div>'+pe(TX.ant,i===T-1?TX.prox:TX.prox,i);
}
function ligar(){cx.setAttribute('aria-labelledby','was-tut-h');
  cx.querySelector('.x').onclick=fechar;
  const ck=cx.querySelector('.nunca');ck.onchange=()=>{try{ck.checked?localStorage.setItem(CH,'nunca'):localStorage.removeItem(CH)}catch(e){}};
  const pu=cx.querySelector('.pular');if(pu)pu.onclick=fechar;
  const a=cx.querySelector('.ant');if(a)a.onclick=()=>ir(fim?T-1:i-1);
  cx.querySelector('.prox').onclick=()=>{if(fim)fechar();else ir(i+1)};
  setTimeout(()=>{const b=cx.querySelector('.prox');b&&b.focus({preventScroll:true})},60)}
let ocupado=false;
async function ir(k){if(ocupado)return;ocupado=true;try{
  if(k<-1)k=-1;
  if(k>=T){fim=true;i=T;alvoAtual=null;if(!cron()){await fecharFicha();await fecharGaveta()}render();return}
  fim=false;i=k;alvoAtual=null;
  if(i>=0){await PASSOS[i].antes();alvoAtual=PASSOS[i].alvo()}else if(!cron()){await fecharFicha();await fecharGaveta()}
  render()}finally{ocupado=false}}
function render(){cx.innerHTML=html();ligar();cx.classList.toggle('centro',i<0||fim);cx.classList.toggle('lado',!(i<0||fim));posicionar(true)}
function caixa(){const P=palco().getBoundingClientRect();let l=P.left,t=Math.max(P.top,0),r=P.right,b=Math.min(P.bottom,innerHeight);
  if(cron()){const lp=$('.wt-lp'),br=$('.wt-bar');if(lp&&lp.offsetWidth&&getComputedStyle(lp).display!=='none'){const q=lp.getBoundingClientRect();if(q.right<l+(r-l)*.6)l=Math.max(l,q.right)}if(br&&br.offsetHeight){const q=br.getBoundingClientRect();if(q.top>t+(b-t)*.4)b=Math.min(b,q.top)}}
  return {l,t,r,b,w:r-l,h:b-t}}
function posicionar(anima){
  const P=caixa(),cel=P.w<700;let x,y,w,h,ar=null;
  const mede=(ww)=>{const tr=cx.style.transition;cx.style.transition='none';cx.style.width=ww+'px';const v=cx.offsetHeight;cx.style.transition=tr;return v};
  if(alvoAtual&&alvoAtual.getBoundingClientRect){const r=alvoAtual.getBoundingClientRect();ar=visivel(r);if(!(r.width||r.height))ar=null}
  if(fim){w=cel?Math.min(P.w-24,400):Math.min(400,Math.round(P.w*.4));cx.style.height='auto';cx.style.maxHeight=(P.h-24)+'px';h=Math.min(mede(w),P.h-24);x=P.l+(P.w-w)/2;y=P.t+(P.h-h)/2}
  else if(i<0){w=cel?Math.min(P.w-24,400):Math.min(460,Math.round(P.w*.42));cx.style.height='auto';cx.style.maxHeight=(P.h-24)+'px';h=Math.min(mede(w),P.h-24);x=P.l+(P.w-w)/2;y=P.t+(P.h-h)/2}
  else if(cel){w=P.w-24;x=P.l+12;cx.style.height='auto';cx.style.maxHeight=Math.round(P.h*.38)+'px';const hh=Math.min(mede(w),P.h*.38);
    const cy=ar?(ar.top+ar.bottom)/2:P.t;y=cy>P.t+P.h*.5?P.t+12:P.b-hh-12;h=hh}
  else{w=Math.round(Math.min(330,Math.max(270,P.w*.22)));cx.style.height='auto';cx.style.maxHeight=(P.h-40)+'px';const hh=Math.min(mede(w),P.h-40);h=hh;
    const cxm=ar?(ar.left+ar.right)/2:P.l;const esq=cxm>P.l+P.w/2;
    // lateral oposta ao recurso; se o painel lateral estiver aberto daquele lado, fica fora dele
    const margem=Math.max(24,P.w*.05);x=esq?P.l+margem:P.r-margem-w;
    if(esq&&gavetaAberta()){const g=$('.wasmapa .col-esq');if(g){const gr=g.getBoundingClientRect();if(gr.width)x=Math.max(x,gr.right+margem)}}
    if(!esq&&fichaAberta()){const f=$('.wasmapa .ficha.janela').getBoundingClientRect();x=Math.min(x,f.left-margem-w)}
    const cy=ar?(ar.top+ar.bottom)/2:P.t+P.h/2;y=Math.max(P.t+20,Math.min(P.b-h-20,cy-h/2))}
  cx.style.width=w+'px';cx.style.left=x+'px';cx.style.top=y+'px';
  rafAte=performance.now()+(anima?650:0);if(!raf)raf=requestAnimationFrame(desenha)}
function agenda(){if(raiz)posicionar(false)}
function desenha(){raf=0;if(!raiz)return;
  const W=innerWidth,H=innerHeight;svg.setAttribute('viewBox','0 0 '+W+' '+H);
  let d='M0 0H'+W+'V'+H+'H0Z';
  const c=cx.getBoundingClientRect();
  let ar=null;if(alvoAtual&&alvoAtual.getBoundingClientRect){const r=alvoAtual.getBoundingClientRect();if(r.width||r.height)ar=visivel(r)}
  if(ar){const m=8,x0=ar.left-m,y0=ar.top-m,x1=ar.right+m,y1=ar.bottom+m,rr=12;
    d+='M'+(x0+rr)+' '+y0+'H'+(x1-rr)+'Q'+x1+' '+y0+' '+x1+' '+(y0+rr)+'V'+(y1-rr)+'Q'+x1+' '+y1+' '+(x1-rr)+' '+y1+'H'+(x0+rr)+'Q'+x0+' '+y1+' '+x0+' '+(y1-rr)+'V'+(y0+rr)+'Q'+x0+' '+y0+' '+(x0+rr)+' '+y0+'Z';
    for(const a of [an,an2]){a.setAttribute('x',x0);a.setAttribute('y',y0);a.setAttribute('width',x1-x0);a.setAttribute('height',y1-y0);a.setAttribute('rx',rr);a.style.display=''}
    // linha elástica: da borda do painel do tutorial até a borda do recurso
    const acx=(x0+x1)/2,acy=(y0+y1)/2,ccx=c.left+c.width/2,ccy=c.top+c.height/2;
    let sx,sy,ex,ey,hor=Math.abs(acx-ccx)>Math.abs(acy-ccy)*.9;
    if(hor){sx=acx>ccx?c.right:c.left;sy=Math.max(c.top+28,Math.min(c.bottom-28,acy));ex=acx>ccx?x0:x1;ey=Math.max(y0+6,Math.min(y1-6,sy))}
    else{sy=acy>ccy?c.bottom:c.top;sx=Math.max(c.left+28,Math.min(c.right-28,acx));ey=acy>ccy?y0:y1;ex=Math.max(x0+6,Math.min(x1-6,sx))}
    const dx=ex-sx,dy=ey-sy,dist=Math.hypot(dx,dy),fl=Math.min(120,dist*.45);
    const c1=hor?[sx+Math.sign(dx)*fl,sy]:[sx,sy+Math.sign(dy)*fl],c2=hor?[ex-Math.sign(dx)*fl,ey+(dy===0?-dist*.12:0)]:[ex+(dx===0?dist*.12:0),ey-Math.sign(dy)*fl];
    const path='M'+sx+' '+sy+'C'+c1[0]+' '+c1[1]+' '+c2[0]+' '+c2[1]+' '+ex+' '+ey;
    if(el.getAttribute('d')!==path){el.setAttribute('d',path);el.style.display=dist>6?'':'none'}
    bs.setAttribute('cx',sx);bs.setAttribute('cy',sy);pt.setAttribute('cx',ex);pt.setAttribute('cy',ey);bs.style.display=pt.style.display=dist>6?'':'none';
    if(!desenha.ult||desenha.ult!==i){desenha.ult=i;const len=el.getTotalLength?el.getTotalLength():0;el.style.transition='none';el.style.strokeDasharray=len;el.style.strokeDashoffset=len;el.getBoundingClientRect();el.style.transition='stroke-dashoffset .6s ease .15s';el.style.strokeDashoffset=0;setTimeout(()=>{el.style.strokeDasharray='none'},900)}
  }else{for(const a of [an,an2,el,bs,pt])a.style.display='none';desenha.ult=null}
  vu.setAttribute('d',d);
  if(performance.now()<rafAte)raf=requestAnimationFrame(desenha)}
function poeModo(m){MODO=m==='cronologico'?'cronologico':'geografico';TX=cron()?TXC:TXG;PASSOS=cron()?PASSOSC:PASSOSG;T=PASSOS.length;CH=cron()?CHC:CHG}
function abrir(m){if(raiz)return;if(typeof m!=='string')m=document.documentElement.classList.contains('was-tempo')?'cronologico':'geografico';poeModo(m);montar();i=-1;fim=false;alvoAtual=null;(async()=>{if(!cron()){await fecharFicha();await fecharGaveta()}render()})()}
const autoJa={};
function auto(m){m=m==='cronologico'?'cronologico':'geografico';if(autoJa[m]||raiz)return;autoJa[m]=1;let nunca=false;try{nunca=localStorage.getItem(m==='cronologico'?CHC:CHG)==='nunca'||/[?&]semtutorial/.test(location.search)}catch(e){}if(!nunca)setTimeout(()=>abrir(m),600)}
async function fechar(){if(!raiz)return;document.removeEventListener('keydown',tecla,true);removeEventListener('resize',agenda);raiz.remove();raiz=null;if(cron())return;await fecharFicha();if(!(document.documentElement.classList.contains('was-cel')&&innerHeight>innerWidth))await abrirGaveta();const b=$('.wasmapa .abrir-gaveta');b&&b.blur&&b.blur()}
// v85: botão "?" embaixo, no centro da tela (alinhado ao logo); se não couber, no meio entre "Camadas e busca" e o botão Globo/Mapa plano
function posAjuda(){const b=$('.wasmapa .was-tut-ajuda'),ar=$('.wasmapa .mapa-area');if(!b||!ar)return;const A=ar.getBoundingClientRect();if(!A.width)return;
  const vis=e=>{if(!e)return null;const r=e.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(e).visibility!=='hidden'?r:null};
  const g=vis($('.wasmapa .abrir-gaveta')),gv=PALCO2()&&PALCO2().classList.contains('gaveta')?vis($('.wasmapa .col:not(.fora)')):null,pj=vis(globo());
  let esq=A.left,dir=A.right;if(g)esq=Math.max(esq,g.right);if(gv&&gv.width<A.width*0.8)esq=Math.max(esq,gv.right);if(pj)dir=Math.min(dir,pj.left);
  const w=b.offsetWidth||44;let x=innerWidth/2-A.left-w/2;if(x<esq-A.left+8||x+w>dir-A.left-8){x=(esq+dir)/2-A.left-w/2;x=Math.max(esq-A.left+8,Math.min(x,dir-A.left-w-8))}
  const base=pj||g;const y=base?A.bottom-base.bottom:20;b.style.left=Math.round(x)+'px';b.style.bottom=Math.round(y)+'px'}
function PALCO2(){return document.getElementById('palco')}
function botaoAjuda(){const c=$('.wasmapa .mapa-area');if(!c||!$('.wasmapa .ctrl'))return false;if(c.querySelector('.was-tut-ajuda'))return true;const b=document.createElement('button');b.type='button';b.className='was-tut-ajuda';b.innerHTML='<span class="ic" aria-hidden="true">?</span><span class="tx">'+esc(TXG.ajuda)+'</span>';b.setAttribute('aria-label',TXG.ajuda);b.title=TXG.ajuda;b.onclick=()=>abrir('geografico');c.appendChild(b);
  let raf=0;const ag=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;posAjuda()})};addEventListener('resize',ag);
  const mo=new MutationObserver(ag);const pl=PALCO2();if(pl)mo.observe(pl,{attributes:true,attributeFilter:['class']});const f=document.getElementById('ficha');if(f)mo.observe(f,{attributes:true,attributeFilter:['hidden','class']});
  for(const t of [0,400,1200,3000])setTimeout(ag,t);document.addEventListener('transitionend',ag,true);return true}
window.wasTutorial={abrir,fechar,auto,versao:'2.0.0'};
// início: espera o mapa e as camadas
let tent=0;(function inicio(){if(!botaoAjuda()||!$('.wasmapa .abrir-gaveta')||!$('#camadasAv')){if(++tent<120)return setTimeout(inicio,250);return}
  const tempo=/[?&]modo=tempo/.test(location.search)||document.documentElement.classList.contains('was-tempo');if(tempo)return;
  let nunca=false;try{nunca=localStorage.getItem(CHG)==='nunca'||/[?&]semtutorial/.test(location.search)||/[?&]f=/.test(location.search)}catch(e){}
  autoJa.geografico=1;
  if(nunca){(async()=>{await fecharFicha();if(!(document.documentElement.classList.contains('was-cel')&&innerHeight>innerWidth))await abrirGaveta()})()}else setTimeout(abrir,400)})();
})();
