/* aviso-aventura 1.0.0 (24/12/2026, regra do Alberto, 10h24): aviso "Antes de ir" no fim de destinos, lugares e atividades, 4 línguas.
   Entra antes de Outros serviços / Compartilhar / Ajude a melhorar / rodapé, o que vier primeiro. Textos: ferramentas/aviso-aventura/TEXTO.md.
   Para uma página não ter o aviso: pôr data-aviso-aventura em qualquer elemento dela. Lista, instalação e como desfazer: ferramentas/aviso-aventura/LEIA.md */
(function () {
  'use strict';
  if (window.__wasAvisoAventura) return; window.__wasAvisoAventura = 1;
  /* a ponte do tema mostra o endereço antigo (/mundo-was/…) até 2,5 s depois do load: vale o novo */
  var W = window.__wasPonte, U = W && W.velho === location.pathname ? W.novo : location.pathname;
  var M = U.match(/^\/(en|es|fr)(?=\/|$)/), H = (document.documentElement.lang || '').slice(0, 2).toLowerCase();
  var L = M ? M[1] : /^(en|es|fr)$/.test(H) ? H : 'pt';
  var P = U.replace(/^\/(en|es|fr)(?=\/|$)/, '').replace(/\/+$/, '') || '/';

  /* ONDE APARECE (sem o prefixo da língua) */
  var PASTAS = /^\/(destinations|expedicoes|atividades-outdoor|guias-de-destino|destination-guides|paises|radar)\/[^\/]+$/;
  var PAGINAS = ' /guias-de-destino /destination-guides /adventure-calculators /adventure-calendar /packing-lists /trip-plan /when-to-go /alerts /emergency-numbers /travel-health /travel-requirements ';
  var FICHAS = /^\/travel-requirements-[a-z-]+$/;
  var MUNDO = ' adventure-territories antarctica astrophotography auroras brejoes-connection calculated-risk cambridge-bay castles costa-rica expeditions itineraries living-jewels-of-costa-rica northeast-greenland northwest-passage pantanal partner-expeditions polar-route routes-and-trails socotra the-leap weather world-by-land yellowstone ';
  var GERAL = ' bahamas-mergulho-com-tubaroes canion-5-diamantes chegando-a-capital-dos-sherpas de-sao-paulo-para-o-caribe-nossa-vida-no-catamara-ocean-eyes expedicoes-culturais-marrakech faca-fotos-mais-coloridas-qual-o-maior-desafio iniciando-na-aventura-de-mergulho mergulho-em-cavernas-cenote-dos-pisos-um-dos-mais-bonitos-da-peninsula-de-yucatan-no-mexico meu-caminho-pelo-sertao-do-rosa pedreira-do-bigua-em-laranjal-paulista-opcao-para-os-mergulhadores-de-sao-paulo remada-de-circum-navegacao-da-ilhabela-de-surfski-3-dias saiba-mais-sobre-a-hipotermia sanner-moraes-canionismo voo-para-lukla-e-primeiro-dia-de-trekking ';
  var FORA = ' /paises/global /radar/high-seas-treaty-in-force ';
  function tem(lista, x) { return lista.indexOf(' ' + x + ' ') > -1; }
  function vale() {
    var m;
    if (tem(FORA, P)) return false;
    if (PASTAS.test(P) || FICHAS.test(P) || tem(PAGINAS, P)) return true;
    if ((m = P.match(/^\/world\/([^\/]+)$/))) return tem(MUNDO, m[1]);
    if ((m = P.match(/^\/conteudo-geral\/([^\/]+)$/))) return tem(GERAL, m[1]);
    return false;
  }
  if (!vale()) return;

  var T = {
    pt: ["Aventure-se com responsabilidade", "Toda aventura tem risco, do mais sutil ao mais extremo. O que você lê aqui é uma porta de entrada: serve para conhecer o lugar e saber por onde começar a pesquisa. Nenhuma informação e nenhum aviso da WAS substituem a palavra das autoridades locais e de guias e agências experientes.", "Antes de decidir, fale com eles e confira os avisos oficiais do dia, porque as condições mudam depressa. Para decidir se vai, confie só nessas fontes. Daqui em diante, buscar a informação mais atual e precisa é responsabilidade sua."],
    en: ["Adventure responsibly", "Every adventure carries risk, from the subtlest to the most extreme. What you read here is a starting point: it helps you get to know the place and see where to begin your research. No information or warning from WAS replaces the word of local authorities and of experienced guides and agencies.", "Before you decide, talk to them and check that day's official advice, because conditions change fast. When deciding whether to go, trust only those sources. From here on, finding the most current and accurate information is your own responsibility."],
    es: ["Aventúrate con responsabilidad", "Toda aventura tiene riesgo, del más sutil al más extremo. Lo que lees aquí es una puerta de entrada: sirve para conocer el lugar y saber por dónde empezar a investigar. Ninguna información ni aviso de la WAS sustituye la palabra de las autoridades locales y de guías y agencias con experiencia.", "Antes de decidir, habla con ellos y consulta los avisos oficiales del día, porque las condiciones cambian rápido. Para decidir si vas, confía solo en esas fuentes. De aquí en adelante, buscar la información más actual y precisa es tu responsabilidad."],
    fr: ["L’aventure, avec responsabilité", "Toute aventure comporte un risque, du plus discret au plus extrême. Ce que vous lisez ici est une porte d’entrée : elle aide à découvrir le lieu et à savoir par où commencer vos recherches. Aucune information ni aucun avertissement de la WAS ne remplace la parole des autorités locales, des guides et des agences expérimentés.", "Avant de décider, parlez-leur et consultez les avis officiels du jour, car les conditions changent vite. Pour décider de partir ou non, ne vous fiez qu’à ces sources. À partir de là, chercher l’information la plus récente et la plus précise relève de votre responsabilité."]
  }[L];

  /* 9 ids: ganha do passo automático do tema claro */
  var N = 'html', i; for (i = 1; i < 10; i++) N += ':not(#av' + i + ')';
  var A = N + ' .was-aviso-aventura', C = N + '[data-tema="claro"][data-tema-pag] .was-aviso-aventura';
  var css = A + '{display:block;box-sizing:border-box;width:100%;max-width:860px;margin:0 auto;padding:48px 20px;background:transparent!important;box-shadow:none!important;border:0!important;text-align:left}' +
    A + ' .av-c{box-sizing:border-box;padding:20px 24px;background:#11161d!important;border:0!important;border-left:4px solid #b90000!important;box-shadow:none!important}' +
    A + ' h2{margin:0 0 10px;padding:0;border:0;font:600 20px/1.3 Montserrat,system-ui,sans-serif;letter-spacing:normal;text-transform:none;color:#fff!important}' +
    A + ' p{margin:0;max-width:none;font:400 17px/1.6 Lato,system-ui,sans-serif;color:#d5dbe1!important}' + A + ' p+p{margin-top:10px}' +
    C + ' .av-c{background:#fff!important;border-left-color:#a3180f!important;box-shadow:0 0 0 1px #d9d4ca!important}' +
    C + ' h2{color:#1a1d21!important}' + C + ' p{color:#2b3036!important}' +
    '@media (max-width:600px){' + A + '{padding-top:36px;padding-bottom:36px}' + A + ' .av-c{padding:18px}}' +
    '@media print{' + [A, C].map(function (s) {
      return s + '{position:relative;z-index:1;background:#fff!important;padding:12pt 0;break-inside:avoid;page-break-inside:avoid}' + s + ' .av-c{background:#fff!important;border-left-color:#000!important;box-shadow:none!important;padding:0 0 0 10pt}' + s + ' h2,' + s + ' p{color:#000!important}' + s + ' h2{font-size:12pt}' + s + ' p{font-size:10pt}';
    }).join('') + '}';

  /* querySelector devolve o primeiro na ordem da página */
  var FIM = '.os-sec,.wl-shb.wl-shp-f,.wm-melhorar,footer.footer-section';
  var av;
  function monta() {
    var st = document.createElement('style'); st.id = 'was-aviso-aventura-css'; st.textContent = css; document.head.appendChild(st);
    av = document.createElement('aside'); av.className = 'was-aviso-aventura'; av.setAttribute('aria-labelledby', 'was-av-t');
    var c = document.createElement('div'), h = document.createElement('h2'); c.className = 'av-c'; h.id = 'was-av-t'; h.textContent = T[0]; c.appendChild(h);
    [T[1], T[2]].forEach(function (x) { var p = document.createElement('p'); p.textContent = x; c.appendChild(p); });
    av.appendChild(c);
  }
  function encaixa() {
    var a = document.querySelector(FIM);
    if (a && a.parentNode && a.previousElementSibling !== av) a.parentNode.insertBefore(av, a);
  }
  function inicia() {
    /* página 404 abre no endereço pedido: sem aviso. Nem onde já houver um. */
    if (document.querySelector('.was-aviso-aventura,[data-aviso-aventura],.service-pages-head,.e4')) return;
    monta(); encaixa();
    /* os blocos do fim chegam por outros scripts: confere a ordem algumas vezes e para */
    [300, 1000, 2500, 4500, 7000].forEach(function (t) { setTimeout(encaixa, t); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', inicia); else inicia();
})();
