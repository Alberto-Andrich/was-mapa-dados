/* WAS endereco 1.0.0 (29/12/2026, Conta 2 I; decisão do Alberto, 29/12, 18h16): mostra o endereço oficial da WAS em Contato (/contact/send-a-message) e Onde estamos (/about/where-we-are), nas 4 línguas, e põe para o Google o JSON-LD de Organization com PostalAddress.
   Em qualquer outra página não faz nada. Aceita com e sem /en, /es, /fr, e os nomes antigos em português das pastas e das páginas (a ponte do tema troca o endereço por uns segundos). Sem mapa, sem telefone, sem pedido à rede.
   Nunca editar: fazer versão nova. Desfazer: tirar a linha que chama este arquivo. */
(function () {
  var m = location.pathname.match(/^\/(?:(en|es|fr)\/)?(?:(?:contact|contato)\/(?:send-a-message|enviar-mensagem)|(?:about|sobre-a-was)\/(?:where-we-are|onde-estamos))\/?$/i);
  if (!m) return;
  var l = (m[1] || 'pt').toLowerCase(), ID = 'was-endereco';
  var T = { pt: ['Endereço oficial', 'Brasil'], en: ['Official address', 'Brazil'], es: ['Dirección oficial', 'Brasil'], fr: ['Adresse officielle', 'Brésil'] }[l];
  var LD = { '@context': 'https://schema.org', '@type': 'Organization', name: 'World Adventure Society', alternateName: 'WAS', url: 'https://www.worldadventuresociety.org/',
    address: { '@type': 'PostalAddress', streetAddress: 'Rua Professor Estevão Pinto, 680 / 201-C, Serra', addressLocality: 'Belo Horizonte', addressRegion: 'MG', postalCode: '30220-060', addressCountry: 'BR' } };
  var S = '#' + ID + '#' + ID, CSS =
    S + '{box-sizing:border-box;display:block;width:100%;margin:0;padding:36px 24px;background:#0f1318!important;border-top:1px solid #3a4049;color:#fff!important;font-family:Lato,"Open Sans",system-ui,sans-serif;text-align:center;position:relative;clear:both}' +
    S + ' h2{margin:0 0 10px;padding:0;border:0;background:none;font:600 14px/1.4 Montserrat,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;text-align:center;color:#d3d6da!important}' +
    S + ' address{margin:0 auto;padding:0;max-width:640px;font-style:normal;font-size:17px;line-height:1.6;text-align:center;color:#fff!important;overflow-wrap:break-word}' +
    S + ' strong{font-weight:700;color:inherit!important}' +
    'html[data-tema="claro"] ' + S + '{background:#f7f5f0!important;border-top-color:#cfc9bc;color:#1a1d21!important}' +
    'html[data-tema="claro"] ' + S + ' h2{color:#4a5361!important}' +
    'html[data-tema="claro"] ' + S + ' address{color:#1a1d21!important}';
  function poe() {
    if (document.getElementById(ID)) return;
    var s = document.createElement('section'), c = document.createElement('style'), j = document.createElement('script');
    s.id = ID; s.setAttribute('aria-labelledby', ID + '-t');
    s.innerHTML = '<h2 id="' + ID + '-t">' + T[0] + '</h2><address translate="no"><strong>World Adventure Society</strong><br>Rua Professor Estevão Pinto, 680 / 201-C<br>Serra, Belo Horizonte, MG<br>30220-060, ' + T[1] + '</address>';
    c.textContent = CSS; j.type = 'application/ld+json'; j.textContent = JSON.stringify(LD);
    s.appendChild(c); s.appendChild(j);
    var f = document.querySelector('.footer-masterdiv') || document.querySelector('footer,[role="contentinfo"]');
    if (f && f.parentNode) f.parentNode.insertBefore(s, f); else document.body.appendChild(s);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', poe); else poe();
})();
