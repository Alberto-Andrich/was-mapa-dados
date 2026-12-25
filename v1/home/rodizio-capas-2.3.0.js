/* WAS · rodízio das capas da home · 2.3.0 (24/12/2026, chat 75, pedido do Alberto 19h47) = 2.2.7 + ORDEM NOVA para o lançamento, com 6 faixas novas:
   serviços, Tribunal da História, para onde ir/calendário, Sobreviventes, Mistérios sem Resposta e Filmoteca. Uma capa (reportagem ou guia) entre cada duas faixas fixas,
   como ele pediu em 16/12: 16 capas (10 reportagens e 6 guias), sem repetir. As faixas novas são criadas aqui e preenchidas pelo serie-home-1.1.0.js.
   Guia: ferramentas/home/APLICAR-SERIES-HOME.md. Desfazer: rodizio-capas-2.2.7.js (e serie-home-1.0.0.js). */
/* WAS · rodízio das capas da home · 2.2.7 (20/12/2026 15h40, pedido do Alberto pela ferramenta Reenquadrar) = 2.2.6 + painel Navios da ciência
   enquadrado mais embaixo (object-position 50% 88%): aparecem as pessoas e corta mais dos mastros; e a home volta a rolar no tablet. Desfazer: voltar o src para rodizio-capas-2.2.6.js. */
/* 2.2.7 (20/12): no tablet (768 a 991 px) a classe .home-body do Designer tinha overflow:hidden e a página não rolava com a roda do mouse nem com o teclado; agora igual ao celular (só corta na horizontal). */
(function(){try{if(document.getElementById('was-home-rolagem'))return;var s=document.createElement('style');s.id='was-home-rolagem';s.textContent='@media (max-width:991px){body.home-body{overflow:visible!important;overflow-x:clip!important}}';(document.head||document.documentElement).appendChild(s)}catch(e){}})();
/* WAS · rodízio das capas da home · 2.2.6 (19/12/2026 09h41, pedido do Alberto às 09h39) = 2.2.5 + enquadramento da foto do perrengue
   "A água que ficou no deserto" (retrato de Xuanzang com o ajudante, MET, foto vertical) na faixa Perrengues da Aventura: o quadro 16:10
   com object-position 50% 60% mostrava o corpo e cortava o rosto do monge; agora 50% 30% mostra os dois rostos. A regra vai pelo
   nome do arquivo da imagem (.pgh-fig img[src*="Portrait_of_Xuanzang"]); a faixa é montada pelo serie-home 1.0.0. Testado no lugar.
   Desfazer: src do rodapé da Home para rodizio-capas-2.2.5.js.
   --- 2.2.5 ---
WAS · rodízio das capas da home · 2.2.5 (19/12/2026 09h28, pedido do Alberto às 09h22) = 2.2.4 + foto do painel "Inuit: viver onde
   o mar congela" (trenó de cães) inteira: o quadro largo (altura clamp 340–604 px) e o zoom de 1,18 da interação cortavam o trenó à
   esquerda e o cachorro da frente à direita (no celular, mais ainda). Agora o painel #capa-inuit segue a proporção da foto (3:2),
   sem zoom, foto centrada. Testado no lugar (Chrome, Home do espelho) antes do deploy.
   Desfazer: src do rodapé da Home para rodizio-capas-2.2.4.js.
   --- 2.2.4 ---
WAS · rodízio das capas da home · 2.2.4 (19/12/2026 08h50, pedido do Alberto às 08h47) = 2.2.3 + painel da grande reportagem
   "Navios da ciência" (/mundo-was/navios-da-ciencia, publicada em 19/12 07h03) em NOVOS e DATA: por ser a mais nova, entra na
   vaga 2 da Home (última grande reportagem); a Astrofotografia passa à vaga da penúltima. Foto: HMS Beagle no estreito de
   Magalhães (R. T. Pritchett, 1890, domínio público), a mesma da abertura da reportagem.
   Reportagem nova daqui em diante: somar uma linha em DATA e um painel em NOVOS (ou criar a faixa no Designer).
   Desfazer: src do rodapé da Home para rodizio-capas-2.2.3.js.
   --- 2.2.3 ---
   WAS · rodízio das capas da home · 2.2.3 (16/12/2026 23h30, pedido do Alberto às 23h15) = 2.2.2 + foto do painel das Auroras enquadrada
   por baixo (object-position 50% 100%): no computador o quadro largo cortava o chão com neve, as árvores e as luzes da base de Eielson;
   agora o chão aparece e corta-se um pouco da aurora em cima. Os painéis montados aqui (NOVOS) aceitam o campo pos.
   Desfazer: src do rodapé da Home para rodizio-capas-2.2.2.js.
   --- 2.2.2 ---
   WAS · rodízio das capas da home · 2.2.2 (16/12/2026 23h21, pedido do Alberto às 23h13) = 2.2.1 + Radar no tema claro: o bloco do Radar
   (#radar-home, classe .rdh, fundo próprio #0b0f14) era clareado pelo tema para #f7f5f0, a mesma cor do guia de destino logo acima, e cobria
   a cor do ciclo (Cor 3, #efece5) pintada na faixa. Agora, dentro de uma seção pintada pelo rodízio, o bloco fica transparente no tema claro
   e aparece a cor do ciclo. Conferido antes: só o Radar fugia do ciclo (as outras 20 seções estavam certas). No escuro nada muda.
   Desfazer: src do rodapé da Home para rodizio-capas-2.2.1.js.
   --- 2.2.1 ---
   WAS · rodízio das capas da home · 2.2.1 (16/12/2026 11h05) = 2.2.0 + contraste: com a ordem nova Perrengues caiu na Cor 1 e a dica
   "Use as setas para ver outros perrengues" (.pgh-dica) ficou 4,46 no tema claro; agora #4a5361 no claro. Desfazer: src para 2.2.0.
   --- 2.2.0 ---
   WAS · rodízio das capas da home · 2.2.0 (16/12/2026, pedido do Alberto às 09h50) = 2.1.1 com ORDEM NOVA (23 posições):
   1 Mapa da aventura (fora desta lista, antes de #materias-home) · 2 última grande reportagem · 3 último guia de destino ·
   4 Radar · 5 penúltima grande reportagem · 6 penúltimo guia · 7 Neste dia · 8 guia sorteado · 9 Destinos ·
   10 grande reportagem sorteada (a lista dele tinha esta linha em branco; entra reportagem para Destinos e Recordes não ficarem colados) ·
   11 Recordes · 12 guia sorteado · 13 Grandes exploradores · 14 reportagem sorteada · 15 Biblioteca · 16 guia sorteado ·
   17 Perrengues · 18 reportagem sorteada · 19 Descobertas · 20 guia sorteado · 21 Galeria · 22 reportagem sorteada ·
   23 Linha do tempo (fora desta lista, depois de #materias-home).
   "Último/penúltimo" = data de publicação: atributo data-data do painel ou tabela DATA (datas levantadas pela API do Webflow),
   do mais novo para o mais velho. Sorteios sem repetir nada que já apareceu. Precisa de 6 reportagens e 6 guias (há 11 e 6).
   Se um dia faltar guia (ou reportagem), a vaga recebe um painel sobrando do outro tipo, para nunca colar duas seções fixas;
   só se não sobrar nenhum painel a vaga some. Cores: ciclo de 3 recalculado (regra de ouro mantida); CSS de contraste da 2.1.1 igual.
   Desfazer: src do rodapé da Home para rodizio-capas-2.1.1.js (backup-webflow/home-ordem-23-2026-12-16/LEIA.md).
   --- 2.1.1 ---
   WAS · rodízio das capas da home · 2.1.1 (16/12/2026 09h55) = 2.1.0 + contraste: com a ordem nova a Galeria passou para a Cor 1
   e a nota "Créditos completos..." (.wmh-nota) ficou abaixo de 4,5 (claro 4,46; escuro 4,06). Agora #4a5361 no claro e #8a939d
   no escuro (mesmo padrão dos créditos da Biblioteca). Também os números das abas dos Destinos (.dsa-tab sup, 3,83 no escuro,
   problema antigo) em #8a939d. Desfazer: src do rodapé da Home para 2.1.0 (ou 2.0.3 para a ordem antiga).
   --- 2.1.0 ---
   WAS · rodízio das capas da home · 2.1.0 (16/12/2026 09h30, pedido do Alberto às 09h13) = 2.0.3 + nenhuma seção fixa
   colada em outra: entre Perrengues e Descobertas entra uma grande reportagem sorteada (R[4]) e entre Descobertas e Galeria
   um guia de destino sorteado (G[4]); a reportagem final passa a ser R[5]. Sem repetição (há 11 reportagens e 6 guias).
   Ordem: ... Biblioteca · P8 guia · Perrengues · P9 reportagem · Descobertas · P10 guia · Galeria · P11 reportagem · [Linha do tempo].
   Cores: o ciclo de 3 (2.0.1) é recalculado sobre a ordem nova, então a regra de ouro continua valendo.
   Desfazer: no rodapé da Home, voltar o src para rodizio-capas-2.0.3.js (backup-webflow/home-ordem-fixas-2026-12-16/LEIA.md).
   --- 2.0.3 ---
   WAS · rodízio das capas da home · 2.0.3 (15/12/2026 23h40) = 2.0.2, mas o filtro do mosaico também vale quando o mosaico carrega depois deste arquivo.
   --- 2.0.2 ---
   2.0.2 (15/12/2026 23h20) = 2.0.1 + tira da Galeria da home (mosaico wasmosaico) as fotos da lista FORA_MOSAICO,
   antes de o mosaico ser montado (ele monta no DOMContentLoaded e este arquivo roda antes, no rodapé). 23h15: montagem do cume do Carstensz (pedido do Alberto).
   Desfazer: voltar o src do rodapé para 2.0.1.
   --- 2.0.1 ---
   2.0.1 (15/12/2026 23h20) = 2.0.0 + cores de fundo em ciclo (regra do Alberto, 23h00: um painel nunca
   tem a cor do anterior nem do próximo). Depois do Mapa da aventura (cor 2), cada seção visível recebe Cor 1, Cor 2, Cor 3, Cor 1...
   até a Linha do tempo. Escuro: #11161d, #000000, #080b0f. Claro: #e9e4d8, #f7f5f0, #efece5. Desfazer: voltar o src do rodapé para 2.0.0.
   --- texto da 2.0.0 ---
   rodízio 2.0.0 (15/12/2026, pedido do Alberto às 21h49)
   Ordem da home (depois do Mapa, que fica fora desta lista; a Linha do tempo fecha a home, também fora):
     P1 última grande reportagem (fixa) · P2 penúltima grande reportagem (fixa) · Altos e baixos ·
     P3 último guia de destino (fixo) · Neste dia · P4 penúltimo guia (fixo) · Destinos de Aventura ·
     P5 reportagem sorteada · Recordes · P6 guia sorteado · Grandes exploradores · P7 reportagem sorteada ·
     Biblioteca · P8 guia sorteado · Perrengues · Descobertas · Galeria · P9 reportagem sorteada.
   Os sorteios nunca repetem o que já apareceu acima. "Matéria de capa" não existe mais: tudo é grande reportagem.
   Tipo e data de cada painel: tabela DATA abaixo (data de criação da página / do item no CMS). Painel novo:
   crie a faixa dentro de #materias-home com data-capa="nome" e, se quiser, data-tipo="guia|reportagem" e
   data-data="AAAA-MM-DDTHH:MM"; sem data-tipo, o tipo sai do rótulo (Guia de destino / Destination guide / Guía / Guide).
   Os painéis de Auroras e Astrofotografia são montados aqui, copiando a estrutura de um painel de reportagem
   da própria página (nas 4 línguas), porque ainda não existem no Webflow.
   Painéis vêm da página (15 + 2), não de lista do CMS: o limite de 100 itens do Webflow não se aplica.
   Desfazer: no rodapé da Home, voltar o src para rodizio-capas-1.0.1.js (backup-webflow/rodizio-capas-2026-12-15/LEIA.md). */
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
  var DATA = {
    'navegacao': ['r', '2026-11-25T16:49'], 'aeropostale': ['r', '2026-11-25T16:09'], 'socotra': ['r', '2026-11-25T21:53'],
    'inuit': ['r', '2026-11-26T02:13'], 'mundo-por-terra': ['r', '2026-11-26T02:54'], 'antartica': ['r', '2026-11-26T22:21'],
    'morcegos': ['r', '2026-11-28T00:07'], 'castelos': ['r', '2026-11-28T00:14'], 'joias-vivas': ['r', '2026-11-28T13:07'],
    'auroras': ['r', '2026-12-15T15:39'], 'astrofotografia': ['r', '2026-12-15T17:49'], 'navios-da-ciencia': ['r', '2026-12-19T07:03'],
    'etna': ['g', '2026-11-26T15:21'], 'aconcagua': ['g', '2026-11-26T15:42'], 'raja-ampat': ['g', '2026-11-26T15:44'],
    'kilimanjaro': ['g', '2026-11-26T15:46'], 'bwindi': ['g', '2026-11-26T15:49'], 'thistlegorm': ['g', '2026-11-26T15:54']
  };
  var W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/';
  var NOVOS = {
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
  reps.sort(porData); guias.sort(porData);
  var R = reps.slice(0, 2).concat(embaralha(reps.slice(2)));
  var G = guias.slice(0, 2).concat(embaralha(guias.slice(2)));
  /* 2.2.0: 6 vagas de cada tipo; sobra de um tipo cobre a falta do outro (sem repetir) */
  var sobraR = R.slice(10), sobraG = G.slice(6); /* 2.3.0: 10 reportagens e 6 guias */
  ['faixa-servicos', 'faixa-tribunal', 'faixa-planeje', 'faixa-sobreviventes', 'faixa-misterios', 'faixa-filmes'].forEach(function (id) { if (!document.getElementById(id)) { var d = document.createElement('div'); d.id = id; box.appendChild(d); } });
  function r(i) { return R[i] || sobraG.shift() || null; }
  function g(i) { return G[i] || sobraR.shift() || null; }
  var ORDEM = [r(0), '#faixa-servicos', g(0), '#faixa-radar', r(1), '#faixa-tribunal', g(1), 'nestedia', r(2), '#faixa-planeje', g(2), '#faixa-destinos',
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
    /* 2.2.5: painel dos Inuit com a foto inteira (3:2, sem zoom) */
    t += '#capa-inuit .capa-mosaico.capa-unica{height:auto!important;aspect-ratio:3/2!important;max-height:none!important}#capa-inuit .capa-tile.capa-unica{height:100%!important}#capa-inuit .capa-img.capa-unica{object-position:50% 50%!important;transform:none!important;scale:none!important}';
    /* 2.2.6: perrengue de Xuanzang com os dois rostos no quadro */
    t += '.pgh-fig img[src*="Portrait_of_Xuanzang"]{object-position:50% 30%!important}';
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
      pintar();
      document.documentElement.setAttribute('data-rodizio', order.map(function (el) { return el.getAttribute('data-capa') || el.id || 'nestedia'; }).join(','));
    } catch (e) { if (window.console) console.warn('rodizio', e); }
  }
  aplicar();
  function depois() { setTimeout(aplicar, 30); setTimeout(aplicar, 1500); setTimeout(pintar, 4000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', depois); else depois();
  window.addEventListener('load', aplicar);
})();
