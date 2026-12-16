/* WAS — cartela "Heróis Invisíveis" na página Grandes exploradores 1.0.0 (16/12/2026, pedido do Alberto 09h19).
   Acrescenta um card depois do último card de categoria (#categorias .dw-cards), no mesmo formato dos outros,
   com os heróis publicados (pub true) do v1/herois/herois.json e link para /mundo-was/herois-invisiveis.
   Contagem calculada dos dados. Desfazer: remover o script registrado "wascartelaherois" da página e publicar o espelho. */
(function () {
  var D = document, L = (location.pathname.match(/^\/(en|es|fr)(\/|$)/) || [0, 'pt'])[1], R = L == 'pt' ? '' : '/' + L;
  var I = { pt: 0, en: 1, es: 2, fr: 3 }[L];
  var T = {
    h: ['Heróis Invisíveis', 'Invisible Heroes', 'Héroes Invisibles', 'Héros invisibles'][I],
    k: [' heróis', ' heroes', ' héroes', ' héros'][I],
    p: ['Cartógrafos, cientistas, guias, patronos e outros que tornaram as grandes explorações possíveis.',
        'Mapmakers, scientists, guides, patrons and others who made the great explorations possible.',
        'Cartógrafos, científicos, guías, mecenas y otros que hicieron posibles las grandes exploraciones.',
        'Cartographes, scientifiques, guides, mécènes et d’autres qui ont rendu possibles les grandes explorations.'][I],
    m: ['Ver a categoria Heróis Invisíveis', 'See the Invisible Heroes category', 'Ver la categoría Héroes Invisibles', 'Voir la catégorie Héros invisibles'][I]
  };
  function E(x) { return String(x).replace(/[&<>"]/g, function (c) { return '&#' + c.charCodeAt(0) + ';' }) }
  function run(d) {
    var g = D.querySelector('#categorias .dw-cards');
    if (!g || g.querySelector('[data-categoria="herois-invisiveis"]')) return;
    var h = (d.herois || []).filter(function (x) { return x.pub; }).map(function (x) {
      return { s: x.slug, n: (x.nome && (x.nome[I] || x.nome[0])) || x.slug };
    }).sort(function (a, b) { return a.n.localeCompare(b.n, L); });
    if (!h.length) return;
    var c = D.createElement('div');
    c.className = 'dw-card'; c.setAttribute('data-categoria', 'herois-invisiveis');
    c.innerHTML = '<div class="dw-kicker">' + h.length + T.k + '</div><h3 class="dw-card-h">' + T.h + '</h3><p class="dw-card-p">' + T.p + '</p><div class="dw-cat-list">' +
      h.map(function (x) { return '<a href="' + R + '/explorers/' + E(x.s) + '" class="dw-link">' + E(x.n) + '</a>'; }).join('') +
      '</div><a href="' + R + '/mundo-was/herois-invisiveis" class="dw-card-more">' + T.m + '</a>';
    g.appendChild(c);
  }
  fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/herois/herois.json?v=3')
    .then(function (r) { return r.json(); }).then(function (d) {
      if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', function () { run(d); }); else run(d);
    }).catch(function () {});
})();
