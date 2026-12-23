/* Listas de equipamento WAS 1.0.0 (23/12/2026, chat 73, pedido do Alberto 20h50). Página /packing-lists (e /en, /es, /fr).
   Dados: <base>/v1/listas/dados-1.json (gerado por ferramentas/servicos/listas/dados.py). As marcas ficam só no aparelho da pessoa. Montar: ferramentas/servicos/monta.py. Desfazer: tirar a linha deste script do rodapé. */
(function () {
  'use strict';
  if (window.__wasListas) return; window.__wasListas = 1;
  /* ---------- comum aos serviços Plano e Listas (ferramentas/servicos/comum.js) ---------- */
  var RAIZ = 'https://was-mapa-dados.albertoandrich.workers.dev/', LG = ['pt', 'en', 'es', 'fr'], path = location.pathname, L = 0, PRE = '', LOC = 'pt-BR', el;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function nb(s) { return L === 3 ? String(s).replace(/ ([?!:;])/g, '\u00a0$1') : String(s); }
  function T(a) { return nb(a[L]); }
  function E(a) { return esc(T(a)); }
  function q(s) { return el.querySelector(s); }
  function qa(s) { return [].slice.call(el.querySelectorAll(s)); }
  function dt(s) { var d = new Date(s + 'T12:00:00Z'); return isNaN(d) ? s : d.toLocaleDateString(LOC, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }); }
  function css(ID) {
    var N = ':not(#sv_a):not(#sv_b):not(#sv_c):not(#sv_d):not(#sv_e):not(#sv_f)', D = 'html' + N + ' #' + ID, C = 'html[data-tema="claro"]' + N + ' #' + ID, PT = 'html' + N + ':not(#sv_g):not(#sv_h) #' + ID;
    function r(s, d, c) { return D + s.replace(/, /g, ', ' + D + ' ') + '{' + d + '}' + (c ? C + s.replace(/, /g, ', ' + C + ' ') + '{' + c + '}' : ''); }
    var UNE = 'html' + N, UNC = 'html[data-tema="claro"]' + N, st = document.createElement('style');
    st.textContent = '@media screen{' + UNE + ' header.pg-avex-section,' + UNE + ' section.dw-section,' + UNE + ' body{background:#0d1117!important;border:0!important}' + UNC + ' header.pg-avex-section,' + UNC + ' section.dw-section,' + UNC + ' body{background:#e9e4d8!important;border:0!important}' + UNE + ' #' + ID + ' section{background:transparent!important}' + UNE + ' section.dw-section{padding-bottom:0!important}}' +
      r('', 'display:block;background:#0d1117!important;color:#e6edf3!important;padding:12px 0 56px;font-family:Lato,system-ui,sans-serif;font-size:17px;line-height:1.55;overflow-wrap:break-word', 'background:#e9e4d8!important;color:#1a1d21!important') +
      r(' *', 'box-sizing:border-box') + r(' [hidden]', 'display:none!important') + r(' .sv', 'max-width:1472px;margin:0 auto;padding:0 16px') +
      r(' h2, h3, h4', 'font-family:Montserrat,system-ui,sans-serif;font-weight:700;line-height:1.25;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' h2', 'font-size:clamp(23px,2.6vw,30px);margin:0 0 10px') + r(' h3', 'font-size:20px;margin:0 0 14px') + r(' h4', 'font-size:17px;margin:18px 0 8px') +
      r(' p, li, label, summary, legend, dt, dd', 'color:#e6edf3!important', 'color:#1a1d21!important') + r(' p', 'margin:0 0 12px;font-size:inherit;line-height:inherit;max-width:80ch') +
      r(' .sv-m', 'color:#aeb8c5!important;font-size:16px', 'color:#4a5360!important') +
      r(' a', 'color:#ff8a80!important;text-decoration:underline;text-underline-offset:3px', 'color:#a3180f!important') + r(' a:hover', 'color:#fff!important', 'color:#1a1d21!important') +
      r(' .sv-av', 'background:#1c2330!important;border:1px solid #e05a4f;border-radius:8px;padding:14px 18px;margin:12px 0 28px', 'background:#fff!important;border-color:#b90000') + r(' .sv-av p', 'margin:0;font-weight:700') +
      r(' .sv-c', 'background:#161b22!important;border:1px solid #2d3748;border-radius:10px;padding:20px 22px;margin:0 0 16px;min-width:0', 'background:#fff!important;border-color:#d8d1c2') + r(' .sv-c>:last-child', 'margin-bottom:0') +
      r(' .sv-bt', 'display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:9px 18px;border-radius:5px;border:2px solid #7b8798;background:#1c2330!important;color:#fff!important;font:700 16px/1.25 Montserrat,system-ui,sans-serif;text-align:center;text-decoration:none!important;cursor:pointer', 'background:#fff!important;color:#1a1d21!important;border-color:#757060') +
      r(' .sv-vm', 'background:#b90000!important;border-color:#b90000;color:#fff!important', 'background:#b90000!important;border-color:#b90000;color:#fff!important') +
      r(' .sv-bt:hover', 'background:#8f0000!important;border-color:#8f0000;color:#fff!important', 'background:#8f0000!important;border-color:#8f0000;color:#fff!important') +
      r(' .sv-bt:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, summary:focus-visible', 'outline:3px solid #ffb4ab;outline-offset:2px', 'outline-color:#7a0d0d') +
      r(' .sv-ac', 'display:flex;flex-wrap:wrap;gap:12px;margin:0 0 14px') +
      r(' input[type=text], input[type=tel], input[type=date], input[type=time], select, textarea', 'display:block;width:100%;min-height:48px;margin:0;padding:10px 12px;font:400 17px/1.35 Lato,system-ui,sans-serif;border:2px solid #7b8798;border-radius:8px;background:#0d1117!important;color:#e6edf3!important;color-scheme:dark;height:auto;box-shadow:none', 'background:#fff!important;color:#1a1d21!important;border-color:#757060;color-scheme:light') +
      r(' textarea', 'min-height:84px;resize:vertical') + r(' ::placeholder', 'color:#aeb8c5;opacity:1', 'color:#5a6270') +
      r(' input[type=checkbox]', 'appearance:auto;-webkit-appearance:checkbox;width:24px;height:24px;margin:0;flex:0 0 24px;accent-color:#b90000') +
      r(' .sv-ck', 'display:flex;gap:12px;align-items:flex-start;min-height:44px;padding:8px 0;cursor:pointer;font-weight:400;margin:0') +
      r(' details.sv-d', 'border:1px solid #2d3748;border-radius:10px;margin:0 0 12px;background:#161b22!important', 'background:#fff!important;border-color:#d8d1c2') +
      r(' details.sv-d>summary', 'min-height:56px;padding:15px 20px;cursor:pointer;font:700 18px/1.4 Montserrat,system-ui,sans-serif') + r(' details.sv-d>div', 'padding:0 20px 16px') +
      r(' .sv-er', 'color:#ffb4ab!important;font-weight:700;margin:8px 0 0', 'color:#8f1010!important') + r(' .sv-ok', 'font-weight:700;min-height:1.5em;margin:0') +
      r(' .sv-fo ul', 'list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 22px') + r(' .sv-fo a', 'display:inline-flex;align-items:center;min-height:44px') + r(' .sv-fo', 'font-size:16px;margin-top:20px') +
      r(' .li-es', 'font-size:22px') + r(' .li-tb', 'display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px') + r(' .li-tb button[aria-pressed="true"]', 'background:#b90000!important;border-color:#b90000!important;color:#fff!important', 'background:#b90000!important;border-color:#b90000!important;color:#fff!important') + r(' .li-to', 'display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;justify-content:space-between;border-bottom:1px solid #2d3748;padding-bottom:16px;margin-bottom:18px', 'border-color:#d8d1c2') + r(' .li-ba', 'height:8px;width:220px;max-width:100%;border-radius:4px;background:#2d3748;margin-top:8px;overflow:hidden', 'background:#d8d1c2') + r(' .li-ba i', 'display:block;height:100%;width:0;background:#e05a4f;transition:width .2s', 'background:#b90000') + r(' .li-folha h2:focus', 'outline:0') + r(' .li-g', 'margin:22px 0 0') + r(' .li-g ul', 'list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 28px') + r(' .li-g li', 'margin:0;padding:0;min-width:0') + r(' .li-g label', 'display:flex;gap:12px;align-items:flex-start;padding:10px 0;margin:0;cursor:pointer;font-weight:400') + r(' .li-x li', 'display:flex;gap:12px;padding:10px 0') + r(' .li-no', 'flex:0 0 24px;text-align:center;font-size:24px;line-height:1;font-weight:700;color:#ff8a80!important', 'color:#b90000!important') + r(' .li-g input', 'flex:0 0 24px;width:24px;height:24px;margin:0;accent-color:#b90000') + r(' .li-g b', 'display:block;font-weight:700') + r(' .li-g small', 'display:block;font-size:15px;line-height:1.45;color:#aeb8c5!important', 'color:#4a5360!important') + r(' .li-av', 'margin:22px 0 0;font-weight:700') + r(' .li-fe', 'display:none') + r(' .li-li', 'display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 12px') + '@media (max-width:767px){' + r(' .li-g ul', 'grid-template-columns:minmax(0,1fr)') + '}' + '@media print{' + D + ' .li-g{margin:8px 0 0!important}' + D + ' .li-g label,' + D + ' .li-x li{padding:2px 0!important}' + D + ' .li-g b{font-size:10.5pt!important}' + D + ' .li-g small{font-size:9pt!important;line-height:1.25!important}' + D + ' .li-g input{width:14px!important;height:14px!important;flex-basis:14px!important}' + D + ' .li-g li{break-inside:avoid}' + D + ' .li-fe{display:block!important;font-size:9pt!important}}' + '@media (max-width:600px){' + r(' .sv-c', 'padding:16px') + r(' .sv-ac .sv-bt', 'flex:1 1 100%') + '}' +
      '@media print{@page{margin:12mm}.sv-np{display:none!important}html,body{background:#fff!important;margin:0!important;padding:0!important;min-height:0!important;height:auto!important}' + PT + ', ' + PT + ' *{background:#fff!important;color:#000!important;border-color:#777!important;box-shadow:none!important}' + D + '{padding:0!important;font-size:11pt!important;line-height:1.35!important}' + D + ' .sv{padding:0!important;max-width:none!important}' + D + ' .sv-nt{display:none!important}' + D + ' a{text-decoration:none!important}}';
    document.head.appendChild(st);
  }
  /* na impressão some tudo o que não é a folha, inclusive cabeçalho e rodapé do site */
  function limpaFolha() { [].forEach.call(document.querySelectorAll('.sv-np'), function (n) { n.classList.remove('sv-np'); }); }
  function folha(n) { limpaFolha(); for (; n && n !== document.body; n = n.parentElement) [].forEach.call(n.parentElement.children, function (i) { if (i !== n && !/^(SCRIPT|STYLE)$/.test(i.tagName)) i.classList.add('sv-np'); }); }
  function copia(t, ok) {
    function velho() { var a = document.createElement('textarea'); a.value = t; a.style.cssText = 'position:fixed;left:-9999px'; document.body.appendChild(a); a.select(); var f = false; try { f = document.execCommand('copy'); } catch (e) { } a.remove(); ok(f); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { ok(true); }, velho); else velho();
  }
  function fontes(fs, d) { return '<div class="sv-fo sv-nt"><p class="sv-m" style="margin:0">' + E(['Fontes. Conferido em', 'Sources. Checked on', 'Fuentes. Comprobado el', 'Sources. Vérifié le']) + ' ' + esc(dt(d)) + '</p><ul>' + fs.map(function (f) { return '<li><a href="' + esc(f[1]) + '" target="_blank" rel="noopener">' + esc(f[0]) + '</a></li>'; }).join('') + '</ul></div>'; }
  function ld(nome, desc, fs, d, faq) {
    var o = location.origin, u = o + path.replace(/\/$/, ''), j = { '@context': 'https://schema.org', '@type': 'WebPage', '@id': u + '#webpage', url: u, name: nome, description: desc, inLanguage: LOC, lastReviewed: d, citation: fs.map(function (f) { return { '@type': 'WebPage', name: f[0], url: f[1] }; }), breadcrumb: { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: T(['Início', 'Home', 'Inicio', 'Accueil']), item: o + (PRE || '/') }, { '@type': 'ListItem', position: 2, name: nome, item: u }] }, publisher: { '@type': 'Organization', name: 'World Adventure Society', url: o + '/' } };
    var s = document.createElement('script'); s.type = 'application/ld+json'; s.textContent = JSON.stringify(j).replace(/</g, '\\u003c'); document.head.appendChild(s);
  }
  function comeca(ID, svg) {
    el = document.getElementById(ID) || document.querySelector('[data-recordes="pagina"]'); if (!el) return false;
    el.id = ID; el.removeAttribute('data-recordes'); var dl = LG.indexOf(el.getAttribute('data-lang')), m = path.match(/^\/(en|es|fr)(\/|$)/);
    L = dl >= 0 ? dl : m ? LG.indexOf(m[1]) : 0; PRE = L ? '/' + LG[L] : ''; LOC = ['pt-BR', 'en-GB', 'es-ES', 'fr-FR'][L]; el.setAttribute('lang', ['pt-BR', 'en', 'es', 'fr'][L]);
    css(ID); var i = document.querySelector('.ds-head-icon'); if (i) { i.removeAttribute('srcset'); i.alt = ''; i.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">' + svg + '</svg>'); }
    window.addEventListener('afterprint', limpaFolha); return true;
  }

  var DATA = '2026-12-23', GUARDA = 'was-listas-1', J = null, AT = null, M = {};
  var TIT = ['Listas de equipamento para aventura', 'Adventure packing lists', 'Listas de equipo para la aventura', 'Listes d’équipement pour l’aventure'];
  var DES = ['O que levar em oito tipos de aventura, com o motivo de cada item. Marque o que já está na mochila e imprima.', 'What to take on eight kinds of adventure, and why. Tick off what is already packed, then print.', 'Qué llevar en ocho tipos de aventura y por qué. Marca lo que ya está en la mochila e imprime.', 'Quoi emporter pour huit types d’aventure, et pourquoi. Cochez ce qui est déjà dans le sac, puis imprimez.'];
  var G = [['Essencial', 'Essential', 'Esencial', 'Indispensable'], ['Segurança', 'Safety', 'Seguridad', 'Sécurité'], ['Conforto e cuidado', 'Comfort and care', 'Comodidad y cuidado', 'Confort et soin'], ['Deixe em casa', 'Leave at home', 'Déjalo en casa', 'À laisser chez vous']];
  var X = {
    esc: ['Escolha a aventura', 'Choose your adventure', 'Elige la aventura', 'Choisissez l’aventure'], pr: ['%a de %b na mochila', '%a of %b packed', '%a de %b en la mochila', '%a sur %b dans le sac'],
    imp: ['Imprimir ou salvar em PDF', 'Print or save as PDF', 'Imprimir o guardar en PDF', 'Imprimer ou enregistrer en PDF'], cop: ['Copiar a lista', 'Copy the list', 'Copiar la lista', 'Copier la liste'], lim: ['Desmarcar tudo', 'Untick all', 'Desmarcar todo', 'Tout décocher'],
    copiou: ['Lista copiada.', 'List copied.', 'Lista copiada.', 'Liste copiée.'], ncop: ['Não deu para copiar. Use o botão de imprimir.', 'Could not copy. Use the print button.', 'No se pudo copiar. Usa el botón de imprimir.', 'Impossible de copier. Utilisez le bouton d’impression.'],
    aviso: ['Esta lista é um ponto de partida. O lugar, a estação e o seu guia podem pedir mais. Equipamento não substitui treino.', 'This list is a starting point. The place, the season and your guide may call for more. Gear does not replace training.', 'Esta lista es un punto de partida. El lugar, la estación y tu guía pueden pedir más. El equipo no sustituye el entrenamiento.', 'Cette liste est un point de départ. Le lieu, la saison et votre guide peuvent en demander plus. Le matériel ne remplace pas la formation.'],
    marcas: ['Não indicamos marcas e não ganhamos com a compra de nada desta página.', 'We do not recommend brands and earn nothing from anything on this page.', 'No recomendamos marcas ni ganamos nada con lo que aparece en esta página.', 'Nous ne recommandons aucune marque et ne gagnons rien sur ce qui figure ici.'],
    plano: ['Fazer o plano “Se eu não voltar”', 'Make an “If I’m not back” plan', 'Hacer el plan «Si no vuelvo»', 'Faire le plan « Si je ne reviens pas »'], saude: ['Ver a saúde do viajante', 'See travel health', 'Ver la salud del viajero', 'Voir la santé du voyageur'],
    erro: ['A lista não carregou. Recarregue a página.', 'The list did not load. Reload the page.', 'La lista no se cargó. Recarga la página.', 'La liste ne s’est pas chargée. Rechargez la page.'], feito: ['Lista de worldadventuresociety.org/packing-lists', 'List from worldadventuresociety.org/packing-lists', 'Lista de worldadventuresociety.org/packing-lists', 'Liste de worldadventuresociety.org/packing-lists']
  };
  function acha(id) { return J.l.filter(function (l) { return l.id === id; })[0]; }
  function salva() { try { localStorage.setItem(GUARDA, JSON.stringify(M)); } catch (e) { } }
  function conta() { var l = AT, t = l.g[0].concat(l.g[1], l.g[2]), m = M[l.id] || {}, n = t.filter(function (i) { return m[i]; }).length; q('.li-pr').textContent = T(X.pr).replace('%a', n).replace('%b', t.length); q('.li-ba i').style.width = (100 * n / t.length) + '%'; }
  function mostra(id, foco) {
    AT = acha(id) || J.l[0]; var m = M[AT.id] || {};
    qa('.li-tb button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-l') === AT.id); });
    q('.li-corpo').innerHTML = '<div class="li-folha"><h2 tabindex="-1">' + E(AT.n) + '</h2><p>' + E(AT.f) + '</p>' + AT.g.map(function (g, n) {
      return '<section class="li-g' + (n === 3 ? ' li-x' : '') + '"><h3>' + E(G[n]) + '</h3><ul>' + g.map(function (i) { var it = J.i[i], tx = '<span><b>' + E(it[0]) + '</b><small>' + E(it[1]) + '</small></span>'; return '<li>' + (n === 3 ? '<span class="li-no" aria-hidden="true">×</span>' + tx : '<label><input type="checkbox" data-i="' + i + '"' + (m[i] ? ' checked' : '') + '>' + tx + '</label>') + '</li>'; }).join('') + '</ul></section>'; }).join('') + '<p class="li-av">' + E(X.aviso) + '</p><p class="li-fe">' + E(X.feito) + '</p></div>';
    q('.li-fo').innerHTML = fontes(AT.fo, DATA); q('.sv-ok').textContent = ''; conta(); if (foco) q('.li-corpo h2').focus({ preventScroll: true });
  }
  function texto() { var m = M[AT.id] || {}; return [T(AT.n).toUpperCase()].concat(AT.g.map(function (g, n) { return '\n' + T(G[n]).toUpperCase() + '\n' + g.map(function (i) { return (n === 3 ? '× ' : m[i] ? '[x] ' : '[ ] ') + T(J.i[i][0]); }).join('\n'); }), ['\n' + T(X.feito)]).join('\n'); }
  function iniciar() {
    if (!comeca('was-listas', '<path d="M20 18v-4a12 8 0 0 1 24 0v4"/><rect x="12" y="18" width="40" height="38" rx="8"/><path d="M12 34h40"/><path d="M23 45l6 6 12-12" stroke="#b90000" stroke-width="4"/>')) return;
    var tem = document.querySelector('h1') && !el.contains(document.querySelector('h1'));
    el.innerHTML = '<div class="sv">' + (tem ? '' : '<h1>' + E(TIT) + '</h1><p>' + E(DES) + '</p>') + '<h2 class="li-es">' + E(X.esc) + '</h2><div class="li-tb"></div><div class="sv-c"><div class="li-to"><div><strong class="li-pr" role="status"></strong><div class="li-ba"><i></i></div></div><div class="sv-ac"><button type="button" class="sv-bt sv-vm" data-a="imp">' + E(X.imp) + '</button><button type="button" class="sv-bt" data-a="cop">' + E(X.cop) + '</button><button type="button" class="sv-bt" data-a="lim">' + E(X.lim) + '</button></div></div><p class="sv-ok" role="status"></p><div class="li-corpo"></div></div><p class="li-li"><a class="sv-bt" href="' + PRE + '/trip-plan">' + E(X.plano) + '</a> <a class="sv-bt" href="' + PRE + '/travel-health">' + E(X.saude) + '</a></p><p class="sv-m">' + E(X.marcas) + '</p><div class="li-fo"></div></div>';
    try { M = JSON.parse(localStorage.getItem(GUARDA)) || {}; } catch (e) { M = {}; }
    fetch((window.WAS_SERV_BASE || RAIZ) + 'v1/listas/dados-1.json').then(function (r) { return r.json(); }).then(function (j) {
      J = j; q('.li-tb').innerHTML = J.l.map(function (l) { return '<button type="button" class="sv-bt" data-l="' + l.id + '" aria-pressed="false">' + E(l.n) + '</button>'; }).join('');
      mostra((location.hash || '').slice(1)); ld(T(TIT), T(DES), [].concat.apply([], J.l.map(function (l) { return l.fo; })).filter(function (f, i, a) { return a.findIndex(function (g) { return g[1] === f[1]; }) === i; }), DATA);
    }).catch(function () { q('.li-corpo').innerHTML = '<p>' + E(X.erro) + '</p>'; });
    el.addEventListener('change', function (e) { var i = e.target.getAttribute('data-i'); if (!i) return; var m = M[AT.id] = M[AT.id] || {}; if (e.target.checked) m[i] = 1; else delete m[i]; salva(); conta(); });
    el.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b || !J) return; var l = b.getAttribute('data-l'), a = b.getAttribute('data-a');
      if (l) { mostra(l, 1); try { history.replaceState(null, '', '#' + l); } catch (x) { } } if (a === 'imp') { folha(q('.li-folha')); window.print(); } if (a === 'cop') copia(texto(), function (ok) { q('.sv-ok').textContent = T(ok ? X.copiou : X.ncop); }); if (a === 'lim') { delete M[AT.id]; salva(); mostra(AT.id); } });
    window.addEventListener('beforeprint', function () { var f = q('.li-folha'); if (f) folha(f); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
