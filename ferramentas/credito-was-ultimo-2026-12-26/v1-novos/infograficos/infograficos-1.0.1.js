/* WAS infograficos 1.0.1 (26/12/2026) = 1.0.0 + imagens novas (nome com "-2"), com a WAS por último no crédito. Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/. Desfazer: voltar para 1.0.0. */
/* WAS infograficos 1.0.0 (26/12/2026): na Rota Polar (/world/polar-route) e em World by Land, troca as imagens antigas do Webflow pelas novas, da Cloudflare, na língua da página.
   Rota Polar: crédito "Igor Bely / Rota Polar / WAS", "A viagem em números" e "A viagem, dia a dia" (sem o mapa desenhado: a rota está no mapa da WAS). Mundo por Terra: 302 mil km. No celular (até 600 px) entram as versões em pé, de letra maior. Se a imagem nova não abrir, a antiga volta.
   Gerador e guia: ferramentas/sobras-2026-12-26/. Desfazer: tirar a linha do rodapé das duas páginas. Nunca editar depois de publicado: fazer versão nova. */
(function () {
  'use strict';
  if (window.__wasInfograficos) return; window.__wasInfograficos = 1;
  var B = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/infograficos/', m = location.pathname.match(/^\/(en|es|fr)(?:\/|$)/), L = m ? m[1] : 'pt', I = { pt: 0, en: 1, es: 2, fr: 3 }[L];
  /* nome antigo: [nome novo, largura, altura, texto alternativo nas 4 línguas (só onde muda)] */
  var A = {
    'rp2-numeros': ['rota-polar-numeros-2', 960, 870, ['A viagem em números. Dez números da viagem de Beto Pandiani e Igor Bely pela Passagem Noroeste, até Arctic Bay, em 2022: 3.100 km a vela e a pedal, em 46 dias', 'The voyage in numbers. Ten figures from Beto Pandiani and Igor Bely’s 2022 voyage in the Northwest Passage, to Arctic Bay: 3,100 km under sail and by pedal, in 46 days', 'El viaje en cifras. Diez cifras del viaje de Beto Pandiani e Igor Bely por el Paso del Noroeste, hasta Arctic Bay, en 2022: 3.100 km a vela y a pedal, en 46 días', 'Le voyage en chiffres. Dix chiffres du voyage de Beto Pandiani et Igor Bely dans le passage du Nord-Ouest, jusqu’à Arctic Bay, en 2022\u00a0: 3\u00a0100\u00a0km à la voile et aux pédales, en 46 jours']],
    'rp2-diario': ['rota-polar-dia-a-dia-2', 960, 428, ['A viagem, dia a dia. Linha do tempo de Tuktoyaktuk, em 19 de julho, a Arctic Bay, em 3 de setembro de 2022, com nove momentos', 'The voyage, day by day. Timeline from Tuktoyaktuk, on July 19, to Arctic Bay, on September 3, 2022, with nine moments', 'El viaje, día a día. Línea de tiempo de Tuktoyaktuk, el 19 de julio, a Arctic Bay, el 3 de septiembre de 2022, con nueve momentos', 'Le voyage, jour après jour. Frise de Tuktoyaktuk, le 19 juillet, à Arctic Bay, le 3 septembre 2022, en neuf moments']],
    'rp2-igloo': ['rota-polar-igloo-2', 960, 708], 'rp2-barcos': ['rota-polar-tres-barcos', 960, 1176], 'rp2-quatro': ['rota-polar-quatro-2', 960, 600],
    'mpt2-numeros': ['mundo-por-terra-numeros-2', 960, 804, ['Seis anos de estrada, em números. As duas voltas ao mundo somadas: 302 mil km, 103 países, 2.230 dias, 160 fronteiras e 32 mil litros de diesel', 'Six years on the road, in numbers. The two trips around the world combined: 302,000 km, 103 countries, 2,230 days, 160 border crossings and 32,000 litres of diesel', 'Seis años de carretera, en cifras. Las dos vueltas al mundo sumadas: 302 mil km, 103 países, 2.230 días, 160 fronteras y 32 mil litros de diésel', 'Six ans de route, en chiffres. Les deux tours du monde additionnés\u00a0: 302\u00a0000\u00a0km, 103 pays, 2\u00a0230 jours, 160 frontières et 32\u00a0000 litres de gazole']]
  };
  /* versão em pé, para o celular */
  var C = { 'rp2-numeros': ['rota-polar-numeros-celular-2', 540, 1360], 'rp2-diario': ['rota-polar-dia-a-dia-celular-2', 540, 1196], 'rp2-igloo': ['rota-polar-igloo-celular-2', 540, 1475], 'rp2-barcos': ['rota-polar-tres-barcos-celular', 540, 1658], 'rp2-quatro': ['rota-polar-quatro-celular-2', 540, 890] };
  for (var c in C) A[c].cel = C[c];
  var M = window.matchMedia ? matchMedia('(max-width: 600px)') : { matches: false };
  A['mpt2m-numeros'] = ['mundo-por-terra-numeros-celular-2', 540, 1200, A['mpt2-numeros'][3]];
  var R = /(rp2-(?:numeros|diario|igloo|barcos|quatro)|mpt2m?-numeros)-(?:pt|en|es|fr)/;
  function velho(s) { var x = R.exec(s || ''); return x && A[x[1]]; }
  function url(a, x) { return B + a[0] + '-' + L + '-' + a[1] * x + '.webp'; }
  function jogo(a) { return url(a, 1) + ' ' + a[1] + 'w, ' + url(a, 2) + ' ' + a[1] * 2 + 'w'; }
  function poe(i) {
    var a = i.__wasInfo, b = a.cel && M.matches ? a.cel : a; if (i.getAttribute('src') === url(b, 1)) return;
    i.setAttribute('sizes', '(max-width: 1100px) 96vw, 1080px'); i.setAttribute('srcset', jogo(b)); i.setAttribute('src', url(b, 1)); i.setAttribute('width', b[1] * 2); i.setAttribute('height', b[2] * 2); i.style.height = 'auto'; i.style.maxWidth = '100%';
  }
  function troca(i) {
    var s = i.getAttribute('src') || '', a = velho(s) || velho(i.getAttribute('srcset')) || velho(i.getAttribute('data-orig')); if (!a || i.__wasFalhou) return;
    var antes = { src: s, srcset: i.getAttribute('srcset'), sizes: i.getAttribute('sizes'), width: i.getAttribute('width'), height: i.getAttribute('height'), alt: i.getAttribute('alt'), style: i.getAttribute('style') };
    ['data-pt', 'data-en', 'data-es', 'data-fr', 'data-orig'].forEach(function (k) { if (velho(i.getAttribute(k))) { antes[k] = i.getAttribute(k); i.removeAttribute(k); } });
    i.onerror = function () {
      i.onerror = null; i.__wasFalhou = 1; i.__wasInfo = null;
      var p = i.parentNode; if (p && p.tagName === 'PICTURE') [].forEach.call(p.querySelectorAll('source'), function (f) { f.__wasFalhou = 1; if (f.__wasAntes) f.setAttribute('srcset', f.__wasAntes); });
      for (var k in antes) antes[k] == null ? i.removeAttribute(k) : i.setAttribute(k, antes[k]);
    };
    i.__wasInfo = a; poe(i); if (a[3]) i.alt = a[3][I];
  }
  function tudo() {
    [].forEach.call(document.querySelectorAll('picture source[srcset]'), function (s) { var v = s.getAttribute('srcset'), a = velho(v); if (a && !s.__wasFalhou) { s.__wasAntes = v; s.setAttribute('srcset', jogo(a)); } });
    [].forEach.call(document.images, troca);
    [].forEach.call(document.querySelectorAll('a[href*="rp2-"],a[href*="mpt2"]'), function (l) { var a = velho(l.getAttribute('href')); if (a) l.href = url(a, 2); });
  }
  function vira() { [].forEach.call(document.images, function (i) { if (i.__wasInfo) poe(i); }); }
  if (M.addEventListener) M.addEventListener('change', vira); else if (M.addListener) M.addListener(vira);
  tudo();
  /* outros scripts da página põem a língua e a versão de celular depois: refaz quando um nome antigo voltar */
  var t = 0; if (window.MutationObserver) new MutationObserver(function () { if (!t) t = setTimeout(function () { t = 0; tudo(); }, 30); }).observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['src', 'srcset'] });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tudo);
})();
