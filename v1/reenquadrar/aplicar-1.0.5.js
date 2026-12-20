/* WAS · aplicar enquadramentos 1.0.5 (20/12/2026 19h05: zoom sem girar recorta a própria foto com clip-path inset, como a prévia da ferramenta, em vez de esconder o que passa no elemento de fora; assim a foto ampliada não cobre a legenda). 1.0.4 (20/12/2026 19h00: também imagens de FUNDO em CSS: regra com "tipo":"fundo" muda o background-position só da camada cuja imagem tem o nome do arquivo). 1.0.3 (20/12/2026 18h30: a ponte do tema mostra o endereço antigo em português durante a carga (/mundo-was/... no lugar de /world/...); agora pastas antigas e novas valem igual (mundo-was=world, conteudo=content, sobre-a-was=about, contato=contact, membros=membership) e a página é conferida a cada aplicação). 1.0.2 (20/12/2026 18h15: erros deixam de ser engolidos em silêncio (window.__wasEnqErr e console.warn); também reaplica quando muda src/srcset de uma foto). 1.0.1 (20/12/2026 18h05: pede regras.json com ?h=<hora> para o navegador não reaproveitar uma resposta 404 velha; base 1.0.0).
   1.0.0 (20/12/2026, chat 59).
   Aplica em qualquer página os pedidos da ferramenta Reenquadrar, lidos de v1/reenquadrar/regras.json (Worker).
   Regra: {id, pag:["/caminho" ou "*"], sel:"seletor CSS (opcional, padrão img)", arq:"trecho do nome do arquivo",
           pos:"X% Y%", z:zoom (1 = sem zoom), rot:graus (+ horário)}.
   O caminho é comparado sem o prefixo de língua (/en, /es, /fr). A foto casa pelo nome do arquivo (src, srcset ou data-orig).
   Usa estilo inline com !important (vence o que os outros scripts põem) e reaplica por 20 s e quando a página muda.
   Desfazer: tirar a linha deste script do rodapé do site (ou esvaziar "regras" no JSON). */
(function () {
  if (window.__wasEnq) return; window.__wasEnq = 1;
  var U = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/reenquadrar/regras.json';
  var PASTAS = [['mundo-was', 'world'], ['conteudo', 'content'], ['sobre-a-was', 'about'], ['contato', 'contact'], ['membros', 'membership']];
  function norm(p) { p = (p || '').replace(/^\/(en|es|fr)(?=\/|$)/, '').replace(/\/+$/, '') || '/'; PASTAS.forEach(function (x) { if (p === '/' + x[0] || p.indexOf('/' + x[0] + '/') === 0) p = '/' + x[1] + p.slice(x[0].length + 1); }); return p; }
  var caminho = norm(location.pathname), TODAS = [];
  var R = [];
  function casaPag(r) { var p = r.pag || ['*']; for (var i = 0; i < p.length; i++) { if (p[i] === '*' || norm(p[i]) === caminho) return true; } return false; }
  function partir(t) { var o = [], d = 0, a = 0; t = t || ''; for (var i = 0; i < t.length; i++) { var c = t.charAt(i); if (c === '(') d++; else if (c === ')') d--; else if (c === ',' && !d) { o.push(t.slice(a, i).trim()); a = i + 1; } } o.push(t.slice(a).trim()); return o; }
  function arqDe(e) { return (e.getAttribute('src') || '') + ' ' + (e.getAttribute('srcset') || '') + ' ' + (e.getAttribute('data-orig') || '') + ' ' + (e.currentSrc || ''); }
  function por(e, p, v) { if (e.style.getPropertyValue(p) !== v || e.style.getPropertyPriority(p) !== 'important') e.style.setProperty(p, v, 'important'); }
  function aplicar() {
    if (!R.length) return;
    try { aplicar0(); } catch (x) { window.__wasEnqErr = String(x && x.stack || x); try { console.warn('[WAS enquadramentos]', x); } catch (y) {} }
  }
  function aplicar0() {
    R.forEach(function (r) {
      var els; try { els = document.querySelectorAll(r.sel || 'img'); } catch (x) { return; }
      if (r.tipo === 'fundo') {
        [].forEach.call(els, function (e) {
          var cs = getComputedStyle(e), imgs = partir(cs.backgroundImage), k = -1;
          for (var i = 0; i < imgs.length; i++) if (!r.arq || imgs[i].indexOf(r.arq) >= 0) { k = i; break; }
          if (k < 0 || !r.pos) return;
          var ps = partir(cs.backgroundPosition), out = [];
          for (var j = 0; j < imgs.length; j++) out.push(j === k ? r.pos : (ps[j % ps.length] || '50% 50%'));
          por(e, 'background-position', out.join(', '));
          e.setAttribute('data-was-enq', r.id || '1');
        });
        return;
      }
      [].forEach.call(els, function (e) {
        if (e.closest && e.closest('#rq-app')) return;
        if (r.arq && arqDe(e).indexOf(r.arq) < 0) return;
        if (r.pos) { por(e, 'object-fit', 'cover'); por(e, 'object-position', r.pos); }
        var z = +r.z || 1, rot = +r.rot || 0;
        if (z > 1.0005 || rot) {
          por(e, 'transform-origin', r.pos || '50% 50%');
          por(e, 'transform', (rot ? 'rotate(' + rot + 'deg) ' : '') + 'scale(' + z + ')');
          if (!rot) {
            var xy = (r.pos || '50% 50%').split(/\s+/), px = (parseFloat(xy[0]) || 50) / 100, py = (parseFloat(xy[1] || '50') || 50) / 100, k = 1 - 1 / z;
            var pc = function (v) { return (Math.round(v * 10000) / 100) + '%'; };
            var ins = 'inset(' + pc(py * k) + ' ' + pc((1 - px) * k) + ' ' + pc((1 - py) * k) + ' ' + pc(px * k) + ')';
            por(e, 'clip-path', ins); por(e, '-webkit-clip-path', ins);
          } else { var p = e.parentElement; if (p && getComputedStyle(p).overflow === 'visible') por(p, 'overflow', 'hidden'); }
        }
        e.setAttribute('data-was-enq', r.id || '1');
      });
    });
  }
  var t0 = Date.now(), ag = 0;
  function agendar() { if (ag) return; ag = setTimeout(function () { ag = 0; aplicar(); }, 120); }
  fetch(U + '?h=' + Math.floor(Date.now() / 36e5)).then(function (x) { return x.ok ? x.json() : null; }).then(function (j) {
    if (!j || !j.regras) return;
    TODAS = j.regras; R = TODAS.filter(casaPag);
    if (!R.length) return;
    aplicar();
    var iv = setInterval(function () { aplicar(); if (Date.now() - t0 > 20000) clearInterval(iv); }, 1000);
    if (window.MutationObserver) new MutationObserver(agendar).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['src', 'srcset'] });
    window.addEventListener('load', aplicar);
  }).catch(function (x) { window.__wasEnqErr = 'fetch/then: ' + String(x && x.stack || x); });
  window.__wasEnqV = '1.0.5';
})();
