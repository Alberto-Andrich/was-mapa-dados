/* WAS · rodízio das capas da home · 1.0.0 (13/12/2026, Alberto 18h37)
   Antes era o bloco inline "was-rodizio-home-js" do rodapé da Home (cópia em backup-webflow/rodizio-capas-2026-12-13/).
   Regra do Alberto: depois do Mapa (fixo, fora desta lista), as seções fixas da home ficam SEMPRE separadas por
   uma grande reportagem sorteada; nenhuma reportagem se repete na mesma visita; só a Galeria pode vir colada
   em outra seção fixa (logo depois de Descobertas). A Linha do tempo fecha a home (fora desta lista).
   ORDEM: 'R' = uma grande reportagem sorteada; '#id' = seção fixa; 'capa:nome' = faixa fixa marcada com data-capa;
   'nestedia' = a faixa do Neste dia (sem id no Webflow).
   Reportagem nova: crie a faixa dentro de #materias-home com data-capa="nome"; ela entra no sorteio sozinha.
   Desfazer: no rodapé da Home, voltar o bloco antigo (backup-webflow/rodizio-capas-2026-12-13/rodizio-inline-antes.html). */
(function () {
  var ORDEM = ['R', '#faixa-radar', 'R', 'nestedia', 'R', '#faixa-destinos', 'R', 'capa:recordes', 'R',
    '#faixa-exploradores', 'R', '#faixa-livros', 'R', '#faixa-perrengues', 'R', '#faixa-descobertas', '#faixa-galeria', 'R'];
  var FIXAS_CAPA = { recordes: 1 };
  try {
    var box = document.getElementById('materias-home'); if (!box) return;
    var park = document.getElementById('rodizio-reserva');
    var todos = [].slice.call(box.children).concat(park ? [].slice.call(park.children) : []);
    var porCapa = {}, pool = [], nd = null;
    todos.forEach(function (b) {
      var n = b.getAttribute('data-capa');
      if (n) { porCapa[n] = b; if (!FIXAS_CAPA[n]) pool.push(b); }
      else if (!b.id && /faixa-secao/.test(b.className) && !nd) nd = b;
    });
    for (var i = pool.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
    var order = [];
    ORDEM.forEach(function (s) {
      var el = null;
      if (s === 'R') el = pool.shift() || null;
      else if (s === 'nestedia') el = nd;
      else if (s.indexOf('capa:') === 0) el = porCapa[s.slice(5)];
      else el = document.getElementById(s.slice(1));
      if (el && order.indexOf(el) < 0) order.push(el);
    });
    if (!park) { park = document.createElement('div'); park.id = 'rodizio-reserva'; park.style.display = 'none'; box.parentNode.insertBefore(park, box.nextSibling); }
    var extra = [];
    todos.forEach(function (c) { if (order.indexOf(c) < 0) { if (c.hasAttribute('data-capa')) park.appendChild(c); else extra.push(c); } });
    order.concat(extra).forEach(function (el) { box.appendChild(el); });
    document.documentElement.setAttribute('data-rodizio', order.map(function (el) { return el.getAttribute('data-capa') || el.id || 'nestedia'; }).join(','));
  } catch (e) { if (window.console) console.warn('rodizio', e); }
})();
