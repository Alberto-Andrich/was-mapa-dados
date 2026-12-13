/* WAS · Contagens do CMS no site (PROPOSTA 1.0.0, 13/12/2026). Ainda não está no site.
   Uso: qualquer elemento com data-was-conta="<caminho>" recebe o número certo vindo de
   https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/contagens-1.json
   Exemplos de caminho:
     total.destinos · total.exploradores · total.livros
     por.destinosPorContinente.Ásia · por.exploradoresPorCategoria.Polos · por.guiasPorCategoria.vulcoes
   Se o arquivo não vier (sem token, erro, fora do ar), nada muda: fica o número que já está na página.
   O texto em volta do número fica intacto; só a primeira sequência de dígitos é trocada. */
(function () {
  var URL_C = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/contagens-1.json';
  function pega(o, caminho) {
    return caminho.split('.').reduce(function (a, k) { return a == null ? a : a[k]; }, o);
  }
  function aplica(dados) {
    var loc = (document.documentElement.lang || 'pt').slice(0, 2);
    var nf = new Intl.NumberFormat(loc === 'en' ? 'en-US' : loc === 'es' ? 'es-ES' : loc === 'fr' ? 'fr-FR' : 'pt-BR');
    document.querySelectorAll('[data-was-conta]').forEach(function (el) {
      var n = pega(dados, el.getAttribute('data-was-conta'));
      if (typeof n !== 'number') return;
      el.textContent = /\d/.test(el.textContent) ? el.textContent.replace(/\d[\d.,\s]*/, nf.format(n) + ' ') .replace(/\s+$/, '') : nf.format(n);
      el.setAttribute('data-was-conta-ok', '1');
    });
    window.WAS_CONTAGENS = dados;
    document.dispatchEvent(new CustomEvent('was:contagens', { detail: dados }));
  }
  fetch(URL_C).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(aplica).catch(function () {});
})();
