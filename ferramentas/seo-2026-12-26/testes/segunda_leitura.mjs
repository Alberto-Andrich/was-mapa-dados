// Segunda leitura (25/12/2026): porteiro de hoje contra o novo, pedido a pedido, em 5 horas ao redor da abertura. Sem rede.
// Uso, na raiz: MF=/tmp/mf node ferramentas/seo-2026-12-26/testes/segunda_leitura.mjs
// Só podem mudar: os robôs acrescentados na entrada do teaser, os 52 endereços antigos, a foto padrão em página sem foto, e a língua da entrada (depois da abertura, ou com o link secreto).
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const A = 'worker/porteiro.js', B = 'ferramentas/seo-2026-12-26/porteiro/porteiro.js', K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org';
const antes = fs.existsSync('ferramentas/seo-2026-12-26/porteiro/porteiro-antes.js') ? 'ferramentas/seo-2026-12-26/porteiro/porteiro-antes.js' : A;
const le = f => fs.readFileSync(f, 'utf8').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`);
const mods = [['velho.js', le(antes)], ['novo.js', le(B)], ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => [x, fs.readFileSync('worker/' + x, 'utf8')])];
const pg = (p, cab) => `<!doctype html><html><head><title>${p}</title>${cab}</head><body><nav><a href="/world/itineraries">r</a></nav><h1>${p}</h1><img src="x.jpg" alt="a"></body></html>`;
const FOTO = '<meta property="og:image" content="https://x/f.jpg"/>';
const mf = new Miniflare({ compatibilityDate: '2026-08-01', modules: [{ type: 'ESModule', path: 'index.js', contents: `import * as V from './velho.js'; import * as N from './novo.js';
export default { async fetch(q, e, c) { const { p, h, m, d, pais } = await q.json(); const f = async X => { const u = new URL(p, '${W}'), n = new Request(u, { method: m, headers: h, redirect: 'manual' }); Object.defineProperty(n, 'cf', { value: { country: pais } });
 try { const r = await X.porteiro(n, u, X.ABERTURA + d, { waitUntil() {} }); return { s: r.status, h: [...r.headers].filter(x => !['date', 'x-was-copia', 'cf-cache-status', 'age'].includes(x[0])).sort(), t: await r.text() }; } catch (x) { return { erro: String(x) }; } };
 if (d >= 0) await f(V); // a primeira visita enche a cópia da borda, que é a mesma para os dois
 return Response.json({ v: await f(V), n: await f(N), ab: [V.ABERTURA, N.ABERTURA] }); } }` }, ...mods.map(([p, contents]) => ({ type: 'ESModule', path: p, contents }))],
  outboundService: q => { const u = new URL(q.url); if (u.pathname === '/sitemap.xml') return new R('<urlset><url><loc>' + W + '/world</loc></url></urlset>', { headers: { 'content-type': 'application/xml' } }); return new R(pg(u.pathname, u.pathname.includes('sem-foto') ? '' : FOTO), { headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
const chrome = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36';
const UA = { pessoa: chrome, google: 'Mozilla/5.0 (compatible; Googlebot/2.1)', inspecao: 'Mozilla/5.0 (compatible; Google-InspectionTool/1.0)', claude: 'Claude-User/1.0', gpt: 'GPTBot/1.1', whats: 'WhatsApp/2.23', vazio: '' };
const CK = { nada: '', chave: 'was_porta=' + K, falsa: 'was_porta=errada', lingua: 'was_lg=es' };
const PS = ['/', '/en', '/es/', '/fr', '/?utm_source=x', '/?ensaio-lingua=FR', '/en?ensaio-lingua=FR', '/world', '/en/destinations/petra', '/sem-foto', '/fr/sem-foto', '/robots.txt', '/sitemap.xml', '/favicon.ico', '/porta/errada', '/porta/' + K, '/porta/sair', '/videos/7k', '/en/waslives/observando-baleias-parte-1', '/galerias/al-andrich-santorini', '/historias/caiaque-vs-lava', '/membership', '/temas/polo-sul', '/wp-login.php', '/.well-known/x', '/VIDEOS/7k', '/videos/a/b', '//videos/7k', '/search?query=x', '/en/%0d%0aLocation:x'];
let n = 0, ruim = 0; const mudou = {};
for (const d of [-864e5, -1000, -1, 0, 1000]) for (const p of PS) for (const [u, ua] of Object.entries(UA)) for (const [k, ck] of Object.entries(CK)) for (const m of ['GET', 'HEAD', 'POST']) for (const pais of ['BR', 'US']) {
  if (m === 'POST' && (u !== 'pessoa' || pais !== 'BR')) continue;
  const h = { 'accept-language': 'fr-FR,fr', ...(ua ? { 'user-agent': ua } : {}), ...(ck ? { cookie: ck } : {}) };
  const { v, n: o, ab } = await (await mf.dispatchFetch('http://t/', { method: 'POST', body: JSON.stringify({ p, h, m, d, pais }) })).json(); n++;
  const semChave = k !== 'chave';
  const certo = (c, porque) => { if (!c) { ruim++; if (ruim < 20) console.log('FALHOU', porque, { d, p, u, k, m, pais }, v.s, o.s, o.h && Object.fromEntries(o.h).location); } };
  certo(!o.erro && !v.erro, 'erro ' + o.erro); certo(ab[0] === ab[1] && ab[0] === Date.UTC(2026, 11, 31, 23, 59), 'hora da abertura');
  certo(d < 0 && semChave || !/hreflang/.test(o.t), 'hreflang apareceu'); // o teaser já tem o dele
  if (d < 0 && semChave) certo(!/<h1>\/(?!<)/.test(o.t) || p.startsWith('/.well-known'), 'página do portal antes da hora');
  if (JSON.stringify(v) === JSON.stringify(o)) continue;
  const velho = /^(\/en)?\/(videos\/7k|waslives|galerias\/al-andrich)/.test(p) && (d >= 0 || !semChave), robo = d < 0 && semChave && ['inspecao', 'claude'].includes(u) && /^\/(\?|$)/.test(p) && v.s === 302 && o.s === 200;
  const foto = p.includes('sem-foto') && v.s === 200 && o.s === 200 && o.t.replace(/<meta property="og:image" content="[^"]*mapa-capa-v2-og-1200.jpg">/, '') === v.t && JSON.stringify(v.h) === JSON.stringify(o.h), ens = p === '/?ensaio-lingua=FR' && d < 0 && !semChave;
  // a entrada: desvio 302 para uma das línguas, ou só o cabeçalho que impede o navegador de guardar a página /
  const semCc = h => JSON.stringify(h.filter(x => x[0] !== 'cache-control')), ent = /^\/(\?|$)/.test(p) && m !== 'POST' && (d >= 0 || !semChave) && v.s === 200 && (o.s === 302 ? /^\/(en|es|fr)(\?|$)/.test(Object.fromEntries(o.h).location) && /no-store/.test(Object.fromEntries(o.h)['cache-control']) : o.s === 200 && o.t === v.t && semCc(o.h) === semCc(v.h));
  const lava = /^(\/(en|es|fr))?\/historias\/caiaque-vs-lava(\/|\?|$)/.test(p); // 26/12, 13h13: a história voltou, por decisão do Alberto
  const q = lava ? 'Caiaque vs Lava voltou' : velho ? 'endereço antigo' : robo ? 'robô novo na entrada do teaser' : foto ? 'foto padrão' : ens ? 'ensaio de língua com o link secreto' : ent ? 'língua na entrada' : null; certo(q, 'mudança não prevista'); mudou[q] = (mudou[q] || 0) + 1;
}
await mf.dispose(); console.log('pedidos', n, '| mudaram, todas previstas:', JSON.stringify(mudou), '| falhas', ruim); process.exit(ruim ? 1 : 0);
