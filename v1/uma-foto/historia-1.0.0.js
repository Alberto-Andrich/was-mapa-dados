/* Uma foto, uma história: página de cada história (/historias/...). v1.0.0, 25/12/2026.
   Traduz os rótulos fixos do modelo, separa o crédito do título no celular, põe a descrição de busca
   e tira das listas as histórias que ainda não foram liberadas. Desfazer: tirar a linha do rodapé do modelo. */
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
  function anda() {
    var sec = document.querySelector('.cpg-umafoto-section'); if (!sec) return;
    var st = document.createElement('style');
    st.textContent = '.cpg-umafoto-section .cpg-umafoto-ficha-pergunta{white-space:normal;padding-right:12px}' +
      '@media (max-width:767px){.cpg-umafoto-section .cpg-umafoto-heroimg-creditos{position:static!important;display:block!important;width:auto!important;height:auto!important;margin:0!important;padding:8px 16px 0!important;text-align:right;line-height:1.4}' +
      '.cpg-umafoto-section .cpg-umafoto-head{margin-top:16px!important}}';
    document.head.appendChild(st);
    var w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT), n, k;
    while ((n = w.nextNode())) {
      k = n.nodeValue.replace(/[\s\u00a0]+/g, ' ').trim();
      if (T.hasOwnProperty(k) && !n.parentNode.closest('.cpg-umafoto-ficha-resposta,.rtb-conteudogeral,h1,h2,h3')) n.nodeValue = T[k][L];
      else if (/^Copyright © 2016-2023 World Adventure Society/.test(k)) n.nodeValue = C[L];
    }
    fetch(W + 'uma-foto/entrada-1.0.1.json').then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }).then(function (d) {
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
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', anda); else anda();
})();
