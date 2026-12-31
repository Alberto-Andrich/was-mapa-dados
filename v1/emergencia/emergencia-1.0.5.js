/* emergencia-1.0.5 (31/12/2026): = emergencia-1.0.4.js + paises-4.json (Namíbia sem o 10177, Uruguai sem o 02911). Gerado por ferramentas/emergencia-telefones-2026-12-31/monta.py. Desfazer: voltar para emergencia-1.0.4.js. */
/* emergencia-1.0.4 (24/12/2026, pedido do Alberto 20h18): = emergencia-1.0.3.js + o botão para a Burocracia usa o nome novo, "Antes de embarcar". Gerado por ferramentas/burocracia/antes_de_embarcar.py. Desfazer: voltar para emergencia-1.0.3.js. */
/* emergencia-1.0.3 (24/12/2026, conferência de segurança): = 1.0.2 + paises-3.json (Canadá, Iêmen, Turquia, Espanha, Portugal, Itália) e nome da região embaixo do número.
   A 1.0.2 dizia usar paises-2.json, mas ainda pedia paises.json: aqui o endereço está certo. Desfazer: 1.0.2. */
/* emergencia-1.0.2 (23/12/2026): = 1.0.1 + paises-2.json (espanhol informal). Desfazer: 1.0.1. */
/* Resgate e emergência WAS 1.0.0 (23/12/2026). Página /emergency-numbers (e /en, /es, /fr).
   Monta tudo dentro de #was-emergencia: título, aviso, busca por país, ficha com os telefones e 5 guias.
   Dados: <base>/v1/emergencia/paises-4.json e guias.json. Para teste: window.WAS_EMERGENCIA_BASE
   = endereço que termina antes de v1/, e <div id="was-emergencia" data-lang="fr">. Sem bibliotecas.
   Regra de dados: número null aparece como "Sem número confirmado", nunca escondido nem deduzido.
   A última ficha aberta fica no localStorage (was-emergencia-ficha) e aparece se os dados não carregarem.
   Desfazer: tirar a linha deste script do rodapé da página. LEIA: LEIA.md */
(function () {
  'use strict';
  if (window.__wasEmergencia) return; window.__wasEmergencia = 1;
  var RAIZ = 'https://was-mapa-dados.albertoandrich.workers.dev/';
  var BASE = String(window.WAS_EMERGENCIA_BASE || RAIZ).replace(/\/?$/, '/') + 'v1/emergencia/';
  var BAND = RAIZ + 'v1/alerta/bandeiras/', GUARDA = 'was-emergencia-ficha';
  var LG = ['pt', 'en', 'es', 'fr'], path = location.pathname;
  var L, PRE, LOC, el, P = null, G = null, ks = [], atual = '';
  var TIT0 = document.title;

  var X = {
    kick: ['Serviço WAS', 'WAS service', 'Servicio WAS', 'Service WAS'],
    h1: ['Resgate e emergência', 'Rescue and emergency', 'Rescate y emergencia', 'Secours et urgences'],
    intro: ['Os telefones de polícia, ambulância, bombeiros e resgate de cada país, com fonte e data. E cinco guias curtos para pedir ajuda na montanha, no mar e longe de casa.', 'Police, ambulance, fire and rescue numbers for each country, with source and date. Plus five short guides to calling for help in the mountains, at sea and far from home.', 'Los teléfonos de policía, ambulancia, bomberos y rescate de cada país, con fuente y fecha. Y cinco guías cortas para pedir ayuda en la montaña, en el mar y lejos de casa.', 'Les numéros de police, d’ambulance, de pompiers et de secours de chaque pays, avec source et date. Et cinq guides courts pour demander de l’aide en montagne, en mer et loin de chez vous.'],
    aviso: ['Em perigo agora? Ligue para a emergência local. A WAS não faz resgate e não recebe pedidos de socorro.', 'In danger now? Call the local emergency number. WAS does not carry out rescues or receive distress calls.', '¿En peligro ahora? Llama a la emergencia local. La WAS no hace rescates ni recibe llamadas de socorro.', 'En danger maintenant ? Appelez les secours locaux. La WAS n’effectue pas de sauvetage et ne reçoit pas d’appels de détresse.'],
    pais: ['Onde você está', 'Where you are', 'Dónde estás', 'Où vous êtes'],
    busca: ['Busque um país', 'Search for a country', 'Busca un país', 'Cherchez un pays'],
    dica: ['Digite o nome ou abra a lista. Use as setas e Enter para escolher.', 'Type a name or open the list. Use the arrow keys and Enter to choose.', 'Escribe el nombre o abre la lista. Usa las flechas y Enter para elegir.', 'Tapez un nom ou ouvrez la liste. Choisissez avec les flèches et Entrée.'],
    abre: ['Abrir a lista de países', 'Open the country list', 'Abrir la lista de países', 'Ouvrir la liste des pays'],
    nada: ['Nenhum país com esse nome na lista.', 'No country with that name in the list.', 'Ningún país con ese nombre en la lista.', 'Aucun pays de ce nom dans la liste.'],
    achou: ['%n países na lista', '%n countries in the list', '%n países en la lista', '%n pays dans la liste'],
    achou1: ['1 país na lista', '1 country in the list', '1 país en la lista', '1 pays dans la liste'],
    todos: ['Todos os países', 'All countries', 'Todos los países', 'Tous les pays'],
    limpa: ['Fechar a ficha', 'Close this country', 'Cerrar la ficha', 'Fermer la fiche'],
    carga: ['Carregando os dados…', 'Loading data…', 'Cargando los datos…', 'Chargement des données…'],
    erro: ['Não foi possível carregar os dados agora.', 'The data could not be loaded right now.', 'No se pudieron cargar los datos ahora.', 'Impossible de charger les données pour le moment.'],
    denovo: ['Tentar de novo', 'Try again', 'Intentar de nuevo', 'Réessayer'],
    fora: ['Ainda não temos a ficha deste país. Escolha outro na busca.', 'We do not have a page for this country yet. Choose another one in the search.', 'Aún no tenemos la ficha de este país. Elige otro en la búsqueda.', 'Nous n’avons pas encore la fiche de ce pays. Choisissez-en un autre dans la recherche.'],
    sem: ['Sem número confirmado: pergunte à polícia local ou à sua embaixada', 'No confirmed number: ask the local police or your embassy', 'Sin número confirmado: pregunta a la policía local o a tu embajada', 'Pas de numéro confirmé : demandez à la police locale ou à votre ambassade'],
    semF: ['Sem fonte registrada', 'No source recorded', 'Sin fuente registrada', 'Aucune source enregistrée'],
    policia: ['Polícia', 'Police', 'Policía', 'Police'],
    ambulancia: ['Ambulância', 'Ambulance', 'Ambulancia', 'Ambulance'],
    bombeiros: ['Bombeiros', 'Fire service', 'Bomberos', 'Pompiers'],
    geral: ['Número geral', 'General number', 'Número general', 'Numéro général'],
    resgate_montanha: ['Resgate em montanha', 'Mountain rescue', 'Rescate en montaña', 'Secours en montagne'],
    resgate_mar: ['Resgate no mar', 'Sea rescue', 'Rescate en el mar', 'Secours en mer'],
    geralP: ['É o número de emergência confirmado neste país.', 'This is the confirmed emergency number in this country.', 'Es el número de emergencia confirmado en este país.', 'C’est le numéro d’urgence confirmé dans ce pays.'],
    liga: ['Ligar', 'Call', 'Llamar', 'Appeler'],
    obs: ['Observação', 'Note', 'Observación', 'Remarque'],
    fontes: ['Fontes', 'Sources', 'Fuentes', 'Sources'],
    conf: ['Conferido em', 'Checked on', 'Comprobado el', 'Vérifié le'],
    imp: ['Imprimir ou salvar', 'Print or save', 'Imprimir o guardar', 'Imprimer ou enregistrer'],
    guard: ['Ficha guardada neste aparelho em %d. Vai para um lugar sem sinal? Imprima ou salve em PDF.', 'Saved on this device on %d. Going somewhere without signal? Print it or save it as a PDF.', 'Ficha guardada en este dispositivo el %d. ¿Vas a un lugar sin señal? Imprímela o guárdala en PDF.', 'Fiche enregistrée sur cet appareil le %d. Vous partez dans une zone sans réseau ? Imprimez-la ou enregistrez-la en PDF.'],
    velha: ['Não deu para carregar os dados. Esta é a última ficha que você abriu, guardada em %d. Os números podem ter mudado.', 'The data could not be loaded. This is the last country you opened, saved on %d. The numbers may have changed.', 'No se pudieron cargar los datos. Esta es la última ficha que abriste, guardada el %d. Los números pueden haber cambiado.', 'Impossible de charger les données. Voici la dernière fiche que vous avez ouverte, enregistrée le %d. Les numéros ont pu changer.'],
    outra: ['Você pediu outro país: esta ficha é de %p.', 'You asked for another country: this page is for %p.', 'Pediste otro país: esta ficha es de %p.', 'Vous avez demandé un autre pays : cette fiche concerne %p.'],
    vejaS: ['Saúde do viajante', 'Travel health', 'Salud del viajero', 'Santé du voyageur'],
    vejaA: ['Avisos no Alerta WAS', 'Notices in WAS Alert', 'Avisos en Alerta WAS', 'Avis dans l’Alerte WAS'],
    vejaB: ['Antes de embarcar: visto e documentos', 'Before you board: visas and documents', 'Antes de embarcar: visado y documentos', 'Avant d’embarquer : visa et documents'],
    guias: ['Guias para pedir ajuda', 'Guides to calling for help', 'Guías para pedir ayuda', 'Guides pour demander de l’aide'],
    guiasP: ['Toque num guia para abrir.', 'Tap a guide to open it.', 'Toca una guía para abrirla.', 'Touchez un guide pour l’ouvrir.'],
    alerta: ['Importante', 'Important', 'Importante', 'Important'],
    ini: ['Início', 'Home', 'Inicio', 'Accueil']
  };

  /* espaço que não quebra linha entre número e unidade, e antes de ? ! : ; no francês */
  function nb(s) { s = String(s).replace(/(\d) (?=\d{3}(?!\d)|m\b|%)/g, '$1\u00a0'); return L === 3 ? s.replace(/ ([?!:;])/g, '\u00a0$1') : s; }
  function T(a) { return nb(a[L]); }
  function tel(v) { /* aceita texto ou lista; só dígitos, espaço, + e * */
    return (Array.isArray(v) ? v : [v]).filter(function (n) { return typeof n === 'string' && /^[+*]?\d[\d *]*$/.test(n.trim()) && n.replace(/\D/g, '').length > 1; }).map(function (n) { return n.trim(); });
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function url(u) { return /^https?:\/\//i.test(u || '') ? u : ''; }
  function tx(o) { return o ? nb(typeof o === 'string' ? o : o[LG[L]] || '') : ''; }
  function sa(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function dt(s) { var d = new Date(s + 'T12:00:00Z'); return isNaN(d) ? esc(s) : d.toLocaleDateString(LOC, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }); }
  function nome(k) { return tx(P[k] && P[k].nome) || k.toUpperCase(); }
  function jget(n) { return fetch(BASE + n + '.json').then(function (r) { if (!r.ok) throw new Error(n); return r.json(); }); }
  function q(s) { return el.querySelector(s); }
  function iso(s) { return String(s || '').toLowerCase().replace(/[^a-z]/g, '').slice(0, 2); }
  function daUrl() { return iso(new URLSearchParams(location.search).get('pais')); }

  /* ---------- cores e formas ---------- */
  function css() {
    if (document.getElementById('er-css')) return;
    var A = 'html:not(#er_a):not(#er_b):not(#er_c) #was-emergencia', C = 'html[data-tema="claro"]:not(#er_a):not(#er_b):not(#er_c) #was-emergencia';
    function r(sel, esc_, cla) { /* regra nos dois temas */
      return sel.split(',').map(function (s) { return A + s; }).join(',') + '{' + esc_ + '}' + (cla ? sel.split(',').map(function (s) { return C + s; }).join(',') + '{' + cla + '}' : '');
    }
    function pr(sel, x) { return r(sel, x, x); }
    var st = document.createElement('style'); st.id = 'er-css';
    var UNE = 'html:has(#was-emergencia):not(#er_a):not(#er_b):not(#er_c):not(#er_d):not(#er_e):not(#er_f):not(#er_g)', UNC = 'html[data-tema="claro"]:has(#was-emergencia):not(#er_a):not(#er_b):not(#er_c):not(#er_d):not(#er_e):not(#er_f):not(#er_g)'; /* título, abertura e conteúdo num painel só */
    st.textContent = '@media screen{' + UNE + ' header.pg-avex-section,' + UNE + ' section.dw-section,' + UNE + ' #was-emergencia,' + UNE + ' body{background:#0d1117!important;border:0!important}' + UNC + ' header.pg-avex-section,' + UNC + ' section.dw-section,' + UNC + ' #was-emergencia,' + UNC + ' body{background:#e9e4d8!important;border:0!important}' + UNE + ' #was-emergencia section{background:transparent!important}' + UNE + ' section.dw-section{padding-bottom:0!important}' + UNE + ' #was-emergencia{padding-top:12px!important}}' +
      r('', 'display:block;background:#0d1117!important;color:#e6edf3!important;padding:48px 0 56px;font-family:Lato,system-ui,sans-serif;font-size:17px;line-height:1.55;overflow-wrap:break-word', 'background:#e9e4d8!important;color:#1a1d21!important') +
      r(' *', 'box-sizing:border-box') + r(' [hidden]', 'display:none!important') +
      r(' .er', 'max-width:1472px;margin:0 auto;padding:0 16px') +
      r(' .er-t', 'font:700 clamp(28px,4vw,42px)/1.15 Montserrat,system-ui,sans-serif;margin:0 0 12px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' h2.er-h', 'font:700 clamp(23px,2.6vw,30px)/1.2 Montserrat,system-ui,sans-serif;margin:0 0 10px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' h3', 'font:700 19px/1.3 Montserrat,system-ui,sans-serif;margin:0 0 10px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' p, li, dt, dd, label, summary', 'color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' p', 'margin:0 0 12px;font-size:inherit;line-height:inherit') +
      r(' .er-m', 'color:#aeb8c5!important;font-size:16px', 'color:#4a5360!important') +
      r(' .er-k', 'font:700 16px/1.3 Montserrat,system-ui,sans-serif;color:#ff8a80!important;margin:0 0 8px', 'color:#a3180f!important') +
      r(' .er-in', 'max-width:75ch;font-size:19px') +
      r(' a', 'color:#ff8a80!important;text-decoration:underline;text-underline-offset:3px', 'color:#a3180f!important') +
      r(' a:hover', 'color:#fff!important', 'color:#1a1d21!important') +
      r(' .er-av', 'background:#1c2330!important;border:1px solid #e05a4f;border-radius:8px;padding:14px 18px;margin:20px 0 32px;display:flex;gap:12px;align-items:flex-start', 'background:#fff!important;border-color:#b90000') +
      r(' .er-av p', 'margin:0;font-weight:700;max-width:85ch') +
      r(' .er-av svg', 'flex:0 0 26px;width:26px;height:26px;margin-top:1px;fill:none;stroke:#ff8a80;stroke-width:2;stroke-linecap:round;stroke-linejoin:round', 'stroke:#b90000') +
      /* busca */
      r(' .er-q', 'max-width:560px;margin:0 0 12px') +
      r(' .er-q label', 'display:block;font-weight:700;margin:0 0 6px') +
      r(' .er-cx', 'position:relative;display:flex') +
      r(' .er-cx input', 'flex:1 1 auto;min-width:0;width:100%;height:50px;margin:0;padding:0 14px;font:400 17px/1.2 Lato,system-ui,sans-serif;border:2px solid #7b8798;border-right:0;border-radius:8px 0 0 8px;background:#161b22!important;color:#e6edf3!important;appearance:none', 'background:#fff!important;color:#1a1d21!important;border-color:#757060') +
      r(' .er-cx input::placeholder', 'color:#aeb8c5;opacity:1', 'color:#5a6270') +
      r(' .er-ab', 'flex:0 0 50px;height:50px;padding:0;border-radius:0 8px 8px 0!important') +
      r(' .er-ab svg', 'width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round') +
      r(' .er-ls', 'position:absolute;z-index:20;left:0;right:0;top:54px;max-height:340px;overflow-y:auto;list-style:none;margin:0;padding:4px;border-radius:8px;border:1px solid #7b8798;background:#1c2330!important;box-shadow:0 10px 28px rgba(0,0,0,.4)', 'background:#fff!important;border-color:#757060') +
      r(' .er-ls li', 'display:flex;align-items:center;gap:10px;min-height:44px;margin:0;padding:8px 10px;border-radius:5px;cursor:pointer;user-select:none;-webkit-user-select:none') +
      r(' .er-ls li[aria-selected="true"], .er-ls li[data-k]:hover', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .er-ls li.er-nd', 'cursor:default') +
      r(' .er-b1', 'width:28px;height:19px;object-fit:cover;border-radius:3px;flex:0 0 28px') +
      r(' .er-sr', 'position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap;margin:0') +
      /* botões */
      r(' .er-bt', 'display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:9px 18px;border-radius:5px;border:2px solid #7b8798;background:#1c2330!important;color:#fff!important;font:700 16px/1.25 Montserrat,system-ui,sans-serif;text-align:center;text-decoration:none!important;cursor:pointer;user-select:none;-webkit-user-select:none;transition:background-color .15s,border-color .15s', 'background:#fff!important;color:#1a1d21!important;border-color:#757060') +
      r(' .er-vm', 'background:#b90000!important;border-color:#b90000;color:#fff!important', 'background:#b90000!important;border-color:#b90000;color:#fff!important') +
      r(' .er-bt:hover', 'background:#b90000!important;border-color:#b90000;color:#fff!important', 'background:#b90000!important;border-color:#b90000;color:#fff!important') +
      r(' .er-vm:hover', 'background:#8f0000!important;border-color:#8f0000', 'background:#8f0000!important;border-color:#8f0000') +
      r(' .er-bt:focus-visible, .er-gb:focus-visible, a:focus-visible, input:focus-visible, summary:focus-visible, .er-ft h2:focus-visible', 'outline:3px solid #ffb4ab;outline-offset:2px', 'outline-color:#7a0d0d') +
      /* lista completa */
      r(' .er-td', 'margin:0 0 28px') +
      r(' .er-td summary', 'display:inline-flex;align-items:center;min-height:44px;cursor:pointer;font-weight:700;user-select:none;-webkit-user-select:none;list-style:none;gap:8px;padding:0 10px;margin-left:-10px;border-radius:5px') +
      r(' .er-td summary::-webkit-details-marker', 'display:none') +
      r(' .er-td summary::before, .er-gb::after', 'content:"";flex:0 0 10px;width:10px;height:10px;border:solid currentColor;border-width:0 3px 3px 0;transform:rotate(45deg) translate(-2px,-2px);transition:transform .15s') +
      r(' .er-td[open] summary::before, .er-gb[aria-expanded="true"]::after', 'transform:rotate(-135deg) translate(-2px,-2px)') +
      r(' .er-td summary:hover', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .er-td ul', 'list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:0 16px') +
      r(' .er-td li', 'margin:0') + r(' .er-td li a', 'display:flex;align-items:center;min-height:44px') +
      /* ficha */
      r(' .er-ft', 'margin:0 0 44px;scroll-margin-top:90px') +
      r(' .er-hd', 'display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px;margin:0 0 16px') +
      r(' .er-hd h2.er-h', 'margin:0;flex:0 1 auto') + r(' .er-hd .er-bt', 'margin-left:auto') +
      r(' .er-b2', 'width:56px;height:38px;object-fit:cover;border-radius:4px') +
      r(' .er-g', 'display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0 0 16px') +
      '@media (max-width:991px){' + r(' .er-g', 'grid-template-columns:repeat(2,minmax(0,1fr))') + '}@media (max-width:600px){' + r(' .er-g', 'grid-template-columns:minmax(0,1fr)') + '}' +
      r(' .er-c', 'background:#161b22!important;border:1px solid #2d3748;border-radius:10px;padding:18px 20px', 'background:#fff!important;border-color:#d8d1c2') +
      r(' .er-c>:last-child', 'margin-bottom:0') +
      r(' .er-n', 'display:flex;flex-direction:column') +
      r(' .er-tl', 'width:100%;margin:0 0 8px;padding:10px 12px;gap:12px;font-size:clamp(26px,2.4vw,34px);line-height:1.15;font-variant-numeric:tabular-nums') +
      r(' .er-tl svg', 'flex:0 0 24px;width:24px;height:24px;fill:currentColor') +
      r(' .er-ds', 'grid-column:1/-1;border:2px solid #e05a4f', 'border-color:#b90000') + r(' .er-ds .er-tl', 'font-size:clamp(40px,6vw,64px);max-width:560px') + r(' .er-ds h3', 'font-size:22px') +
      r(' .er-ac', 'display:flex;flex-wrap:wrap;gap:12px;margin:0 0 12px') + r(' .er-lg', 'font-size:22px') +
      r(' .er-vl', 'border-left:0;background:#1c2330!important;border:1px solid #e05a4f;border-radius:8px;padding:14px 18px;margin:0 0 16px', 'background:#fff!important;border-color:#b90000') +
      r(' .er-pr', 'display:none') +
      r(' dl', 'margin:0 0 12px') + r(' dt', 'font-weight:400;font-size:16px;color:#aeb8c5!important;margin:0', 'color:#4a5360!important') +
      r(' dd', 'margin:0 0 14px;font-weight:700') + r(' dd:last-child', 'margin-bottom:0') +
      r(' dd.er-sd, p.er-sd', 'font-weight:400;font-style:italic') +
      r(' .er-v', 'margin:0 0 12px;padding:0 0 0 20px;list-style:disc') + r(' .er-v li', 'margin:0 0 4px') +
      r(' .er-lk', 'display:flex;flex-wrap:wrap;gap:12px;margin:0 0 16px') +
      r(' .er-fo', 'font-size:16px') + r(' .er-fo ul', 'list-style:none;margin:0;padding:0') + r(' .er-fo li', 'margin:0') +
      r(' .er-fo a', 'display:inline-flex;align-items:center;min-height:44px;min-width:44px') + r(' .er-fo p', 'margin:0 0 4px') +
      /* guias */
      r(' .er-rg', 'margin:4px 0 14px;font-size:16px;line-height:1.4') +
      r(' .er-gs', 'max-width:980px;margin-top:16px') +
      r(' .er-gi', 'margin:0 0 12px;border:1px solid #2d3748;border-radius:10px;overflow:hidden;background:#161b22!important;scroll-margin-top:90px', 'background:#fff!important;border-color:#d8d1c2') +
      r(' .er-gi h3', 'margin:0;font-size:inherit') +
      r(' .er-gb', 'display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;min-height:64px;margin:0;padding:14px 22px 14px 20px;border:0;background:transparent!important;color:#e6edf3!important;text-align:left;cursor:pointer;user-select:none;-webkit-user-select:none;transition:background-color .15s', 'color:#1a1d21!important') +
      r(' .er-gb b', 'display:block;font:700 19px/1.3 Montserrat,system-ui,sans-serif;color:inherit!important') +
      r(' .er-gb i', 'display:block;font:400 16px/1.45 Lato,system-ui,sans-serif;margin-top:4px;color:#aeb8c5!important', 'color:#4a5360!important') +
      r(' .er-gb:hover, .er-gb:hover i', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .er-gb:focus-visible', 'outline-offset:-4px') +
      r(' .er-gc', 'padding:8px 20px 16px') + r(' .er-gc>p', 'max-width:75ch') +
      r(' .er-al', 'background:#3a1214!important;border-radius:8px;padding:14px 18px;margin:18px 0 14px', 'background:#fbe9e6!important') +
      r(' .er-al h4', 'font:700 17px/1.3 Montserrat,system-ui,sans-serif;margin:0 0 8px;color:#ffb4ab!important', 'color:#8f1010!important') +
      r(' .er-al ul', 'margin:0;padding:0 0 0 20px;list-style:disc') + r(' .er-al li', 'margin:0 0 6px;max-width:75ch') +
      '@media (max-width:600px){' + r('', 'padding:32px 0 40px') + r(' .er-in', 'font-size:17px') + r(' .er-ac .er-bt', 'flex:1 1 auto;padding:9px 12px') + r(' .er-lk .er-bt', 'width:100%') + r(' .er-c', 'padding:14px 16px') + r(' .er-g', 'gap:12px') + '}' +
      '@media (prefers-reduced-motion:reduce){' + r(' *, .er-gb::after', 'transition:none!important') + '}' +
      '@media print{@page{margin:12mm}.er-np{display:none!important}html,body{background:#fff!important;margin:0!important;padding:0!important;min-height:0!important;height:auto!important}' +
      pr('', 'background:#fff!important;color:#000!important;padding:0;font-size:11pt;line-height:1.35') + pr(' .er', 'padding:0;max-width:none') +
      pr(' p, li, h2.er-h, h3, a', 'color:#000!important;text-decoration:none') + pr(' .er-ft', 'margin:0') + pr(' .er-ac, .er-lk, .er-b2, .er-tl svg, .er-gd', 'display:none!important') +
      pr(' .er-hd', 'margin:0 0 8px') + pr(' h2.er-h', 'font-size:22pt') + pr(' h3', 'font-size:11pt;margin:0 0 2px') +
      pr(' .er-g', 'grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:0 0 8px') +
      pr(' .er-c', 'background:#fff!important;border:1px solid #555;border-radius:4px;padding:8px 12px;break-inside:avoid') +
      pr(' .er-tl', 'display:block;width:auto;max-width:none;min-height:0;margin:0;padding:0;border:0;background:#fff!important;color:#000!important;text-align:left;font-size:20pt') + pr(' .er-ds .er-tl', 'font-size:32pt') +
      pr(' .er-m, .er-fo, .er-fo a, .er-fo p', 'font-size:9pt;color:#000!important') + pr(' .er-fo a', 'display:inline;min-height:0;overflow-wrap:anywhere') + pr(' .er-fo li', 'display:inline;margin-right:12px') +
      pr(' .er-vl', 'background:#fff!important;border:1px solid #000;padding:6px 10px;margin:0 0 8px') + pr(' .er-pr', 'display:block;font-size:9pt;margin:8px 0 0') + '}';
    document.head.appendChild(st);
  }

  /* ---------- pedaços ---------- */
  function band(k, c) { return '<img class="' + c + '" src="' + BAND + k + '.png" alt="" loading="lazy">'; }
  function semBand(raiz) { [].forEach.call(raiz.querySelectorAll('img'), function (i) { i.addEventListener('error', function () { i.style.visibility = 'hidden'; i.style.display = i.className === 'er-b2' ? 'none' : ''; }); }); }
  function fontes(fs, d) {
    fs = (fs || []).filter(function (f) { return f && url(f.url); });
    return '<div class="er-fo"><p class="er-m">' + esc(T(X.fontes)) + (d ? '. ' + esc(T(X.conf)) + ' ' + dt(d) : '') + '</p>' +
      (fs.length ? '<ul>' + fs.map(function (f) { return '<li><a href="' + esc(f.url) + '" target="_blank" rel="noopener">' + esc(f.nome || f.url) + '</a></li>'; }).join('') + '</ul>' : '<p class="er-sd">' + esc(T(X.semF)) + '</p>') + '</div>';
  }
  /* ---------- ficha ---------- */
  function cartao(campo, c, forte) {
    var ns = tel(c[campo]), t = esc(T(X[campo])), ro = (c.rotulos || {})[campo] || [];
    return '<div class="er-c er-n' + (forte ? ' er-ds' : '') + '" data-campo="' + campo + '"><h3>' + t + '</h3>' + (ns.length ? ns.map(function (n, i) {
      return '<a class="er-bt er-vm er-tl' + (n.length > 11 ? ' er-lg' : '') + '" href="tel:' + n.replace(/[^\d+*]/g, '') + '" aria-label="' + t + ': ' + esc(T(X.liga)) + ' ' + esc(n) + (ro[i] ? ', ' + esc(tx(ro[i])) : '') + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg><span>' + esc(n.replace(/ /g, '\u00a0')) + '</span></a>' + (ro[i] ? '<p class="er-rg">' + esc(tx(ro[i])) + '</p>' : '');
    }).join('') + (forte ? '<p>' + esc(T(X.geralP)) + '</p>' : '') : '<p class="er-sd">' + esc(T(X.sem)) + '</p>') + '</div>';
  }
  /* c = registro do país; velha = data em que a ficha foi guardada, quando os dados não carregam */
  function fichaHtml(k, c, velha, pedido) {
    var nm = tx(c.nome) || k.toUpperCase(), g = tel(c.geral).length;
    var forte = g && !['policia', 'ambulancia', 'bombeiros'].some(function (f) { return tel(c[f]).length; });
    var tres = tel(c.policia).length && tel(c.ambulancia).length && tel(c.bombeiros).length; /* sem número geral, mas com os três: não há geral, e o quadro vazio confundia */
    var ordem = g ? ['geral', 'policia', 'ambulancia', 'bombeiros'] : tres ? ['policia', 'ambulancia', 'bombeiros'] : ['policia', 'ambulancia', 'bombeiros', 'geral'];
    return '<div class="er-hd">' + band(k, 'er-b2') + '<h2 class="er-h" tabindex="-1">' + esc(nm) + '</h2></div>' +
      (velha ? '<div class="er-vl" role="alert"><p><b>' + esc(T(X.velha)).replace('%d', dt(velha)) + (pedido ? ' ' + esc(T(X.outra)).replace('%p', esc(nm)) : '') + '</b></p><button type="button" class="er-bt er-gd" data-denovo>' + esc(T(X.denovo)) + '</button></div>' : '') +
      '<div class="er-g">' + ordem.concat(['resgate_montanha', 'resgate_mar']).map(function (f) { return cartao(f, c, f === 'geral' && forte); }).join('') + '</div>' +
      (tx(c.obs) ? '<div class="er-c" style="margin-bottom:16px"><h3>' + esc(T(X.obs)) + '</h3><p>' + esc(tx(c.obs)) + '</p></div>' : '') +
      '<p class="er-m er-gd" data-guardada hidden></p>' +
      '<div class="er-ac"><button type="button" class="er-bt er-vm" data-imprime>' + esc(T(X.imp)) + '</button><button type="button" class="er-bt" data-fecha>' + esc(T(X.limpa)) + '</button></div>' +
      '<div class="er-lk"><a class="er-bt" href="' + PRE + '/alerts?pais=' + k.toUpperCase() + '">' + esc(T(X.vejaA)) + '</a><a class="er-bt" href="' + PRE + '/travel-health?pais=' + k + '">' + esc(T(X.vejaS)) + '</a><a class="er-bt" href="' + PRE + '/travel-requirements?pais=' + k + '">' + esc(T(X.vejaB)) + '</a></div>' +
      fontes(c.fontes, c.conferido) + '<p class="er-pr">' + esc(T(X.h1)) + ', World Adventure Society: ' + esc(location.host + path) + '?pais=' + k + '</p>';
  }
  function hoje() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function guarda(k, c) { try { localStorage.setItem(GUARDA, JSON.stringify({ k: k, c: c, em: hoje() })); return true; } catch (e) { return false; } }
  function guardada() { try { var g = JSON.parse(localStorage.getItem(GUARDA)); return g && iso(g.k) && g.c && g.em && !(g.k === 'ca' && !g.c.rotulos) ? g : null; } catch (e) { return null; } }
  /* na impressão some tudo o que não é a ficha, inclusive o cabeçalho e o rodapé do site */
  function limpaFolha() { [].forEach.call(document.querySelectorAll('.er-np'), function (n) { n.classList.remove('er-np'); }); }
  function folha() {
    limpaFolha(); var n = q('.er-ft'); if (!n || n.hidden) return;
    for (; n && n !== document.body; n = n.parentElement) [].forEach.call(n.parentElement.children, function (i) { if (i !== n && !/^(SCRIPT|STYLE)$/.test(i.tagName)) i.classList.add('er-np'); });
  }
  function ligaFicha(ft) {
    ft.querySelector('[data-imprime]').addEventListener('click', function () { folha(); window.print(); });
    ft.querySelector('[data-fecha]').addEventListener('click', function () { endereco(''); if (P) { escolhe('', false); q('#er-in').focus(); } else { erro(ft, carregaPaises); } });
    var d = ft.querySelector('[data-denovo]'); if (d) d.addEventListener('click', carregaPaises);
  }
  function endereco(k) {
    try { var u = new URL(location.href); if (k) u.searchParams.set('pais', k); else u.searchParams.delete('pais'); if (k) u.hash = ''; history.replaceState(history.state, '', u.pathname + u.search + u.hash); } catch (e) { }
  }
  function escolhe(k, foco) {
    var ft = q('.er-ft'); atual = k && P[k] ? k : '';
    if (k && !P[k]) { ft.innerHTML = '<p>' + esc(T(X.fora)) + '</p>'; ft.hidden = false; return; }
    ft.hidden = !atual; ft.innerHTML = atual ? fichaHtml(atual, P[atual]) : '';
    semBand(ft);
    document.title = atual ? nome(atual) + ': ' + T(X.h1) + ' | World Adventure Society' : TIT0;
    dadosEstruturados();
    var inp = q('#er-in'); inp.value = atual ? nome(atual) : '';
    if (atual) {
      ligaFicha(ft);
      if (guarda(atual, P[atual])) { var gd = q('[data-guardada]'); gd.textContent = T(X.guard).replace('%d', dt(hoje())); gd.hidden = false; }
    }
    if (foco && atual) {
      endereco(atual); var h = ft.querySelector('h2'); h.focus({ preventScroll: true });
      ft.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    }
  }

  /* ---------- busca (combobox com lista) ---------- */
  function busca() {
    var inp = q('#er-in'), ls = q('#er-ls'), ab = q('.er-ab'), viva = q('#er-viva'), hits = [], sel = -1;
    function fecha() { ls.hidden = true; sel = -1; inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); viva.textContent = ''; }
    function marca(i) {
      sel = i;
      [].forEach.call(ls.children, function (li, n) { li.setAttribute('aria-selected', String(n === i)); if (n === i) { inp.setAttribute('aria-activedescendant', li.id); var a = li.offsetTop, b = a + li.offsetHeight; if (a < ls.scrollTop) ls.scrollTop = a - 4; else if (b > ls.scrollTop + ls.clientHeight) ls.scrollTop = b - ls.clientHeight + 4; } });
      if (i < 0) inp.removeAttribute('aria-activedescendant');
    }
    function abre(tudo) {
      var t = tudo ? '' : sa(inp.value.trim());
      hits = ks.filter(function (k) { if (!t || k === t) return true; var n = P[k].nome || {}; return LG.some(function (g) { return sa(n[g]).indexOf(t) >= 0; }); });
      /* quem começa pelo que foi digitado vem antes */
      if (t) hits.sort(function (a, b) { return (sa(nome(b)).indexOf(t) === 0) - (sa(nome(a)).indexOf(t) === 0); });
      ls.innerHTML = hits.length ? hits.map(function (k, i) { return '<li role="option" id="er-o' + i + '" aria-selected="false" data-k="' + k + '">' + band(k, 'er-b1') + '<span>' + esc(nome(k)) + '</span></li>'; }).join('') : '<li role="option" aria-disabled="true" aria-selected="false" class="er-nd">' + esc(T(X.nada)) + '</li>';
      semBand(ls); ls.hidden = false; ls.scrollTop = 0; inp.setAttribute('aria-expanded', 'true');
      viva.textContent = !hits.length ? T(X.nada) : hits.length === 1 ? T(X.achou1) : T(X.achou).replace('%n', hits.length);
      marca(t && hits.length ? 0 : -1);
    }
    function vai(k) { fecha(); escolhe(k, true); }
    inp.addEventListener('input', function () { abre(false); });
    inp.addEventListener('click', function () { if (ls.hidden) { inp.select(); abre(true); } });
    inp.addEventListener('keydown', function (e) {
      var n = hits.length;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); if (ls.hidden) { abre(!!atual || !inp.value.trim()); n = hits.length; if (sel >= 0) return; }
        if (n) marca(e.key === 'ArrowDown' ? (sel + 1) % n : (sel <= 0 ? n : sel) - 1);
      } else if (e.key === 'Enter') {
        if (!ls.hidden) { e.preventDefault(); if (sel >= 0 && hits[sel]) vai(hits[sel]); }
      } else if (e.key === 'Escape') { if (!ls.hidden) { e.preventDefault(); fecha(); } } else if (e.key === 'Tab') fecha();
    });
    ab.addEventListener('mousedown', function (e) { e.preventDefault(); });
    ab.addEventListener('click', function () { if (ls.hidden) { inp.focus(); abre(true); } else fecha(); });
    ls.addEventListener('mousedown', function (e) { e.preventDefault(); });
    ls.addEventListener('click', function (e) { var li = e.target.closest('li[data-k]'); if (li) vai(li.getAttribute('data-k')); });
    inp.addEventListener('blur', fecha);
    q('.er-td').addEventListener('click', function (e) {
      var a = e.target.closest('a[data-k]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
      e.preventDefault(); escolhe(a.getAttribute('data-k'), true);
    });
  }

  /* ---------- guias ---------- */
  function guias() {
    var gs = q('.er-gs');
    gs.innerHTML = G.guias.map(function (g) {
      var id = esc(g.id);
      return '<div class="er-gi" id="guia-' + id + '"><h3><button type="button" class="er-gb" id="er-b-' + id + '" aria-expanded="false" aria-controls="er-c-' + id + '"><span><b>' + esc(tx(g.titulo)) + '</b><i>' + esc(tx(g.resumo)) + '</i></span></button></h3>' +
        '<div class="er-gc" id="er-c-' + id + '" role="region" aria-labelledby="er-b-' + id + '" hidden>' + g.itens.map(function (i) { return '<p>' + esc(tx(i)) + '</p>'; }).join('') +
        '<div class="er-al"><h4>' + esc(T(X.alerta)) + '</h4><ul>' + g.alerta.map(function (i) { return '<li>' + esc(tx(i)) + '</li>'; }).join('') + '</ul></div>' + fontes(g.fontes, g.conferido) + '</div></div>';
    }).join('');
    gs.addEventListener('click', function (e) { var b = e.target.closest('.er-gb'); if (b) alterna(b, b.getAttribute('aria-expanded') !== 'true'); });
    function daHash() { var m = location.hash.match(/^#guia-([a-z-]+)$/), b = m && document.getElementById('er-b-' + m[1]); if (b) { alterna(b, true); b.closest('.er-gi').scrollIntoView({ block: 'start' }); } }
    window.addEventListener('hashchange', daHash); daHash();
  }
  function alterna(b, abre) { b.setAttribute('aria-expanded', String(abre)); document.getElementById(b.getAttribute('aria-controls')).hidden = !abre; }

  /* ---------- schema.org ---------- */
  function dadosEstruturados() {
    var o = location.origin, pag = o + path.replace(/\/$/, ''), fs = [], vistos = {}, k = atual;
    (k ? P[k].fontes || [] : (G ? G.guias : []).reduce(function (a, g) { return a.concat(g.fontes); }, [])).forEach(function (f) { if (f && url(f.url) && !vistos[f.url]) { vistos[f.url] = 1; fs.push({ '@type': 'WebPage', name: f.nome, url: f.url }); } });
    var u = pag + (k ? '?pais=' + k : ''), d = k ? P[k].conferido : G && G.conferido;
    var tr = [{ '@type': 'ListItem', position: 1, name: T(X.ini), item: o + (PRE || '/') }, { '@type': 'ListItem', position: 2, name: T(X.h1), item: pag }];
    if (k) tr.push({ '@type': 'ListItem', position: 3, name: nome(k), item: u });
    var j = { '@context': 'https://schema.org', '@type': 'WebPage', '@id': u + '#webpage', url: u, name: (k ? nome(k) + ': ' : '') + T(X.h1), description: T(X.intro), inLanguage: LOC, breadcrumb: { '@type': 'BreadcrumbList', itemListElement: tr }, publisher: { '@type': 'Organization', name: 'World Adventure Society', url: o + '/' } };
    if (fs.length) j.citation = fs;
    if (d) j.lastReviewed = d;
    var s = document.getElementById('er-ld'); if (!s) { s = document.createElement('script'); s.type = 'application/ld+json'; s.id = 'er-ld'; document.head.appendChild(s); }
    s.textContent = JSON.stringify(j).replace(/</g, '\\u003c');
  }

  /* ---------- montagem ---------- */
  function erro(alvo, refaz) {
    alvo.hidden = false; alvo.innerHTML = '<p role="alert">' + esc(T(X.erro)) + '</p><button type="button" class="er-bt">' + esc(T(X.denovo)) + '</button>';
    alvo.querySelector('button').addEventListener('click', refaz);
  }
  function carregaPaises() {
    var ft = q('.er-ft'); ft.hidden = false; ft.innerHTML = '<p class="er-m">' + esc(T(X.carga)) + '</p>';
    jget('paises-4').then(function (r) {
      P = r.paises || r;
      ks = Object.keys(P).filter(function (k) { return /^[a-z]{2}$/.test(k) && P[k] && P[k].nome; }).sort(function (a, b) { return nome(a).localeCompare(nome(b), LOC); });
      q('.er-td ul').innerHTML = ks.map(function (k) { return '<li><a data-k="' + k + '" href="' + esc(path) + '?pais=' + k + '">' + esc(nome(k)) + '</a></li>'; }).join('');
      q('.er-td summary').textContent = T(X.todos) + ' (' + ks.length + ')';
      q('.er-busca').hidden = false; busca(); escolhe(daUrl(), false);
    }).catch(function () {
      P = null; var g = guardada(), u = daUrl(); if (!g) { erro(ft, carregaPaises); return; }
      ft.innerHTML = fichaHtml(g.k, g.c, g.em, u && u !== g.k); semBand(ft); ligaFicha(ft);
    });
  }
  function carregaGuias() {
    var gs = q('.er-gs'); gs.innerHTML = '<p class="er-m">' + esc(T(X.carga)) + '</p>';
    jget('guias').then(function (g) { G = g; guias(); dadosEstruturados(); }).catch(function () { erro(gs, carregaGuias); });
  }
  function icone() { /* boia de resgate no lugar do ícone herdado */
    var i = document.querySelector('.ds-head-icon'); if (!i) return;
    i.removeAttribute('srcset'); i.alt = '';
    i.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="10"/><path d="M25 9.500l2.500 13M39 9.500l-2.500 13M25 54.500l2.500-13M39 54.500l-2.500-13M9.500 25l13 2.500M9.500 39l13-2.500M54.500 25l-13 2.500M54.500 39l-13-2.500"/></svg>');
  }
  function iniciar() {
    el = document.getElementById('was-emergencia') || document.querySelector('[data-recordes="pagina"]'); if (!el) return;
    el.id = 'was-emergencia'; el.removeAttribute('data-recordes');
    var dl = LG.indexOf(el.getAttribute('data-lang')), m = path.match(/^\/(en|es|fr)(\/|$)/);
    L = dl >= 0 ? dl : m ? LG.indexOf(m[1]) : 0; PRE = L ? '/' + LG[L] : ''; LOC = ['pt-BR', 'en-GB', 'es-ES', 'fr-FR'][L];
    el.setAttribute('lang', ['pt-BR', 'en', 'es', 'fr'][L]);
    css();
    /* H1 único: se a página do Webflow já tem um H1, o título daqui vira H2 */
    var h0 = document.querySelector('h1'), fora = h0 && !el.contains(h0); /* 1.0.1: com o H1 e a abertura já na página, não repete */
    if (fora) icone();
    el.innerHTML = '<div class="er">' + (fora ? '' : '<p class="er-k">' + esc(T(X.kick)) + '</p><h1 class="er-t">' + esc(T(X.h1)) + '</h1><p class="er-in">' + esc(T(X.intro)) + '</p>') +
      '<div class="er-av" role="note"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 7v6M12 16.8v.2"/></svg><p>' + esc(T(X.aviso)) + '</p></div>' +
      '<div class="er-busca" hidden><h2 class="er-h">' + esc(T(X.pais)) + '</h2><div class="er-q"><label for="er-in">' + esc(T(X.busca)) + '</label><div class="er-cx">' +
      '<input id="er-in" type="text" role="combobox" autocomplete="off" autocapitalize="off" spellcheck="false" aria-expanded="false" aria-controls="er-ls" aria-autocomplete="list" aria-describedby="er-dc">' +
      '<button type="button" class="er-bt er-ab" tabindex="-1" aria-label="' + esc(T(X.abre)) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></button>' +
      '<ul class="er-ls" id="er-ls" role="listbox" aria-label="' + esc(T(X.todos)) + '" hidden></ul></div><p class="er-m" id="er-dc" style="margin:6px 0 0">' + esc(T(X.dica)) + '</p><p class="er-sr" id="er-viva" aria-live="polite"></p></div>' +
      '<details class="er-td"><summary></summary><ul></ul></details></div>' +
      '<section class="er-ft" hidden></section>' +
      '<section><h2 class="er-h">' + esc(T(X.guias)) + '</h2><p class="er-m">' + esc(T(X.guiasP)) + '</p><div class="er-gs"></div></section></div>';
    carregaPaises(); carregaGuias();
    window.addEventListener('beforeprint', folha); window.addEventListener('afterprint', limpaFolha);
    window.addEventListener('online', function () { if (!P) carregaPaises(); if (!G) carregaGuias(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
