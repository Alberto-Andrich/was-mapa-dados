/* wasbusca 1.1.7 (28/12/2026): = 1.1.6 + seções Duelo de ideias e Encontros, que cairiam em "A WAS". Gerador: ferramentas/duelo-publicar-2026-12-28/gera.py. Desfazer: wasbusca-1.1.6.js. */
/* wasbusca 1.1.6 (28/12/2026, decisão do Alberto): = 1.1.5 + dica da busca e aviso "encontrado em" com as línguas na ordem inglês, português, espanhol, francês. Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: wasbusca-1.1.5.js. */
/* wasbusca 1.1.5 (25/12/2026, chat 76): = 1.1.4 + seção Destaques do Plantão (/news-features) e os 5 serviços que caíam em "A WAS" (/when-to-go, /adventure-calendar, /adventure-calculators, /trip-plan, /packing-lists). Desfazer: 1.1.4. */
/* wasbusca 1.1.4 (24/12/2026, chat 74): = 1.1.3 + seção O Tribunal da História (/court-of-history), que cairia em "A WAS". Desfazer: 1.1.3. */
/* wasbusca 1.1.3 (24/12/2026, chat 74): = 1.1.2 + seções Sobreviventes (/survivors) e Mistérios sem Resposta (/unsolved-mysteries), que cairiam em "A WAS". Desfazer: 1.1.2. */
/* wasbusca 1.1.2 (23/12/2026, chat 73): = 1.1.0 + seções com os endereços novos (/world, serviços etc. caíam em "A WAS"), grupo Serviços, aceita ?q= e espanhol informal. Desfazer: 1.1.0. */
/* WAS · Busca do site em 4 idiomas (versão simples, sem serviço externo). v1.1.0 — 06/12/2026: busca por ASSUNTO (dicionário de temas e sinônimos em 4 idiomas, o mesmo da Literatura: was-mapa-dados v1/literatura/busca-assunto-indice.json). v1.0.0 — 01/12/2026
   Procura em PT, EN, ES e FR ao mesmo tempo e mostra o resultado no idioma da página; sugere buscas parecidas.
   Ativa em <div id="was-busca" data-idx="URL do índice"></div> na página /search. Índice gerado por busca_indexer.js. */
(function () {
  'use strict';
  var root = document.getElementById('was-busca');
  if (!root || root.__wasb) return; root.__wasb = 1;

  /* ---------- idioma e textos ---------- */
  var M = location.pathname.match(/^\/(en|es|fr)(\/|$)/);
  var L = M ? M[1] : 'pt';
  var PRE = L === 'pt' ? '' : '/' + L;
  var T = {
    pt: { ph: 'O que você procura? Ex.: Shackleton, cavernas, Antártica', btn: 'Buscar', all: 'Tudo', res1: 'resultado', resN: 'resultados', for_: 'para', none: 'Nada encontrado para', tryx: 'Tente outra palavra ou uma das sugestões abaixo.', partial: 'Nenhuma página tem todas as palavras. Mostrando as que têm parte delas.', mean: 'Você quis dizer', rel: 'Buscas relacionadas', start: 'Sugestões para começar', browse: 'Explore por seção', more: 'Mostrar mais', relev: 'Mais relevantes', az: 'A–Z', sort: 'Ordenar', foundIn: 'Encontrado em', loading: 'Carregando a busca…', err: 'Não foi possível carregar a busca agora. Tente de novo em instantes.', tip: 'Dica: a busca procura em inglês, português, espanhol e francês ao mesmo tempo. Escreva no idioma que preferir.', pages: 'páginas', clear: 'Limpar', go: 'Ler' },
    en: { ph: 'What are you looking for? E.g. Shackleton, caves, Antarctica', btn: 'Search', all: 'All', res1: 'result', resN: 'results', for_: 'for', none: 'Nothing found for', tryx: 'Try another word or one of the suggestions below.', partial: 'No page has all the words. Showing pages that have some of them.', mean: 'Did you mean', rel: 'Related searches', start: 'Ideas to get started', browse: 'Browse by section', more: 'Show more', relev: 'Most relevant', az: 'A–Z', sort: 'Sort', foundIn: 'Found in', loading: 'Loading search…', err: 'The search could not be loaded right now. Please try again shortly.', tip: 'Tip: the search looks in English, Portuguese, Spanish and French at the same time. Type in whichever language you like.', pages: 'pages', clear: 'Clear', go: 'Read' },
    es: { ph: '¿Qué buscas? Ej.: Shackleton, cuevas, Antártida', btn: 'Buscar', all: 'Todo', res1: 'resultado', resN: 'resultados', for_: 'para', none: 'No se encontró nada para', tryx: 'Prueba otra palabra o una de las sugerencias de abajo.', partial: 'Ninguna página tiene todas las palabras. Se muestran las que tienen parte de ellas.', mean: '¿Quisiste decir', rel: 'Búsquedas relacionadas', start: 'Ideas para empezar', browse: 'Explora por sección', more: 'Mostrar más', relev: 'Más relevantes', az: 'A–Z', sort: 'Ordenar', foundIn: 'Encontrado en', loading: 'Cargando la búsqueda…', err: 'No se pudo cargar la búsqueda ahora. Inténtalo de nuevo en unos instantes.', tip: 'Consejo: la búsqueda mira en inglés, portugués, español y francés a la vez. Escribe en el idioma que prefieras.', pages: 'páginas', clear: 'Borrar', go: 'Leer' },
    fr: { ph: 'Que cherchez-vous ? Ex. : Shackleton, grottes, Antarctique', btn: 'Rechercher', all: 'Tout', res1: 'résultat', resN: 'résultats', for_: 'pour', none: 'Aucun résultat pour', tryx: 'Essayez un autre mot ou l’une des suggestions ci-dessous.', partial: 'Aucune page ne contient tous les mots. Voici celles qui en contiennent une partie.', mean: 'Vouliez-vous dire', rel: 'Recherches associées', start: 'Idées pour commencer', browse: 'Explorer par rubrique', more: 'Afficher plus', relev: 'Les plus pertinents', az: 'A–Z', sort: 'Trier', foundIn: 'Trouvé en', loading: 'Chargement de la recherche…', err: 'La recherche n’a pas pu être chargée. Réessayez dans un instant.', tip: 'Astuce : la recherche porte à la fois sur l’anglais, le portugais, l’espagnol et le français. Écrivez dans la langue de votre choix.', pages: 'pages', clear: 'Effacer', go: 'Lire' }
  }[L];
  var LN = { pt: { pt: 'português', en: 'inglês', es: 'espanhol', fr: 'francês' }, en: { pt: 'Portuguese', en: 'English', es: 'Spanish', fr: 'French' }, es: { pt: 'portugués', en: 'inglés', es: 'español', fr: 'francés' }, fr: { pt: 'portugais', en: 'anglais', es: 'espagnol', fr: 'français' } }[L];

  /* seções do site: chave do endereço → [rótulo pt, en, es, fr], grupo, peso */
  var SV = [['Serviços', 'Services', 'Servicios', 'Services'], 'srv', 1.1];
  var SEC = {
    'world': [['Mundo WAS', 'WAS World', 'Mundo WAS', 'Monde WAS'], 'rep', 1.12],
    'historic-expeditions': [['Expedições históricas', 'Historic expeditions', 'Expediciones históricas', 'Expéditions historiques'], 'rep', 1.05],
    'guias-de-destino': [['Guias de destino', 'Destination guides', 'Guías de destino', 'Guides de destination'], 'des', 1.1],
    'on-this-day': [['Neste dia na aventura', 'On this day in adventure', 'Tal día como hoy en la aventura', 'Ce jour-là dans l’aventure'], 'rep', 1.0],
    'content': [['Acervo', 'Archive', 'Archivo', 'Archives'], 'med', 1.05],
    'films': [['Filmoteca', 'Film library', 'Filmoteca', 'Filmothèque'], 'med', 1.0],
    'alerts': SV, 'news-now': SV, 'travel-requirements': SV, 'travel-health': SV, 'emergency-numbers': SV,
    'when-to-go': SV, 'adventure-calendar': SV, 'adventure-calculators': SV, 'trip-plan': SV, 'packing-lists': SV,
    'explorers': [['Grandes exploradores', 'Great explorers', 'Grandes exploradores', 'Grands explorateurs'], 'exp', 1.15],
    'aventureiros-e-exploradores': [['Aventureiros', 'Adventurers', 'Aventureros', 'Aventuriers'], 'exp', 1.0],
    'destinations': [['Destinos', 'Destinations', 'Destinos', 'Destinations'], 'des', 1.12],
    'paises': [['Países', 'Countries', 'Países', 'Pays'], 'des', 0.95],
    'mundo-was': [['Mundo WAS', 'WAS World', 'Mundo WAS', 'Monde WAS'], 'rep', 1.12],
    'conteudo-geral': [['Reportagens', 'Stories', 'Reportajes', 'Reportages'], 'rep', 1.0],
    'conteudo': [['Reportagens', 'Stories', 'Reportajes', 'Reportages'], 'rep', 1.0],
    'historias': [['Histórias', 'Stories', 'Historias', 'Histoires'], 'rep', 1.0],
    'temas': [['Temas', 'Topics', 'Temas', 'Thèmes'], 'rep', 0.95],
    'records': [['Recordes', 'Records', 'Récords', 'Records'], 'rep', 1.0],
    'mishaps': [['Perrengues da aventura', 'Adventure mishaps', 'Percances de la aventura', 'Galères de l’aventure'], 'rep', 1.0],
    'accidental-discoveries': [['Descobertas por acaso', 'Accidental discoveries', 'Descubrimientos por azar', 'Découvertes par hasard'], 'rep', 1.0],
    'survivors': [['Sobreviventes', 'Survivors', 'Supervivientes', 'Survivants'], 'rep', 1.0],
    'unsolved-mysteries': [['Mistérios sem Resposta', 'Unsolved Mysteries', 'Misterios sin Respuesta', 'Mystères sans réponse'], 'rep', 1.0],
    'court-of-history': [['O Tribunal da História', 'The Court of History', 'El Tribunal de la Historia', 'Le Tribunal de l’Histoire'], 'rep', 1.0],
    'duel-of-ideas': [['Duelo de ideias', 'Duel of Ideas', 'Duelo de ideas', 'Duel d’idées'], 'rep', 1.0],
    'encounters': [['Encontros', 'Encounters', 'Encuentros', 'Rencontres'], 'rep', 1.0],
    'news-features': [['Destaques do Plantão', 'Newswire features', 'Destacados del Plantão', 'À la une du Fil WAS'], 'rep', 1.0],
    'radar': [['Radar WAS', 'WAS Radar', 'Radar WAS', 'Radar WAS'], 'srv', 0.95],
    'indicacoes-de-literatura': [['Livros', 'Books', 'Libros', 'Livres'], 'liv', 1.0],
    'expedicoes': [['Expedições', 'Expeditions', 'Expediciones', 'Expéditions'], 'was', 1.0],
    'historico-de-atividades': [['Atividades da WAS', 'WAS activities', 'Actividades de la WAS', 'Activités de la WAS'], 'was', 0.95],
    'videos': [['Vídeos', 'Videos', 'Vídeos', 'Vidéos'], 'med', 1.0],
    'galerias-de-videos': [['Vídeos', 'Videos', 'Vídeos', 'Vidéos'], 'med', 1.0],
    'galerias': [['Galerias de fotos', 'Photo galleries', 'Galerías de fotos', 'Galeries photo'], 'med', 1.0],
    'waslives': [['WAS Lives', 'WAS Lives', 'WAS Lives', 'WAS Lives'], 'med', 1.0]
  };
  var GRP = [
    ['exp', ['Exploradores', 'Explorers', 'Exploradores', 'Explorateurs']],
    ['des', ['Destinos', 'Destinations', 'Destinos', 'Destinations']],
    ['rep', ['Reportagens', 'Stories', 'Reportajes', 'Reportages']],
    ['srv', ['Serviços', 'Services', 'Servicios', 'Services']],
    ['liv', ['Livros', 'Books', 'Libros', 'Livres']],
    ['med', ['Fotos e vídeos', 'Photos and videos', 'Fotos y vídeos', 'Photos et vidéos']],
    ['was', ['A WAS', 'The WAS', 'La WAS', 'La WAS']]
  ];
  var LI = { pt: 0, en: 1, es: 2, fr: 3 }[L];
  function secOf(s) { if (/^travel-requirements-/.test(s)) return SV; return SEC[s] || [['A WAS', 'The WAS', 'La WAS', 'La WAS'], 'was', 0.9]; }
  function secLabel(n) { if (!secLabel.m) { secLabel.m = {}; for (var k in SEC) SEC[k][0].forEach(function (x) { secLabel.m[norm(x)] = 1; }); GRP.forEach(function (g) { g[1].forEach(function (x) { secLabel.m[norm(x)] = 1; }); }); } return secLabel.m[n]; }
  function grpName(g) { for (var i = 0; i < GRP.length; i++) if (GRP[i][0] === g) return GRP[i][1][LI]; return g; }

  /* sugestões iniciais (termos que existem no acervo) */
  var START = {
    pt: ['Antártica', 'Everest', 'Shackleton', 'cavernas', 'vulcões', 'mergulho', 'Passagem Noroeste', 'Amazônia', 'Pantanal', 'polo Norte', 'Darwin', 'navegação'],
    en: ['Antarctica', 'Everest', 'Shackleton', 'caves', 'volcanoes', 'diving', 'Northwest Passage', 'Amazon', 'Pantanal', 'North Pole', 'Darwin', 'sailing'],
    es: ['Antártida', 'Everest', 'Shackleton', 'cuevas', 'volcanes', 'buceo', 'Paso del Noroeste', 'Amazonia', 'Pantanal', 'Polo Norte', 'Darwin', 'navegación'],
    fr: ['Antarctique', 'Everest', 'Shackleton', 'grottes', 'volcans', 'plongée', 'passage du Nord-Ouest', 'Amazonie', 'Pantanal', 'pôle Nord', 'Darwin', 'navigation']
  }[L];

  var STOP = {};
  ('a o e as os um uma uns umas de da do das dos em no na nos nas ao aos à às por para com sem sob sobre que se ou mais como seu sua the of and in on at to for with from by an is are was were or la el los las del al y en un una unos unas le les des du au aux et une pour sur dans par avec sans ce ces est qui que l d s ' +
    'was world adventure society').split(' ').forEach(function (w) { if (w) STOP[w] = 1; });

  function norm(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/[’'`´]/g, ' ').replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function toks(s) { return norm(s).split(' ').filter(function (w) { return w && !STOP[w] && (w.length > 1 || /\d/.test(w)); }); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  /* ---------- estilos (mesma linguagem visual dos perfis: dw-*) ---------- */
  var css = '' +
    'html.wasb-on .pg-buscas-novabusca-div,html.wasb-on .pg-buscas-wrapper{display:none!important}' +
    '#was-busca{color:#e6e6e6;font-family:Lato,sans-serif;max-width:1180px;margin:0 auto;padding:10px 22px 70px}' +
    '#was-busca *{box-sizing:border-box}' +
    '.wasb-form{display:flex;gap:10px;align-items:stretch;background:#11161d;border:1px solid #2a313b;padding:10px;transition:border-color .2s}' +
    '.wasb-form:focus-within{border-color:#b90000}' +
    '.wasb-ic{width:44px;display:flex;align-items:center;justify-content:center;color:#9aa3ad;flex:0 0 44px}' +
    '.wasb-in{flex:1;min-width:0;background:transparent;border:0;outline:0;color:#fff;font:400 20px/1.3 Lato,sans-serif;padding:12px 4px}' +
    '.wasb-in::placeholder{color:#7d8792}' +
    '.wasb-in::-webkit-search-cancel-button{display:none}' +
    '.wasb-x{background:transparent;border:0;color:#9aa3ad;font:600 13px Montserrat,sans-serif;cursor:pointer;padding:0 10px;letter-spacing:.06em;text-transform:uppercase}' +
    '.wasb-x:hover{color:#fff}' +
    '.wasb-go{background:#b90000;color:#fff;border:0;border-radius:5px;font:600 15px Montserrat,sans-serif;padding:0 26px;cursor:pointer}' +
    '.wasb-go:hover{background:#d40000}' +
    '.wasb-tip{color:#9aa3ad;font-size:14px;margin:12px 2px 0}' +
    '.wasb-kick{font:700 13px Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#9aa3ad;margin:34px 0 12px}' +
    '.wasb-chips{display:flex;flex-wrap:wrap;gap:8px}' +
    '.wasb-chip{background:#11161d;border:1px solid #2a313b;color:#e6e6e6;border-radius:999px;padding:8px 15px;font:600 14px Montserrat,sans-serif;cursor:pointer;line-height:1.2;text-decoration:none}' +
    '.wasb-chip:hover{border-color:#b90000;color:#fff}' +
    '.wasb-chip.on{background:#b90000;border-color:#b90000;color:#fff}' +
    '.wasb-chip small{font-weight:400;opacity:.75;margin-left:6px}' +
    '.wasb-bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px;margin:30px 0 6px}' +
    '.wasb-count{font:600 20px Montserrat,sans-serif;color:#fff;border-left:6px solid #b90000;padding-left:14px}' +
    '.wasb-count em{font-style:normal;color:#ff6b6b}' +
    '.wasb-sort{display:flex;gap:6px;align-items:center;color:#9aa3ad;font-size:14px}' +
    '.wasb-note{background:#11161d;border-left:4px solid #b90000;padding:12px 16px;margin:16px 0;color:#d0d0d0;font-size:16px}' +
    '.wasb-note a{color:#fff;font-weight:700;cursor:pointer;text-decoration:underline}' +
    '.wasb-list{display:grid;grid-template-columns:1fr;gap:14px;margin-top:16px}' +
    '.wasb-it{display:grid;grid-template-columns:200px 1fr;gap:22px;background:#11161d;text-decoration:none;color:inherit;border:1px solid transparent;transition:border-color .2s,transform .2s}' +
    '.wasb-it:hover{border-color:#b90000}' +
    '.wasb-img{width:200px;height:100%;min-height:130px;max-height:170px;object-fit:cover;display:block;background:#0b0f14}' +
    '.wasb-noimg{width:200px;min-height:130px;background:linear-gradient(135deg,#1a222c,#0b0f14);display:flex;align-items:center;justify-content:center;color:#3a4450;font:700 30px Montserrat,sans-serif}' +
    '.wasb-body{padding:18px 22px 18px 0;min-width:0}' +
    '.wasb-sec{font:700 12px Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#9aa3ad;margin-bottom:6px}' +
    '.wasb-sec span{color:#ff6b6b}' +
    '.wasb-h{font:600 20px/1.3 Montserrat,sans-serif;color:#fff;margin:0 0 6px}' +
    '.wasb-p{font-size:16px;line-height:1.5;color:#d0d0d0;margin:0;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}' +
    '.wasb-h mark,.wasb-p mark{background:rgba(185,0,0,.35);color:#fff;padding:0 2px}' +
    '.wasb-more{display:block;margin:26px auto 0;background:transparent;border:1px solid #b90000;color:#fff;border-radius:5px;font:600 15px Montserrat,sans-serif;padding:12px 30px;cursor:pointer}' +
    '.wasb-more:hover{background:#b90000}' +
    '.wasb-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}' +
    '.wasb-sc{background:#11161d;padding:22px;cursor:pointer;border:1px solid transparent;text-align:left;color:#e6e6e6;font-family:Lato,sans-serif}' +
    '.wasb-sc:hover{border-color:#b90000}' +
    '.wasb-sc b{display:block;font:600 19px Montserrat,sans-serif;color:#fff;margin-bottom:4px}' +
    '.wasb-sc span{color:#9aa3ad;font-size:14px}' +
    '.wasb-load{color:#9aa3ad;padding:30px 0}' +
    '@media (max-width:767px){.wasb-form{padding:6px}.wasb-ic{display:none}.wasb-in{font-size:17px}.wasb-go{padding:0 16px}' +
    '.wasb-it{grid-template-columns:1fr;gap:0}.wasb-img,.wasb-noimg{width:100%;max-height:200px;height:180px}.wasb-body{padding:16px}' +
    '.wasb-grid{grid-template-columns:1fr 1fr}.wasb-count{font-size:17px}}' +
    '@media (max-width:479px){.wasb-grid{grid-template-columns:1fr}.wasb-x{display:none}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  /* ---------- estrutura ---------- */
  var q0 = new URLSearchParams(location.search);
  root.innerHTML =
    '<form class="wasb-form" role="search" action="' + PRE + '/search">' +
    '<span class="wasb-ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></span>' +
    '<input class="wasb-in" type="search" name="query" autocomplete="off" spellcheck="false" aria-label="' + esc(T.btn) + '" placeholder="' + esc(T.ph) + '">' +
    '<button type="button" class="wasb-x" hidden>' + esc(T.clear) + '</button>' +
    '<button type="submit" class="wasb-go">' + esc(T.btn) + '</button></form>' +
    '<p class="wasb-tip">' + esc(T.tip) + '</p>' +
    '<div class="wasb-out" aria-live="polite"><div class="wasb-load">' + esc(T.loading) + '</div></div>';
  document.documentElement.classList.add('wasb-on');
  var form = root.querySelector('.wasb-form'), inp = root.querySelector('.wasb-in'), xb = root.querySelector('.wasb-x'), out = root.querySelector('.wasb-out');
  inp.value = q0.get('query') || q0.get('q') || '';
  var state = { q: inp.value, g: q0.get('secao') || '', sort: q0.get('ordem') === 'az' ? 'az' : 'rel', shown: 20 };

  /* ---------- índice ---------- */
  var IT = [], INV = {}, VOC = [], DF = {}, ready = false;
  var W = { t: 10, h: 7, p: 6, k: 4, d: 2 };
  function add(tok, i, w, lang) {
    var m = INV[tok]; if (!m) { m = INV[tok] = {}; DF[tok] = 0; }
    var c = m[i];
    if (!c) { m[i] = c = [0, {}]; DF[tok]++; }
    if (w > c[0]) c[0] = w;
    c[1][lang] = 1;
  }
  function build(data, extra) {
    var arr = data.itens || [];
    var known = {};
    arr.forEach(function (e) { known[e.p] = 1; });
    (data.fora || []).forEach(function (p) { known[p] = 1; });   /* páginas fora da busca (noindex, internas) */
    (extra || []).forEach(function (p) {
      if (known[p]) return;
      var parts = p.split('/'); var slug = parts[parts.length - 1] || '';
      var t = slug.replace(/-/g, ' ').replace(/\b\w/g, function (c) { return c.toUpperCase(); });
      arr.push({ p: p, s: parts[1] || '', l: { pt: [t] }, novo: 1 });
    });
    arr.forEach(function (e, i) {
      var pt = e.l.pt || [];
      IT.push(e);
      ['pt', 'en', 'es', 'fr'].forEach(function (lg) {
        var r = e.l[lg]; if (r === 0 || !r) return;
        toks(r[0]).forEach(function (x) { add(x, i, W.t, lg); });
        toks(r[2]).forEach(function (x) { add(x, i, W.h, lg); });
        toks(r[3]).forEach(function (x) { add(x, i, W.k, lg); });
        toks(r[1]).forEach(function (x) { add(x, i, W.d, lg); });
      });
      toks(e.p.split('/').pop().replace(/-/g, ' ')).forEach(function (x) { add(x, i, W.p, 'pt'); });
      e._nt = ['pt', 'en', 'es', 'fr'].map(function (lg) { var r = e.l[lg]; return r ? norm(r[0]) : ''; }).join(' | ');
    });
    VOC = Object.keys(INV);
    ready = true;
  }
  function rec(e) { var r = e.l[L]; if (!r) r = e.l.pt || []; return r; }

  /* distância de edição limitada */
  function lev(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var prev = [], cur = [], i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i]; var best = i;
      for (j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (cur[j] < best) best = cur[j];
      }
      if (best > max) return max + 1;
      prev = cur;
    }
    return prev[b.length];
  }
  var expCache = {}, CON = [], CUSED = {};
  var CONURL = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/literatura/busca-assunto-indice.json';
  var TA = { pt: 'Também buscamos pelos assuntos:', en: 'We also searched the topics:', es: 'También buscamos por los temas:', fr: 'Nous avons aussi cherché les thèmes\u00a0:' }[L];
  function conExp(t, r) {
    var seen = {}; r.forEach(function (x) { seen[x[0]] = 1; });
    CON.forEach(function (c) {
      if (!c[2].some(function (u) { return u.indexOf(' ') < 0 && (u === t || (u.length >= 4 && t.indexOf(u) === 0 && t.length - u.length <= 3) || (t.length >= 4 && u.indexOf(t) === 0)); })) return;
      CUSED[c[0]] = c[1];
      c[2].forEach(function (u) { if (u.indexOf(' ') >= 0) return; for (var i = 0; i < VOC.length; i++) { var v = VOC[i]; if (!seen[v] && (v === u || (u.length >= 4 && v.indexOf(u) === 0))) { seen[v] = 1; r.push([v, 0.45]); } } });
    });
  }
  function expand(t) {
    if (expCache[t]) { (expCache[t].cu || []).forEach(function (c) { CUSED[c[0]] = c[1]; }); return expCache[t]; }
    var before = Object.assign({}, CUSED);
    var r = [];
    if (INV[t]) r.push([t, 1]);
    if (t.length >= 2) for (var i = 0; i < VOC.length; i++) { var v = VOC[i]; if (v !== t && v.length > t.length && v.indexOf(t) === 0) r.push([v, t.length >= 4 ? 0.8 : 0.6]); }
    if (t.length >= 3) conExp(t, r);
    if (t.length >= 5 && !r.length) {
      var max = t.length >= 8 ? 2 : 1;
      for (var k = 0; k < VOC.length; k++) { var w = VOC[k]; if (w[0] !== t[0] && w[1] !== t[1]) continue; var d = lev(t, w, max); if (d <= max) r.push([w, d === 1 ? 0.55 : 0.4, 1]); }
    }
    if (r.length > 400) { r.sort(function (a, b) { return b[1] - a[1] || DF[b[0]] - DF[a[0]]; }); r = r.slice(0, 400); }
    r.cu = Object.keys(CUSED).filter(function (k) { return !before[k]; }).map(function (k) { return [k, CUSED[k]]; });
    expCache[t] = r; return r;
  }

  function search(q) {
    var qt = toks(q); var res = { items: [], partial: false, fix: null, qt: qt }; CUSED = {};
    if (!qt.length) return res;
    var per = qt.map(function (t) {
      var sc = {}, ex = expand(t);
      ex.forEach(function (x) {
        var m = INV[x[0]];
        for (var i in m) { var s = m[i][0] * x[1]; var c = sc[i]; if (!c || s > c[0]) sc[i] = [s, m[i][1], x[2]]; else if (c) for (var lg in m[i][1]) c[1][lg] = 1; }
      });
      return { t: t, sc: sc, fuzzy: ex.length && ex.every(function (x) { return x[2]; }) ? ex.slice().sort(function (a, b) { return DF[b[0]] - DF[a[0]]; })[0][0] : null };
    });
    var fixes = per.map(function (p) { return p.fuzzy; });
    if (fixes.some(Boolean)) res.fix = qt.map(function (t, i) { return fixes[i] || t; }).join(' ');
    function collect(needAll) {
      var tot = {};
      per.forEach(function (p) {
        for (var i in p.sc) { var c = tot[i] || (tot[i] = { s: 0, n: 0, lg: {} }); c.s += p.sc[i][0]; c.n++; for (var lg in p.sc[i][1]) c.lg[lg] = 1; }
      });
      var nq = norm(q), list = [];
      for (var i in tot) {
        var c = tot[i]; if (needAll && c.n < per.length) continue;
        var e = IT[i]; var s = c.s * (needAll ? 1 : c.n / per.length);
        if (nq.length > 2 && e._nt.indexOf(nq) >= 0) s += 25;
        s *= secOf(e.s)[2];
        if (e.novo) s *= 0.8;
        list.push({ e: e, s: s, lg: c.lg });
      }
      return list;
    }
    var list = collect(true);
    if (!list.length && per.length > 1) { list = collect(false); res.partial = list.length > 0; }
    list.sort(function (a, b) { return b.s - a.s; });
    res.items = list;
    return res;
  }

  /* buscas relacionadas a partir dos resultados */
  function related(res, q) {
    var nq = norm(q), seen = {}, out = [], cnt = {};
    var top = res.items.slice(0, 25);
    top.forEach(function (x, n) {
      var r = rec(x.e);
      (r[3] || '').split('·').forEach(function (k) {
        k = k.trim(); var nk = norm(k); if (!nk || nk.length < 3 || nk === nq || /^\d/.test(nk)) return;
        if (/\bwas\b/.test(nk) || secLabel(nk)) return;
        cnt[k] = (cnt[k] || 0) + 1 + (25 - n) / 50;
      });
    });
    Object.keys(cnt).sort(function (a, b) { return cnt[b] - cnt[a]; }).slice(0, 4).forEach(function (k) { if (!seen[norm(k)]) { seen[norm(k)] = 1; out.push(k); } });
    top.slice(0, 14).forEach(function (x) {
      if (out.length >= 9) return;
      var t = (rec(x.e)[0] || '').split(/\s[|–—]\s|:\s|,\s|\s\(/)[0].trim();
      var nt = norm(t);
      if (!t || t.length > 42 || nt === nq || seen[nt] || nt.indexOf(nq) === 0 && nt.length - nq.length < 3) return;
      seen[nt] = 1; out.push(t);
    });
    return out;
  }

  function hl(text, qt) {
    var s = esc(text); if (!qt.length) return s;
    var ws = []; qt.forEach(function (t) { expand(t).slice(0, 30).forEach(function (x) { ws.push(x[0]); }); });
    ws = ws.filter(function (w) { return w.length > 1; }).sort(function (a, b) { return b.length - a.length; }).slice(0, 40);
    if (!ws.length) return s;
    /* compara sem acento, marcando no texto original */
    var plain = s.normalize('NFD'), map = [], flat = '';
    for (var i = 0; i < plain.length; i++) { var ch = plain[i]; if (/[̀-ͯ]/.test(ch)) continue; map.push(i); flat += ch.toLowerCase(); }
    var marks = [];
    ws.forEach(function (w) {
      var re = new RegExp('(^|[^a-z0-9])(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'g'), m;
      while ((m = re.exec(flat))) { var a = m.index + m[1].length; marks.push([a, a + m[2].length]); }
    });
    if (!marks.length) return s;
    marks.sort(function (a, b) { return a[0] - b[0]; });
    var merged = []; marks.forEach(function (m) { var l = merged[merged.length - 1]; if (l && m[0] <= l[1]) l[1] = Math.max(l[1], m[1]); else merged.push(m.slice()); });
    var outS = '', last = 0;
    merged.forEach(function (m) {
      var a = map[m[0]], b = m[1] < map.length ? map[m[1]] : plain.length;
      outS += plain.slice(last, a) + '<mark>' + plain.slice(a, b) + '</mark>'; last = b;
    });
    outS += plain.slice(last);
    return outS.normalize('NFC');
  }

  /* ---------- desenho ---------- */
  function chip(label, attrs, on) { return '<button type="button" class="wasb-chip' + (on ? ' on' : '') + '" ' + attrs + '>' + label + '</button>'; }
  function home() {
    var counts = {}; IT.forEach(function (e) { var g = secOf(e.s)[1]; counts[g] = (counts[g] || 0) + 1; });
    var h = '<div class="wasb-kick">' + esc(T.start) + '</div><div class="wasb-chips">' +
      START.map(function (s) { return chip(esc(s), 'data-q="' + esc(s) + '"'); }).join('') + '</div>' +
      '<div class="wasb-kick">' + esc(T.browse) + '</div><div class="wasb-grid">' +
      GRP.filter(function (g) { return counts[g[0]]; }).map(function (g) {
        return '<button type="button" class="wasb-sc" data-g="' + g[0] + '"><b>' + esc(g[1][LI]) + '</b><span>' + counts[g[0]] + ' ' + esc(T.pages) + '</span></button>';
      }).join('') + '</div>';
    out.innerHTML = h;
  }
  function card(x, qt) {
    var e = x.e, r = rec(e), sec = secOf(e.s)[0][LI];
    var title = r[0] || e.p, desc = r[1] || r[2] || '';
    var other = ['en', 'pt', 'es', 'fr'].filter(function (lg) { return lg !== L && x.lg && x.lg[lg]; });
    var hereHit = x.lg && x.lg[L] || (x.lg && x.lg.pt && e.l[L] === 0);
    var badge = (!hereHit && other.length) ? ' · <span>' + esc(T.foundIn) + ' ' + other.map(function (lg) { return LN[lg]; }).join(', ') + '</span>' : '';
    var img = e.i ? '<img class="wasb-img" loading="lazy" alt="" src="' + esc(e.i) + '">' : '<div class="wasb-noimg">WAS</div>';
    return '<a class="wasb-it" href="' + esc(PRE + e.p) + '">' + img + '<div class="wasb-body"><div class="wasb-sec">' + esc(sec) + badge + '</div>' +
      '<h3 class="wasb-h">' + hl(title, qt) + '</h3>' + (desc ? '<p class="wasb-p">' + hl(desc, qt) + '</p>' : '') + '</div></a>';
  }
  function render() {
    var q = state.q.trim();
    xb.hidden = !inp.value;
    if (!ready) return;
    if (!q && !state.g) { home(); return; }
    var res;
    if (q) res = search(q);
    else res = { items: IT.map(function (e) { return { e: e, s: 0, lg: {} }; }), qt: [] };
    var counts = {}; res.items.forEach(function (x) { var g = secOf(x.e.s)[1]; counts[g] = (counts[g] || 0) + 1; });
    var items = state.g ? res.items.filter(function (x) { return secOf(x.e.s)[1] === state.g; }) : res.items;
    if (state.sort === 'az' || !q) items = items.slice().sort(function (a, b) { return (rec(a.e)[0] || '').localeCompare(rec(b.e)[0] || '', L); });
    var h = '';
    if (q && !res.items.length) {
      h += '<div class="wasb-bar"><div class="wasb-count">' + esc(T.none) + ' <em>“' + esc(q) + '”</em></div></div>';
      if (res.fix && res.fix !== norm(q)) h += '<div class="wasb-note">' + esc(T.mean) + ' <a data-q="' + esc(res.fix) + '">' + esc(res.fix) + '</a>' + (L === 'es' ? '?' : '?') + '</div>';
      h += '<div class="wasb-note">' + esc(T.tryx) + '</div>';
      h += '<div class="wasb-kick">' + esc(T.start) + '</div><div class="wasb-chips">' + START.map(function (s) { return chip(esc(s), 'data-q="' + esc(s) + '"'); }).join('') + '</div>';
      out.innerHTML = h; return;
    }
    var n = items.length;
    h += '<div class="wasb-bar"><div class="wasb-count">' + n + ' ' + esc(n === 1 ? T.res1 : T.resN) + (q ? ' ' + esc(T.for_) + ' <em>“' + esc(q) + '”</em>' : '') + '</div>' +
      (q ? '<div class="wasb-sort">' + esc(T.sort) + ': ' + chip(esc(T.relev), 'data-sort="rel"', state.sort === 'rel') + chip(esc(T.az), 'data-sort="az"', state.sort === 'az') + '</div>' : '') + '</div>';
    h += '<div class="wasb-chips" style="margin-top:14px">' + chip(esc(T.all) + '<small>' + res.items.length + '</small>', 'data-g=""', !state.g) +
      GRP.filter(function (g) { return counts[g[0]]; }).map(function (g) { return chip(esc(g[1][LI]) + '<small>' + counts[g[0]] + '</small>', 'data-g="' + g[0] + '"', state.g === g[0]); }).join('') + '</div>';
    if (res.partial) h += '<div class="wasb-note">' + esc(T.partial) + '</div>';
    var cl = Object.keys(CUSED).map(function (k) { return CUSED[k][LI]; }).filter(Boolean);
    if (q && cl.length) h += '<div class="wasb-note">' + esc(TA) + ' ' + esc(cl.slice(0, 5).join(' · ')) + '</div>';
    if (q && res.fix && res.fix !== res.qt.join(' ')) h += '<div class="wasb-note">' + esc(T.mean) + ' <a data-q="' + esc(res.fix) + '">' + esc(res.fix) + '</a>?</div>';
    if (q) { var rel = related(res, q); if (rel.length) h += '<div class="wasb-kick">' + esc(T.rel) + '</div><div class="wasb-chips">' + rel.map(function (s) { return chip(esc(s), 'data-q="' + esc(s) + '"'); }).join('') + '</div>'; }
    h += '<div class="wasb-list">' + items.slice(0, state.shown).map(function (x) { return card(x, res.qt); }).join('') + '</div>';
    if (n > state.shown) h += '<button type="button" class="wasb-more">' + esc(T.more) + ' (' + (n - state.shown) + ')</button>';
    out.innerHTML = h;
  }
  function sync(push) {
    var p = new URLSearchParams();
    if (state.q.trim()) p.set('query', state.q.trim());
    if (state.g) p.set('secao', state.g);
    if (state.sort === 'az') p.set('ordem', 'az');
    var u = location.pathname + (p.toString() ? '?' + p : '');
    try { history[push ? 'pushState' : 'replaceState'](null, '', u); } catch (e) {}
  }
  function setQ(v, push) { inp.value = v; state.q = v; state.shown = 20; render(); sync(push); }

  var tm;
  inp.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(function () { state.q = inp.value; state.shown = 20; render(); sync(false); }, 140); });
  form.addEventListener('submit', function (ev) { ev.preventDefault(); clearTimeout(tm); setQ(inp.value, true); inp.blur(); });
  xb.addEventListener('click', function () { state.g = ''; setQ('', true); inp.focus(); });
  out.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-q],[data-g],[data-sort],.wasb-more'); if (!b) return;
    if (b.hasAttribute('data-q')) { ev.preventDefault(); state.g = ''; setQ(b.getAttribute('data-q'), true); window.scrollTo({ top: root.getBoundingClientRect().top + window.scrollY - 120, behavior: 'smooth' }); return; }
    if (b.hasAttribute('data-g')) { state.g = b.getAttribute('data-g'); state.shown = 20; render(); sync(true); return; }
    if (b.hasAttribute('data-sort')) { state.sort = b.getAttribute('data-sort'); render(); sync(false); return; }
    if (b.classList.contains('wasb-more')) { state.shown += 20; render(); }
  });
  window.addEventListener('popstate', function () { var p = new URLSearchParams(location.search); inp.value = state.q = p.get('query') || p.get('q') || ''; state.g = p.get('secao') || ''; state.sort = p.get('ordem') === 'az' ? 'az' : 'rel'; render(); });
  document.addEventListener('keydown', function (ev) { if (ev.key === '/' && document.activeElement !== inp && !/input|textarea/i.test((document.activeElement || {}).tagName)) { ev.preventDefault(); inp.focus(); } });

  /* ---------- carga ---------- */
  var idxUrl = root.getAttribute('data-idx');
  var pIdx = fetch(idxUrl).then(function (r) { if (!r.ok) throw 0; return r.json(); });
  var pSm = fetch('/sitemap.xml').then(function (r) { return r.ok ? r.text() : ''; }).then(function (x) {
    var ps = [], re = /<loc>([^<]+)<\/loc>/g, m;
    while ((m = re.exec(x))) { try { var p = new URL(m[1]).pathname.replace(/\/+$/, ''); if (p && !/^\/(en|es|fr)(\/|$)/.test(p) && !/^\/(checkout|order-confirmation|paypal-checkout|search|folha-de-fotos-uso-interno|membros|dados-lugares|product)(\/|$)/.test(p)) ps.push(p); } catch (e) {} }
    return ps;
  }).catch(function () { return []; });
  var pCon = fetch(CONURL).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
  Promise.all([pIdx, pSm, pCon]).then(function (r) { CON = (r[2] && r[2].c) || []; build(r[0], r[1]); render(); if (!state.q) inp.focus(); })
    .catch(function () { out.innerHTML = '<div class="wasb-note">' + esc(T.err) + '</div>'; document.documentElement.classList.remove('wasb-on'); });
})();
