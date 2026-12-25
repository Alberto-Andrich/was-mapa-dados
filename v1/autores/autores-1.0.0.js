/* Páginas de autor (/autores/<nome>, 4 línguas). v1.0.0, 25/12/2026.
   1) Resumo de cada história com até 4 linhas, sem cortar palavra (só quando o cartão tem link para a história).
   2) Seção sem nenhum item some, com o título. 3) Rótulos na língua da página.
   Não usa classe própria do modelo: só as padrão do Webflow (w-dyn-*, w-richtext), os links /historias/ e o texto dos rótulos.
   Se a página for diferente do esperado, não mexe. O que achou fica em <html data-was-autores="...">.
   Não põe cor nenhuma: os temas claro e escuro ficam como estão. Desfazer: tirar o <script>. */
(function () {
  var D = document, H = D.documentElement, P = location.pathname;
  if (!/^\/(?:(?:en|es|fr)\/)?autores\/[^\/]+\/?$/.test(P) || H.hasAttribute('data-was-autores')) return;
  var L = { en: 1, es: 2, fr: 3 }[(P.match(/^\/(en|es|fr)\//) || [])[1]] || 0, LINHAS = 4, MIN = 180;
  var T = [['Histórias', 'Stories', 'Historias', 'Histoires'], ['Fotos', 'Photos', 'Fotos', 'Photos'],
    ['Vídeos', 'Videos', 'Videos', 'Vidéos'], ['Outros autores', 'Other authors', 'Otros autores', 'Autres auteurs']], K = {};
  T.forEach(function (t) { t.forEach(function (x) { K[x.toLowerCase()] = t; }); });
  var FORA = 'nav,header,footer,.w-nav,.footer-section,script,style,noscript,.w-dyn-item', HIST = /\/historias\/[a-z0-9-]+/;
  function q(s, e) { return [].slice.call((e || D).querySelectorAll(s)); }
  function limpo(s) { return s.replace(/[\s\u00a0]+/g, ' ').trim(); }
  function some(e) { e.style.setProperty('display', 'none', 'important'); }
  function textos(e) { var w = D.createTreeWalker(e, NodeFilter.SHOW_TEXT), r = [], n; while ((n = w.nextNode())) if (limpo(n.nodeValue)) r.push(n); return r; }

  function rotulos() {
    var r = [];
    textos(D.body).forEach(function (n) {
      var k = limpo(n.nodeValue), t = K.hasOwnProperty(k.toLowerCase()) && K[k.toLowerCase()], e = n.parentElement;
      if (!t || e.closest(FORA)) return;
      if (limpo(e.textContent) !== k) return; // o rótulo tem de estar sozinho no elemento
      var novo = k === k.toUpperCase() ? t[L].toUpperCase() : t[L];
      if (k !== novo) n.nodeValue = novo;
      if (!e.closest('a,button')) r.push(e);
    });
    return r;
  }

  /* seção = do rótulo até o próximo rótulo ou título; só some se tiver lista e todas estiverem sem item */
  function vazias(rot) {
    var marcos = q('h1,h2,h3,h4,h5,h6').filter(function (h) { return !h.closest('.w-dyn-item,.w-dyn-empty') && !rot.some(function (r) { return h.contains(r) || r.contains(h); }); }).concat(rot);
    var listas = q('.w-dyn-list').filter(function (l) { return !l.closest('footer,.footer-section,.w-dyn-item'); }), n = 0;
    function depois(a, b) { return !!(a.compareDocumentPosition(b) & 4); }
    rot.forEach(function (r) {
      var minhas = listas.filter(function (l) {
        if (l.contains(r)) return !rot.some(function (x) { return x !== r && l.contains(x); });
        return depois(r, l) && !marcos.some(function (m) { return m !== r && depois(r, m) && (depois(m, l) || l.contains(m)); });
      });
      if (!minhas.length || minhas.some(function (l) { return q('.w-dyn-item', l).some(function (i) { return !i.classList.contains('w-condition-invisible'); }); })) return;
      var tira = minhas.concat(r); tira.forEach(some); n++;
      /* a moldura também some quando não sobra nada nela */
      var p = r.parentElement;
      function dentro(x) { return tira.some(function (t) { return t.contains(x); }); }
      while (p && !/^(BODY|MAIN|HTML)$/.test(p.tagName)) {
        if (textos(p).some(function (x) { return !dentro(x); }) || q('img,picture,video,iframe,svg,canvas,a,input,button,script,style,[id]', p).some(function (x) { return !dentro(x); })) break;
        some(p); tira.push(p); p = p.parentElement;
      }
    });
    return n;
  }

  function bloco(n, item) {
    var e = n.parentElement, rico = e.closest('.w-richtext');
    if (rico && item.contains(rico)) return rico;
    while (e !== item && /^inline/.test(getComputedStyle(e).display)) e = e.parentElement;
    return e;
  }
  /* reaproveita o elemento que já existe: o tema marca a cor elemento por elemento */
  function encurta(e, texto) {
    var cx = e, pal = texto.split(' '), larg = -1, no = D.createTextNode(''), f = D.createRange();
    if (e.classList.contains('w-richtext')) { cx = e.querySelector('p') || D.createElement('p'); e.textContent = ''; e.appendChild(cx); }
    cx.textContent = ''; cx.appendChild(no); f.selectNodeContents(cx);
    function poe(n) { no.nodeValue = n >= pal.length ? texto : pal.slice(0, n).join(' ').replace(/[\s.,;:!?…–—-]+$/, '') + '…'; }
    function linhas() { f.selectNodeContents(cx); return f.getClientRects().length; }
    function ajusta() {
      var w = Math.round(cx.getBoundingClientRect().width); if (w === larg) return; larg = w;
      if (!w) { var c = 0, i = 0; while (i < pal.length && c + pal[i].length < 240) c += pal[i++].length + 1; poe(i); return; } // escondido: medida fixa
      var a = 1, b = pal.length;
      while (a < b) { var m = Math.ceil((a + b) / 2); poe(m); if (linhas() <= LINHAS) a = m; else b = m - 1; }
      poe(a);
    }
    ajusta();
    if (window.ResizeObserver) new ResizeObserver(function () { requestAnimationFrame(ajusta); }).observe(e);
    if (D.fonts && D.fonts.ready) D.fonts.ready.then(function () { larg = -1; ajusta(); });
  }
  function resumos() {
    var alvos = [];
    q('.w-dyn-item').forEach(function (item) {
      function liga(x) { return HIST.test(x.getAttribute('href') || ''); }
      if (!q('a[href]', item).some(liga) || q('.w-dyn-item', item).length) return; // sem link para a história, o texto fica inteiro
      textos(item).forEach(function (n) {
        if (n.parentElement.closest('script,style')) return;
        var e = bloco(n, item);
        if (e === item || alvos.some(function (a) { return a[0] === e; })) return;
        if (q('a[href]', e).some(liga) || q('script,style', e).length) return;
        if (!e.classList.contains('w-richtext') && q('*', e).some(function (x) { return !/^(BR|EM|I|STRONG|B|SPAN|A|SUP|SUB|U)$/.test(x.tagName); })) return;
        var c = e.cloneNode(true); q('br,p,li,h1,h2,h3,h4,h5,h6,blockquote,figure', c).forEach(function (x) { x.after(' '); });
        var t = limpo(c.textContent); if (t.length >= MIN) alvos.push([e, t]);
      });
    });
    alvos.forEach(function (a) { encurta(a[0], a[1]); });
    return alvos.length;
  }

  function anda() {
    var r = [], v = 0, s = 0;
    try { r = rotulos(); v = vazias(r); s = resumos(); } catch (e) { console.warn('autores', e); }
    H.setAttribute('data-was-autores', '1.0.0 rotulos=' + r.length + ' vazias=' + v + ' resumos=' + s);
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', anda); else anda();
})();
