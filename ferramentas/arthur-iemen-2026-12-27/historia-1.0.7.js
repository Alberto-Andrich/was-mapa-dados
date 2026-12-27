/* Uma foto, uma história: página de cada história (/historias/...). v1.0.7, 27/12/2026.
   1.0.7 = lê a lista de 12 histórias (entrada-1.0.4.json) e, na foto de arquivo pessoal, a ficha diz "Foto: arquivo pessoal", não "Fotógrafo". Desfazer: 1.0.6.
   1.0.6 = 1.0.4 + a caixa do fim, em português, não fala mais de tradução. Desfazer: 1.0.4.
   1.0.4 = lê a lista de 11 histórias (entrada-1.0.3.json). Desfazer: 1.0.3.
   1.0.3 = lê a lista de 10 histórias (entrada-1.0.2.json). Desfazer: 1.0.2.
   1.0.2 = título escuro no tema claro (saía branco no bege).
   1.0.1 = a logo do menu não cobre mais a foto (cobria o rosto do Arthur Simões no celular) e a caixa do fim diz que o relato é do autor.
   Traduz os rótulos fixos do modelo, separa o crédito do título no celular, põe a descrição de busca
   e tira das listas as histórias que ainda não foram liberadas. Desfazer: 1.0.1. */
(function () {
  var W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var G = (location.pathname.match(/^\/(en|es|fr)(?=\/|$)/) || [])[1] || 'pt', L = { pt: 0, en: 1, es: 2, fr: 3 }[G];
  var T = {
    'Fotógrafo': ['Fotógrafo', 'Photographer', 'Fotógrafo', 'Photographe'],
    'ano da foto': ['Ano da foto', 'Year of the photo', 'Año de la foto', 'Année de la photo'],
    'local': ['Local', 'Place', 'Lugar', 'Lieu'],
    'quem está na foto': ['Quem está na foto', 'Who is in the photo', 'Quién aparece en la foto', 'Sur la photo'],
    'SOBRE O AUTOR': ['Sobre o autor', 'About the author', 'Sobre el autor', 'À propos de l’auteur'],
    'Tags:': ['Assuntos:', 'Topics:', 'Temas:', 'Sujets :'],
    'Mais histórias de': ['Mais histórias de', 'More stories by', 'Más historias de', 'D’autres histoires de'],
    'Outras histórias': ['Outras histórias', 'Other stories', 'Otras historias', 'Autres histoires'],
    'Todas histórias': ['Todas as histórias', 'All stories', 'Todas las historias', 'Toutes les histoires']
  };
  var C = ['© World Adventure Society. Todos os direitos reservados. Proibida a reprodução sem autorização por escrito.',
    '© World Adventure Society. All rights reserved. No reproduction without written permission.',
    '© World Adventure Society. Todos los derechos reservados. Prohibida la reproducción sin autorización por escrito.',
    '© World Adventure Society. Tous droits réservés. Reproduction interdite sans autorisation écrite.'];
  /* histórias com foto do arquivo pessoal do autor */
  var ACERVO = ["escoltado-no-iemen"], CR = ["arquivo pessoal de Arthur Simões / WAS", "Arthur Simões personal archive / WAS", "archivo personal de Arthur Simões / WAS", "archives personnelles d’Arthur Simões / WAS"][L];
  function acervo(sec) {
    if (ACERVO.indexOf((location.pathname.match(/historias\/([a-z0-9-]+)/) || [])[1]) < 0) return;
    var f = [].slice.call(sec.querySelectorAll('.cpg-umafoto-ficha-pergunta,.cpg-umafoto-ficha-resposta'));
    for (var i = 0; i < f.length - 1; i++) {
      if (f[i].textContent.trim() !== 'Fotógrafo' || !f[i + 1].classList.contains('cpg-umafoto-ficha-resposta')) continue;
      var r = f[i + 1].querySelector('a') || f[i + 1]; f[i].textContent = ['Foto', 'Photo', 'Foto', 'Photo'][L]; r.textContent = CR; return;
    }
  }
  function anda() {
    var sec = document.querySelector('.cpg-umafoto-section'); if (!sec) return;
    acervo(sec);
    var st = document.createElement('style');
    st.textContent = 'html[data-tema=claro]:not(#h_a):not(#h_b):not(#h_c):not(#h_d):not(#h_e) .cpg-umafoto-section h1.cpg-umafoto-head{color:#1a1d21!important;text-shadow:none!important}.cpg-umafoto-section .cpg-umafoto-ficha-pergunta{white-space:normal;padding-right:12px}' +
      '.cpg-umafoto-section .cpg-umafoto-foto-div{margin-top:36px!important}@media (max-width:767px){.cpg-umafoto-section .cpg-umafoto-foto-div{margin-top:86px!important}.cpg-umafoto-section .cpg-umafoto-heroimg-creditos{position:static!important;display:block!important;width:auto!important;height:auto!important;margin:0!important;padding:8px 16px 0!important;text-align:right;line-height:1.4}' +
      '.cpg-umafoto-section .cpg-umafoto-head{margin-top:16px!important}}';
    document.head.appendChild(st);
    var h = sec.querySelector('h1.cpg-umafoto-head'); if (h && h.style.color) h.style.removeProperty('color');
    var w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT), n, k;
    while ((n = w.nextNode())) {
      k = n.nodeValue.replace(/[\s\u00a0]+/g, ' ').trim();
      if (T.hasOwnProperty(k) && !n.parentNode.closest('.cpg-umafoto-ficha-resposta,.rtb-conteudogeral,h1,h2,h3')) n.nodeValue = T[k][L];
      else if (/^Copyright © 2016-2023 World Adventure Society/.test(k)) n.nodeValue = C[L];
    }
    fetch(W + 'uma-foto/entrada-1.0.4.json').then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }).then(function (d) {
      var por = {}; d.itens.forEach(function (x) { por[x.s] = x; });
      var aqui = por[(location.pathname.match(/historias\/([a-z0-9-]+)/) || [])[1]];
      var r = aqui && aqui[G] && aqui[G].r, m = document.querySelector('meta[name="description"]');
      if (r && (!m || !m.content)) { if (!m) { m = document.createElement('meta'); m.name = 'description'; document.head.appendChild(m); } m.content = r; }
      [].forEach.call(sec.querySelectorAll('a[href*="historias/"]'), function (a) {
        var s = (a.getAttribute('href').match(/historias\/([a-z0-9-]+)/) || [])[1], i = a.closest('.w-dyn-item');
        if (s && i && !por[s]) i.style.display = 'none';
      });
      [].forEach.call(sec.querySelectorAll('.w-dyn-list'), function (l) {
        var v = [].some.call(l.querySelectorAll('.w-dyn-item'), function (i) { return i.style.display !== 'none'; });
        if (!v) { l.style.display = 'none'; var p = l.previousElementSibling; if (p && /maishistoriasde|outrashistorias/.test(p.className)) p.style.display = 'none'; }
      });
    }).catch(function (e) { console.warn('uma-foto', e); });
  }
  var A = ['Relato do autor, revisado com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
    'Written by the author, edited and translated with the help of artificial intelligence. Spotted a mistake, or have something to add? Send us a contribution.',
    'Relato del autor, revisado y traducido con apoyo de inteligencia artificial. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
    'Récit de l’auteur, relu et traduit avec l’aide de l’intelligence artificielle. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'];
  function caixa() { var p = document.querySelector('.wm-melhorar .tx p'); if (p && p.textContent !== A[L]) p.textContent = A[L]; return !!p; }
  if (!caixa()) { var o = new MutationObserver(function () { if (caixa()) o.disconnect(); }); o.observe(document.documentElement, { childList: true, subtree: true }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', anda); else anda();
})();
