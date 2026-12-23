/* pagina404 1.0.2 (23/12/2026, chat 73): página de erro que ajuda a pessoa a achar o que queria. Busca já preenchida com as palavras do endereço e caminhos do portal, nas 4 línguas e nos 2 temas. Desfazer: tirar a linha do rodapé da página 404. */
(function () {
  var m = location.pathname.match(/^\/(en|es|fr)(?=\/|$)/), LG = m ? m[1] : 'pt', L = { pt: 0, en: 1, es: 2, fr: 3 }[LG], PRE = m ? m[0] : '';
  var T = {
    h: ['Este caminho não está no mapa', 'This path is not on the map', 'Este camino no está en el mapa', 'Ce chemin n’est pas sur la carte'],
    p: ['A página que você procura não existe ou mudou de endereço. Procure de novo ou siga por um destes caminhos.', 'The page you are looking for does not exist or has moved. Search again or take one of these paths.', 'La página que buscas no existe o cambió de dirección. Busca de nuevo o sigue por uno de estos caminos.', 'La page que vous cherchez n’existe pas ou a changé d’adresse. Cherchez à nouveau ou suivez l’un de ces chemins.'],
    l: ['O que você procura?', 'What are you looking for?', '¿Qué buscas?', 'Que cherchez-vous ?'],
    b: ['Buscar', 'Search', 'Buscar', 'Chercher'],
    r: ['Avisar a WAS deste erro', 'Tell WAS about this error', 'Avisar a la WAS de este error', 'Signaler cette erreur à la WAS']
  };
  var CAM = [['/world/adventure-map', ['Mapa da aventura', 'Adventure Map', 'Mapa de la aventura', 'Carte de l’aventure']], ['/guias-de-destino', ['Destinos', 'Destinations', 'Destinos', 'Destinations']], ['/world/great-explorers', ['Grandes exploradores', 'Great explorers', 'Grandes exploradores', 'Grands explorateurs']], ['/world/adventure-territories', ['Grandes reportagens', 'Great stories', 'Grandes reportajes', 'Grands reportages']], ['/content/library', ['Biblioteca', 'Library', 'Biblioteca', 'Bibliothèque']], ['/', ['Página inicial', 'Home page', 'Página de inicio', 'Page d’accueil']]];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function palavras() {
    var u = ''; try { u = decodeURIComponent(location.pathname.replace(/\/+$/, '').split('/').pop() || ''); } catch (e) { }
    u = u.replace(/\.\w{2,5}$/, '').replace(/[-_+]+/g, ' ').trim(); return u.length > 2 && u.length < 60 && /[a-zà-ÿ]{3}/i.test(u) && !/^(en|es|fr|404)$/.test(u) ? u : '';
  }
  function vai() {
    var h = document.querySelector('.service-pages-head'); if (!h || document.querySelector('.e4')) return;
    var alvo = h.closest('section,.w-container,[class*="service-pages"]:not(h2)') || h.parentElement, x = document.querySelector('.service-pages---info'), c = h.parentElement;
    while (c && x && !c.contains(x)) c = c.parentElement; c = c || alvo; c = c.closest('.home-section-default') || c;
    var A = 'html:not(#e4_a):not(#e4_b):not(#e4_c) ', C = 'html[data-tema="claro"]:not(#e4_a):not(#e4_b):not(#e4_c) ', st = document.createElement('style');
    st.textContent = A + '.e4{max-width:820px;margin:0 auto;padding:120px 20px 80px;box-sizing:border-box;text-align:left;width:100%}' +
      A + '.e4 h1{font:800 clamp(30px,5vw,46px)/1.12 Montserrat,system-ui,sans-serif;color:#fff!important;margin:0 0 16px}' + C + '.e4 h1{color:#14181d!important}' +
      A + '.e4 p{font:400 19px/1.55 Lato,system-ui,sans-serif;color:#d5dbe1!important;margin:0 0 26px}' + C + '.e4 p{color:#2b3036!important}' +
      A + '.e4 label{display:block;font:700 15px/1.3 Montserrat,system-ui,sans-serif;color:#e6edf3!important;margin:0 0 8px}' + C + '.e4 label{color:#1a1d21!important}' +
      A + '.e4 form{display:flex;gap:10px;margin:0 0 34px}' +
      A + '.e4 input{width:100%;box-sizing:border-box;height:50px;padding:0 16px;border:1px solid #8b949e;border-radius:4px;background:#0d1117!important;color:#fff!important;font:400 17px/1.3 Lato,system-ui,sans-serif}' + C + '.e4 input{background:#fff!important;color:#14181d!important;border-color:#6b6558}' +
      A + '.e4 button{height:50px;padding:0 24px;border:0;border-radius:4px;background:#b90000!important;color:#fff!important;font:700 15px/1 Montserrat,system-ui,sans-serif;cursor:pointer}' +
      A + '.e4 ul{list-style:none;margin:0 0 30px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}' + A + '.e4 li{margin:0}' +
      A + '.e4 li a{display:flex;align-items:center;min-height:52px;padding:8px 18px;border:1px solid #9aa3ad;border-radius:4px;background:#161b22!important;color:#fff!important;font:700 15px/1.25 Montserrat,system-ui,sans-serif;text-decoration:none!important}' +
      C + '.e4 li a{background:#fff!important;color:#1a1d21!important;border-color:#6b6558}' +
      A + '.e4 li a:hover,' + A + '.e4 li a:focus-visible,' + C + '.e4 li a:hover,' + C + '.e4 li a:focus-visible{background:#b90000!important;border-color:#b90000;color:#fff!important}' +
      A + '.e4 .e4r{font:400 16px/1.4 Lato,system-ui,sans-serif;color:#ff8a80!important;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:10px 0}' + C + '.e4 .e4r{color:#a3180f!important}' +
      '@media (max-width:479px){' + A + '.e4{padding-top:100px}' + A + '.e4 form{flex-direction:column}' + A + '.e4 button{width:100%}' + A + '.e4 input{width:100%}}';
    document.head.appendChild(st);
    var d = document.createElement('div'); d.className = 'e4';
    d.innerHTML = '<h1>' + esc(T.h[L]) + '</h1><p>' + esc(T.p[L]) + '</p><form action="' + PRE + '/search" method="get" role="search"><div style="flex:1 1 auto;min-width:0"><label for="e4q">' + esc(T.l[L]) + '</label><input id="e4q" name="query" type="search" autocomplete="off" value="' + esc(palavras()) + '"></div><button type="submit" style="align-self:flex-end">' + esc(T.b[L]) + '</button></form><ul>' +
      CAM.map(function (x) { return '<li><a href="' + esc(PRE + (x[0] === '/' ? (PRE ? '' : '/') : x[0])) + '">' + esc(x[1][L]) + '</a></li>'; }).join('') + '</ul><a class="e4r" href="' + PRE + '/contact/report-an-error">' + esc(T.r[L]) + '</a>';
    c.parentNode.insertBefore(d, c); c.style.display = 'none';
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', vai); else vai();
})();
