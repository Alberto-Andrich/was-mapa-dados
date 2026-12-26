/* saude-1.0.8 (26/12/2026): = 1.0.7 + altitudes-3.json (Larkya La, no Manaslu: 5.106 m, com a divergência dita na nota). Desfazer: 1.0.7. */
/* saude-1.0.7 (24/12/2026, pedido do Alberto 20h18): = saude-1.0.6.js + o botão para a Burocracia usa o nome novo, "Antes de embarcar". Gerado por ferramentas/burocracia/antes_de_embarcar.py. Desfazer: voltar para saude-1.0.6.js. */
/* saude-1.0.6 (24/12/2026, conferência de segurança): = 1.0.5 + guias-2.json (guia novo de mordida e raiva; frio, calor, altitude, água, malária e mergulho corrigidos)
   e, em cada guia, a ligação para os telefones de emergência. Desfazer: 1.0.5. */
/* saude-1.0.5: = 1.0.4 + altitudes-2.json (71 destinos). */
/* saude-1.0.4: = 1.0.3 + altitude da visita e da noite em números. */
/* saude-1.0.3 (23/12/2026, chat 73): = 1.0.2 + quadro Altitude na ficha do país (altitudes-1.json). Desfazer: 1.0.2. */
/* Saúde do viajante WAS 1.0.0 (23/12/2026): Serviço 3. Página /travel-health (e /en, /es, /fr).
   Monta tudo dentro de #was-saude: título, aviso fixo, busca por país, ficha do país e 7 guias.
   Dados: paises.json, vacinas.json e guias.json (Worker, v1/saude/). Para teste: window.WAS_SAUDE_BASE = 'pasta/'
   e, se preciso, <div id="was-saude" data-lang="fr">. Sem bibliotecas, sem mapa.
   Regra de dados: null nunca vira "não"; aparece como "Sem dado confirmado: consulte a fonte oficial".
   Desfazer: tirar a linha deste script do rodapé da página. LEIA: LEIA-pagina.md */
(function () {
  'use strict';
  if (window.__wasSaude) return; window.__wasSaude = 1;
  var RAIZ = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var BASE = String(window.WAS_SAUDE_BASE || RAIZ + 'saude/').replace(/\/?$/, '/');
  var BAND = RAIZ + 'alerta/bandeiras/';
  var LG = ['pt', 'en', 'es', 'fr'], path = location.pathname;
  var L, PRE, LOC, el, P = null, V = {}, G = null, ks = [], atual = '';
  var TIT0 = document.title;

  var X = {
    kick: ['Serviço WAS', 'WAS service', 'Servicio WAS', 'Service WAS'],
    h1: ['Saúde do viajante', 'Travel health', 'Salud del viajero', 'Santé du voyageur'],
    intro: ['O que saber de saúde antes de ir: febre amarela, malária e vacinas por país, e oito guias curtos para altitude, frio, calor, mergulho, mordida de animal e outros riscos da aventura.', 'What to know about health before you go: yellow fever, malaria and vaccines by country, plus eight short guides to altitude, cold, heat, diving, animal bites and other adventure risks.', 'Lo que debes saber de salud antes de ir: fiebre amarilla, malaria y vacunas por país, y ocho guías cortas sobre altitud, frío, calor, buceo, mordeduras y otros riesgos de la aventura.', 'Ce qu’il faut savoir sur la santé avant de partir : fièvre jaune, paludisme et vaccins par pays, et huit guides courts sur l’altitude, le froid, la chaleur, la plongée, les morsures et d’autres risques de l’aventure.'],
    aviso: ['Informação geral, não substitui consulta médica. Procure um serviço de medicina do viajante de 4 a 8 semanas antes da viagem.', 'General information, not a substitute for medical advice. See a travel medicine service 4 to 8 weeks before your trip.', 'Información general, no sustituye la consulta médica. Acude a un servicio de medicina del viajero de 4 a 8 semanas antes del viaje.', 'Information générale, qui ne remplace pas une consultation médicale. Consultez un service de médecine des voyages 4 à 8 semaines avant le départ.'],
    pais: ['Seu destino', 'Your destination', 'Tu destino', 'Votre destination'],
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
    sem: ['Sem dado confirmado: consulte a fonte oficial', 'No confirmed data: check the official source', 'Sin dato confirmado: consulta la fuente oficial', 'Pas de donnée confirmée : consultez la source officielle'],
    fa: ['Febre amarela', 'Yellow fever', 'Fiebre amarilla', 'Fièvre jaune'],
    faE: ['Exige certificado de vacinação?', 'Vaccination certificate required?', '¿Exige certificado de vacunación?', 'Certificat de vaccination exigé ?'],
    faR: ['Há risco de transmissão no país?', 'Is there a risk of transmission in the country?', '¿Hay riesgo de transmisión en el país?', 'Y a-t-il un risque de transmission dans le pays ?'],
    eTodos: ['Sim, de todos os viajantes', 'Yes, from all travellers', 'Sí, a todos los viajeros', 'Oui, à tous les voyageurs'],
    eRisco: ['Sim, de quem chega de país com risco de febre amarela', 'Yes, from travellers arriving from a country with yellow fever risk', 'Sí, a quien llega de un país con riesgo de fiebre amarilla', 'Oui, aux voyageurs arrivant d’un pays à risque de fièvre jaune'],
    eNao: ['Não', 'No', 'No', 'Non'],
    sim: ['Sim', 'Yes', 'Sí', 'Oui'], nao: ['Não', 'No', 'No', 'Non'],
    parte: ['Sim, em parte do país', 'Yes, in part of the country', 'Sí, en parte del país', 'Oui, dans une partie du pays'],
    idade: ['Vale a partir de', 'Applies from', 'Se aplica a partir de', 'S’applique à partir de'],
    idTodas: ['todas as idades', 'all ages', 'todas las edades', 'tout âge'],
    mes1: ['1 mês de idade', '1 month of age', '1 mes de edad', 'l’âge de 1 mois'],
    meses: ['%n meses de idade', '%n months of age', '%n meses de edad', 'l’âge de %n mois'],
    ano1: ['1 ano de idade', '1 year of age', '1 año de edad', 'l’âge de 1 an'],
    anos: ['%n anos de idade', '%n years of age', '%n años de edad', 'l’âge de %n ans'],
    trans: ['Conexão em país com risco', 'Transit through a risk country', 'Escala en un país con riesgo', 'Escale dans un pays à risque'],
    transH: ['também conta, se passar de %n horas', 'also counts if longer than %n hours', 'también cuenta si supera %n horas', 'compte aussi au-delà de %n heures'],
    trans0: ['também conta, com qualquer duração', 'also counts, however short', 'también cuenta, sea cual sea su duración', 'compte aussi, quelle que soit la durée'],
    mal: ['Malária', 'Malaria', 'Malaria', 'Paludisme'],
    malQ: ['Há malária no país?', 'Is there malaria in the country?', '¿Hay malaria en el país?', 'Y a-t-il du paludisme dans le pays ?'],
    areas: ['Onde', 'Where', 'Dónde', 'Où'],
    malM: ['Converse com um médico sobre a prevenção.', 'Talk to a doctor about prevention.', 'Consulta a un médico sobre la prevención.', 'Parlez de la prévention avec un médecin.'],
    vac: ['Vacinas', 'Vaccines', 'Vacunas', 'Vaccins'],
    vacG: ['Confira se as vacinas de rotina estão em dia e pergunte ao médico sobre hepatite A, febre tifoide e raiva: depende do seu roteiro.', 'Check that your routine vaccines are up to date and ask a doctor about hepatitis A, typhoid and rabies: it depends on your route.', 'Comprueba que tus vacunas de rutina estén al día y pregunta al médico por la hepatitis A, la fiebre tifoidea y la rabia: depende de tu ruta.', 'Vérifiez que vos vaccins de routine sont à jour et interrogez un médecin sur l’hépatite A, la typhoïde et la rage : tout dépend de votre itinéraire.'],
    vacP: ['Para este destino, pergunte também sobre', 'For this destination, also ask about', 'Para este destino, pregunta también por', 'Pour cette destination, demandez aussi'],
    vacL: ['Lista completa da CDC, por destino (em inglês)', 'Full CDC list by destination', 'Lista completa de los CDC, por destino (en inglés)', 'Liste complète des CDC, par destination (en anglais)'],
    vacN: ['Nem todas servem para todo viajante. Um médico diz quais valem para você.', 'Not every vaccine is for every traveller. A doctor can tell you which apply to you.', 'No todas son para todos los viajeros. Un médico te dirá cuáles te corresponden.', 'Tous ne concernent pas chaque voyageur. Un médecin vous dira lesquels sont utiles pour vous.'],
    obs: ['Observação', 'Note', 'Observación', 'Remarque'],
    fontes: ['Fontes', 'Sources', 'Fuentes', 'Sources'],
    conf: ['Conferido em', 'Checked on', 'Comprobado el', 'Vérifié le'],
    vejaA: ['Surtos e avisos no Alerta WAS', 'Outbreaks and notices in WAS Alert', 'Brotes y avisos en Alerta WAS', 'Épidémies et avis dans l’Alerte WAS'],
    vejaB: ['Antes de embarcar: visto e documentos', 'Before you board: visas and documents', 'Antes de embarcar: visado y documentos', 'Avant d’embarquer : visa et documents'],
    guias: ['Guias de saúde para a aventura', 'Health guides for adventure', 'Guías de salud para la aventura', 'Guides santé pour l’aventure'],
    guiasP: ['Toque num guia para abrir.', 'Tap a guide to open it.', 'Toca una guía para abrirla.', 'Touchez un guide pour l’ouvrir.'],
    alerta: ['Sinais de alerta: procure socorro', 'Warning signs: get help', 'Señales de alarma: busca ayuda', 'Signes d’alerte : demandez de l’aide'],
    soc: ['Este guia não substitui o médico. Procure atendimento e, em emergência, ligue para o número do país onde você está.', 'This guide does not replace a doctor. Get medical care and, in an emergency, call the number of the country you are in.', 'Esta guía no sustituye al médico. Busca atención y, en una emergencia, llama al número del país donde estás.', 'Ce guide ne remplace pas un médecin. Faites-vous soigner et, en cas d’urgence, appelez le numéro du pays où vous êtes.'],
    socB: ['Ver telefones de emergência', 'See emergency numbers', 'Ver teléfonos de emergencia', 'Voir les numéros d’urgence'],
    ini: ['Início', 'Home', 'Inicio', 'Accueil']
  };

  /* espaço que não quebra linha entre número e unidade, e antes de ? ! : ; no francês */
  function nb(s) { s = String(s).replace(/(\d) (?=\d{3}(?!\d)|m\b|%)/g, '$1\u00a0'); return L === 3 ? s.replace(/ ([?!:;])/g, '\u00a0$1') : s; }
  function T(a) { return nb(a[L]); }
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
    if (document.getElementById('sv-css')) return;
    var A = 'html:not(#sv_a):not(#sv_b):not(#sv_c) #was-saude', C = 'html[data-tema="claro"]:not(#sv_a):not(#sv_b):not(#sv_c) #was-saude';
    function r(sel, esc_, cla) { /* regra nos dois temas */
      return sel.split(',').map(function (s) { return A + s; }).join(',') + '{' + esc_ + '}' + (cla ? sel.split(',').map(function (s) { return C + s; }).join(',') + '{' + cla + '}' : '');
    }
    var st = document.createElement('style'); st.id = 'sv-css';
    var UNE = 'html:has(#was-saude):not(#sv_a):not(#sv_b):not(#sv_c):not(#sv_d):not(#sv_e):not(#sv_f):not(#sv_g)', UNC = 'html[data-tema="claro"]:has(#was-saude):not(#sv_a):not(#sv_b):not(#sv_c):not(#sv_d):not(#sv_e):not(#sv_f):not(#sv_g)'; /* título, abertura e conteúdo num painel só, como na Burocracia */
    st.textContent = UNE + ' header.pg-avex-section,' + UNE + ' section.dw-section,' + UNE + ' #was-saude{background:#0d1117!important;border:0!important}' + UNC + ' header.pg-avex-section,' + UNC + ' section.dw-section,' + UNC + ' #was-saude{background:#e9e4d8!important;border:0!important}' + UNE + ' body{background:#0d1117!important}' + UNC + ' body{background:#e9e4d8!important}' + UNE + ' #was-saude section{background:transparent!important}' + UNE + ' section.dw-section{padding-bottom:0!important}' + UNE + ' #was-saude{padding-top:12px!important}' +
      r('', 'display:block;background:#0d1117!important;color:#e6edf3!important;padding:48px 0 56px;font-family:Lato,system-ui,sans-serif;font-size:17px;line-height:1.55;overflow-wrap:break-word', 'background:#e9e4d8!important;color:#1a1d21!important') +
      r(' *', 'box-sizing:border-box') + r(' [hidden]', 'display:none!important') +
      r(' .sv', 'max-width:1472px;margin:0 auto;padding:0 16px') +
      r(' .sv-t', 'font:700 clamp(28px,4vw,42px)/1.15 Montserrat,system-ui,sans-serif;margin:0 0 12px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' h2.sv-h', 'font:700 clamp(23px,2.6vw,30px)/1.2 Montserrat,system-ui,sans-serif;margin:0 0 10px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' h3', 'font:700 19px/1.3 Montserrat,system-ui,sans-serif;margin:0 0 10px;color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' p, li, dt, dd, label, summary', 'color:#e6edf3!important', 'color:#1a1d21!important') +
      r(' p', 'margin:0 0 12px;font-size:inherit;line-height:inherit') +
      r(' .sv-m', 'color:#aeb8c5!important;font-size:16px', 'color:#4a5360!important') +
      r(' .sv-k', 'font:700 16px/1.3 Montserrat,system-ui,sans-serif;color:#ff8a80!important;margin:0 0 8px', 'color:#a3180f!important') +
      r(' .sv-in', 'max-width:75ch;font-size:19px') +
      r(' a', 'color:#ff8a80!important;text-decoration:underline;text-underline-offset:3px', 'color:#a3180f!important') +
      r(' a:hover', 'color:#fff!important', 'color:#1a1d21!important') +
      r(' .sv-av', 'background:#1c2330!important;border:1px solid #e05a4f;border-radius:8px;padding:14px 18px;margin:20px 0 32px;display:flex;gap:12px;align-items:flex-start', 'background:#fff!important;border-color:#b90000') +
      r(' .sv-av p', 'margin:0;font-weight:700;max-width:85ch') +
      r(' .sv-av svg', 'flex:0 0 26px;width:26px;height:26px;margin-top:1px;fill:none;stroke:#ff8a80;stroke-width:2;stroke-linecap:round;stroke-linejoin:round', 'stroke:#b90000') +
      /* busca */
      r(' .sv-q', 'max-width:560px;margin:0 0 12px') +
      r(' .sv-q label', 'display:block;font-weight:700;margin:0 0 6px') +
      r(' .sv-cx', 'position:relative;display:flex') +
      r(' .sv-cx input', 'flex:1 1 auto;min-width:0;width:100%;height:50px;margin:0;padding:0 14px;font:400 17px/1.2 Lato,system-ui,sans-serif;border:2px solid #7b8798;border-right:0;border-radius:8px 0 0 8px;background:#161b22!important;color:#e6edf3!important;appearance:none', 'background:#fff!important;color:#1a1d21!important;border-color:#757060') +
      r(' .sv-cx input::placeholder', 'color:#aeb8c5;opacity:1', 'color:#5a6270') +
      r(' .sv-ab', 'flex:0 0 50px;height:50px;padding:0;border-radius:0 8px 8px 0!important') +
      r(' .sv-ab svg', 'width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round') +
      r(' .sv-ls', 'position:absolute;z-index:20;left:0;right:0;top:54px;max-height:340px;overflow-y:auto;list-style:none;margin:0;padding:4px;border-radius:8px;border:1px solid #7b8798;background:#1c2330!important;box-shadow:0 10px 28px rgba(0,0,0,.4)', 'background:#fff!important;border-color:#757060') +
      r(' .sv-ls li', 'display:flex;align-items:center;gap:10px;min-height:44px;margin:0;padding:8px 10px;border-radius:5px;cursor:pointer;user-select:none;-webkit-user-select:none') +
      r(' .sv-ls li[aria-selected="true"], .sv-ls li[data-k]:hover', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .sv-ls li.sv-nd', 'cursor:default') +
      r(' .sv-b1', 'width:28px;height:19px;object-fit:cover;border-radius:3px;flex:0 0 28px') +
      r(' .sv-sr', 'position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap;margin:0') +
      /* botões */
      r(' .sv-bt', 'display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:9px 18px;border-radius:5px;border:2px solid #7b8798;background:#1c2330!important;color:#fff!important;font:700 16px/1.25 Montserrat,system-ui,sans-serif;text-align:center;text-decoration:none!important;cursor:pointer;user-select:none;-webkit-user-select:none;transition:background-color .15s,border-color .15s', 'background:#fff!important;color:#1a1d21!important;border-color:#757060') +
      r(' .sv-bt:hover', 'background:#b90000!important;border-color:#b90000;color:#fff!important', 'background:#b90000!important;border-color:#b90000;color:#fff!important') +
      r(' .sv-bt:focus-visible, .sv-gb:focus-visible, a:focus-visible, input:focus-visible, summary:focus-visible, .sv-ft h2:focus-visible', 'outline:3px solid #ffb4ab;outline-offset:2px', 'outline-color:#7a0d0d') +
      /* lista completa */
      r(' .sv-td', 'margin:0 0 28px') +
      r(' .sv-td summary', 'display:inline-flex;align-items:center;min-height:44px;cursor:pointer;font-weight:700;user-select:none;-webkit-user-select:none;list-style:none;gap:8px;padding:0 10px;margin-left:-10px;border-radius:5px') +
      r(' .sv-td summary::-webkit-details-marker', 'display:none') +
      r(' .sv-td summary::before, .sv-gb::after', 'content:"";flex:0 0 10px;width:10px;height:10px;border:solid currentColor;border-width:0 3px 3px 0;transform:rotate(45deg) translate(-2px,-2px);transition:transform .15s') +
      r(' .sv-td[open] summary::before, .sv-gb[aria-expanded="true"]::after', 'transform:rotate(-135deg) translate(-2px,-2px)') +
      r(' .sv-td summary:hover', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .sv-td ul', 'list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:0 16px') +
      r(' .sv-td li', 'margin:0') + r(' .sv-td li a', 'display:flex;align-items:center;min-height:44px') +
      /* ficha */
      r(' .sv-ft', 'margin:0 0 44px;scroll-margin-top:90px') +
      r(' .sv-hd', 'display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px;margin:0 0 16px') +
      r(' .sv-hd h2.sv-h', 'margin:0;flex:0 1 auto') + r(' .sv-hd .sv-bt', 'margin-left:auto') +
      r(' .sv-b2', 'width:56px;height:38px;object-fit:cover;border-radius:4px') +
      r(' .sv-g', 'display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0 0 16px') +
      '@media (max-width:991px){' + r(' .sv-g', 'grid-template-columns:minmax(0,1fr)') + '}' +
      r(' .sv-c', 'background:#161b22!important;border:1px solid #2d3748;border-radius:10px;padding:18px 20px', 'background:#fff!important;border-color:#d8d1c2') +
      r(' .sv-c>:last-child', 'margin-bottom:0') +
      r(' dl', 'margin:0 0 12px') + r(' dt', 'font-weight:400;font-size:16px;color:#aeb8c5!important;margin:0', 'color:#4a5360!important') +
      r(' dd', 'margin:0 0 14px;font-weight:700') + r(' dd:last-child', 'margin-bottom:0') +
      r(' dd.sv-sd, p.sv-sd', 'font-weight:400;font-style:italic') +
      r(' .sv-v', 'margin:0 0 12px;padding:0 0 0 20px;list-style:disc') + r(' .sv-v li', 'margin:0 0 4px') +
      r(' .sv-lk', 'display:flex;flex-wrap:wrap;gap:12px;margin:0 0 16px') +
      r(' .sv-fo', 'font-size:16px') + r(' .sv-fo ul', 'list-style:none;margin:0;padding:0') + r(' .sv-fo li', 'margin:0') +
      r(' .sv-fo a', 'display:inline-flex;align-items:center;min-height:44px') + r(' .sv-fo p', 'margin:0 0 4px') +
      /* guias */
      r(' .sv-gs', 'max-width:980px;margin-top:16px') +
      r(' .sv-gi', 'margin:0 0 12px;border:1px solid #2d3748;border-radius:10px;overflow:hidden;background:#161b22!important;scroll-margin-top:90px', 'background:#fff!important;border-color:#d8d1c2') +
      r(' .sv-gi h3', 'margin:0;font-size:inherit') +
      r(' .sv-gb', 'display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;min-height:64px;margin:0;padding:14px 22px 14px 20px;border:0;background:transparent!important;color:#e6edf3!important;text-align:left;cursor:pointer;user-select:none;-webkit-user-select:none;transition:background-color .15s', 'color:#1a1d21!important') +
      r(' .sv-gb b', 'display:block;font:700 19px/1.3 Montserrat,system-ui,sans-serif;color:inherit!important') +
      r(' .sv-gb i', 'display:block;font:400 16px/1.45 Lato,system-ui,sans-serif;margin-top:4px;color:#aeb8c5!important', 'color:#4a5360!important') +
      r(' .sv-gb:hover, .sv-gb:hover i', 'background:#b90000!important;color:#fff!important', 'background:#b90000!important;color:#fff!important') +
      r(' .sv-gb:focus-visible', 'outline-offset:-4px') +
      r(' .sv-gc', 'padding:8px 20px 16px') + r(' .sv-gc>p', 'max-width:75ch') +
      r(' .sv-al', 'background:#3a1214!important;border-radius:8px;padding:14px 18px;margin:18px 0 14px', 'background:#fbe9e6!important') +
      r(' .sv-al h4', 'font:700 17px/1.3 Montserrat,system-ui,sans-serif;margin:0 0 8px;color:#ffb4ab!important', 'color:#8f1010!important') +
      r(' .sv-al ul', 'margin:0;padding:0 0 0 20px;list-style:disc') + r(' .sv-al li', 'margin:0 0 6px;max-width:75ch') +
      '@media (max-width:600px){' + r('', 'padding:32px 0 40px') + r(' .sv-in', 'font-size:17px') + r(' .sv-hd .sv-bt', 'margin-left:0') + r(' .sv-lk .sv-bt', 'width:100%') + '}' +
      '@media (prefers-reduced-motion:reduce){' + r(' *, .sv-gb::after', 'transition:none!important') + '}';
    document.head.appendChild(st);
  }

  /* ---------- pedaços ---------- */
  function band(k, c) { return '<img class="' + c + '" src="' + BAND + k + '.png" alt="" loading="lazy">'; }
  function semBand(raiz) { [].forEach.call(raiz.querySelectorAll('img'), function (i) { i.addEventListener('error', function () { i.style.visibility = 'hidden'; i.style.display = i.className === 'sv-b2' ? 'none' : ''; }); }); }
  function linha(t, v) { return '<dt>' + esc(T(t)) + '</dt>' + (v ? '<dd>' + esc(v) + '</dd>' : '<dd class="sv-sd">' + esc(T(X.sem)) + '</dd>'); }
  function fontes(fs, d) {
    fs = (fs || []).filter(function (f) { return f && url(f.url); });
    return '<div class="sv-fo"><p class="sv-m">' + esc(T(X.fontes)) + (d ? '. ' + esc(T(X.conf)) + ' ' + dt(d) : '') + '</p>' +
      (fs.length ? '<ul>' + fs.map(function (f) { return '<li><a href="' + esc(f.url) + '" target="_blank" rel="noopener">' + esc(f.nome || f.url) + '</a></li>'; }).join('') + '</ul>' : '<p class="sv-sd">' + esc(T(X.sem)) + '</p>') + '</div>';
  }
  function idade(n) {
    if (typeof n !== 'number') return '';
    if (n <= 0) return T(X.idTodas);
    if (n === 1) return T(X.mes1);
    if (n === 12) return T(X.ano1);
    return n % 12 ? T(X.meses).replace('%n', n) : T(X.anos).replace('%n', n / 12);
  }
  function transito(n) { return typeof n !== 'number' ? '' : n <= 0 ? T(X.trans0) : T(X.transH).replace('%n', n); }

  /* ---------- ficha ---------- */
  var ALT = {}, XA = {
    h: ['Altitude', 'Altitude', 'Altitud', 'Altitude'],
    p: ['Destinos deste país, no portal, com visita acima de 2.500 m:', 'Destinations in this country, on our site, that go above 2,500 m:', 'Destinos de este país, en el portal, con visita por encima de 2.500 m:', 'Destinations de ce pays, sur le site, avec une visite au-dessus de 2 500 m :'],
    g: ['Guia rápido de altitude', 'Quick altitude guide', 'Guía rápida de altitud', 'Guide rapide de l’altitude']
  };
  function altNum(o) {
    var f = function (n) { return new Intl.NumberFormat(['pt-BR', 'en', 'es', 'fr'][L], { useGrouping: 'always' }).format(n) + '\u00a0m'; };
    return ['Visita até %m', 'Visit up to %m', 'Visita hasta %m', 'Visite jusqu’à %m'][L].replace('%m', f(o.m)) + (o.d ? ['; noite a %d.', '; night at %d.', '; noche a %d.', ' ; nuit à %d.'][L].replace('%d', f(o.d)) : '.');
  }
  function altHtml(k) {
    var a = Object.keys(ALT).filter(function (s) { return ALT[s].c.indexOf(k) >= 0; }).sort(function (x, y) { return ALT[y].m - ALT[x].m; }); if (!a.length) return '';
    return '<div class="sv-c" style="margin-bottom:16px"><h3>' + esc(T(XA.h)) + '</h3><p>' + esc(T(XA.p)) + '</p><ul class="sv-alt">' + a.map(function (s) { return '<li><a href="' + PRE + '/destinations/' + s + '">' + esc(ALT[s].t[L]) + '</a> · <b>' + esc(altNum(ALT[s])) + '</b><br>' + esc(nb(ALT[s].n[L])) + '</li>'; }).join('') + '</ul><p><a href="#guia-altitude" data-gal>' + esc(T(XA.g)) + '</a></p></div>';
  }
  function fichaHtml(k) {
    var c = P[k], ex = { todos: T(X.eTodos), de_risco: T(X.eRisco), nao: T(X.eNao) }[c.fa_exige] || '';
    var ri = c.fa_risco === true ? T(X.sim) : c.fa_risco === false ? T(X.nao) : c.fa_risco === 'parte' ? T(X.parte) : '';
    var ma = { sim: T(X.sim), parte: T(X.parte), nao: T(X.nao) }[c.malaria] || '', temMal = c.malaria === 'sim' || c.malaria === 'parte';
    var va = (Array.isArray(c.vacinas) ? c.vacinas : c.vacinas_parcial || []).filter(function (v) { return !/^(rotina|hep-a|febre-tifoide|raiva)$/.test(v); }); // lista por país é parcial: nunca apresentar como completa
    return '<div class="sv-hd">' + band(k, 'sv-b2') + '<h2 class="sv-h" tabindex="-1">' + esc(nome(k)) + '</h2><button type="button" class="sv-bt" data-fecha>' + esc(T(X.limpa)) + '</button></div>' +
      '<div class="sv-g"><div class="sv-c"><h3>' + esc(T(X.fa)) + '</h3><dl>' + linha(X.faE, ex) +
      (ex && c.fa_exige !== 'nao' ? linha(X.idade, idade(c.fa_idade)) : '') +
      (c.fa_exige === 'de_risco' && typeof c.fa_transito_h === 'number' ? linha(X.trans, transito(c.fa_transito_h)) : '') +
      linha(X.faR, ri) + '</dl></div>' +
      '<div class="sv-c"><h3>' + esc(T(X.mal)) + '</h3><dl>' + linha(X.malQ, ma) + (temMal ? linha(X.areas, tx(c.malaria_areas)) : '') + '</dl>' + (temMal ? '<p>' + esc(T(X.malM)) + '</p>' : '') + '</div>' +
      '<div class="sv-c"><h3>' + esc(T(X.vac)) + '</h3><p>' + esc(T(X.vacG)) + '</p>' + (va.length ? '<p class="sv-m">' + esc(T(X.vacP)) + '</p><ul class="sv-v">' + va.map(function (v) { return '<li>' + esc(tx(V[v]) || v) + '</li>'; }).join('') + '</ul>' : '') + '<p><a href="https://wwwnc.cdc.gov/travel/destinations/list" target="_blank" rel="noopener">' + esc(T(X.vacL)) + '</a></p></div></div>' +
      (tx(c.obs) ? '<div class="sv-c" style="margin-bottom:16px"><h3>' + esc(T(X.obs)) + '</h3><p>' + esc(tx(c.obs)) + '</p></div>' : '') +
      altHtml(k) +
      '<div class="sv-lk"><a class="sv-bt" href="' + PRE + '/alerts?pais=' + k.toUpperCase() + '">' + esc(T(X.vejaA)) + '</a><a class="sv-bt" href="' + PRE + '/travel-requirements?pais=' + k + '">' + esc(T(X.vejaB)) + '</a></div>' +
      fontes(c.fontes, c.conferido);
  }
  function endereco(k) {
    try { var u = new URL(location.href); if (k) u.searchParams.set('pais', k); else u.searchParams.delete('pais'); if (k) u.hash = ''; history.replaceState(history.state, '', u.pathname + u.search + u.hash); } catch (e) { }
  }
  function escolhe(k, foco) {
    var ft = q('.sv-ft'); atual = k && P[k] ? k : '';
    if (k && !P[k]) { ft.innerHTML = '<p>' + esc(T(X.fora)) + '</p>'; ft.hidden = false; return; }
    ft.hidden = !atual; ft.innerHTML = atual ? fichaHtml(atual) : '';
    semBand(ft);
    document.title = atual ? nome(atual) + ': ' + T(X.h1) + ' | World Adventure Society' : TIT0;
    dadosEstruturados();
    var inp = q('#sv-in'); inp.value = atual ? nome(atual) : '';
    if (atual) q('[data-fecha]').addEventListener('click', function () { endereco(''); escolhe('', false); q('#sv-in').focus(); });
    if (foco && atual) {
      endereco(atual); var h = ft.querySelector('h2'); h.focus({ preventScroll: true });
      ft.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    }
  }

  /* ---------- busca (combobox com lista) ---------- */
  function busca() {
    var inp = q('#sv-in'), ls = q('#sv-ls'), ab = q('.sv-ab'), viva = q('#sv-viva'), hits = [], sel = -1;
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
      ls.innerHTML = hits.length ? hits.map(function (k, i) { return '<li role="option" id="sv-o' + i + '" aria-selected="false" data-k="' + k + '">' + band(k, 'sv-b1') + '<span>' + esc(nome(k)) + '</span></li>'; }).join('') : '<li role="option" aria-disabled="true" aria-selected="false" class="sv-nd">' + esc(T(X.nada)) + '</li>';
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
    q('.sv-td').addEventListener('click', function (e) {
      var a = e.target.closest('a[data-k]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
      e.preventDefault(); escolhe(a.getAttribute('data-k'), true);
    });
  }

  /* ---------- guias ---------- */
  function guias() {
    var gs = q('.sv-gs');
    gs.innerHTML = G.guias.map(function (g) {
      var id = esc(g.id);
      return '<div class="sv-gi" id="guia-' + id + '"><h3><button type="button" class="sv-gb" id="sv-b-' + id + '" aria-expanded="false" aria-controls="sv-c-' + id + '"><span><b>' + esc(tx(g.titulo)) + '</b><i>' + esc(tx(g.resumo)) + '</i></span></button></h3>' +
        '<div class="sv-gc" id="sv-c-' + id + '" role="region" aria-labelledby="sv-b-' + id + '" hidden>' + g.itens.map(function (i) { return '<p>' + esc(tx(i)) + '</p>'; }).join('') +
        '<div class="sv-al"><h4>' + esc(T(X.alerta)) + '</h4><ul>' + g.alerta.map(function (i) { return '<li>' + esc(tx(i)) + '</li>'; }).join('') + '</ul></div><p class="sv-soc">' + esc(T(X.soc)) + '</p><p><a class="sv-bt" href="' + PRE + '/emergency-numbers">' + esc(T(X.socB)) + '</a></p>' + fontes(g.fontes, g.conferido) + '</div></div>';
    }).join('');
    gs.addEventListener('click', function (e) { var b = e.target.closest('.sv-gb'); if (b) alterna(b, b.getAttribute('aria-expanded') !== 'true'); });
    function daHash() { var m = location.hash.match(/^#guia-([a-z-]+)$/), b = m && document.getElementById('sv-b-' + m[1]); if (b) { alterna(b, true); b.closest('.sv-gi').scrollIntoView({ block: 'start' }); } }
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
    var s = document.getElementById('sv-ld'); if (!s) { s = document.createElement('script'); s.type = 'application/ld+json'; s.id = 'sv-ld'; document.head.appendChild(s); }
    s.textContent = JSON.stringify(j).replace(/</g, '\\u003c');
  }

  /* ---------- montagem ---------- */
  function erro(alvo, refaz) {
    alvo.hidden = false; alvo.innerHTML = '<p role="alert">' + esc(T(X.erro)) + '</p><button type="button" class="sv-bt">' + esc(T(X.denovo)) + '</button>';
    alvo.querySelector('button').addEventListener('click', refaz);
  }
  function carregaPaises() {
    var ft = q('.sv-ft'); ft.hidden = false; ft.innerHTML = '<p class="sv-m">' + esc(T(X.carga)) + '</p>';
    Promise.all([jget('paises'), jget('vacinas').catch(function () { return {}; }), jget('altitudes-3').catch(function () { return {}; })]).then(function (r) {
      ALT = r[2] || {};
      P = r[0].paises || r[0]; V = r[1].vacinas || r[1];
      ks = Object.keys(P).filter(function (k) { return /^[a-z]{2}$/.test(k) && P[k] && P[k].nome; }).sort(function (a, b) { return nome(a).localeCompare(nome(b), LOC); });
      q('.sv-td ul').innerHTML = ks.map(function (k) { return '<li><a data-k="' + k + '" href="' + esc(path) + '?pais=' + k + '">' + esc(nome(k)) + '</a></li>'; }).join('');
      q('.sv-td summary').textContent = T(X.todos) + ' (' + ks.length + ')';
      q('.sv-busca').hidden = false; busca(); escolhe(daUrl(), false);
    }).catch(function () { erro(ft, carregaPaises); });
  }
  function carregaGuias() {
    var gs = q('.sv-gs'); gs.innerHTML = '<p class="sv-m">' + esc(T(X.carga)) + '</p>';
    jget('guias-2').then(function (g) { G = g; guias(); dadosEstruturados(); }).catch(function () { erro(gs, carregaGuias); });
  }
  function icone() { /* cruz com batimento no lugar da montanha herdada */
    var i = document.querySelector('.ds-head-icon'); if (!i) return;
    i.removeAttribute('srcset'); i.alt = '';
    i.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 8h16v16h16v16H40v16H24V40H8V24h16z"/><path d="M14 32h9l4-7 6 14 5-10 3 3h9"/></svg>');
  }
  function iniciar() {
    el = document.getElementById('was-saude') || document.querySelector('[data-recordes="pagina"]'); if (!el) return;
    el.id = 'was-saude'; el.removeAttribute('data-recordes');
    var dl = LG.indexOf(el.getAttribute('data-lang')), m = path.match(/^\/(en|es|fr)(\/|$)/);
    L = dl >= 0 ? dl : m ? LG.indexOf(m[1]) : 0; PRE = L ? '/' + LG[L] : ''; LOC = ['pt-BR', 'en-GB', 'es-ES', 'fr-FR'][L];
    el.setAttribute('lang', ['pt-BR', 'en', 'es', 'fr'][L]);
    css();
    /* H1 único: se a página do Webflow já tem um H1, o título daqui vira H2 */
    var h0 = document.querySelector('h1'), fora = h0 && !el.contains(h0); /* 1.0.1: com o H1, a abertura e o aviso já na página, não repete */
    if (fora) icone();
    el.innerHTML = '<div class="sv">' + (fora ? '' : '<p class="sv-k">' + esc(T(X.kick)) + '</p><h1 class="sv-t">' + esc(T(X.h1)) + '</h1><p class="sv-in">' + esc(T(X.intro)) + '</p>') +
      '<div class="sv-av" role="note"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 7v6M12 16.8v.2"/></svg><p>' + esc(T(X.aviso)) + '</p></div>' +
      '<div class="sv-busca" hidden><h2 class="sv-h">' + esc(T(X.pais)) + '</h2><div class="sv-q"><label for="sv-in">' + esc(T(X.busca)) + '</label><div class="sv-cx">' +
      '<input id="sv-in" type="text" role="combobox" autocomplete="off" autocapitalize="off" spellcheck="false" aria-expanded="false" aria-controls="sv-ls" aria-autocomplete="list" aria-describedby="sv-dc">' +
      '<button type="button" class="sv-bt sv-ab" tabindex="-1" aria-label="' + esc(T(X.abre)) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></button>' +
      '<ul class="sv-ls" id="sv-ls" role="listbox" aria-label="' + esc(T(X.todos)) + '" hidden></ul></div><p class="sv-m" id="sv-dc" style="margin:6px 0 0">' + esc(T(X.dica)) + '</p><p class="sv-sr" id="sv-viva" aria-live="polite"></p></div>' +
      '<details class="sv-td"><summary></summary><ul></ul></details></div>' +
      '<section class="sv-ft" hidden></section>' +
      '<section><h2 class="sv-h">' + esc(T(X.guias)) + '</h2><p class="sv-m">' + esc(T(X.guiasP)) + '</p><div class="sv-gs"></div></section></div>';
    carregaPaises(); carregaGuias();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
