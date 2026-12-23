/* servicos-destino 1.0.0 (23/12/2026, chat 73): no fim da Segurança de cada destino, ligação para Saúde, telefones de emergência, documentos e alertas do país.
   País: v1/alerta/destinos-paises.json (o mesmo arquivo do Alerta). Sem país conhecido, não aparece. Desfazer: tirar a linha do rodapé do template Destinos. */
(function () {
  if (window.__wasServDest) return; window.__wasServDest = 1;
  var p = location.pathname, m = p.match(/^\/(en|es|fr)(?=\/|$)/), LG = m ? m[1] : 'pt', L = { pt: 0, en: 1, es: 2, fr: 3 }[LG], PRE = m ? m[0] : '';
  var slug = (p.match(/\/destinations\/([^\/?#]+)/) || [])[1]; if (!slug) return;
  var T = {
    h: ['Antes de ir: %p', 'Before you go: %p', 'Antes de ir: %p', 'Avant de partir : %p'],
    s: ['Vacinas e saúde', 'Vaccines and health', 'Vacunas y salud', 'Vaccins et santé'],
    e: ['Telefones de emergência', 'Emergency numbers', 'Teléfonos de emergencia', 'Numéros d’urgence'],
    b: ['Visto e documentos', 'Visa and documents', 'Visado y documentos', 'Visa et documents'],
    a: ['Alertas de agora', 'Current alerts', 'Alertas de ahora', 'Alertes en cours']
  };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function monta(cc) {
    var s = document.getElementById('seguranca'), w = s && (s.querySelector('.dw-wrap') || s); if (!w || document.querySelector('.sd-cx')) return;
    var nome = cc.toUpperCase(); try { nome = new Intl.DisplayNames([['pt-BR', 'en', 'es', 'fr'][L]], { type: 'region' }).of(nome); } catch (e) { }
    var A = 'html:not(#sd_a):not(#sd_b):not(#sd_c) ', C = 'html[data-tema="claro"]:not(#sd_a):not(#sd_b):not(#sd_c) ', st = document.createElement('style');
    st.textContent = A + '.sd-cx{max-width:var(--was-·-largura-de-leitura-texto,820px);margin:28px auto 0;box-sizing:border-box}' +
      A + '.sd-cx p{font:700 17px/1.35 Montserrat,system-ui,sans-serif;margin:0 0 12px;color:#e6edf3!important}' + C + '.sd-cx p{color:#1a1d21!important}' +
      A + '.sd-l{display:flex;flex-wrap:wrap;gap:10px}' +
      A + '.sd-l a{display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border-radius:4px;border:1px solid #9aa3ad;background:#161b22!important;color:#fff!important;font:700 14px/1.25 Montserrat,system-ui,sans-serif;text-decoration:none!important;user-select:none;-webkit-user-select:none;transition:background .15s,border-color .15s}' +
      C + '.sd-l a{background:#fff!important;color:#1a1d21!important;border-color:#6b6558}' +
      A + '.sd-l a:hover,' + A + '.sd-l a:focus-visible,' + C + '.sd-l a:hover,' + C + '.sd-l a:focus-visible{background:#b90000!important;border-color:#b90000;color:#fff!important}' +
      '@media (max-width:479px){' + A + '.sd-l a{flex:1 1 100%;justify-content:center}}';
    document.head.appendChild(st);
    var d = document.createElement('div'); d.className = 'sd-cx';
    d.innerHTML = '<p>' + esc(T.h[L].replace('%p', nome)) + '</p><div class="sd-l">' +
      [['/travel-health?pais=' + cc, T.s], ['/emergency-numbers?pais=' + cc, T.e], ['/travel-requirements?pais=' + cc, T.b], ['/alerts?pais=' + cc.toUpperCase(), T.a]]
        .filter(function (x) { return !(x[1] === T.s && /^(eh|sj)$/.test(cc)); }) /* sem ficha de saúde */
        .map(function (x) { return '<a href="' + PRE + x[0] + '">' + esc(x[1][L]) + '</a>'; }).join('') + '</div>';
    w.appendChild(d);
  }
  function vai() {
    fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/destinos-paises.json').then(function (r) { return r.json(); }).then(function (j) { var c = (j.d || {})[slug]; if (c && /^[a-z]{2}$/.test(c[0])) monta(c[0]); }).catch(function () { });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', vai); else vai();
})();
