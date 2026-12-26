// ===== Dados estruturados (JSON-LD) das páginas fixas, 26/12/2026. Guia e como desfazer: ferramentas/seo-ld-2026-12-26/LEIA.md =====
// As páginas fixas trazem endereços antigos e, em en, es e fr, o texto em português. Aqui saem com o endereço de hoje e com o título e a descrição da própria página.
// Páginas do CMS (destinos, exploradores, histórias...) não passam por aqui. Desligar: LD_FIXAS = null.
const LD_FIXAS = /^(?:\/(en|es|fr))?(\/(?:(?:world|about|content)\/[a-z0-9-]+|radar))\/?$/;
// endereço antigo -> atual, pelas regras 301 do Webflow (redirects-2026-12-21-leva5.csv), já no destino final. Endereço que não está aqui fica como veio.
const LD_ENDERECOS = new Map();
const ldPares = (antiga, nova, lista) => lista.trim().split(/\s+/).forEach(x => { const [a, b] = x.split('>'); LD_ENDERECOS.set(antiga + a, nova + (b || a)); });
ldPares('/mundo-was/', '/world/', `antarctica auroras brejoes-connection cambridge-bay castles costa-rica inuit northeast-greenland northwest-passage pantanal socotra yellowstone
  a-saga-da-aeropostale>aeropostale a-saga-da-navegacao-portuguesa>portuguese-navigators astrofotografia>astrophotography aventura-na-educacao>adventure-in-education continentes>continents
  destaque-do-dia>highlight-of-the-day expedicoes>expeditions expedicoes-historicas>historic-expeditions expedicoes-parceiras>partner-expeditions exploradores-e-aventureiros>explorers-and-adventurers
  herois-invisiveis>unsung-heroes incendios-do-pantanal-2020>pantanal-fires-2020 joias-vivas-da-costa-rica>living-jewels-of-costa-rica mapa-da-aventura>adventure-map morcegos>bats mundo-por-terra>world-by-land
  navios-da-ciencia>science-ships o-salto>the-leap previsao-do-tempo>weather risco-calculado>calculated-risk rota-polar>polar-route rotas-e-caminhos>routes-and-trails territorios-de-aventura>adventure-territories
  uma-foto-uma-historia>one-photo-one-story grandes-exploradores>great-explorers grandes-exploradores-aviacao>great-explorers-aviation grandes-exploradores-ciencia>great-explorers-science
  grandes-exploradores-cavernas-e-mundo-subterraneo>great-explorers-caves-and-underground grandes-exploradores-desertos-e-grandes-travessias>great-explorers-deserts-and-great-crossings
  grandes-exploradores-espaco-e-estratosfera>great-explorers-space-and-stratosphere grandes-exploradores-montanhas>great-explorers-mountains grandes-exploradores-polos>great-explorers-poles
  grandes-exploradores-oceanos-e-navegacao>great-explorers-oceans-and-navigation grandes-exploradores-rios-e-grandes-descidas>great-explorers-rivers-and-great-descents
  grandes-exploradores-selvas-e-florestas-tropicais>great-explorers-jungles-and-rainforests grandes-exploradores-sertao-e-povos-indigenas>great-explorers-backlands-and-indigenous-peoples`);
// 29 páginas de parques que viraram guias (backup-webflow/paginas-parques-antigas-2026-12-15/de-para.json)
ldPares('/mundo-was/', '/destinations/', `parque-nacional-banff>banff-national-park parque-nacional-canaima>canaima-national-park parque-nacional-corcovado>corcovado-national-park
  parque-nacional-da-chapada-diamantina>chapada-diamantina-national-park parque-nacional-da-chapada-dos-veadeiros>chapada-dos-veadeiros-national-park parque-nacional-da-serra-da-capivara>serra-da-capivara-national-park
  parque-nacional-de-etosha>etosha-national-park parque-nacional-de-sarek>sarek-national-park parque-nacional-de-yellowstone>yellowstone-national-park parque-nacional-de-yosemite>yosemite-national-park
  parque-nacional-del-manu>manu-national-park parque-nacional-do-grand-canyon>grand-canyon-national-park parque-nacional-do-iguacu>iguazu-national-park parque-nacional-do-itatiaia>itatiaia-national-park
  parque-nacional-do-kilimanjaro>kilimanjaro-national-park parque-nacional-do-nordeste-da-groenlandia>northeast-greenland-national-park parque-nacional-do-pantanal-matogrossense>pantanal-matogrossense-national-park
  parque-nacional-do-serengeti>serengeti-national-park parque-nacional-dos-lagos-de-plitvice>plitvice-lakes-national-park parque-nacional-dos-lencois-maranhenses>lencois-maranhenses-national-park
  parque-nacional-e-reserva-denali>denali-national-park-and-preserve parque-nacional-galapagos>galapagos-national-park parque-nacional-kruger>kruger-national-park parque-nacional-los-glaciares>los-glaciares-national-park
  parque-nacional-marinho-de-fernando-de-noronha>fernando-de-noronha-marine-national-park parque-nacional-sagarmatha>sagarmatha-national-park parque-nacional-torres-del-paine>torres-del-paine-national-park
  parque-nacional-vatnajokull>vatnajokull-national-park reserva-de-caca-de-moremi>moremi-game-reserve`);
ldPares('/sobre-a-was/', '/about/', 'conhecendo-a-was>meet-the-was historico-de-atividades>activity-history linha-do-tempo>timeline o-que-fazemos>what-we-do onde-estamos>where-we-are palavra-do-presidente>presidents-message quem-somos>who-we-are');
ldPares('/conteudo/', '/content/', 'audios>audio documentos>documents filmoteca>film-library galerias-de-fotos>photo-galleries jornais-e-revistas>newspapers-and-magazines literatura-recomendada>library mapas>maps');
ldPares('/explorers/', '/explorers/', 'harper-and-stuck>hudson-stuck hillary-and-tenzing>edmund-hillary lewis-and-clark>meriwether-lewis nain-singh-and-kintup>nain-singh susi-and-chuma>james-chuma');
ldPares('/aventureiros-e-exploradores/', '/aventureiros-e-exploradores/', 'igor-belly>igor-bely');
// nomes soltos em português que não são o título da página: [en, es, fr]
const LD_NOMES = new Map(Object.entries({
  'Início': ['Home', 'Inicio', 'Accueil'], 'A WAS': ['The WAS', 'La WAS', 'La WAS'], 'Sobre a WAS': ['About the WAS', 'Sobre la WAS', 'À propos de la WAS'],
  'Grandes exploradores': ['Great explorers', 'Grandes exploradores', 'Grands explorateurs'], 'Territórios de Aventura': ['Adventure Territories', 'Territorios de Aventura', 'Territoires d’aventure'], 'Expedições': ['Expeditions', 'Expediciones', 'Expéditions'],
  'Pantanal: o pulso das águas': ['Pantanal: the pulse of the waters', 'Pantanal: el pulso de las aguas', 'Pantanal : le pouls des eaux'], 'Fundador e presidente': ['Founder and president', 'Fundador y presidente', 'Fondateur et président'],
  'Brasil': ['Brazil', 'Brasil', 'Brésil'], 'São Paulo, Brasil': ['São Paulo, Brazil', 'São Paulo, Brasil', 'São Paulo, Brésil'], 'Canadá': ['Canada', 'Canadá', 'Canada'], 'Estados Unidos': ['United States', 'Estados Unidos', 'États-Unis'],
  'Groenlândia': ['Greenland', 'Groenlandia', 'Groenland'], 'Iêmen': ['Yemen', 'Yemen', 'Yémen'], 'Iacútia': ['Yakutia', 'Yakutia', 'Iakoutie'], 'Corredor de Wakhan': ['Wakhan Corridor', 'Corredor de Wakán', 'Corridor du Wakhan'],
  'Cordilheira dos Andes': ['Andes', 'Cordillera de los Andes', 'Cordillère des Andes'], 'Patagônia': ['Patagonia', 'Patagonia', 'Patagonie'], 'Antártica': ['Antarctica', 'Antártida', 'Antarctique'],
  'Passagem Noroeste': ['Northwest Passage', 'Paso del Noroeste', 'Passage du Nord-Ouest'], 'Pantanal Mato-Grossense': ['Pantanal', 'Pantanal', 'Pantanal'], 'Parque Nacional de Yellowstone': ['Yellowstone National Park', 'Parque Nacional de Yellowstone', 'Parc national de Yellowstone'],
  'Parque Nacional do Nordeste da Groenlândia': ['Northeast Greenland National Park', 'Parque Nacional del Noreste de Groenlandia', 'Parc national du Nord-Est du Groenland'], 'Incêndios no Pantanal em 2020': ['2020 Pantanal fires', 'Incendios en el Pantanal en 2020', 'Incendies au Pantanal en 2020'],
  'Infante D. Henrique': ['Prince Henry the Navigator', 'Enrique el Navegante', 'Henri le Navigateur'], 'Fernão de Magalhães': ['Ferdinand Magellan', 'Fernando de Magallanes', 'Fernand de Magellan'], 'Caiaque extremo': ['Extreme kayaking', 'Kayak extremo', 'Kayak extrême'],
  'Parques nacionais e áreas protegidas do mundo': ['National parks and protected areas of the world', 'Parques nacionales y áreas protegidas del mundo', 'Parcs nationaux et aires protégées du monde'],
  'Biodiversidade': ['Biodiversity', 'Biodiversidad', 'Biodiversité'], 'Anfíbios': ['Amphibians', 'Anfibios', 'Amphibiens'], 'Aves': ['Birds', 'Aves', 'Oiseaux'], 'Borboletas': ['Butterflies', 'Mariposas', 'Papillons'],
}));
const LD_CASA = /^https?:\/\/(?:(?:www\.)?worldadventuresociety\.org|was-mirror\.webflow\.io)(?=[\/?#]|$)/i, LD_PT = /^pt(?:-|$)/i;
const ldTexto = s => s.replace(/&(?:#(\d{1,7})|#x([0-9a-f]{1,6})|(amp|lt|gt|quot|apos|nbsp));/gi, (m, d, x, n) => n ? { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' }[n.toLowerCase()] : String.fromCodePoint(d ? +d : parseInt(x, 16))).replace(/[ \t\r\n]+/g, ' ').trim(); // os espaços duros do francês ficam
function ldArruma(bloco, lg, aqui, titulo, descricao) {
  const o = JSON.parse(bloco); if (!o || typeof o !== 'object') return bloco;
  const nos = Array.isArray(o['@graph']) ? o['@graph'] : [o], sou = nos.filter(n => n && LD_PT.test(n.inLanguage));
  const i = LINGUAS.indexOf(lg), traduz = i >= 0 && !!titulo && sou.length > 0; // sem título lido, ou bloco já na língua certa: só os endereços
  const caminho = u => { const m = typeof u === 'string' && u.match(LD_CASA); return m ? u.slice(m[0].length).replace(/[?#].*$/, '').replace(/\/+$/, '').replace(/^\/(?:en|es|fr)(?=\/|$)/, '') : null; };
  const link = (u, k) => { const m = u.match(LD_CASA); if (!m) return u;
    const [, p, fim] = u.slice(m[0].length).match(/^([^?#]*)([\s\S]*)$/), l = (p.match(/^\/(en|es|fr)(?=\/|$)/) || [''])[0], b = p.slice(l.length).replace(/\/+$/, ''), novo = LD_ENDERECOS.get(b) || b;
    if (!b) return 'https://' + OFICIAL + (traduz && !l && k === 'item' ? '/' + lg : p) + fim; // a raiz é o endereço da WAS; só na trilha ela é a página de entrada da língua
    return 'https://' + OFICIAL + (l || (traduz ? '/' + lg : '')) + novo + fim; };
  const meus = new Set(sou.flatMap(n => [n.headline, n.name]).filter(x => typeof x === 'string')); // o título em português, onde quer que ele se repita
  if (traduz) for (const n of sou) { for (const k of ['headline', 'name']) if (k in n) n[k] = titulo; if ('description' in n) { if (descricao) n.description = descricao; else delete n.description; } delete n.keywords; n.inLanguage = lg; }
  const nome = s => meus.has(s) ? titulo : LD_NOMES.has(s) ? LD_NOMES.get(s)[i] : s;
  const anda = (x, k) => {
    if (typeof x === 'string') { if (LD_CASA.test(x)) return link(x, k); if (aqui === '/world/world-by-land') x = x.replace(/\b301(?=[.,\s]?(?:mil|000)\b)/g, '302'); return traduz && /^(?:name|headline|about|jobTitle|foundingLocation)$/.test(k) ? nome(x) : x; } // 302 mil km: Alberto, 26/12/2026, 18h04
    if (Array.isArray(x)) return x.map(y => anda(y, k));
    if (!x || typeof x !== 'object') return x;
    if (x['@type'] === 'BreadcrumbList' && Array.isArray(x.itemListElement)) {
      const v = x.itemListElement.filter(y => !y || !['/mundo-was', '/world'].includes(caminho(y.item))); // "Mundo WAS" não tem página: um passo que abria em erro
      if (v.length < x.itemListElement.length) v.forEach((y, n) => { if (y && 'position' in y) y.position = n + 1; });
      if (traduz) for (const y of v) { const c = y && caminho(y.item); if (c && (LD_ENDERECOS.get(c) || c) === aqui) y.name = titulo; }
      x.itemListElement = v;
    }
    if (traduz) for (const c of ['hasPart', 'itemListElement']) if (Array.isArray(x[c]) && x['@type'] !== 'BreadcrumbList') { // listas de páginas: o endereço basta; o nome estava em português
      x[c] = x[c].filter(y => y && y.url); x[c].forEach(y => { delete y.name; delete y.headline; }); }
    for (const c of Object.keys(x)) { x[c] = anda(x[c], c); if (traduz && c === 'mainEntity' && x[c] && Array.isArray(x[c].itemListElement) && !x[c].itemListElement.length) delete x[c]; }
    return x;
  };
  const antes = JSON.stringify(JSON.parse(bloco)), depois = JSON.stringify(anda(o, ''));
  return antes === depois ? bloco : depois.replace(/</g, '\\u003c');
}
// lê o título e a descrição quando passam (vêm antes no <head>) e conserta o bloco. Só guarda na memória esses dois textos e o próprio bloco. Se algo falhar, o bloco sai como veio.
const ldDaPagina = url => rede(() => {
  const m = LD_FIXAS && url.pathname.match(LD_FIXAS); if (!m) return null;
  let t = '', lido = false, d = '';
  return { lingua: !!m[1],
    titulo: { text(c) { if (lido) return; t += c.text; if (c.lastInTextNode) lido = true; } }, descricao: { element(e) { d = d || e.getAttribute('content') || ''; } },
    arruma: s => rede(() => ldArruma(s, m[1] || '', m[2], ldTexto(t).replace(/\s*\|\s*(?:WAS )?World Adventure Society$/i, ''), ldTexto(d)), s) };
}, null);
const comLd = (w, ld) => ld && ld.lingua ? w.on('head > title', ld.titulo).on('meta[name="description"]', ld.descricao) : w;
