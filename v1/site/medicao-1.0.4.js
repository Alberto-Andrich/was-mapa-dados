/* WAS · Medição do portal 1.0.4 (1/1/2027: tempo de permanência, ver o bloco TEMPO. Na 1.0.3, 1/1/2027: visita confirmada, ver o bloco VISTO. Antes, na 1.0.2, 31/12/2026: o aviso diz que os dados do Analytics vão para os Estados Unidos e leva à Política; a chave nova, was_ck2, pergunta de novo a quem viu o texto antigo). Google Analytics só depois do "Aceitar". Entra pelo porteiro (worker/porteiro.js), só no domínio oficial.
   A escolha fica em localStorage was_ck2 (o teaser usa was_ck). No ensaio (link secreto) mostra o aviso, mas marca as visitas como "ensaio". */
(function () {
  'use strict';
  if (window.wasCookies) return;
  var ID = 'G-XGVYVG8CFB', K = 'was_ck2', on = false, D = document, me = D.currentScript, ensaio = !!(me && me.hasAttribute('data-ensaio'));
  var m = location.pathname.match(/^\/(en|es|fr)(?:\/|$)/), L = m ? m[1] : 'pt';
  var T = {
    pt: ['Usamos o Google Analytics para contar as visitas. Se você aceitar, os dados vão para os Estados Unidos.', 'Aceitar', 'Recusar', 'Cookies', 'Política de Privacidade', '/about/privacy'],
    en: ['We use Google Analytics to count visits. If you accept, the data goes to the United States.', 'Accept', 'Decline', 'Cookies', 'Privacy Policy', '/en/about/privacy'],
    es: ['Usamos Google Analytics para contar las visitas. Si aceptas, los datos van a Estados Unidos.', 'Aceptar', 'Rechazar', 'Cookies', 'Política de Privacidad', '/es/about/privacy'],
    fr: ['Nous utilisons Google Analytics pour compter les visites. Si vous acceptez, les données sont envoyées aux États-Unis.', 'Accepter', 'Refuser', 'Cookies', 'Politique de confidentialité', '/fr/about/privacy']
  }[L];
  /* VISTO: a página ficou 2 segundos à vista, com JavaScript funcionando. Avisa o próprio site (/porta/visto), que só soma. Não identifica ninguém, não lê nem grava nada
     no aparelho, e por isso não depende dos cookies. Vai: o caminho da página, o nome do site de onde a pessoa veio (sem o endereço completo) e a marca da campanha. */
  (function () {
    try {
      if (ensaio || navigator.webdriver || location.hostname !== 'www.worldadventuresociety.org') return;
      var feito = false, relogio = 0, de = '', c = 'p=' + encodeURIComponent(location.pathname.slice(0, 200)), q = location.search;
      try { de = new URL(D.referrer).hostname; } catch (e) {}
      if (de) c += '&r=' + encodeURIComponent(de.slice(0, 100));
      var u = q.match(/[?&]utm_source=([^&]{1,60})/); if (u) c += '&utm_source=' + u[1];
      ['gclid', 'gbraid', 'wbraid', 'igsh', 'igshid', 'fbclid'].forEach(function (k) { if (new RegExp('[?&]' + k + '=').test(q)) c += '&' + k + '=1'; }); // só o nome da marca, nunca o código
      var manda = function (rota, x) { try { if (!(navigator.sendBeacon && navigator.sendBeacon(rota, x)) && window.fetch) fetch(rota, { method: 'POST', body: x, keepalive: true }).catch(function () {}); } catch (e) {} };
      var avisa = function () {
        if (feito || D.visibilityState !== 'visible') return; feito = true; D.removeEventListener('visibilitychange', corre);
        manda('/porta/visto', c);
      };
      var corre = function () { clearTimeout(relogio); if (!feito && D.visibilityState === 'visible') relogio = setTimeout(avisa, 2000); };
      D.addEventListener('visibilitychange', corre); corre();
      /* TEMPO: quanto tempo a página ficou à vista e em uso. Só depois de confirmada (acima). Para de contar quando a página some, ou depois de 2 minutos sem nenhum sinal da pessoa
         (vídeo ou áudio com som e vídeo de fora em uso contam como sinal); no máximo 30 minutos por página. Vai ao sair ou esconder a página, sem aceite, pela mesma razão do VISTO: não identifica
         ninguém e não lê nem grava nada no aparelho; o número vive só na memória desta página. Se a pessoa volta, vai só a diferença: a = tempo já contado, t = tempo agora, em milésimos. */
      if (!window.performance || !performance.now) return;
      var PARADO = 120000, TETO = 1800000, MAX_ENVIOS = 20, tempo = 0, contado = 0, envios = 0, desde = null, sinal = 0, preso = false;
      var vendo = function () { var a = D.activeElement; return !!(a && a.tagName === 'IFRAME') || Array.prototype.some.call(D.querySelectorAll('video,audio'), comSom); };
      var comSom = function (v) { return !v.paused && !v.ended && !v.muted && v.volume > 0; };
      var fecha = function (agora) { if (desde === null) return; var ate = preso ? agora : Math.min(agora, sinal + PARADO); if (ate > desde) tempo = Math.min(TETO, tempo + ate - desde); desde = agora; };
      var comeca = function () { if (desde === null && D.visibilityState === 'visible') { desde = sinal = performance.now(); preso = vendo(); } };
      var mexeu = function (ja) { var agora = performance.now(); if (desde === null || (ja !== true && agora - sinal < 1000)) return; fecha(agora); sinal = agora; preso = vendo(); };
      var sai = function () {
        fecha(performance.now()); desde = null; var t = Math.round(tempo); if (!feito || t - contado < 1000 || envios >= MAX_ENVIOS) return;
        manda('/porta/tempo', (contado ? c.split('&')[0] : c) + '&a=' + contado + '&t=' + t); contado = t; envios++;
      };
      D.addEventListener('visibilitychange', function () { if (D.visibilityState === 'hidden') sai(); else comeca(); });
      window.addEventListener('pagehide', sai); window.addEventListener('pageshow', comeca);
      ['scroll', 'pointerdown', 'pointermove', 'touchstart', 'wheel', 'keydown'].forEach(function (n) { window.addEventListener(n, mexeu, { passive: true, capture: true }); });
      window.addEventListener('blur', function () { setTimeout(function () { mexeu(true); }, 0); }); // tocou num vídeo de fora (YouTube): a página perde o foco para ele
      ['play', 'pause', 'ended', 'volumechange'].forEach(function (n) { D.addEventListener(n, function (e) { if (preso || comSom(e.target)) mexeu(true); }, true); }); // vídeo de fundo, sem som, não é sinal de ninguém
      comeca();
    } catch (e) { /* a contagem nunca atrapalha a página */ }
  })();
  function le() { try { return localStorage.getItem(K); } catch (e) { return null; } }
  function gr(v) { try { localStorage.setItem(K, v); } catch (e) {} }
  function liga() {
    if (on || !/(^|\.)worldadventuresociety\.org$/.test(location.hostname)) return;
    on = true; window['ga-disable-' + ID] = false; window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
    window.gtag('js', new Date());
    var c = { content_group: ensaio ? 'ensaio' : 'portal' }; if (ensaio) c.traffic_type = 'internal';
    window.gtag('config', ID, c);
    var s = D.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID; D.head.appendChild(s);
  }
  function desliga() {
    window['ga-disable-' + ID] = true; on = false;
    D.cookie.split(';').forEach(function (c) { var n = c.split('=')[0].trim(); if (/^_ga/.test(n)) ['', '; domain=.worldadventuresociety.org', '; domain=' + location.hostname].forEach(function (d) { D.cookie = n + '=; Max-Age=0; path=/' + d; }); });
  }
  function estilo() {
    if (D.getElementById('was-ck-css')) return;
    var s = D.createElement('style'); s.id = 'was-ck-css';
    s.textContent = '#was-ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:2147483000;max-width:620px;margin:0 auto;padding:16px 18px;box-sizing:border-box;background:#11161d;color:#e6e6e6;border:1px solid #262d37;border-top:4px solid #b90000;border-radius:6px;font:400 15px/1.5 Lato,Arial,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.45)}' +
      '#was-ck p{margin:0 0 12px;color:inherit;font:inherit}#was-ck div{display:flex;gap:10px;flex-wrap:wrap}' +
      '#was-ck button{flex:1 1 120px;min-height:44px;padding:8px 18px;border:1px solid #6b7480;border-radius:4px;background:#1b222b;color:#fff;font:700 15px Lato,Arial,sans-serif;cursor:pointer;-webkit-user-select:none;user-select:none}' +
      'html[data-tema="claro"] #was-ck{background:#fff;color:#1b222b;border-color:#c9c3b6;border-top-color:#b90000}html[data-tema="claro"] #was-ck button{background:#f7f5f0;color:#1b222b;border-color:#6b7480}' +
      'html #was-ck#was-ck button:hover{background:#b90000;border-color:#b90000;color:#fff}#was-ck button:focus-visible{outline:3px solid #b90000;outline-offset:2px}' +
      '#was-ck-l{display:block;margin:0 auto;padding:12px;background:none;border:0;color:#9aa3ad;font:400 13px Lato,Arial,sans-serif;text-decoration:underline;cursor:pointer;-webkit-user-select:none;user-select:none}#was-ck-l:hover{color:#fff}@media print{#was-ck,#was-ck-l{display:none}}';
    D.head.appendChild(s);
  }
  function pede() {
    if (D.getElementById('was-ck')) return; estilo();
    var d = D.createElement('section'), p = D.createElement('p'), v = D.createElement('div'); d.id = 'was-ck'; d.setAttribute('aria-label', T[3]); p.textContent = T[0] + ' '; var k = D.createElement('a'); k.href = T[5]; k.textContent = T[4]; k.style.cssText = 'color:inherit;text-decoration:underline'; p.appendChild(k);
    [[T[2], '0', desliga], [T[1], '1', liga]].forEach(function (x) { var b = D.createElement('button'); b.type = 'button'; b.textContent = x[0]; b.onclick = function () { gr(x[1]); x[2](); d.remove(); }; v.appendChild(b); });
    d.appendChild(p); d.appendChild(v); D.body.appendChild(d);
  }
  function ev(n, p) { if (on && window.gtag) window.gtag('event', n, p || {}); }
  function inicio() {
    var v = le(); if (v === '1') liga(); else if (v !== '0') pede();
    var fs = D.querySelectorAll('footer,.w-section[class*="footer" i],[class*="footer" i]'), f = fs[0];
    if (f && !D.getElementById('was-ck-l')) { estilo(); var l = D.createElement('button'); l.type = 'button'; l.id = 'was-ck-l'; l.textContent = T[3]; l.onclick = pede; f.appendChild(l); }
    // inscrição enviada com sucesso: o Webflow mostra o .w-form-done do formulário
    Array.prototype.forEach.call(D.querySelectorAll('.w-form'), function (w) {
      var ok = w.querySelector('.w-form-done'), fo = w.querySelector('form'), ja = false; if (!ok || !fo) return;
      new MutationObserver(function () { if (!ja && getComputedStyle(ok).display !== 'none') { ja = true; if (!ensaio) { try { navigator.sendBeacon('/porta/inscrito', 'portal'); } catch (e) {} } ev('generate_lead', { form_name: fo.getAttribute('data-name') || fo.id || 'formulario', lead_source: 'portal' }); } }).observe(ok, { attributes: true, attributeFilter: ['style', 'class'] });
    });
  }
  window.wasCookies = pede;
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', inicio); else inicio();
})();
