/* WAS · rodízio das capas da home · 1.0.1 (13/12/2026; 1.0.1 = a ordem escolhida é reaplicada depois que a faixa do Radar é criada e depois do carregamento, porque outros scripts mexem nas faixas; 1.0.0 = Alberto 18h37)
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
  var box = document.getElementById('materias-home'); if (!box) return;
  var park = document.getElementById('rodizio-reserva');
  if (!park) { park = document.createElement('div'); park.id = 'rodizio-reserva'; park.style.display = 'none'; box.parentNode.insertBefore(park, box.nextSibling); }
  var todos = [].slice.call(box.children).concat([].slice.call(park.children));
  var porCapa = {}, pool = [], nd = null;
  todos.forEach(function (b) {
    var n = b.getAttribute('data-capa');
    if (n) { porCapa[n] = b; if (!FIXAS_CAPA[n]) pool.push(b); }
    else if (!nd && b.querySelector('#neste-dia,[id^="neste-dia"]')) nd = b;
  });
  for (var i = pool.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
  var sorteio = [];
  ORDEM.forEach(function (s) { if (s === 'R') sorteio.push(pool.shift() || null); });
  function aplicar() {
    try {
      var order = [], k = 0;
      ORDEM.forEach(function (s) {
        var el = null;
        if (s === 'R') el = sorteio[k++];
        else if (s === 'nestedia') el = nd;
        else if (s.indexOf('capa:') === 0) el = porCapa[s.slice(5)];
        else el = document.getElementById(s.slice(1));
        if (el && order.indexOf(el) < 0) order.push(el);
      });
      var atual = [].slice.call(box.children);
      var extra = atual.filter(function (c) { return order.indexOf(c) < 0 && !c.hasAttribute('data-capa'); });
      atual.forEach(function (c) { if (order.indexOf(c) < 0 && c.hasAttribute('data-capa')) park.appendChild(c); });
      var alvo = order.concat(extra), igual = alvo.length === box.children.length && alvo.every(function (el, n) { return box.children[n] === el; });
      if (!igual) alvo.forEach(function (el) { box.appendChild(el); });
      document.documentElement.setAttribute('data-rodizio', order.map(function (el) { return el.getAttribute('data-capa') || el.id || 'nestedia'; }).join(','));
    } catch (e) { if (window.console) console.warn('rodizio', e); }
  }
  aplicar();
  function depois() { setTimeout(aplicar, 30); setTimeout(aplicar, 1500); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', depois); else depois();
  window.addEventListener('load', aplicar);
})();
