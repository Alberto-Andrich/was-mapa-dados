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
      /*CSS*/ '@media (max-width:600px){' + r(' .sv-c', 'padding:16px') + r(' .sv-ac .sv-bt', 'flex:1 1 100%') + '}' +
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
