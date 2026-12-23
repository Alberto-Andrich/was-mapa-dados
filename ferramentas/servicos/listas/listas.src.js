/* Listas de equipamento WAS 1.0.0 (23/12/2026, chat 73, pedido do Alberto 20h50). Página /packing-lists (e /en, /es, /fr).
   Dados: <base>/v1/listas/dados-1.json (gerado por ferramentas/servicos/listas/dados.py). As marcas ficam só no aparelho da pessoa. Montar: ferramentas/servicos/monta.py. Desfazer: tirar a linha deste script do rodapé. */
(function () {
  'use strict';
  if (window.__wasListas) return; window.__wasListas = 1;
/*COMUM*/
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
