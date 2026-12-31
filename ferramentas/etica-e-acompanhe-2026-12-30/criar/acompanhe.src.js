/* acompanhe 1.0.0 (30/12/2026): página /about/follow-the-was. O texto sobre o RSS está na própria página do Webflow, nas 4 línguas; aqui só entram o esquema dos 4 caminhos, antes do texto, e a caixa de copiar o endereço.
   Classes wna-*: o passo automático do tema não repinta nada dentro de [class^="wn"]. Estilo: acompanhe-1.0.0.css, no head da página.
   Se este arquivo falhar, ficam o título e o texto, com o endereço do RSS por escrito. Fonte: ferramentas/etica-e-acompanhe-2026-12-30/criar/. Nunca editar no ar: fazer versão nova. */
(function () {
  'use strict';
  if (window.__wasAcomp) return; window.__wasAcomp = 1;
  var m = location.pathname.match(/^\/(?:(en|es|fr)\/)?(?:about|sobre-a-was)\/follow-the-was\/?$/); if (!m) return; // o tema troca /about por /sobre-a-was enquanto a página carrega
  var D = /*DADOS*/0[m[1] || 'pt'];
  function por() {
    var s = document.getElementById('inicio'), e = document.getElementById('was-rss-endereco');
    if (s && !document.getElementById('was-acompanhe')) {
      var d = document.createElement('div'); d.className = 'wna'; d.id = 'was-acompanhe'; d.innerHTML = D.esquema; s.insertBefore(d, s.firstChild);
    }
    if (e) {
      var c = document.createElement('div'); c.className = 'wna-x'; c.innerHTML = D.caixa; e.replaceChildren(c);
      var i = c.querySelector('input'), b = c.querySelector('button'), a = c.querySelector('[role=status]');
      var fim = function (ok) { a.textContent = ok ? D.ok : D.erro; };
      var velho = function () { var ok = false; i.focus(); i.select(); try { ok = document.execCommand('copy'); } catch (x) {} fim(ok); };
      b.addEventListener('click', function () { a.textContent = ''; if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(i.value).then(function () { fim(true); }, velho); else velho(); });
      i.addEventListener('focus', function () { i.select(); });
    }
    var h = /^#(rss|passos|para-quem)$/.exec(location.hash), t = h && document.getElementById(h[1]); if (t) t.scrollIntoView();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', por); else por();
})();
