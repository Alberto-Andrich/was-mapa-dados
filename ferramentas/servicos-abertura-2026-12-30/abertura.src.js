/* servicos-abertura 1.0.0 (30/12/2026): diagrama no alto das 10 páginas de Serviços, antes do texto. Um arquivo só, 4 línguas, claro e escuro.
   Classes wns-*: o passo automático do tema não repinta nada dentro de [class^="wn"].
   NÃO usar <p> aqui dentro: o alerta-was troca o texto dos <p> que acha logo depois do cabeçalho.
   Não mexe na ferramenta nem no texto. Só em /emergency-numbers o texto de abertura passa para depois da ferramenta (a ferramenta fica na primeira tela).
   Desfazer: tirar a linha deste script do rodapé da página. LEIA: ferramentas/servicos-abertura-2026-12-30/LEIA.md. Nunca editar no ar: fazer versão nova. */
(function () {
  'use strict';
  if (window.__wasAbre) return; window.__wasAbre = 1;
  var LG = ['pt', 'en', 'es', 'fr'], m = location.pathname.match(/^\/(en|es|fr)(?=\/|$)/), L = m ? LG.indexOf(m[1]) : 0, PRE = L ? '/' + LG[L] : '';
  var PG = location.pathname.replace(/^\/(en|es|fr)(?=\/|$)/, '').replace(/^\/|\/$/g, '');
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function T(a) { var s = a[L]; return esc(L === 3 ? s.replace(/ ([?!:;»])/g, '\u00a0$1').replace(/« /g, '«\u00a0') : s); }
  function svg(x, vb, c) { return '<svg class="' + (c || 'wns-v') + '" viewBox="' + (vb || '0 0 240 130') + '" aria-hidden="true" focusable="false">' + x + '</svg>'; }
  /* quadros lado a lado que formam uma cena só (no celular, um embaixo do outro) */
  function trilho(q, c) { return '<ol class="wns-tr ' + (c || '') + '" style="--n:' + q.length + '">' + q.map(function (k, i) { return '<li class="wns-q' + (k.c ? ' ' + k.c : '') + '"><div class="wns-ce">' + svg(k.d) + '</div><div class="wns-tx"><span class="wns-n" aria-hidden="true">' + (i + 1) + '</span><div><b class="wns-b">' + T(k.t) + '</b><span class="wns-s">' + T(k.s) + '</span>' + (k.x || '') + '</div></div></li>'; }).join('') + '</ol>'; }
  function linhas(a) { return a.join(''); }
  var CHAO = '<path class="wns-g" d="M-300 112H540V400H-300z"/><path class="wns-a" d="M-300 112H540"/>';
  function gente(x, y, c) { return '<g transform="translate(' + x + ' ' + y + ')"><circle class="' + (c || 'wns-t') + '" cx="0" cy="-37" r="6.5"/><path class="' + (c ? 'wns-r' : 'wns-a') + '" d="M0-29V-13M0-13l-7 13M0-13l7 13M0-25l-9 9M0-25l9 9"/></g>'; }
  var X = {
    leva: ['Você sai com', 'You leave with', 'Te llevas', 'Vous repartez avec'],
    dif: ['Alerta ou Radar?', 'Alert or Radar?', '¿Alerta o Radar?', 'Alerte ou Radar ?'],
    al: ['Alerta WAS', 'WAS Alert', 'Alerta WAS', 'Alerte WAS'], ra: ['Radar WAS', 'WAS Radar', 'Radar WAS', 'Radar WAS'],
    alS: ['perigo agora, país por país.', 'danger right now, country by country.', 'peligro ahora, país por país.', 'le danger du moment, pays par pays.'],
    raS: ['o que está mudando para quem viaja: regras, custos, clima, fauna.', 'what is changing for travellers: rules, costs, climate, wildlife.', 'lo que está cambiando para quien viaja: reglas, costes, clima, fauna.', 'ce qui change pour les voyageurs : règles, coûts, climat, faune.'],
    aqui: ['Você está aqui', 'You are here', 'Esta página', 'Vous êtes ici']
  };
  function difere(q) {
    function um(k, n, s, u) { var tx = '<b>' + T(n) + ':</b> ' + T(s); if (L === 3) tx = '<b>' + T(n) + '\u00a0:</b> ' + T(s); return k === q ? '<span class="wns-df wns-on">' + tx + ' <em>' + T(X.aqui) + '</em></span>' : '<a class="wns-df" href="' + PRE + u + '">' + tx + ' <i aria-hidden="true">→</i></a>'; }
    return '<div class="wns-dd"><strong class="wns-dq">' + T(X.dif) + '</strong>' + um('al', X.al, X.alS, '/alerts') + um('ra', X.ra, X.raS, '/radar') + '</div>';
  }
  /*SERVICOS*/
  var S = SV[PG]; if (!S) return;
  function estilo() {
    var P = 'html:not(#wns_a):not(#wns_b):not(#wns_c):not(#wns_d) #was-abre', C = 'html[data-tema="claro"]:not(#wns_a):not(#wns_b):not(#wns_c):not(#wns_d) #was-abre', s = document.createElement('style'); s.id = 'was-abre-css';
    s.textContent = /*CSS*/''.replace(/@C/g, C).replace(/@/g, P).replace(/§/g, '@');
    document.head.appendChild(s);
  }
  function vai(e) {
    var a = null; S.alvo.some(function (q) { a = document.querySelector(q); if (a && !a.getClientRects().length) a = null; return a; });
    if (!a) { var i = document.getElementById('inicio'); a = i && i.nextElementSibling; while (a && !a.offsetHeight) a = a.nextElementSibling; }
    if (!a) return; if (e) e.preventDefault();
    var calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: a.getBoundingClientRect().top + window.pageYOffset - 150, behavior: calmo ? 'auto' : 'smooth' });
    /* leva o foco junto; no celular só abre o teclado na página de emergência */
    if (/^(INPUT|SELECT|BUTTON)$/.test(a.tagName) && (S.foco || a.tagName === 'BUTTON' || !window.matchMedia || matchMedia('(hover:hover)').matches)) a.focus({ preventScroll: true });
  }
  function monta() {
    if (document.getElementById('was-abre')) return;
    var ini = document.getElementById('inicio'), cab = document.querySelector('header.pg-avex-section') || (document.querySelector('h1') || document.body).closest('header'); if (!ini && !cab) return;
    estilo(); var d = document.createElement('div'); d.id = 'was-abre'; d.className = 'wns wns-' + S.k; d.setAttribute('role', 'region'); d.setAttribute('aria-labelledby', 'was-abre-t'); d.setAttribute('lang', ['pt-BR', 'en', 'es', 'fr'][L]);
    d.innerHTML = '<div class="wns-cx"><div class="wns-to"><h2 class="wns-h" id="was-abre-t">' + T(S.t) + '</h2><button type="button" class="wns-bt">' + T(S.b) + ' <span aria-hidden="true">↓</span></button></div>' + S.d() + '<div class="wns-pe"><span class="wns-lv"><b>' + T(X.leva) + (L === 3 ? '\u00a0:' : ':') + '</b> ' + T(S.l) + '</span>' + (S.av ? '<span class="wns-av">' + T(S.av) + '</span>' : '') + '</div></div>';
    d.querySelector('.wns-bt').addEventListener('click', vai);
    if (S.antes && ini) { /* emergência: diagrama, ferramenta e só então o texto de abertura */
      var f = document.querySelector('#was-emergencia,[data-recordes="pagina"]'), pai = ini.parentNode; while (f && f.parentNode !== pai) f = f.parentNode;
      pai.insertBefore(d, ini); if (f) pai.insertBefore(ini, f.nextSibling);
    } else if (ini) ini.insertBefore(d, ini.firstChild); else cab.parentNode.insertBefore(d, cab.nextSibling);
  }
  function seguro() { try { monta(); } catch (e) { if (window.console) console.warn('WAS abertura', e); } }
  if (document.getElementById('inicio') || document.readyState !== 'loading') seguro(); else document.addEventListener('DOMContentLoaded', seguro);
})();
