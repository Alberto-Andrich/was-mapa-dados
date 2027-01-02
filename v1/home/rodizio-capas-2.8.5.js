/* 2.8.5 (2/1/2027, 10h20): = 2.8.4 + enquadramento da capa dos castelos. Desfazer: rodizio-capas-2.8.4.js. */
/* 2.8.4 (1/1/2027, 21h26, pedido do Alberto): = 2.8.3 + a capa dos Inuit no formato padrão. Desfazer: rodizio-capas-2.8.3.js. */
/* 2.8.3 (1/1/2027, 20h23): = 2.8.2 + capa nova de "Onde é o fim do mundo?", a Ilha Inacessível, escolhida pelo Alberto. */
/* 2.8.2 (1/1/2027, 19h22): = 2.8.1 + o lugar da foto do Alberto (perto do Monte Roraima, Venezuela). */
/* WAS · rodízio das capas da home · 2.8.1 (1/1/2027, pedidos do Alberto às 18h20 e 18h28) = 2.8.0 + os cumes do Everest inteiros e a foto nova de "Conservar não é preservar". Desfazer: rodizio-capas-2.8.0.js. */
/* WAS · rodízio das capas da home · 2.8.0 (1/1/2027) = 2.7.0 + as reportagens "Everest sem oxigênio" e "Conservar não é preservar", as duas mais novas. Desfazer: rodizio-capas-2.7.0.js. */
/* WAS · rodízio das capas da home · 2.7.0 (31/12/2026, pedido do Alberto às 20h40) = 2.6.0 + o painel do guia do Thistlegorm dá lugar ao do Tavurvur (Rabaul). Desfazer: rodizio-capas-2.6.0.js. */
/* WAS · rodízio das capas da home · 2.6.0 (29/12/2026, pedido do Alberto às 23h31 de 28/12) = 2.5.0 + a reportagem "Onde é o fim do mundo?", a mais nova no ar, no alto da home. Reportagem nova: uma linha em DATA e uma em NOVOS. Desfazer: rodizio-capas-2.5.0.js. */
/* WAS · rodízio das capas da home · 2.5.0 (28/12/2026) = 2.4.0 + a faixa dos Encontros (#faixa-encontros, do serie-home-1.6.0) depois de "Neste dia" e de uma capa, e mais uma reportagem do sorteio entre ela e "Para onde ir". Nada mais muda de ordem.
   Fonte: ferramentas/home-encontros-2026-12-28/monta.py. Guia: LEIA.md na mesma pasta. Desfazer: rodizio-capas-2.4.0.js. */
/* WAS · rodízio das capas da home · 2.4.0 (27/12/2026, pedido do Alberto às 13h47) = 2.3.0 + separação entre "Antes de sair de casa" e a capa seguinte:
   1) a faixa de serviços (#faixa-servicos) fica inteira em grafite, com fio vermelho embaixo, nos dois temas; as cores das outras faixas não mudam;
   2) a capa que vem logo depois dela ganha um cabeçalho de seção (quadrado vermelho + título): "Novo guia de destino", "Guia de destino" ou "Grande reportagem". Vale para qualquer capa que cair ali;
   3) essa capa é o primeiro guia de v1/home/guia-destaque-1.json (trocar o guia = mudar o .json, sem mexer aqui). Se o arquivo falhar, entra o Thistlegorm, como antes; se der certo, o Thistlegorm vai para o sorteio;
   4) o ⚠ do Alerta WAS dentro de botão vermelho fica branco (vem de v1/alerta/alerta-was-1.1.7.js, .aw-mk).
   Guia: ferramentas/home/SEPARACAO-2026-12-27.md. Histórico até a 2.3.0: no alto de rodizio-capas-2.3.0.js. Desfazer: rodizio-capas-2.3.0.js. */
/* 2.2.7 (20/12): no tablet (768 a 991 px) a classe .home-body do Designer tinha overflow:hidden e a página não rolava; agora só corta na horizontal. */
(function(){try{if(document.getElementById('was-home-rolagem'))return;var s=document.createElement('style');s.id='was-home-rolagem';s.textContent='@media (max-width:991px){body.home-body{overflow:visible!important;overflow-x:clip!important}}';(document.head||document.documentElement).appendChild(s)}catch(e){}})();
(function () {
  /* 2.0.3: o mosaico pode carregar depois deste arquivo; então a lista é filtrada também no momento em que for criada */
  var FORA_MOSAICO = ['lugar-carstensz-cume'];
  function filtra(D) { if (!D || !D.length) return D; for (var i = D.length - 1; i >= 0; i--) { var u = (D[i] && D[i][0]) || ''; if (FORA_MOSAICO.some(function (k) { return u.indexOf(k) >= 0; })) D.splice(i, 1); } return D; }
  if (window.__WASMOS_DADOS) { filtra(window.__WASMOS_DADOS); return; }
  try {
    var guardado;
    Object.defineProperty(window, '__WASMOS_DADOS', { configurable: true, enumerable: true,
      get: function () { return guardado; }, set: function (v) { guardado = filtra(v); } });
  } catch (e) {}
})();
(function () {
  var LG = (location.pathname.match(/^\/(en|es|fr)(?=\/|$)/) || [])[1] || 'pt', PF = LG === 'pt' ? '' : '/' + LG;
  var box = document.getElementById('materias-home'); if (!box) return;
  /* 2.7.0: o painel do Thistlegorm (que continua no Webflow) vira o do Tavurvur */
  (function () {
    var b = document.querySelector('[data-capa="thistlegorm"]'); if (!b) return;
    var U = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Tavurvur_volcano_edit-cb014569-', t = {
      pt: ['Guia de destino · Vulcão · Papua-Nova Guiné', 'Tavurvur: o vulcão que cobriu Rabaul de cinza', 'Em setembro de 1994, dois vulcões acordaram quase ao mesmo tempo e a cinza enterrou grande parte de Rabaul. A capital da província mudou de cidade. Na beira da baía, a areia é preta e morna, e a água sai do chão quente demais para tocar.', 'Coluna alta de cinza saindo do vulcão Tavurvur, em Rabaul, sob céu laranja, com o mar escuro na frente', 'Foto: Taro Taylor e Richard Bartz, CC BY 2.0, via Wikimedia Commons.'],
      en: ['Destination guide · Volcano · Papua New Guinea', 'Tavurvur: the volcano that buried Rabaul in ash', 'In September 1994, two volcanoes woke almost at the same time and ash buried much of Rabaul. The provincial capital moved to another town. At the edge of the bay the sand is black and warm, and water seeps from the ground too hot to touch.', 'Tall column of ash rising from Tavurvur volcano, in Rabaul, under an orange sky, with the dark sea in front', 'Photo: Taro Taylor and Richard Bartz, CC BY 2.0, via Wikimedia Commons.'],
      es: ['Guía de destino · Volcán · Papúa Nueva Guinea', 'Tavurvur: el volcán que cubrió Rabaul de ceniza', 'En septiembre de 1994, dos volcanes despertaron casi al mismo tiempo y la ceniza enterró gran parte de Rabaul. La capital de la provincia cambió de ciudad. Al borde de la bahía, la arena es negra y tibia, y el agua sale del suelo demasiado caliente para tocarla.', 'Columna alta de ceniza que sale del volcán Tavurvur, en Rabaul, bajo un cielo naranja, con el mar oscuro delante', 'Foto: Taro Taylor y Richard Bartz, CC BY 2.0, vía Wikimedia Commons.'],
      fr: ['Guide de destination · Volcan · Papouasie-Nouvelle-Guinée', 'Tavurvur : le volcan qui a couvert Rabaul de cendres', 'En septembre 1994, deux volcans se sont réveillés presque en même temps et les cendres ont enseveli une grande partie de Rabaul. La capitale de la province a changé de ville. Au bord de la baie, le sable est noir et tiède, et l’eau sort du sol trop chaude pour être touchée.', 'Haute colonne de cendres sortant du volcan Tavurvur, à Rabaul, sous un ciel orange, avec la mer sombre devant', 'Photo : Taro Taylor et Richard Bartz, CC BY 2.0, via Wikimedia Commons.']
    }[LG], q = function (c) { return b.querySelector(c); }, x = function (c, i) { var e = q(c); if (e) e.textContent = t[i]; };
    b.setAttribute('data-capa', 'tavurvur'); var sec = q('.capa-hero'); if (sec) sec.id = 'capa-tavurvur';
    var im = q('img.capa-img') || q('img'); if (im) { ['data-orig', 'onerror', 'sizes', 'width', 'height'].forEach(function (k) { im.removeAttribute(k); }); im.setAttribute('sizes', '(max-width:767px) 100vw, 1440px'); im.setAttribute('srcset', U + '800.webp 800w, ' + U + '1600.webp 1600w'); im.setAttribute('src', U + '1600.webp'); im.alt = t[3]; im.style.setProperty('object-position', '55% 30%', 'important'); }
    x('.capa-kicker', 0); x('.capa-titulo', 1); x('.capa-lead', 2); x('.capa-cred', 4);
    [].forEach.call(b.querySelectorAll('a[href*="ss-thistlegorm"]'), function (a) { a.setAttribute('href', PF + '/destinations/tavurvur-rabaul'); });
  })();
  var DATA = {
    'navegacao': ['r', '2026-11-25T16:49'], 'aeropostale': ['r', '2026-11-25T16:09'], 'socotra': ['r', '2026-11-25T21:53'],
    'inuit': ['r', '2026-11-26T02:13'], 'mundo-por-terra': ['r', '2026-11-26T02:54'], 'antartica': ['r', '2026-11-26T22:21'],
    'morcegos': ['r', '2026-11-28T00:07'], 'castelos': ['r', '2026-11-28T00:14'], 'joias-vivas': ['r', '2026-11-28T13:07'],
    'auroras': ['r', '2026-12-15T15:39'], 'astrofotografia': ['r', '2026-12-15T17:49'], 'navios-da-ciencia': ['r', '2026-12-19T07:03'], 'fim-do-mundo': ['r', '2026-12-27T19:46'], 'conservar-preservar': ['r', '2027-01-01T09:45'], 'everest-sem-oxigenio': ['r', '2027-01-01T09:46'],
    'etna': ['g', '2026-11-26T15:21'], 'aconcagua': ['g', '2026-11-26T15:42'], 'raja-ampat': ['g', '2026-11-26T15:44'],
    'kilimanjaro': ['g', '2026-11-26T15:46'], 'bwindi': ['g', '2026-11-26T15:49'], 'tavurvur': ['g', '2026-11-26T15:54']
  };
  var W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/';
  var NOVOS = {
    'everest-sem-oxigenio': { href: '/world/everest-without-oxygen', img: W + 'Mount_Everest_from_Kala_Patthar-acda0d66-1600.webp', pos: '66% 0%',
      pt: ["Grande reportagem · Montanha", "Everest sem oxigênio: quem repetiu Messner e Habeler", "Em 1978, dois homens chegaram ao topo respirando só o ar de lá. Desde então, só 226 dos 14.751 cumes foram assim. A reportagem conta quem foram, quanto custou e por que ainda se discute a conta.", "O Everest visto de Kala Patthar, no Nepal", "Foto: Matheus Hobold Sovernigo, CC BY-SA 4.0, via Wikimedia Commons."],
      en: ["Feature story · Mountains", "Everest without oxygen: who followed Messner and Habeler", "In 1978 two men reached the top breathing only the air up there. Since then, just 226 of 14,751 summits were made that way. Who they were, what it cost and why the count is still disputed.", "Everest seen from Kala Patthar, Nepal", "Photo: Matheus Hobold Sovernigo, CC BY-SA 4.0, via Wikimedia Commons."],
      es: ["Gran reportaje · Montaña", "Everest sin oxígeno: quién repitió lo de Messner y Habeler", "En 1978, dos hombres llegaron a la cima respirando solo el aire de allí. Desde entonces, solo 226 de las 14.751 cumbres fueron así. Quiénes fueron, cuánto costó y por qué aún se discute la cuenta.", "El Everest visto desde Kala Patthar, en Nepal", "Foto: Matheus Hobold Sovernigo, CC BY-SA 4.0, vía Wikimedia Commons."],
      fr: ["Grand reportage · Montagne", "Everest sans oxygène : qui a refait l’exploit de Messner et Habeler", "En 1978, deux hommes atteignent le sommet en ne respirant que l’air de là-haut. Depuis, seuls 226 des 14 751 sommets ont été faits ainsi. Qui étaient-ils, à quel prix et pourquoi le compte se discute encore.", "L’Everest vu de Kala Patthar, au Népal", "Photo : Matheus Hobold Sovernigo, CC BY-SA 4.0, via Wikimedia Commons."] },
    'conservar-preservar': { href: '/world/conservation-and-preservation', img: W + 'Alberto_Andrich_mata_cachoeira_20091029-1600.webp', pos: '84% 42%',
      pt: ["Grande reportagem · História natural", "Conservar não é preservar: seis palavras que a gente confunde", "Natureza, história natural, ecologia, conservação, preservação, sustentabilidade. De onde vem cada palavra, o que a lei do Brasil separa e o que muda para quem vai viajar.", "Mata perto do Monte Roraima, na Venezuela, vista do alto, com uma cachoeira", "Foto: Alberto Andrich / WAS."],
      en: ["Feature story · Natural history", "Conserving is not preserving: six words we keep mixing up", "Nature, natural history, ecology, conservation, preservation, sustainability. Where each word comes from, what Brazilian law tells apart and what it changes for travellers.", "Forest near Mount Roraima, Venezuela, seen from above, with a waterfall", "Photo: Alberto Andrich / WAS."],
      es: ["Gran reportaje · Historia natural", "Conservar no es preservar: seis palabras que confundimos", "Naturaleza, historia natural, ecología, conservación, preservación, sostenibilidad. De dónde viene cada palabra, qué separa la ley de Brasil y qué cambia para quien viaja.", "Selva cerca del monte Roraima, en Venezuela, vista desde lo alto, con una cascada", "Foto: Alberto Andrich / WAS."],
      fr: ["Grand reportage · Histoire naturelle", "Conserver n’est pas préserver : six mots que l’on confond", "Nature, histoire naturelle, écologie, conservation, préservation, durabilité. D’où vient chaque mot, ce que sépare la loi du Brésil et ce qui change pour qui voyage.", "Forêt près du mont Roraima, au Venezuela, vue d’en haut, avec une cascade", "Photo : Alberto Andrich / WAS."] },
    'fim-do-mundo': { href: '/world/where-is-the-end-of-the-world', img: W + 'Ilha_Inacessivel_Warrenmck_corte-1600.webp', pos: '50% 50%',
      pt: ['Grande reportagem · Lugares extremos', 'Onde é o fim do mundo? Os lugares mais remotos da Terra', 'Uma ilha com nove navios por ano, uma vila onde o correio chega de mula, um ponto no meio de Mato Grosso. O lugar muda conforme a régua, e a reportagem usa nove, com mapa e infográficos.', 'Ilha Inacessível, no arquipélago de Tristão da Cunha, sozinha no mar', 'Foto recortada: Warrenmck, CC BY-SA 4.0, via Wikimedia Commons.'],
      en: ['Feature story · Extreme places', 'Where is the end of the world? The remotest places on Earth', 'An island with nine ships a year, a village where the mail comes by mule, a spot in the middle of Mato Grosso. The answer depends on the yardstick, and this story uses nine, with a map and infographics.', 'Inaccessible Island, in the Tristan da Cunha archipelago, alone in the sea', 'Cropped photo: Warrenmck, CC BY-SA 4.0, via Wikimedia Commons.'],
      es: ['Gran reportaje · Lugares extremos', '¿Dónde está el fin del mundo? Los lugares más remotos de la Tierra', 'Una isla con nueve barcos al año, un pueblo donde el correo llega en mula, un punto en medio de Mato Grosso. El lugar cambia según la vara, y el reportaje usa nueve, con mapa e infografías.', 'La isla Inaccesible, en el archipiélago de Tristán de Acuña, sola en el mar', 'Foto recortada: Warrenmck, CC BY-SA 4.0, vía Wikimedia Commons.'],
      fr: ['Grand reportage · Lieux extrêmes', 'Où est le bout du monde\u00a0? Les lieux les plus isolés de la Terre', 'Une île où neuf navires passent par an, un village où le courrier arrive à dos de mule, un point au milieu du Mato Grosso. Le lieu change selon la mesure, et le reportage en utilise neuf, avec carte et infographies.', 'L’île Inaccessible, dans l’archipel de Tristan da Cunha, seule en mer', 'Photo recadrée\u00a0: Warrenmck, CC BY-SA 4.0, via Wikimedia Commons.'] },
    'navios-da-ciencia': { href: '/mundo-was/navios-da-ciencia', img: W + 'PSM_V57_D097_Hms_beagle_in_the_straits_of_magellan-5eef7f5f-1600.webp', pos: '50% 88%',
      pt: ['Grande reportagem · Ciência e navegação', 'Navios da ciência: os HMS que levaram Cook, Darwin e Hooker aos confins do mundo', 'Entre 1768 e 1876, navios da Marinha Real britânica levaram astrônomos, botânicos e um jovem Charles Darwin. Rotas, capitães, descobertas e fracassos do Endeavour ao Challenger.', 'O HMS Beagle no estreito de Magalhães, com o monte Sarmiento ao fundo, em desenho antigo', 'Desenho: R. T. Pritchett (1890), domínio público, via Wikimedia Commons.'],
      en: ['Feature story · Science and seafaring', 'Ships of science: the HMS vessels that took Cook, Darwin and Hooker to the ends of the Earth', 'Between 1768 and 1876, Royal Navy ships carried astronomers, botanists and a young Charles Darwin. Routes, captains, discoveries and failures, from Endeavour to Challenger.', 'HMS Beagle in the Strait of Magellan, with Mount Sarmiento behind, in an old drawing', 'Drawing: R. T. Pritchett (1890), public domain, via Wikimedia Commons.'],
      es: ['Gran reportaje · Ciencia y navegación', 'Barcos de la ciencia: los HMS que llevaron a Cook, Darwin y Hooker a los confines del mundo', 'Entre 1768 y 1876, barcos de la Marina Real británica llevaron astrónomos, botánicos y a un joven Charles Darwin. Rutas, capitanes, descubrimientos y fracasos, del Endeavour al Challenger.', 'El HMS Beagle en el estrecho de Magallanes, con el monte Sarmiento al fondo, en un dibujo antiguo', 'Dibujo: R. T. Pritchett (1890), dominio público, vía Wikimedia Commons.'],
      fr: ['Grand reportage · Science et navigation', 'Navires de la science : les HMS qui ont emmené Cook, Darwin et Hooker au bout du monde', 'De 1768 à 1876, des navires de la Royal Navy ont emmené astronomes, botanistes et un jeune Charles Darwin. Routes, capitaines, découvertes et échecs, de l’Endeavour au Challenger.', 'Le HMS Beagle dans le détroit de Magellan, avec le mont Sarmiento au fond, dans un dessin ancien', 'Dessin : R. T. Pritchett (1890), domaine public, via Wikimedia Commons.'] },
    auroras: { href: '/mundo-was/auroras', img: W + 'Aurora_borealis_over_Eielson_Air_Force_Base__Alaska-5c9837cc-1600.webp', pos: '50% 100%',
      pt: ['Grande reportagem · Céu e ciência', 'Auroras boreal e austral: quando o espaço acende o céu', 'O que são as auroras, por que brilham em verde e vermelho e quando ficam mais fortes. A reportagem ensina a ler o índice Kp e mostra onde ver a aurora boreal e a austral.', 'Aurora boreal verde sobre a Base Aérea de Eielson, no Alasca', 'Foto: Joshua Strang, Força Aérea dos EUA, domínio público, via Wikimedia Commons.'],
      en: ['Feature story · Sky and science', 'Auroras borealis and australis: when space lights up the sky', 'What auroras are, why they glow green and red and when they are strongest. The story explains how to read the Kp index and shows where to see the northern and southern lights.', 'Green northern lights over Eielson Air Force Base, Alaska', 'Photo: Joshua Strang, U.S. Air Force, public domain, via Wikimedia Commons.'],
      es: ['Gran reportaje · Cielo y ciencia', 'Auroras boreal y austral: cuando el espacio enciende el cielo', 'Qué son las auroras, por qué brillan en verde y rojo y cuándo son más fuertes. El reportaje enseña a leer el índice Kp y muestra dónde ver la aurora boreal y la austral.', 'Aurora boreal verde sobre la Base Aérea de Eielson, en Alaska', 'Foto: Joshua Strang, Fuerza Aérea de EE. UU., dominio público, vía Wikimedia Commons.'],
      fr: ['Grand reportage · Ciel et science', 'Aurores boréale et australe : quand l’espace allume le ciel', 'Ce que sont les aurores, pourquoi elles brillent en vert et en rouge et quand elles sont les plus fortes. Le reportage explique l’indice Kp et montre où voir les aurores boréale et australe.', 'Aurore boréale verte au-dessus de la base aérienne d’Eielson, en Alaska', 'Photo : Joshua Strang, US Air Force, domaine public, via Wikimedia Commons.'] },
    astrofotografia: { href: '/mundo-was/astrofotografia', img: W + 'ESO_-_Milky_Way-db692ce8-1600.webp',
      pt: ['Grande reportagem · Céu e ciência', 'Astrofotografia: como fotografar o céu noturno', 'Uma câmera comum num tripé vê mais estrelas do que o olho. A reportagem conta a história da astrofotografia e explica a escala de Bortle, a regra dos 500, o empilhamento de fotos e onde fotografar no Brasil.', 'A Via Láctea num panorama do céu inteiro', 'Foto: ESO/S. Brunier, CC BY 4.0, via Wikimedia Commons.'],
      en: ['Feature story · Sky and science', 'Astrophotography: how to photograph the night sky', 'An ordinary camera on a tripod sees more stars than the eye. The story tells the history of astrophotography and explains the Bortle scale, the 500 rule, image stacking and where to find dark skies.', 'The Milky Way in a panorama of the whole sky', 'Photo: ESO/S. Brunier, CC BY 4.0, via Wikimedia Commons.'],
      es: ['Gran reportaje · Cielo y ciencia', 'Astrofotografía: cómo fotografiar el cielo nocturno', 'Una cámara común sobre un trípode ve más estrellas que el ojo. El reportaje cuenta la historia de la astrofotografía y explica la escala de Bortle, la regla de 500, el apilado de fotos y dónde encontrar cielos oscuros.', 'La Vía Láctea en un panorama de todo el cielo', 'Foto: ESO/S. Brunier, CC BY 4.0, vía Wikimedia Commons.'],
      fr: ['Grand reportage · Ciel et science', 'Astrophotographie : photographier le ciel nocturne', 'Un appareil ordinaire sur un trépied voit plus d’étoiles que l’œil. Le reportage raconte l’histoire de l’astrophotographie et explique l’échelle de Bortle, la règle des 500, l’empilement et où trouver un ciel noir.', 'La Voie lactée dans un panorama du ciel entier', 'Photo : ESO/S. Brunier, CC BY 4.0, via Wikimedia Commons.'] }
  };
  var park = document.getElementById('rodizio-reserva');
  if (!park) { park = document.createElement('div'); park.id = 'rodizio-reserva'; park.style.display = 'none'; box.parentNode.insertBefore(park, box.nextSibling); }
  function todos() { return [].slice.call(box.children).concat([].slice.call(park.children)); }
  function porNome(n) { return todos().filter(function (b) { return b.getAttribute('data-capa') === n; })[0] || null; }

  /* monta os painéis novos copiando um painel de reportagem existente */
  function limpa(el) {
    [el].concat([].slice.call(el.querySelectorAll('*'))).forEach(function (e) {
      e.removeAttribute('data-wf-target'); e.removeAttribute('style'); e.removeAttribute('srcset'); e.removeAttribute('sizes');
    });
  }
  Object.keys(NOVOS).forEach(function (n) {
    if (porNome(n)) return;
    var mod = porNome('navegacao') || porNome('antartica') || porNome('castelos'); if (!mod) return;
    var d = NOVOS[n], t = d[LG] || d.pt, f = mod.cloneNode(true); limpa(f);
    f.setAttribute('data-capa', n); f.setAttribute('data-tipo', 'reportagem');
    var sec = f.querySelector('.capa-hero'); if (sec) sec.id = 'capa-' + n;
    var im = f.querySelector('img.capa-img') || f.querySelector('img');
    if (im) { im.setAttribute('src', d.img); im.setAttribute('alt', t[3]); im.setAttribute('loading', 'lazy'); im.removeAttribute('data-orig');  if (d.pos) im.style.setProperty('object-position', d.pos, 'important'); }
    var k = f.querySelector('.capa-kicker'); if (k) k.textContent = t[0];
    var h = f.querySelector('.capa-titulo'); if (h) h.textContent = t[1];
    var p = f.querySelector('.capa-lead'); if (p) p.textContent = t[2];
    var a = f.querySelector('a.dw-btn'); if (a) a.setAttribute('href', PF + d.href);
    var c = f.querySelector('.capa-cred'); if (c) c.textContent = t[4];
    park.appendChild(f);
  });

  /* 2.4.0: a vaga do guia novo. Nasce como cópia escondida de um painel de guia (mesma altura, a página não pula) e é preenchida com o .json */
  var reserva = porNome('tavurvur'), vaga = null;
  (function () {
    var mod = reserva || porNome('bwindi') || porNome('etna'); if (!mod || porNome('guia-destaque')) return;
    vaga = mod.cloneNode(true); limpa(vaga);
    vaga.setAttribute('data-capa', 'guia-destaque'); vaga.setAttribute('data-tipo', 'guia'); vaga.classList.add('wrc-guia', 'wrc-espera');
    var sec = vaga.querySelector('.capa-hero'); if (sec) sec.id = 'capa-guia-destaque';
    var im = vaga.querySelector('img.capa-img') || vaga.querySelector('img'); if (im) { im.removeAttribute('src'); im.removeAttribute('data-orig'); im.alt = ''; }
    [].forEach.call(vaga.querySelectorAll('a[href]'), function (a) { a.removeAttribute('href'); });
    park.appendChild(vaga);
  })();

  function tipo(b) {
    var n = b.getAttribute('data-capa'), dt = b.getAttribute('data-tipo');
    if (dt) return dt.charAt(0) === 'g' ? 'g' : 'r';
    if (DATA[n]) return DATA[n][0];
    var k = (b.querySelector('.capa-kicker') || {}).textContent || '';
    return /guia de destino|destination guide|gu[ií]a de destino|guide de destination/i.test(k) ? 'g' : 'r';
  }
  function data(b) { var n = b.getAttribute('data-capa'); return b.getAttribute('data-data') || (DATA[n] && DATA[n][1]) || '0'; }
  function embaralha(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  var nd = null, reps = [], guias = [];
  todos().forEach(function (b) {
    var n = b.getAttribute('data-capa');
    if (n) { if (n !== 'recordes') (tipo(b) === 'g' ? guias : reps).push(b); }
    else if (!nd && b.querySelector('#neste-dia,[id^="neste-dia"]')) nd = b;
  });
  var porData = function (a, b) { return data(b) < data(a) ? -1 : data(b) > data(a) ? 1 : 0; };
  guias = guias.filter(function (b) { return b !== vaga; });
  reps.sort(porData); guias.sort(porData);
  var R = reps.slice(0, 2).concat(embaralha(reps.slice(2)));
  var G = guias.slice(0, 2).concat(embaralha(guias.slice(2)));
  if (vaga) { /* 2.4.0: guia do .json primeiro; o penúltimo guia segue fixo; o Thistlegorm entra no sorteio */
    var fixo = guias.filter(function (b) { return b !== reserva; })[0];
    G = [vaga].concat(fixo || [], embaralha(guias.filter(function (b) { return b !== fixo; })));
  }
  /* 2.2.0: 6 vagas de cada tipo; sobra de um tipo cobre a falta do outro (sem repetir) */
  var sobraR = R.slice(11), sobraG = G.slice(6); /* 2.5.0: 11 reportagens e 6 guias */
  ['faixa-servicos', 'faixa-tribunal', 'faixa-planeje', 'faixa-sobreviventes', 'faixa-misterios', 'faixa-filmes', 'faixa-encontros'].forEach(function (id) { if (!document.getElementById(id)) { var d = document.createElement('div'); d.id = id; box.appendChild(d); } });
  function r(i) { return R[i] || sobraG.shift() || null; }
  function g(i) { return G[i] || sobraR.shift() || null; }
  var ORDEM = [r(0), '#faixa-servicos', g(0), '#faixa-radar', r(1), '#faixa-tribunal', g(1), 'nestedia', r(2), '#faixa-encontros', r(10), '#faixa-planeje', g(2), '#faixa-destinos',
    r(3), '#faixa-sobreviventes', r(4), 'capa:recordes', g(3), '#faixa-exploradores', r(5), '#faixa-misterios', r(6), '#faixa-livros',
    g(4), '#faixa-perrengues', r(7), '#faixa-filmes', g(5), '#faixa-descobertas', r(8), '#faixa-galeria', r(9)];


  var COR = { escuro: ['#11161d', '#000000', '#080b0f'], claro: ['#e9e4d8', '#f7f5f0', '#efece5'] };
  (function () {
    var P = 'html:not(#c1):not(#c2):not(#c3):not(#c4):not(#c5)', t = '';
    ['escuro', 'claro'].forEach(function (m) { COR[m].forEach(function (c, i) {
      t += P + '[data-tema="' + m + '"] [data-was-cor="' + (i + 1) + '"]{background-color:' + c + '!important}';
    }); });
    t += P + ' [data-was-cor] .capa-hero{background-color:transparent!important}';
    /* contraste nas cores novas (verificador 15/12 23h25): links vermelhos dos Grandes exploradores sobre preto, números das abas do Radar e créditos da Biblioteca */
    t += P + '[data-tema="escuro"] [data-was-cor] .ge-dd-k,' + P + '[data-tema="escuro"] [data-was-cor] .ge-dd-a,' + P + '[data-tema="escuro"] [data-was-cor] .ge-hi-a{color:#ef5a48!important}';
    t += P + '[data-tema="escuro"] [data-was-cor] .rdh-tab:not(.tc-btnr) sup,' + P + '[data-tema="escuro"] [data-was-cor] .lvh-txt [data-bib=cred],' + P + '[data-tema="escuro"] [data-was-cor] .lvh-cred{color:#8a939d!important}';
    t += P + '[data-tema="claro"] [data-was-cor] .lvh-txt [data-bib=cred],' + P + '[data-tema="claro"] [data-was-cor] .lvh-cred{color:#4a5361!important}';
    /* 2.1.1: nota de créditos da Galeria e números das abas dos Destinos */
    t += P + '[data-tema="claro"] [data-was-cor] .wmh-nota{color:#4a5361!important}';
    /* 2.2.1: dica das setas de Perrengues/Descobertas no tema claro */
    t += P + '[data-tema="claro"] [data-was-cor] .pgh-dica{color:#4a5361!important}';
    /* 2.2.2: no claro o bloco do Radar (#radar-home/.rdh) não cobre a cor do ciclo */
    t += P + '[data-tema="claro"] [data-was-cor] :is(#radar-home,.rdh):not([data-was-cor]){background-color:transparent!important}';
    t += P + '[data-tema="escuro"] [data-was-cor] .wmh-nota,' + P + '[data-tema="escuro"] [data-was-cor] .dsa-tab:not(.tc-btnr) sup{color:#8a939d!important}';
    /* 2.8.5: castelos com o cume da montanha e a bandeira da torre inteiros */
    t += '#capa-castelos .capa-img.capa-unica{object-position:50% 28%!important}';
    /* 2.8.4: Inuit no formato padrão dos painéis, com a montanha, os cães e pouco céu; no celular, as duas fotos panorâmicas em 2:1, para caberem inteiras */
    t += '#capa-inuit .capa-img.capa-unica{object-position:50% 11%!important;transform:none!important;scale:none!important}';
    t += '@media (max-width:767px){[data-capa="inuit"] .capa-mosaico.capa-unica,[data-capa="fim-do-mundo"] .capa-mosaico.capa-unica{height:auto!important;aspect-ratio:2/1!important;min-height:0!important;max-height:none!important}:is([data-capa="inuit"],[data-capa="fim-do-mundo"]) .capa-tile.capa-unica{height:100%!important}}';
    /* 2.2.6: perrengue de Xuanzang com os dois rostos no quadro */
    t += '.pgh-fig img[src*="Portrait_of_Xuanzang"]{object-position:50% 30%!important}';
    /* 2.4.0: ⚠ do Alerta WAS dentro de botão vermelho (era vermelho no vermelho) */
    t += P + ' :is(.dw-btn,.w-button) .aw-mk{color:#fff!important}';
    /* 2.4.0: faixa de serviços em grafite nos dois temas */
    var F = P + ' #faixa-servicos';
    t += F + '.wsh-fx{--tx:#fff;--sc:#dfe4ea;--mu:#c3cad4;--lk:#9ccaff;--ln:rgba(255,255,255,.17);--cd:#171c24;--hv:#0f1319;background-color:#2a323d!important;border-bottom:6px solid #b90000!important;padding-bottom:clamp(44px,5vw,76px)}';
    t += F + ' .wsh-sv a{box-shadow:none!important}';
    /* 2.4.0: cabeçalho de seção na capa que vem depois dela; os respiros da capa passam para o painel */
    var C = P + ' .wrc-tem';
    t += C + '{display:block!important;padding-top:clamp(44px,5vw,72px)!important}' + C + ' .capa-hero{margin-top:0!important;padding-top:0!important}' + C + ' .capa-mosaico{margin-top:0!important}';
    t += P + ' .wrc-cab{--t:#fff;--l:#7ab6ff;box-sizing:border-box;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 28px;width:calc(100% - 8vw);max-width:1440px;margin:0 auto clamp(18px,1.8vw,26px)}' + P + '[data-tema="claro"] .wrc-cab{--t:#1a1d21;--l:#8f140c}';
    t += P + ' .wrc-t{display:flex;align-items:center;gap:14px;min-width:0}' + P + ' .wrc-t svg{flex:none;box-sizing:border-box;width:44px;height:44px;padding:8px;background:#b90000!important;stroke:#fff!important;color:#fff!important}';
    t += P + ' .wrc-t h2{margin:0;padding:0;border:0;background:none;color:var(--t)!important;font:700 clamp(24px,2.3vw,34px)/1.18 Montserrat,system-ui,sans-serif;text-transform:none;text-align:left}';
    t += P + ' .wrc-cab a{display:inline-flex;align-items:center;min-height:44px;color:var(--l)!important;background:none!important;font:700 16px/1.3 Lato,system-ui,sans-serif;text-decoration:none!important}' + P + ' .wrc-cab a:hover{text-decoration:underline!important}' + P + ' .wrc-cab a:focus-visible{outline:3px solid var(--l);outline-offset:3px}';
    t += P + ' .wrc-espera .capa-hero{visibility:hidden}' + P + ' .wrc-guia img.capa-img{object-position:var(--wrc-p,50% 50%)!important}@media (max-width:767px){' + P + ' .wrc-guia img.capa-img{object-position:var(--wrc-pc,50% 50%)!important}}';
    var st = document.createElement('style'); st.id = 'was-rodizio-cores'; st.textContent = t; document.head.appendChild(st);
  })();
  function fundo(e) {
    var x = e;
    while (getComputedStyle(x).backgroundColor === 'rgba(0, 0, 0, 0)' && x.firstElementChild && x.firstElementChild.offsetHeight >= e.offsetHeight * 0.9) x = x.firstElementChild;
    return getComputedStyle(x).backgroundColor === 'rgba(0, 0, 0, 0)' ? e : x;
  }
  function pintar() {
    try {
      [].forEach.call(document.querySelectorAll('[data-was-cor]'), function (e) { e.removeAttribute('data-was-cor'); });
      var seq = [].slice.call(box.children), irmao = box.nextElementSibling;
      while (irmao) { if (irmao !== park && !/footer/i.test(irmao.className + irmao.tagName) && irmao.tagName !== 'SCRIPT') seq.push(irmao); irmao = irmao.nextElementSibling; }
      var n = 0;
      seq.forEach(function (e) { if (e.offsetHeight < 60 || getComputedStyle(e).display === 'none') return; fundo(e).setAttribute('data-was-cor', String((n % 3) + 1)); n++; });
    } catch (e) { if (window.console) console.warn('rodizio cores', e); }
  }
  /* 2.4.0: cabeçalho de seção na capa logo depois da faixa de serviços, seja ela qual for */
  var CAB = {
    novo: { pt: 'Novo guia de destino', en: 'New destination guide', es: 'Nueva guía de destino', fr: 'Nouveau guide de destination' },
    g: { pt: 'Guia de destino', en: 'Destination guide', es: 'Guía de destino', fr: 'Guide de destination' },
    r: { pt: 'Grande reportagem', en: 'Feature story', es: 'Gran reportaje', fr: 'Grand reportage' },
    todos: { pt: 'Ver todos os guias', en: 'See all guides', es: 'Ver todas las guías', fr: 'Voir tous les guides' },
    ig: '<path d="M7 15l16-6 18 6 16-6v40l-16 6-18-6-16 6zM23 9v40M41 15v40"/>',
    ir: '<path d="M47 19h7a4 4 0 0 1 4 4v28a5 5 0 0 1-10 0M47 51V9H6v43a4 4 0 0 0 4 4h43M15 19h23v11H15zM15 39h23M15 47h23"/>'
  };
  function cabecalho() {
    var f = document.getElementById('faixa-servicos'), p = f && f.nextElementSibling;
    if (p && !p.hasAttribute('data-capa')) p = null;
    todos().forEach(function (b) { if (b !== p && b.classList.contains('wrc-tem')) { b.classList.remove('wrc-tem'); b.removeChild(b.querySelector('.wrc-cab')); } });
    if (!p) return;
    var k = tipo(p), n = CAB[p === vaga ? 'novo' : k][LG], c = p.querySelector('.wrc-cab');
    if (c && c.getAttribute('data-n') === n) return;
    if (!c) { c = document.createElement('div'); c.className = 'wrc-cab'; p.insertBefore(c, p.firstChild); p.classList.add('wrc-tem'); }
    c.setAttribute('data-n', n);
    c.innerHTML = '<div class="wrc-t"><svg viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + (k === 'g' ? CAB.ig : CAB.ir) + '</svg><h2>' + n + '</h2></div>' + (k === 'g' ? '<a href="' + PF + '/guias-de-destino">' + CAB.todos[LG] + '&nbsp;→</a>' : '');
  }
  /* tira um painel da ordem e põe no lugar um guia que sobrou do sorteio */
  function cede(el) { var j = ORDEM.indexOf(el); if (j >= 0) ORDEM[j] = G.filter(function (b) { return b !== vaga && ORDEM.indexOf(b) < 0; })[0] || null; }
  function semLista(e) { /* o .json falhou: a vaga fica com o Thistlegorm, como na 2.3.0 */
    if (!vaga) return; if (window.console) console.warn('rodizio: guia-destaque', e);
    var i = ORDEM.indexOf(vaga), v = vaga, q = reserva || G.filter(function (b) { return b !== v; })[0]; vaga = null;
    if (q) cede(q); if (i >= 0) ORDEM[i] = q || null;
    aplicar(); if (v.parentNode) v.parentNode.removeChild(v);
  }
  function comLista(d) {
    var x = ((d && d.guias) || []).filter(function (g) { return g && /^[\w-]+$/.test(g.s) && /^[\w-]+$/.test(g.foto) && (g[LG] || []).length === 5; })[0]; if (!x) throw 'lista vazia';
    var t = x[LG], im = vaga.querySelector('img.capa-img') || vaga.querySelector('img'), h = PF + '/destinations/' + x.s;
    /* se esse guia já tem painel próprio na home, o painel sai: nada se repete */
    G.forEach(function (b) { if (b !== vaga && b.querySelector('a[href$="/destinations/' + x.s + '"]')) cede(b); });
    [['.capa-kicker', 0], ['.capa-titulo', 1], ['.capa-lead', 2], ['.capa-cred', 4]].forEach(function (c) { var e = vaga.querySelector(c[0]); if (e) e.textContent = t[c[1]]; });
    [].forEach.call(vaga.querySelectorAll('a'), function (a) { if (!a.closest('.wrc-cab')) a.setAttribute('href', h); });
    if (im) {
      im.style.setProperty('--wrc-p', x.pos || '50% 50%'); im.style.setProperty('--wrc-pc', x.posc || x.pos || '50% 50%');
      im.alt = t[3]; im.setAttribute('width', x.w); im.setAttribute('height', x.h); im.setAttribute('loading', 'lazy'); im.setAttribute('decoding', 'async');
      im.setAttribute('sizes', '(min-width:1566px) 1440px, 92vw'); im.setAttribute('srcset', W + x.foto + '-800.webp 800w, ' + W + x.foto + '-1600.webp ' + x.w + 'w'); im.setAttribute('src', W + x.foto + '-1600.webp');
    }
    vaga.setAttribute('data-guia', x.s); vaga.classList.remove('wrc-espera'); aplicar();
  }
  function lista() {
    if (!vaga) return;
    if (!window.fetch || !window.Promise) return semLista('navegador antigo');
    Promise.race([fetch(W.replace('leves-h/', 'home/guia-destaque-1.json')).then(function (r) { if (!r.ok) throw r.status; return r.json(); }), new Promise(function (o, n) { setTimeout(function () { n('demorou'); }, 6000); })]).then(comLista).catch(semLista);
  }
  function aplicar() {
    try {
      var order = [];
      ORDEM.forEach(function (s) {
        var el = null;
        if (s && typeof s === 'object') el = s;
        else if (s === 'nestedia') el = nd;
        else if (typeof s === 'string' && s.indexOf('capa:') === 0) el = porNome(s.slice(5));
        else if (typeof s === 'string') el = document.getElementById(s.slice(1));
        if (el && order.indexOf(el) < 0) order.push(el);
      });
      var atual = [].slice.call(box.children);
      var extra = atual.filter(function (c) { return order.indexOf(c) < 0 && !c.hasAttribute('data-capa'); });
      atual.forEach(function (c) { if (order.indexOf(c) < 0 && c.hasAttribute('data-capa')) park.appendChild(c); });
      var alvo = order.concat(extra), igual = alvo.length === box.children.length && alvo.every(function (el, n) { return box.children[n] === el; });
      if (!igual) alvo.forEach(function (el) { box.appendChild(el); });
      cabecalho(); pintar();
      document.documentElement.setAttribute('data-rodizio', order.map(function (el) { return el.getAttribute('data-capa') || el.id || 'nestedia'; }).join(','));
    } catch (e) { if (window.console) console.warn('rodizio', e); }
  }
  aplicar(); lista();
  function depois() { setTimeout(aplicar, 30); setTimeout(aplicar, 1500); setTimeout(pintar, 4000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', depois); else depois();
  window.addEventListener('load', aplicar);
})();
