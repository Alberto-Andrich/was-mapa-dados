/* servicos-destino 1.0.4 (26/12/2026): = 1.0.3 + altitudes-3.json (Larkya La, no Manaslu: 5.106 m, com a divergência dita na caixa). Desfazer: 1.0.3. */
/* servicos-destino 1.0.3: = 1.0.2 + altitudes-2.json (71 destinos). */
/* servicos-destino 1.0.2: = 1.0.1 + altitude da visita e da noite em números. */
/* servicos-destino 1.0.1 (23/12/2026, chat 73): = 1.0.0 + quadro de altitude nos 65 destinos com visita acima de 2.500 m (dados: conta 2, lote 4). Desfazer: 1.0.0.
   servicos-destino 1.0.0 (23/12/2026, chat 73): no fim da Segurança de cada destino, ligação para Saúde, telefones de emergência, documentos e alertas do país.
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
  /* destinos com visita acima de 2.500 m: só eles baixam v1/saude/altitudes-1.json */
  var ALTOS = ' machu-picchu mont-blanc-chamonix mount-fuji matterhorn-zermatt huascaran-cordillera-blanca drakensberg song-kul jebel-shams karakul-lake-tajikistan chimgan-mountains mount-paektu la-rinconada atacama-desert salar-de-uyuni chimborazo caparao-national-park pico-da-neblina-national-park ojos-del-salado broad-peak gasherbrum-i annapurna-i nanga-parbat manaslu dhaulagiri cho-oyu makalu lhotse kangchenjunga k2 carstensz-pyramid vinson-massif mount-elbrus mount-everest virunga-national-park mount-rinjani ol-doinyo-lengai mount-nyiragongo villarrica-volcano mount-bromo mount-teide kilimanjaro-national-park manu-national-park canaima-national-park yosemite-national-park sagarmatha-national-park yellowstone-national-park grand-canyon-national-park itatiaia-national-park aconcagua mount-etna pico-de-orizaba mariposa-monarca iztaccihuatl-popocatepetl toubkal-national-park volcanoes-national-park pico-do-fogo pico-basile cameroon rila-national-park vanoise-national-park bjeshket-e-nemuna-national-park durmitor-national-park retezat-national-park triglav-national-park swiss-national-park ordesa-y-monte-perdido-national-park kamchatka-volcanoes altai-mountains-belukha band-e-amir-national-park mount-aragats paro-taktsang-tigers-nest '.indexOf(' ' + slug + ' ') >= 0;
  var AL = {
    h: ['Altitude', 'Altitude', 'Altitud', 'Altitude'],
    p: ['O mal da altitude costuma aparecer acima de 2.500 m. Suba devagar e conheça os sinais de alerta.', 'Altitude sickness usually appears above 2,500 m. Go up slowly and learn the warning signs.', 'El mal de altura suele aparecer por encima de 2.500 m. Sube despacio y conoce las señales de alerta.', 'Le mal des montagnes apparaît souvent au-dessus de 2 500 m. Montez lentement et apprenez les signes d’alerte.'],
    g: ['Guia rápido de altitude', 'Quick altitude guide', 'Guía rápida de altitud', 'Guide rapide de l’altitude']
  };
  function altNum(o) {
    var f = function (n) { return new Intl.NumberFormat(['pt-BR', 'en', 'es', 'fr'][L], { useGrouping: 'always' }).format(n) + '\u00a0m'; };
    return ['Visita até %m', 'Visit up to %m', 'Visita hasta %m', 'Visite jusqu’à %m'][L].replace('%m', f(o.m)) + (o.d ? ['; noite a %d.', '; night at %d.', '; noche a %d.', ' ; nuit à %d.'][L].replace('%d', f(o.d)) : '.');
  }
  function altitude(o) {
    var c = document.querySelector('.sd-cx'); if (!o || !c || document.querySelector('.sd-al')) return;
    var d = document.createElement('div'); d.className = 'sd-al';
    d.innerHTML = '<p>' + esc(AL.h[L]) + '</p><div class="sd-t"><b>' + esc(altNum(o)) + '</b> ' + esc(o.n[L]) + ' ' + esc(AL.p[L]) + '</div><div class="sd-l"><a href="' + PRE + '/travel-health#guia-altitude">' + esc(AL.g[L]) + '</a></div>';
    c.insertBefore(d, c.firstChild);
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function monta(cc) {
    var s = document.getElementById('seguranca'), w = s && (s.querySelector('.dw-wrap') || s); if (!w || document.querySelector('.sd-cx')) return;
    var nome = cc.toUpperCase(); try { nome = new Intl.DisplayNames([['pt-BR', 'en', 'es', 'fr'][L]], { type: 'region' }).of(nome); } catch (e) { }
    var A = 'html:not(#sd_a):not(#sd_b):not(#sd_c) ', C = 'html[data-tema="claro"]:not(#sd_a):not(#sd_b):not(#sd_c) ', st = document.createElement('style');
    st.textContent = A + '.sd-cx{max-width:var(--was-·-largura-de-leitura-texto,820px);margin:28px auto 0;box-sizing:border-box}' +
      A + '.sd-cx p{font:700 17px/1.35 Montserrat,system-ui,sans-serif;margin:0 0 12px;color:#e6edf3!important}' + C + '.sd-cx p{color:#1a1d21!important}' +
      A + '.sd-al{margin:0 0 24px}' + A + '.sd-t{font:400 17px/1.55 Lato,system-ui,sans-serif;margin:0 0 14px;color:#d5dbe1!important}' + C + '.sd-t{color:#2b3036!important}' +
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
    if (ALTOS) fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/saude/altitudes-3.json').then(function (r) { return r.json(); }).then(function (j) { altitude(j[slug]); }).catch(function () { });
  }
  function vai() {
    fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/destinos-paises.json').then(function (r) { return r.json(); }).then(function (j) { var c = (j.d || {})[slug]; if (c && /^[a-z]{2}$/.test(c[0])) monta(c[0]); }).catch(function () { });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', vai); else vai();
})();
