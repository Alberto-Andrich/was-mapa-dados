// 27/12/2026: (a) "Escoltado no Iêmen" voltou e tem de ficar no mapa do site; (b) /waslives/... leva a /lives#conversa, e a âncora tem de existir na lista; (c) sem argumento, testa o porteiro no ar (worker/porteiro.js), e não a cópia de 26/12.
// Testes das trocas de SEO num Worker de verdade (miniflare), sem rede. Uso, na raiz do repo: MF=/tmp/mf node ferramentas/seo-2026-12-26/testes/seo_teste.mjs [porteiro.js]
import fs from 'node:fs'; import path from 'node:path'; import { gunzipSync } from 'node:zlib'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const F = process.argv[2] || 'worker/porteiro.js', K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org';
const itens = JSON.parse(fs.readFileSync('v1/busca/indice.json')).itens, S = new Set(itens.map(x => x.p)), QUATRO = new Set(itens.filter(x => ['pt', 'en', 'es', 'fr'].every(l => x.l[l])).map(x => x.p));
const antigos = [...gunzipSync(fs.readFileSync('backup-webflow/oficial-antigo-2026-12-22/sitemap.xml.gz')).toString().matchAll(/<loc>\s*([^<\s]+)/g)].map(m => new URL(m[1]).pathname);
const pag = (cab, corpo = '<h1>x</h1>') => '<!doctype html><html><head><title>t</title>' + cab + '</head><body>' + corpo + '</body></html>';
const HL = '<link rel="alternate" hreflang="pt-BR" href="' + W + '/com-hl"/>';
const site = { '/com-hl': pag(HL), '/com-foto': pag('<meta property="og:image" content=""/><meta content="https://x/f.jpg" property="og:image"/>'), '/foto-vazia': pag('<meta content="" property="og:image"/>'),
  '/canon-outro': pag('<link rel="canonical" href="' + W + '/outra"/>'), '/canon-igual': pag('<link href="' + W + '/canon-igual/" rel="canonical"/>'), '/noindex': pag('<meta name="robots" content="noindex"/>') };
const idas = [];
async function liga(consts) {
  let c = fs.readFileSync(F, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`);
  for (const [k, v] of Object.entries(consts)) { const re = new RegExp(`const ${k} = (?:true|false);`); if (!re.test(c)) throw new Error('sem constante ' + k); c = c.replace(re, `const ${k} = ${v};`); }
  const mf = new Miniflare({ modules: [
    { type: 'ESModule', path: 'index.js', contents: `import { porteiro, ABERTURA, limpaSitemap } from './porteiro.js'; export default { fetch(q, e, c) { const h = q.headers, u = new URL(q.url); if (h.get('x-limpa')) return q.text().then(t => new Response(limpaSitemap(t)));
      const n = new Request(q); n.headers.delete('x-t'); n.headers.delete('x-pais'); for (const k of ['sec-fetch-mode', 'sec-fetch-site', 'referer']) { const v = h.get('x-h-' + k); n.headers.delete(k); n.headers.delete('x-h-' + k); if (v) n.headers.set(k, v); } if (h.get('x-sem-al')) { n.headers.delete('accept-language'); n.headers.delete('x-sem-al'); } Object.defineProperty(n, 'cf', { value: { country: h.get('x-pais') || undefined } });
      return porteiro(n, u, ABERTURA + (h.get('x-t') === 'depois' ? 1 : -864e5), c); } }` },
    { type: 'ESModule', path: 'porteiro.js', contents: c }, ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
    compatibilityDate: '2026-08-01', outboundService: q => { const u = new URL(q.url); idas.push(u.pathname); return new R(site[u.pathname] || pag('', '<h1>' + u.pathname + '</h1>'), { headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
  // o fetch do Node impõe os próprios sec-fetch-*; por isso eles viajam com outro nome e o Worker de teste os recoloca
  const nomes = h => Object.fromEntries(Object.entries(h || {}).map(([k, v]) => [/^(sec-fetch-|referer)/.test(k) ? 'x-h-' + k : k, v]));
  const pede = async (p, o = {}) => { const r = await mf.dispatchFetch(W + p, { redirect: 'manual', method: o.m || 'GET', headers: { 'accept-language': 'xx', ...(o.antes ? {} : { 'x-t': 'depois' }), ...(o.pais ? { 'x-pais': o.pais } : {}), ...nomes(o.h) } }); return { s: r.status, l: r.headers.get('location'), t: await r.text(), h: r.headers }; };
  return { mf, pede };
}
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, x)); };
const link = { antes: true, h: { cookie: 'was_porta=' + K } }, lgs = ['', '/en', '/es', '/fr'];

// ---------- A. como vai ao ar: HREFLANG desligado, ENTRADA ligada ----------
let { mf, pede } = await liga({}); const tabela = {};
try {
  const velho = /^\/(videos|waslives|galerias-de-videos|canal-was)\/|^\/conteudo\/(canal-was|autores)$|^\/galerias\/al-andrich|^\/aventureiros-e-exploradores\/(bruno-vargas|marlon-macarini|sabrina-marmirolli-paschoal|thiago-salles|tiago-santa-ritta|vicente-albanez)$/;
  const alvo = antigos.filter(p => velho.test(p)); ok('52 endereços antigos', alvo.length === 52, alvo.length); const LIVES = new Set(JSON.parse(fs.readFileSync('v1/lives/lives-1.2.0.json')).lives.map(x => x.id));
  for (const p of alvo) { ok(p + ' não existe mais no índice', !S.has(p)); for (const l of lgs) for (const o of [{}, link]) { const r = await pede(l + p, o); const d = (r.l || '').replace(/^\/(en|es|fr)(?=\/)/, ''), [dp, anc] = d.split('#'); ok('antigo ' + l + p, [301, 302].includes(r.s) && r.l === l + d && QUATRO.has(dp) && (!anc || dp === '/lives' && LIVES.has(anc)), r.s + ' ' + r.l); if (!l) tabela[p] = [r.s, d]; } }
  let r = await pede('/videos/7k/'); ok('barra no fim', r.s === 302 && r.l === '/content/film-library'); r = await pede('/videos/7k', { antes: true }); ok('antes da abertura continua no teaser', r.s === 302 && r.l === '/');
  for (const x of itens) { const d = await pede(x.p, x.p === '/' ? { pais: 'BR' } : {}); if (![200].includes(d.s)) { ok('página de hoje segue aberta ' + x.p, false, d.s + ' ' + d.l); } else bom++; }
  // foto padrão
  const fotos = t => [...t.matchAll(/<meta[^>]*og:image"[^>]*>/g)].map(m => m[0]);
  r = await pede('/com-foto'); ok('com foto: só a dela', fotos(r.t).length === 1 && r.t.includes('https://x/f.jpg'), fotos(r.t)); for (const p of ['/foto-vazia', '/sem-foto', '/fr/sem-foto']) { r = await pede(p); ok('foto padrão ' + p, fotos(r.t).length === 1 && fotos(r.t)[0].includes('/v1/home/mapa-capa-v2-og-1200.jpg'), fotos(r.t)); }
  ok('a foto padrão existe no repositório', fs.existsSync('v1/home/mapa-capa-v2-og-1200.jpg'));
  // mapa do site
  const xml = ps => '<urlset>' + ps.map(p => `<url>\n<loc>${W}${p}</loc>\n</url>\n`).join('') + '</urlset>', limpa = async ps => [...(await (await mf.dispatchFetch(W + '/x', { method: 'POST', body: xml(ps), headers: { 'x-limpa': '1' } })).text()).matchAll(/<loc>([^<]+)/g)].map(m => m[1].slice(W.length));
  const todos = itens.flatMap(x => lgs.map(l => l + (x.p === '/' && l ? '' : x.p))), sai = new Set(todos); (await limpa(todos)).forEach(p => sai.delete(p)); const fichas = new Set(fs.readFileSync('ferramentas/seo-2026-12-26/porteiro/fichas-so-nome.txt', 'utf8').trim().split('\n').flatMap(x => lgs.map(l => l + '/staff/' + x))); ok('do índice, só as fichas da equipe sem texto saem do mapa do site', sai.size === fichas.size && [...sai].every(p => fichas.has(p)), [...sai].filter(p => !fichas.has(p)).slice(0, 5));
  const fora = [...JSON.parse(fs.readFileSync('v1/busca/indice.json')).fora, '/checkout', '/search', '/product/camisa-was', '/401', '/videos/7k', '/historias/um-amigo-na-fronteira', '/world/huni-kuin', '/membership/plans'].flatMap(p => lgs.map(l => l + p)); const fica = await limpa(fora); ok('internas, vazias e de sistema saem', fica.length === 0, fica.slice(0, 5)); const iemen = lgs.map(l => l + '/historias/escoltado-no-iemen'); ok('Iêmen fica no mapa do site', (await limpa(iemen)).join() === iemen.join()); for (const p of iemen) { r = await pede(p); ok('Iêmen aberto ' + p, r.s === 200, r.s + ' ' + r.l); }
  // robô de inspeção, durante o teaser
  const UA = { inspecao: 'Mozilla/5.0 (compatible; Google-InspectionTool/1.0)', inspecaoCel: 'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36 (compatible; Google-InspectionTool/1.0)', outro: 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GoogleOther) Chrome/130.0.0.0 Safari/537.36', googlebot: 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)', chatgpt: 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot' };
  for (const [n, u] of Object.entries(UA)) { r = await pede('/', { antes: true, pais: 'US', h: { 'user-agent': u } }); ok('teaser em português para ' + n, r.s === 200 && r.t.includes('<html lang="pt-BR"'), r.s + ' ' + r.l); }
  r = await pede('/', { antes: true, pais: 'US', h: { 'user-agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/300.0 Mobile/15E148 Safari/604.1' } }); ok('pessoa no app do Google segue indo para o inglês', r.l === '/en');
  // desligados não fazem nada
  r = await pede('/pagina'); ok('sem hreflang com a constante desligada', !/hreflang/.test(r.t)); r = await pede('/', { pais: 'US', h: { 'accept-language': 'en-US' } }); ok('entrada LIGADA no arquivo que vai ao ar', r.s === 302 && r.l === '/en', r.s + ' ' + r.l);
  // ensaio pelo link secreto
  r = await pede('/?ensaio-lingua=fr', { ...link, h: { ...link.h, 'accept-language': 'pt-BR' } }); ok('ensaio da entrada', r.s === 302 && r.l === '/fr?ensaio-lingua=fr', r.l); r = await pede('/?ensaio-lingua=FR', { antes: true, pais: 'BR' }); ok('sem o link secreto o ensaio não existe', r.s === 200 && r.t.includes('lang="pt-BR"'));
} finally { await mf.dispose(); }

// ---------- B. hreflang ligado ----------
({ mf, pede } = await liga({ HREFLANG: true, ENTRADA: false }));
try {
  const hl = t => Object.fromEntries([...t.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"/g)].map(m => [m[1], m[2]]));
  const base = {}; for (const l of lgs) { const r = await pede(l + '/destinations/ephesus/'), h = hl(r.t); base[l] = JSON.stringify(h); ok('5 etiquetas ' + l, Object.keys(h).join() === 'pt,en,es,fr,x-default', base[l]); ok('aponta para si mesma ' + l, h[l.slice(1) || 'pt'] === W + l + '/destinations/ephesus' && r.t.includes('<link rel="canonical" href="' + h[l.slice(1) || 'pt'] + '">')); ok('no cabeçalho', r.t.indexOf('hreflang') < r.t.indexOf('</head>')); }
  ok('as 4 línguas dizem o mesmo (ida e volta)', new Set(Object.values(base)).size === 1);
  let r = await pede('/en'); ok('entrada em inglês', JSON.stringify(hl(r.t)) === JSON.stringify({ pt: W + '/', en: W + '/en', es: W + '/es', fr: W + '/fr', 'x-default': W + '/en' }), JSON.stringify(hl(r.t)));
  r = await pede('/com-hl'); ok('já tem: não põe outra', (r.t.match(/hreflang/g) || []).length === 1); for (const p of ['/canon-outro', '/noindex', '/search', '/historias/onca-pintada', '/fr/historias/onca-pintada']) { r = await pede(p); ok('sem hreflang ' + p, r.s === 200 && !/hreflang/.test(r.t)); }
  r = await pede('/', { pais: 'US', h: { 'accept-language': 'en-US' } }); ok('desligar funciona: / em português, como antes', r.s === 200 && r.h.get('cache-control') === 'public, max-age=60', r.h.get('cache-control')); r = await pede('/?ensaio-lingua=FR', link); ok('desligada, o ensaio ainda responde', r.l === '/fr?ensaio-lingua=FR');
  r = await pede('/canon-igual'); ok('canonical igual, com barra: põe', !!hl(r.t).fr); r = await pede('/a?utm_source=x&b=1'); ok('sem parâmetros', hl(r.t).en === W + '/en/a'); r = await pede('/pagina', link); ok('também no link secreto', !!hl(r.t).es);
  r = await pede('/pagina'); await new Promise(s => setTimeout(s, 100)); const r2 = await pede('/pagina'); ok('página guardada na borda: uma vez só', r2.h.get('x-was-copia') === 'guardada' && (r2.t.match(/hreflang/g) || []).length === 5, r2.h.get('x-was-copia'));
  for (const x of itens) if (!QUATRO.has(x.p)) { r = await pede(x.p); ok('página sem as 4 línguas não promete tradução ' + x.p, !/hreflang/.test(r.t)); }
} finally { await mf.dispose(); }

// ---------- C. língua na entrada ligada ----------
({ mf, pede } = await liga({ ENTRADA: true, HREFLANG: true }));
try {
  const N = { 'sec-fetch-mode': 'navigate', 'sec-fetch-site': 'none' }, casos = [
    ['Brasil, aparelho em inglês', 'BR', { 'accept-language': 'en-US,en;q=0.9' }, null], ['Portugal', 'PT', { 'accept-language': 'pt-PT' }, null], ['Argentina', 'AR', { 'accept-language': 'es-AR' }, '/es'], ['França', 'FR', { 'accept-language': 'fr-FR' }, '/fr'], ['Estados Unidos', 'US', { 'accept-language': 'en-US' }, '/en'],
    ['brasileiro nos Estados Unidos', 'US', { 'accept-language': 'pt-BR,pt;q=0.9' }, '/en'], ['mexicano na Alemanha', 'DE', { 'accept-language': 'es-MX' }, '/en'], ['alemão', 'DE', { 'accept-language': 'de-DE,pt;q=0.5' }, '/en'], ['Suíça em francês', 'CH', { 'accept-language': 'fr-CH' }, '/fr'], ['Suíça em alemão', 'CH', { 'accept-language': 'de-CH' }, '/en'], ['sem país', '', { 'accept-language': 'fr' }, '/en'],
    ['escolheu português', 'US', { 'accept-language': 'en-US', cookie: 'a=1; was_lg=pt' }, null], ['escolheu inglês no Brasil', 'BR', { 'accept-language': 'pt-BR', cookie: 'was_lg=en; b=2' }, '/en'], ['cookie estragado', 'BR', { 'accept-language': 'pt-BR', cookie: 'was_lg=enx' }, null],
    ['clique em PT dentro do site, sem cookie (menu 3.59)', 'US', { 'accept-language': 'en-US', 'sec-fetch-site': 'same-origin' }, null], ['navegador antigo, só referer', 'US', { 'accept-language': 'en-US', 'sec-fetch-site': '', referer: W + '/en/library' }, null], ['link interno com inglês escolhido', 'US', { 'accept-language': 'en-US', 'sec-fetch-site': 'same-origin', cookie: 'was_lg=en' }, null],
    ['veio do Google', 'US', { 'accept-language': 'en-US', 'sec-fetch-site': 'cross-site', referer: 'https://www.google.com/' }, '/en'], ['referer que imita o nome', 'US', { 'accept-language': 'en-US', referer: 'https://www.worldadventuresociety.org.exemplo.com/' }, '/en'],
    ['Googlebot', 'US', { 'x-sem-al': '1', 'user-agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' }, null], ['Googlebot com língua', 'US', { 'accept-language': 'en', 'user-agent': 'Googlebot/2.1' }, null], ['Inspeção de URL', 'US', { 'accept-language': 'en', 'user-agent': 'Mozilla/5.0 (compatible; Google-InspectionTool/1.0)' }, null], ['Bing', 'US', { 'accept-language': 'en', 'user-agent': 'Mozilla/5.0 (compatible; bingbot/2.0)' }, null], ['WhatsApp', 'US', { 'accept-language': 'en', 'user-agent': 'WhatsApp/2.23' }, null], ['robô desconhecido, sem língua', 'US', { 'x-sem-al': '1' }, null], ['script lendo a página', 'US', { 'accept-language': 'en', 'sec-fetch-mode': 'cors' }, null] ];
  for (const [n, pais, h, para] of casos) for (const m of ['GET', 'HEAD']) { const r = await pede('/?utm_source=ig', { pais, m, h: { ...N, ...h } }); ok('entrada: ' + n + ' ' + m, para ? r.s === 302 && r.l === para + '?utm_source=ig' && /no-store/.test(r.h.get('cache-control')) : r.s === 200 && r.l === null, r.s + ' ' + r.l); }
  // a cópia na borda não mistura línguas
  const h1 = t => (t.match(/<h1>([^<]*)/) || [])[1]; const en = { ...N, 'accept-language': 'en-US' }, br = { ...N, 'accept-language': 'pt-BR' };
  for (let i = 0; i < 3; i++) { let r = await pede('/', { pais: 'US', h: en }); ok('americano desviado ' + i, r.l === '/en'); r = await pede('/en', { pais: 'US', h: en }); ok('/en em inglês ' + i, r.s === 200 && h1(r.t) === '/en'); r = await pede('/', { pais: 'BR', h: br }); ok('/ em português ' + i, r.s === 200 && h1(r.t) === '/' && r.h.get('cache-control') === 'private, no-cache', h1(r.t)); await new Promise(s => setTimeout(s, 60)); }
  let r = await pede('/', { pais: 'BR', h: br }); ok('/ continua guardada na borda', r.h.get('x-was-copia') === 'guardada', r.h.get('x-was-copia')); ok('x-default da entrada é /', r.t.includes('hreflang="x-default" href="' + W + '/"'));
  for (const p of ['/en', '/es', '/fr', '/library', '/destinations/petra', '/pt']) { r = await pede(p, { pais: 'JP', h: en }); ok('só / desvia: ' + p, r.s === 200, r.s); ok('resto do site com a mesma guarda ' + p, r.h.get('cache-control') === 'public, max-age=60'); }
  r = await pede('/', { pais: 'US', m: 'POST', h: en }); ok('POST não desvia', r.s === 200); r = await pede('/robots.txt', { pais: 'US', h: en }); ok('robots.txt igual', r.t.includes('Disallow: /search')); r = await pede('/', { ...link, pais: 'US', h: { ...link.h, ...en } }); ok('link secreto já abre como o site vai abrir', r.s === 302 && r.l === '/en'); r = await pede('/', { ...link, pais: 'BR', h: { ...link.h, ...en } }); ok('link secreto no Brasil: português', r.s === 200 && /noindex/.test(r.h.get('x-robots-tag')));
  r = await pede('/', { antes: true, pais: 'US', h: { ...en, 'accept-language': 'pt-BR' } }); ok('teaser não muda com ENTRADA ligada', r.l === '/en');
} finally { await mf.dispose(); }
if (process.env.TABELA) fs.writeFileSync(process.env.TABELA, JSON.stringify(tabela, null, 1));
console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
