/* WAS · contagens reais dos Destinos de Aventura na home · 1.0.4 (13/12/2026; 1.0.4 = Alberto 18h21: no tema claro, a barra vertical antes dos títulos das faixas da home (.home-galeria-head) fica no vermelho do site #a3180f; 1.0.3 = Alberto 18h19: título "Literatura recomendada" da home passa a "Biblioteca" nas 4 línguas; 1.0.2 = Alberto 17h50: no tema claro, Mapa da aventura com o fundo do Altos e baixos (#efece5) e Altos e baixos com o fundo claro do mapa (#f7f5f0); 1.0.1 = Alberto 17h50: no tema claro, o item ativo/hover do Índice de campo fica claro (antes faixa preta com texto apagado); 1.0.0 = Alberto 17h33)
   As abas (Todos, Ásia, ...) e o "5 de N" do índice mostram o total do CMS, lido do Worker
   (/v1/cms/contagens-1.json), e não só os 100 itens que a lista do Webflow carrega.
   Funciona nas 4 línguas (reconhece a região pelo nome). Se o Worker falhar, nada muda.
   Desfazer: tirar o <script> deste arquivo do head da Home e publicar só o espelho. */
(function () {
  try { var st = document.createElement('style'); st.id = 'was-dst-ativo-claro'; st.textContent = 'html[data-tema="claro"] #destinos-home .dst-item.is-active .dst-link{background:#fff!important}html[data-tema="claro"] #destinos-home .dst-item.is-active .dst-nome{color:#1a1d21!important}html[data-tema="claro"]:not(#w1):not(#w2):not(#w3) #mapa-da-aventura{background-color:#efece5!important}html[data-tema="claro"]:not(#w1):not(#w2):not(#w3) #faixa-radar .rdh{background-color:#f7f5f0!important}html[data-tema="claro"]:not(#w1):not(#w2):not(#w3) .home-galeria-head{border-left-color:#a3180f!important}'; (document.head || document.documentElement).appendChild(st); } catch (e) {}
  (function () {
    var L = (location.pathname.match(/^\/(en|es|fr)(?=\/|$)/) || [])[1] || 'pt';
    var N = { pt: 'Biblioteca', en: 'Library', es: 'Biblioteca', fr: 'Bibliothèque' }[L];
    function tit() { var f = document.getElementById('faixa-livros') || document.getElementById('livros-home'); var h = f && f.querySelector('.home-galeria-head'); if (h && h.textContent !== N) h.textContent = N; }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tit); else tit();
  })();
  var U = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/contagens-1.json', D = null;
  function regiao(v) {
    var s = (v || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    if (!s) return '';
    if (/centr/.test(s)) return 'América Central e Caribe';
    if (/sul|south|sur\b|sud\b/.test(s)) return 'América do Sul';
    if (/norte|north|nord/.test(s)) return 'América do Norte';
    if (/antar/.test(s)) return 'Antártida';
    if (/asi/.test(s)) return 'Ásia';
    if (/europ/.test(s)) return 'Europa';
    if (/ocean/.test(s)) return 'Oceania';
    if (/afri/.test(s)) return 'África';
    return v;
  }
  function conta(v) {
    var k = regiao(v);
    if (!k) return D.total && D.total.destinos;
    return D.por && D.por.destinosPorContinente && D.por.destinosPorContinente[k];
  }
  function apl() {
    if (!D) return;
    var tb = document.querySelectorAll('#destinos-home .dsa-tab'), sel = null;
    for (var i = 0; i < tb.length; i++) {
      var b = tb[i], s = b.querySelector('sup'), n = conta(b.getAttribute('data-val'));
      if (b.getAttribute('aria-selected') === 'true') sel = n;
      if (s && typeof n === 'number' && s.textContent !== String(n)) s.textContent = n;
    }
    var ic = document.querySelector('#destinos-home .dsa-index-count');
    if (ic && typeof sel === 'number') {
      var t = ic.textContent, novo = t.replace(/\d+(?!.*\d)/, String(sel));
      if (novo !== t) ic.textContent = novo;
    }
  }
  function go() {
    fetch(U).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !j.total) return;
      D = j; apl();
      var h = document.getElementById('destinos-home');
      if (h && window.MutationObserver) new MutationObserver(apl).observe(h, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['aria-selected'] });
    }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
