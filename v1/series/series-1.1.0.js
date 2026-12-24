/* series 1.1.0 (24/12/2026, chat 74): = 1.0.0 + página de entrada de O Tribunal da História (/court-of-history), com a etiqueta da balança no lugar do selo. Sobreviventes e Mistérios seguem iguais (podem ficar no 1.0.0). Nunca editar: fazer versão nova. Desfazer: series-1.0.0.js. Guia: ferramentas/tribunal/APLICAR.md */
(function () {
  'use strict';
  var RAIZ = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var m = location.pathname.match(/^(?:\/(en|es|fr))?\/(survivors|unsolved-mysteries|court-of-history)\/?$/); if (!m) return;
  var LG = m[1] || 'pt', PRE = m[1] ? '/' + m[1] : '', SERIE = m[2];
  var SELO = { aberto: /^(em aberto|open|abierto|ouvert|non résolu)/i, quase: /^(quase|nearly|almost|casi|presque)/i, disputa: /^(em disputa|disputed|en disputa|contesté|débattu)/i };
  /* a balança: o texto vem do CMS, na língua da página; daqui sai só o desenho. "Quase todos de um lado" começa como o selo "Quase resolvido", por isso a lista depende da série */
  var BAL = { empate: /^(empate|a tie|tie|égalité)/i, pende: /^(pende|tips|se inclina|penche)/i, todos: /^(quase todos|almost all|casi todos|presque tous)/i, criterio: /^(depende|depends|dépend)/i };
  var HOJE = { pt: 'A balança hoje: ', en: 'The scales today: ', es: 'La balanza hoy: ', fr: 'La balance aujourd’hui\u00a0: ' }[LG];
  function balanca(x, t) {
    x.classList.remove('ds-meta'); x.classList.add('sr-bal'); if (!t) { x.hidden = true; x.style.display = 'none'; return; }
    for (var k in BAL) if (BAL[k].test(t)) { x.classList.add('sr-b-' + k); break; }
    var s = document.createElement('span'); s.className = 'sr-lido'; s.textContent = HOJE; x.insertBefore(s, x.firstChild);
  }
  function foto(a) {
    if (a.querySelector('.ds-card-img')) return;
    var f = a.getAttribute('data-foto'), s = a.getAttribute('data-slug'), i = document.createElement('img');
    if (!f && !/\/mishaps\//.test(a.getAttribute('href'))) { a.classList.add('sr-sem'); return; }
    i.className = 'ds-card-img'; i.alt = ''; i.loading = 'lazy'; i.decoding = 'async'; i.width = 800; i.height = 450;
    i.onerror = function () { i.onerror = null; if (f && i.src !== f) i.src = f; else { i.remove(); a.classList.add('sr-sem'); } };
    i.src = f ? f.replace(/-1600\.webp$/, '-800.webp') : RAIZ + 'series/cards/' + s + '-800.webp';
    a.insertBefore(i, a.firstChild);
  }
  function monta() {
    var sec = document.getElementById('casos'); if (!sec || sec.getAttribute('data-pronto')) return; sec.setAttribute('data-pronto', '1');
    /* a segunda lista (histórias que moram em /mishaps) continua a grade da primeira */
    var gr = [].slice.call(sec.querySelectorAll('.w-dyn-items'));
    gr.slice(1).forEach(function (g) { while (g.firstElementChild) gr[0].appendChild(g.firstElementChild); (g.closest('.w-dyn-list') || g).hidden = true; });
    var itens = [];
    [].forEach.call(sec.querySelectorAll('a.ds-card[data-slug]'), function (a) {
      var s = a.getAttribute('data-slug'), h = (a.getAttribute('href') || '').replace(/^https?:\/\/[^\/]+/, '').replace(/[?#].*$/, ''), pasta = /(^|\/)mishaps(\/|$)/.test(h) ? 'mishaps' : SERIE;
      a.setAttribute('href', PRE + '/' + pasta + '/' + s);
      foto(a);
      var x = a.querySelector('[data-selo]'), t = x && x.textContent.trim();
      if (x && SERIE === 'court-of-history') balanca(x, t);
      else if (x) { x.classList.remove('ds-meta'); x.classList.add('sr-selo'); if (!t) x.hidden = true; else for (var k in SELO) if (SELO[k].test(t)) x.classList.add('sr-' + k); }
      var n = a.querySelector('.dw-card-h'), im = a.querySelector('.ds-card-img');
      itens.push({ '@type': 'ListItem', position: itens.length + 1, url: location.origin + PRE + '/' + pasta + '/' + s, name: n ? n.textContent.trim() : s, image: im ? im.src : undefined });
    });
    var u = location.origin + PRE + '/' + SERIE, h1 = document.querySelector('h1'), nome = h1 ? h1.textContent.trim() : document.title, d = document.querySelector('meta[name="description"]');
    var j = { '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': u + '#webpage', url: u, name: nome, description: d ? d.content : undefined, inLanguage: LG === 'pt' ? 'pt-BR' : LG,
      isPartOf: { '@id': 'https://www.worldadventuresociety.org/#website' }, publisher: { '@id': 'https://www.worldadventuresociety.org/#organization' },
      breadcrumb: { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: { pt: 'Início', en: 'Home', es: 'Inicio', fr: 'Accueil' }[LG], item: location.origin + (PRE || '/') }, { '@type': 'ListItem', position: 2, name: nome, item: u }] },
      mainEntity: { '@type': 'ItemList', numberOfItems: itens.length, itemListElement: itens } };
    var st = document.createElement('script'); st.type = 'application/ld+json'; st.id = 'sr-ld'; st.textContent = JSON.stringify(j).replace(/</g, '\\u003c'); document.head.appendChild(st);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', monta); else monta();
})();
