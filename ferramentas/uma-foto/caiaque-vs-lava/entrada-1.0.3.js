/* uma-foto/entrada 1.0.0 (25/12/2026): página de entrada "Uma foto, uma história" (/world/one-photo-one-story, 4 línguas).
   Monta cabeçalho e grade dentro de .pg-umafoto-section com as histórias "pronta": true de entrada-1.0.0.json e só então esconde as listas antigas.
   Se o JSON falhar, a página antiga continua como estava. A grade fecha sem vão com qualquer quantidade: o primeiro cartão alarga o que faltar.
   Dados: ferramentas/uma-foto/gerar_entrada.py. Teste: ferramentas/uma-foto/teste_entrada.py.
   Nunca editar depois de publicado: fazer versão nova. Desfazer: tirar o <script> do rodapé da página. 
   1.0.3 (26/12/2026) = volta Caiaque vs Lava, com o texto acertado com o autor (11 ao todo). Desfazer: 1.0.2.
   1.0.2 (25/12/2026) = mais 3 histórias liberadas pelo Alberto (10 ao todo): De Volta às Origens da Terra, Onça-pintada e Nos Trilhos da Vida. Desfazer: 1.0.1.
   1.0.1 (25/12/2026) = no celular o título desce, para a logo do menu não cobrir. Desfazer: 1.0.0. */
(function () {
  'use strict';
  var VERSAO = '1.0.3', W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var m = location.pathname.match(/^\/(en|es|fr)(?:\/|$)/), LG = m ? m[1] : 'pt', PRE = m ? '/' + LG : '';
  var T = {
    pt: { h: 'Uma foto, uma história', i: 'Fotografias de aventureiros da WAS e a história por trás de cada uma.', c: 'Foto: ', l: 'Ler a história', v: 'Voltar ao topo', o: 'Início' },
    en: { h: 'One photo, one story', i: 'Photographs by WAS adventurers and the story behind each one.', c: 'Photo: ', l: 'Read the story', v: 'Back to top', o: 'Home' },
    es: { h: 'Una foto, una historia', i: 'Fotografías de aventureros de la WAS y la historia detrás de cada una.', c: 'Foto: ', l: 'Leer la historia', v: 'Volver arriba', o: 'Inicio' },
    fr: { h: 'Une photo, une histoire', i: 'Des photographies d’aventuriers de la WAS et l’histoire derrière chacune.', c: 'Photo\u00a0: ', l: 'Lire l’histoire', v: 'Retour en haut', o: 'Accueil' }
  }[LG];
  /* colunas por largura; a mesma tabela faz a grade e a conta do primeiro cartão */
  var FAIXAS = [{ c: 2, q: '(min-width:600px) and (max-width:991px)' }, { c: 3, q: '(min-width:992px) and (max-width:1359px)' }, { c: 4, q: '(min-width:1360px)' }];

  /* os :not(#...) só dão força às regras, para vencer o CSS do Webflow e o passo automático do tema */
  var N = 'html' + [1, 2, 3, 4, 5, 6, 7, 8, 9].map(function (n) { return ':not(#uf' + n + ')'; }).join(''), C = N + '[data-tema="claro"]';
  var F = 'Montserrat,system-ui,sans-serif', LATO = 'Lato,system-ui,sans-serif';
  var CSS = [
    N + ' .uf-sec{display:block!important;height:auto!important;padding-left:0!important;padding-right:0!important;background:#000!important}',
    C + ' .uf-sec{background:#f7f5f0!important}',
    N + ' .uf-velho{display:none!important}',
    N + ' .uf{--uf-tx:#fff;--uf-sc:#c9d1d9;--uf-mu:#aeb8c3;--uf-card:#11161d;--uf-ln:#2f3844;--uf-lk:#ffb4ab;--uf-faixa:#11161d;--uf-foto:#1c2330;display:block;width:100%;box-sizing:border-box;text-align:left;color:var(--uf-tx);font:400 17px/1.5 ' + LATO + '}',
    C + ' .uf{--uf-tx:#1a1d21;--uf-sc:#4a5361;--uf-mu:#5f6873;--uf-card:#fff;--uf-ln:#d9d4ca;--uf-lk:#a3180f;--uf-faixa:#efece5;--uf-foto:#d9d4ca;color:var(--uf-tx)}',
    N + ' .uf *{box-sizing:border-box}',
    N + ' .uf-cab{background:var(--uf-faixa);border-bottom:1px solid var(--uf-ln)}',
    N + ' .uf-lim{max-width:1504px;margin:0 auto;padding:0 16px}',
    N + ' .uf-tit{display:flex;align-items:stretch;gap:16px;padding-top:92px;padding-bottom:24px}',
    N + ' .uf-ic{flex:none;width:6px;background:#b90000}',
    N + ' .uf-ic img{display:none}',
    N + ' .uf-h1{margin:0;padding:0;color:var(--uf-tx);font:700 28px/1.2 ' + F + ';letter-spacing:0;text-transform:none}',
    N + ' .uf-intro{margin:8px 0 0;padding:0;max-width:62ch;color:var(--uf-sc);font:400 17px/1.5 ' + LATO + '}',
    N + ' .uf-grade{list-style:none;padding-top:24px;padding-bottom:32px;display:grid;grid-template-columns:minmax(0,1fr);gap:24px}',
    N + ' .uf-c{position:relative;display:flex;flex-direction:column;min-width:0;margin:0;padding:0;background:var(--uf-card);border:1px solid var(--uf-ln);border-radius:6px;overflow:hidden}',
    N + ' .uf-c::before{content:none}',
    N + ' .uf-f{position:relative;flex:none;width:100%;aspect-ratio:3/2;background:var(--uf-foto);overflow:hidden}',
    N + ' .uf-f img{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;margin:0;object-fit:cover}',
    N + ' .uf-f img.uf-inteira{object-fit:contain;background:#000}',
    N + ' .uf-b{display:flex;flex-direction:column;flex:1;min-width:0;padding:16px}',
    N + ' .uf-h2{margin:0;padding:0;color:var(--uf-tx);font:700 20px/1.25 ' + F + ';letter-spacing:0;text-transform:none;overflow-wrap:break-word}',
    N + ' .uf-h2 a{color:inherit;text-decoration:none}',
    N + ' .uf-h2 a:focus{outline:none}',
    N + ' .uf-h2 a::after{content:"";position:absolute;inset:0;z-index:1}',
    N + ' .uf-cr{margin:4px 0 0;padding:0;color:var(--uf-mu);font:400 14px/1.4 ' + LATO + '}',
    N + ' .uf-r{margin:12px 0 16px;padding:0;color:var(--uf-sc);font:400 16px/1.5 ' + LATO + '}',
    N + ' .uf-l{margin-top:auto;color:var(--uf-lk);font:600 15px/1.4 ' + F + '}',
    N + ' .uf-c:focus-within{outline:3px solid var(--uf-lk);outline-offset:2px}',
    '@media (hover:hover){' + N + ' .uf-c:hover{border-color:var(--uf-lk)}' + N + ' .uf-c:hover .uf-l{text-decoration:underline;text-underline-offset:3px}}',
    N + ' .uf-pe{padding-bottom:48px;text-align:center}',
    N + ' .uf-topo{display:inline-block;min-height:44px;padding:10px 22px;border:1px solid var(--uf-mu);border-radius:5px;background:transparent;color:var(--uf-tx);font:600 15px/22px ' + F + ';cursor:pointer;-webkit-user-select:none;user-select:none}',
    N + ' .uf-topo:is(:hover,:focus-visible){background:#a3180f;border-color:#a3180f;color:#fff}',
    N + ' .uf-topo:focus-visible{outline:3px solid var(--uf-lk);outline-offset:3px}',
    '@media (min-width:768px){' + N + ' .uf-tit{align-items:center;gap:20px;padding-top:32px;padding-bottom:32px}' + N + ' .uf-ic{display:flex;align-items:center;justify-content:center;width:66px;height:66px}' + N + ' .uf-ic img{display:block;width:42px;height:42px;max-width:none}' + N + ' .uf-h1{font-size:34px}' + N + ' .uf-grade{padding-top:32px}}',
    '@media (min-width:992px){' + N + ' .uf-tit{gap:24px}' + N + ' .uf-ic{width:96px;height:96px}' + N + ' .uf-ic img{width:60px;height:60px}' + N + ' .uf-h1{font-size:42px}}'
  ];

  /* grade de cada faixa: as células que faltam na última linha vão para o primeiro cartão, que fica deitado (foto ao lado do texto) */
  function grade(total) {
    return FAIXAS.map(function (f) {
      var falta = (f.c - total % f.c) % f.c, vao = 1 + falta, r = N + ' .uf-grade{grid-template-columns:repeat(' + f.c + ',minmax(0,1fr))}';
      if (falta) {
        var P = N + ' .uf-c:first-child', cheia = vao === f.c;
        r += P + '{grid-column:span ' + vao + ';flex-direction:row}' +
          /* linha inteira: foto 3:2 sem corte. Ao lado de outros cartões: a foto ocupa a altura do cartão */
          P + ' .uf-f{' + (cheia ? 'width:' + (f.c === 4 ? 50 : 60) + '%;align-self:center' : 'width:' + (vao === 2 ? 64 : 70) + '%;aspect-ratio:auto') + '}' +
          P + ' .uf-b{justify-content:center;padding:' + (cheia && f.c > 2 ? '24px 32px' : '16px 20px') + '}' + P + ' .uf-l{margin-top:0}' +
          (cheia && f.c > 2 ? P + ' .uf-h2{font-size:28px}' + P + ' .uf-r{font-size:18px}' : '');
      }
      return '@media ' + f.q + '{' + r + '}';
    });
  }

  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }

  function foto(x, n) {
    var i = el('img'), d = x[LG], fila = [x.f, x.g];
    i.alt = d.a; i.width = 720; i.height = 480; i.decoding = 'async';
    if (n > 1) i.loading = 'lazy'; else i.setAttribute('fetchpriority', 'high');
    if (x.pos) i.style.objectPosition = x.pos;
    /* foto que não é 3:2 e não tem ponto escolhido aparece inteira, para nunca cortar o assunto */
    i.onload = function () { var r = i.naturalWidth / i.naturalHeight / 1.5; i.classList.toggle('uf-inteira', !x.pos && Math.min(r, 1 / r) < 0.96); };
    i.onerror = function () { i.removeAttribute('srcset'); i.removeAttribute('sizes'); var u = fila.shift(); if (u) i.src = u; else { i.onerror = null; i.style.visibility = 'hidden'; } };
    if (x.w) {
      var b = W + 'leves/' + encodeURIComponent(x.w);
      i.sizes = n ? '(min-width:1504px) 350px,(min-width:1360px) 24vw,(min-width:992px) 32vw,(min-width:600px) 48vw,94vw' : '(min-width:1504px) 740px,(min-width:992px) 58vw,(min-width:600px) 60vw,94vw';
      i.srcset = b + '-480.webp 480w,' + b + '-960.webp 960w,' + b + '-1600.webp 1600w'; i.src = b + '-960.webp';
    } else i.src = fila.shift();
    return i;
  }

  function cartao(x, n) {
    var d = x[LG], li = el('li', 'uf-c'), f = el('div', 'uf-f'), b = el('div', 'uf-b'), h = el('h2', 'uf-h2'), a = el('a', '', d.t), l = el('span', 'uf-l', T.l);
    f.appendChild(foto(x, n)); a.href = d.h; h.appendChild(a); l.setAttribute('aria-hidden', 'true');
    b.appendChild(h); b.appendChild(el('p', 'uf-cr', T.c + x.c)); b.appendChild(el('p', 'uf-r', d.r)); b.appendChild(l);
    li.appendChild(f); li.appendChild(b); return li;
  }

  function dados(itens) {
    var o = location.origin, u = o + PRE + '/world/one-photo-one-story';
    var j = {
      '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': u + '#webpage', url: u, name: T.h, description: T.i, inLanguage: LG === 'pt' ? 'pt-BR' : LG,
      isPartOf: { '@id': 'https://www.worldadventuresociety.org/#website' }, publisher: { '@id': 'https://www.worldadventuresociety.org/#organization' },
      breadcrumb: { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: T.o, item: o + (PRE || '/') }, { '@type': 'ListItem', position: 2, name: T.h, item: u }] },
      mainEntity: { '@type': 'ItemList', numberOfItems: itens.length, itemListElement: itens.map(function (x, n) { return { '@type': 'ListItem', position: n + 1, url: o + x[LG].h, name: x[LG].t, image: x.w ? W + 'leves/' + encodeURIComponent(x.w) + '-1600.webp' : x.g }; }) }
    };
    var s = el('script'); s.type = 'application/ld+json'; s.id = 'uf-ld'; s.textContent = JSON.stringify(j).replace(/</g, '\\u003c'); return s;
  }

  function monta(d) {
    var secs = document.querySelectorAll('.pg-umafoto-section'), sec = secs[0];
    if (!sec || document.querySelector('.uf')) return;
    var itens = d.itens.filter(function (x) { return x.pronta === true; }); if (!itens.length) throw new Error('sem histórias prontas');
    /* tema-escuro: o passo automático do tema não repinta nada aqui dentro; as cores dos dois temas estão no CSS acima */
    var uf = el('div', 'uf tema-escuro'), cab = el('div', 'uf-cab'), tit = el('div', 'uf-lim uf-tit'), ic = el('div', 'uf-ic'), im = el('img'), tx = el('div'), g = el('ul', 'uf-lim uf-grade');
    im.alt = ''; im.width = 60; im.height = 60; im.src = W + 'icones-cabecalho/uma-foto-uma-historia-1.svg'; ic.appendChild(im);
    /* se a página já tiver um H1 próprio fora da seção, o título daqui vira parágrafo com a mesma cara */
    var outro = [].some.call(document.querySelectorAll('h1'), function (h) { return !h.closest('.pg-umafoto-section'); });
    tx.appendChild(el(outro ? 'p' : 'h1', 'uf-h1', T.h)); tx.appendChild(el('p', 'uf-intro', T.i));
    tit.appendChild(ic); tit.appendChild(tx); cab.appendChild(tit); uf.appendChild(cab);
    g.setAttribute('role', 'list'); itens.forEach(function (x, n) { g.appendChild(cartao(x, n)); }); uf.appendChild(g);
    /* o botão antigo some com a seção; se ele estiver fora dela, continua e não repetimos */
    var fora = [].some.call(document.querySelectorAll('.was-button-default'), function (b) { return !b.closest('.pg-umafoto-section') && /voltar ao topo/i.test(b.textContent); });
    if (!fora) {
      var pe = el('div', 'uf-lim uf-pe'), v = el('button', 'uf-topo', T.v); v.type = 'button';
      v.onclick = function () { scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); };
      pe.appendChild(v); uf.appendChild(pe);
    }
    var ld = dados(itens), st = el('style'); st.id = 'uf-css'; st.textContent = CSS.concat(grade(itens.length)).join('\n');
    /* daqui para baixo tudo já deu certo: entra o novo e some o antigo, no mesmo quadro */
    document.head.appendChild(st); document.head.appendChild(ld);
    [].forEach.call(secs, function (s, n) { if (n) s.classList.add('uf-velho'); else [].forEach.call(s.children, function (c) { if (!/^(SCRIPT|STYLE)$/.test(c.tagName)) c.classList.add('uf-velho'); }); });
    sec.classList.add('uf-sec'); sec.insertBefore(uf, sec.firstChild);
  }

  function comeca() {
    if (!document.querySelector('.pg-umafoto-section')) return;
    fetch(W + 'uma-foto/entrada-' + VERSAO + '.json').then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }).then(monta).catch(function (e) { console.warn('uma-foto', e); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', comeca); else comeca();
})();
