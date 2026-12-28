/* Links úteis 1.0.0 (28/12/2026, rascunho). Página /useful-links (e /en, /es, /fr).
   Todos os links já vêm no HTML (entrada-1.0.0-<língua>.html, posto pelo porteiro). Se não vierem, este script busca o mesmo corpo.
   Aqui só o filtro, que esconde e nunca apaga, e o ícone do cabeçalho. Endereço: ?por=atividade&v=mergulho e âncoras #antes #vespera #durante #sempre #curiosos.
   Gerado em ferramentas/links-uteis-2026-12-28/pagina. Desfazer: tirar a linha deste script. */
(function () {
  'use strict';
  if (window.__wasLinksUteis) return; window.__wasLinksUteis = 1;
  var s = document.currentScript, B = (s && s.src || '').split('/v1/')[0] || 'https://was-mapa-dados.albertoandrich.workers.dev';
  var l = (location.pathname.match(/^\/(en|es|fr)(?=\/|$)/) || [0, 'pt'])[1], n = 0;
  var ICONE = '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M27 37a11 11 0 0 1 0-15.600l8.500-8.500a11 11 0 0 1 15.600 15.600l-5 5"/><path d="M37 27a11 11 0 0 1 0 15.600l-8.500 8.500a11 11 0 0 1-15.600-15.600l5-5"/></svg>';
  function todos(r, q) { return [].slice.call(r.querySelectorAll(q)); }
  function icone() {
    var i = document.querySelector('.ds-head-icon'); if (!i) return;
    i.removeAttribute('srcset'); i.alt = ''; i.src = 'data:image/svg+xml,' + encodeURIComponent(ICONE);
  }
  function liga(el) {
    var jeitos = todos(el, '[data-jeito]'), fichas = todos(el, '[data-v]'), itens = todos(el, '.lu-li'), conta = el.querySelector('.lu-conta'), limpa = el.querySelector('.lu-limpa');
    var j = 'momento', v = '';
    function serve(i) {
      if (j === 'salva' || j === 'pro') return (' ' + (i.getAttribute('data-p') || '') + ' ').indexOf(' ' + j + ' ') > -1;
      if (!v) return true;
      if (j === 'momento') return i.closest('.lu-mo').id === v;
      return (' ' + i.getAttribute(j === 'assunto' ? 'data-s' : j === 'atividade' ? 'data-a' : 'data-l') + ' ').indexOf(' ' + v + ' ') > -1;
    }
    function pinta(guarda) {
      var a = 0;
      itens.forEach(function (i) { var ok = serve(i); i.hidden = !ok; if (ok) a++; });
      todos(el, '.lu-as').forEach(function (g) { g.hidden = !g.querySelector('.lu-li:not([hidden])'); });
      todos(el, '.lu-mo').forEach(function (g) { g.hidden = !g.querySelector('.lu-li:not([hidden])'); });
      jeitos.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-jeito') === j)); });
      todos(el, '[data-painel]').forEach(function (p) { p.hidden = p.getAttribute('data-painel') !== j; });
      fichas.forEach(function (b) { b.setAttribute('aria-pressed', String(b.closest('[data-painel]').getAttribute('data-painel') === j && b.getAttribute('data-v') === v)); });
      conta.textContent = conta.getAttribute('data-t').replace('%a', a).replace('%n', itens.length);
      limpa.hidden = a === itens.length;
      if (guarda) try {
        var u = new URL(location.href), q = u.searchParams, livre = j === 'momento' && !v;
        if (livre) { q.delete('por'); q.delete('v'); } else { q.set('por', j); if (v) q.set('v', v); else q.delete('v'); }
        u.hash = ''; history.replaceState(history.state, '', u.pathname + u.search);
      } catch (e) { }
    }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-jeito')) { j = b.getAttribute('data-jeito'); v = ''; pinta(true); }
      else if (b.hasAttribute('data-v')) { v = b.getAttribute('data-v'); pinta(true); }
      else if (b === limpa) { j = 'momento'; v = ''; pinta(true); el.querySelector('[data-jeito]').focus(); }
    });
    try {
      var q = new URLSearchParams(location.search), qj = q.get('por'), qv = q.get('v') || '';
      if (qj && jeitos.some(function (b) { return b.getAttribute('data-jeito') === qj; })) {
        j = qj; v = fichas.some(function (b) { return b.getAttribute('data-v') === qv && b.closest('[data-painel]').getAttribute('data-painel') === j; }) ? qv : '';
      }
    } catch (e) { }
    pinta(false);
  }
  function vai() {
    var el = document.getElementById('was-links-uteis');
    if (el) { icone(); liga(el); return; }
    var h = document.querySelector('header.pg-avex-section,.pg-avex-section'); if (!h) return;
    fetch(B + '/v1/links-uteis/entrada-1.0.0-' + l + '.html').then(function (r) { if (!r.ok) throw r.status; return r.text(); }).then(function (t) {
      if (!document.getElementById('was-links-uteis')) h.insertAdjacentHTML('afterend', t);
      icone(); liga(document.getElementById('was-links-uteis'));
      var a = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (a) a.scrollIntoView();
    }).catch(function () { if (!n) { n = 1; setTimeout(vai, 1500); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', vai); else vai();
})();
