// Língua por país: todos os códigos da ISO 3166-1 (mais XK, T1, XX e sem código), em aparelhos nas 4 línguas e em outras, com robôs, cookies e cliques. Worker de verdade (miniflare), sem rede.
// Uso, na raiz: MF=/tmp/mf node ferramentas/seo-2026-12-26/testes/lingua_teste.mjs
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
import { CLDR, FORA_ISO, espera } from '../lingua/dados.mjs';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const D = 'ferramentas/seo-2026-12-26/porteiro/', K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org';
const le = f => fs.readFileSync(D + f, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`);
const idas = [];
const mf = new Miniflare({ compatibilityDate: '2026-08-01', modules: [{ type: 'ESModule', path: 'index.js', contents: `import * as N from './novo.js'; import * as V from './velho.js';
export default { async fetch(q, e, c) { const saida = []; for (const x of await q.json()) { const f = async X => { const u = new URL(x.p || '/', '${W}'), n = new Request(u, { method: x.m || 'GET', headers: x.h, redirect: 'manual' }); Object.defineProperty(n, 'cf', { value: x.pais === null ? undefined : { country: x.pais } });
 const r = await X.porteiro(n, u, X.ABERTURA + x.d, c), t = await r.text(); return { s: r.status, l: r.headers.get('location'), cc: r.headers.get('cache-control'), copia: r.headers.get('x-was-copia'), q: (t.match(/<h1>([^<]*)/) || [])[1], ck: r.headers.get('set-cookie'), t: x.velho ? t : '' }; };
 const o = await f(N); if (x.velho) o.igual = JSON.stringify(o) === JSON.stringify(await f(V)); delete o.t; saida.push(o); } return Response.json(saida); } }` },
  { type: 'ESModule', path: 'novo.js', contents: le('porteiro.js') }, { type: 'ESModule', path: 'velho.js', contents: le('porteiro-antes.js') }, ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  outboundService: q => { const u = new URL(q.url); idas.push([u.pathname, q.headers.get('accept-language'), q.headers.get('cookie'), q.method]); return new R('<!doctype html><html><head></head><body><h1>' + u.pathname + '</h1></body></html>', { headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
const pede = async xs => { const o = []; for (let i = 0; i < xs.length; i += 1500) o.push(...await (await mf.dispatchFetch('http://t/', { method: 'POST', body: JSON.stringify(xs.slice(i, i + 1500)) })).json()); return o; };
let bom = 0, ruim = 0; const conta = {}, ok = (g, n, c, x) => { conta[g] = (conta[g] || 0) + 1; c ? bom++ : (ruim++, ruim < 25 && console.log('FALHOU', g, n, x)); };
const cr = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36';
const N = { 'user-agent': cr, 'sec-fetch-mode': 'navigate', 'sec-fetch-site': 'none' };
const PAISES = [...Object.keys(CLDR), ...Object.keys(FORA_ISO), '', null];
const AL = { pt: 'pt-BR,pt;q=0.9', en: 'en-US,en;q=0.9', es: 'es-MX,es;q=0.9', fr: 'fr-FR,fr;q=0.9', de: 'de-CH,de;q=0.9', 'de+en': 'de-CH,de;q=0.9,en;q=0.8,fr;q=0.7', 'nl+fr': 'nl-BE, nl;q=0.9, fr;q=0.8, en;q=0.7', 'pt+en': 'pt-PT,pt;q=0.9,en;q=0.5,fr;q=0.4', 'fr fraco, en forte': 'fr;q=0.3,en;q=0.8', 'es+fr': 'es;q=1.0,fr;q=0.9', curinga: '*', ja: 'ja-JP' };
const ordem = { pt: ['pt'], en: ['en'], es: ['es'], fr: ['fr'], de: [], 'de+en': ['en', 'fr'], 'nl+fr': ['fr', 'en'], 'pt+en': ['pt', 'en', 'fr'], 'fr fraco, en forte': ['en', 'fr'], 'es+fr': ['es', 'fr'], curinga: [], ja: [] };
const certa = (p, a) => { const e = espera(p); return e.lg || ordem[a].find(l => e.duas.includes(l)) || e.duas[0]; };
const veio = (r, lg) => lg === 'pt' ? r.s === 200 && r.q === '/' && r.l === null && r.cc === 'private, no-cache' : r.s === 302 && r.l === '/' + lg && /no-store/.test(r.cc) && !r.ck;
async function roda(g, xs) { const rs = await pede(xs); xs.forEach((x, i) => ok(g, x.n, x.certo(rs[i]), JSON.stringify(rs[i]))); return rs; }
try {
  ok('lista', '249 códigos', Object.keys(CLDR).length === 249);
  // 1. todos os países em todos os aparelhos, depois da abertura (na hora exata e depois) e pelo link secreto antes dela
  for (const [g, d, ck] of [['país x aparelho, na hora da abertura', 0], ['país x aparelho, dias depois', 5 * 864e5], ['link secreto, antes da abertura', -864e5, 'was_porta=' + K]])
    await roda(g, PAISES.flatMap(p => Object.keys(AL).flatMap(a => { const lg = certa(p, a); return ['GET', 'HEAD'].map(m => ({ n: p + ' ' + a + ' ' + m, m, pais: p, d, h: { ...N, 'accept-language': AL[a], ...(ck ? { cookie: ck } : {}) }, certo: r => ck ? (lg === 'pt' ? r.s === 200 && r.cc === 'private, no-store' : r.s === 302 && r.l === '/' + lg) : m === 'HEAD' && lg === 'pt' ? r.s === 200 : veio(r, lg) })); })));
  // 2. a escolha da pessoa vale em todos os países
  await roda('escolha no menu', PAISES.flatMap(p => ['pt', 'en', 'es', 'fr'].flatMap(c => ['en', 'pt'].map(a => ({ n: p + ' escolheu ' + c, pais: p, d: 1, h: { ...N, 'accept-language': AL[a], cookie: 'x=1; was_lg=' + c }, certo: r => veio(r, c) })))));
  await roda('cookie estragado', ['was_lg=', 'was_lg=de', 'was_lg=enx', 'xwas_lg=fr', 'was_lg=PT'].map(c => ({ n: c, pais: 'AR', d: 1, h: { ...N, 'accept-language': AL.en, cookie: c }, certo: r => veio(r, 'es') })));
  // 3. clique de dentro, script e pedido sem língua: nunca desviados, em nenhum país
  const dentro = { mesmo: { 'sec-fetch-site': 'same-origin' }, 'mesmo, com escolha': { 'sec-fetch-site': 'same-origin', cookie: 'was_lg=fr' }, referer: { 'sec-fetch-site': '', referer: W + '/en/library' }, script: { 'sec-fetch-mode': 'cors' }, 'sem língua': { 'accept-language': '' } };
  await roda('clique de dentro, script, sem língua', PAISES.flatMap(p => Object.entries(dentro).map(([n, x]) => ({ n: p + ' ' + n, pais: p, d: 1, h: Object.fromEntries(Object.entries({ ...N, 'accept-language': AL.en, ...x }).filter(z => z[1])), certo: r => veio(r, 'pt') }))));
  await roda('chegou de fora', PAISES.flatMap(p => [{ 'sec-fetch-site': 'cross-site', referer: 'https://www.google.com/' }, { 'sec-fetch-site': 'cross-site', referer: 'https://l.instagram.com/' }].map(x => ({ n: p + ' ' + x.referer, pais: p, d: 1, h: { ...N, 'accept-language': AL.ja, ...x }, certo: r => veio(r, certa(p, 'ja')) }))));
  // 4. robôs e prévias leem / em português, venham de onde vierem
  const RB = ['Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)', 'Mozilla/5.0 (compatible; Google-InspectionTool/1.0)', 'Mozilla/5.0 (compatible; bingbot/2.0)', 'Mozilla/5.0 (compatible; YandexBot/3.0)', 'DuckDuckBot/1.1', 'Mozilla/5.0 (compatible; OAI-SearchBot/1.0)', 'ChatGPT-User/1.0', 'PerplexityBot/1.0', 'Claude-User/1.0', 'WhatsApp/2.23', 'facebookexternalhit/1.1', 'TelegramBot (like TwitterBot)', 'Twitterbot/1.0', 'LinkedInBot/1.0', 'Slackbot-LinkExpanding 1.0', 'Discordbot/2.0'];
  await roda('robôs', PAISES.flatMap(p => RB.map(u => ({ n: p + ' ' + u, pais: p, d: 1, h: { 'user-agent': u, 'accept-language': 'en' }, certo: r => veio(r, 'pt') }))));
  await roda('gente que parece robô', ['Mozilla/5.0 (Linux; Android 14; CUBOT KINGKONG 9) AppleWebKit/537.36 Chrome/130.0.0.0 Mobile Safari/537.36', cr + ' Telegram-Android/11.3.3 (Samsung; Android 14; SDK 34; HIGH)', cr + ' Instagram 350.0', cr + ' [FBAN/FBIOS;FBAV/480.0]'].map(u => ({ n: u, pais: 'FR', d: 1, h: { ...N, 'user-agent': u, 'accept-language': AL.fr }, certo: r => veio(r, 'fr') })));
  // 5. só / desvia: /en, /es, /fr e as páginas de dentro abrem na língua do endereço, em todos os países (sem laço: o destino do desvio nunca desvia)
  const PG = ['/en', '/es', '/fr', '/library', '/fr/destinations/petra', '/es/library'];
  await roda('endereço com língua, sem laço', PAISES.flatMap(p => PG.flatMap(g => ['', 'was_lg=es'].map(ck => ({ n: p + ' ' + g + ' ' + ck, p: g, pais: p, d: 1, h: { ...N, 'accept-language': AL.de, ...(ck ? { cookie: ck } : {}) }, certo: r => r.s === 200 && r.l === null && r.q === g })))));
  // 6. cópia na borda: gente de 4 línguas misturada, pedido após pedido; ninguém recebe a página da outra
  const mist = []; for (let i = 0; i < 80; i++) for (const [p, lg] of [['BR', 'pt'], ['US', 'en'], ['MX', 'es'], ['FR', 'fr'], ['JP', 'en']]) mist.push({ n: p + i, pais: p, d: 1, h: { ...N, 'accept-language': AL.en }, certo: r => veio(r, lg) }, { n: p + ' /' + lg + i, p: lg === 'pt' ? '/library' : '/' + lg, pais: p, d: 1, h: { ...N, 'accept-language': AL.en }, certo: r => r.s === 200 && r.q === (lg === 'pt' ? '/library' : '/' + lg) });
  const rs = await roda('cópia na borda', mist); ok('cópia na borda', '/ veio da cópia guardada', rs.some(r => r.q === '/' && r.copia === 'guardada'));
  const enche = idas.filter(x => x[3] === 'GET' && !(x[2] || '').includes('was_porta')); ok('cópia na borda', 'para encher a cópia, o Webflow é lido sem língua nem cookie de quem pede', enche.length > 0 && enche.every(x => !x[1] && !x[2]), enche.find(x => x[1] || x[2]));
  await roda('campanha', [{ n: 'utm', p: '/?utm_source=ig', pais: 'FR', d: 1, h: { ...N, 'accept-language': AL.fr }, certo: r => r.l === '/fr?utm_source=ig' }]);
  // 7. antes da abertura, sem o link secreto: tudo igual ao porteiro de hoje, até o último milésimo, em todos os países
  await roda('teaser igual ao de hoje', PAISES.flatMap(p => [-864e5, -1].flatMap(d => ['pt', 'en', 'fr', 'de'].flatMap(a => ['', 'was_lg=pt', 'was_porta=errada'].flatMap(ck => ['/', '/en', '/?ensaio-lingua=FR'].map(g => ({ n: [p, d, a, ck, g].join(' '), p: g, velho: true, pais: p, d, h: { ...N, 'accept-language': AL[a], ...(ck ? { cookie: ck } : {}) }, certo: r => r.igual }))))))); 
  // 8. ensaio de outro país pelo link secreto
  await roda('ensaio pelo link secreto', PAISES.filter(Boolean).flatMap(p => [p, p.toLowerCase()].map(x => ({ n: x, p: '/?ensaio-lingua=' + x, pais: 'BR', d: -864e5, h: { ...N, 'accept-language': AL.pt, cookie: 'was_porta=' + K }, certo: r => { const lg = certa(p, 'pt'); return lg === 'pt' ? r.s === 200 && r.q === '/' : r.s === 302 && r.l === '/' + lg + '?ensaio-lingua=' + x; } }))));
} finally { await mf.dispose(); }
console.log(JSON.stringify(conta)); console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
