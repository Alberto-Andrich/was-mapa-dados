// Testa porteiro-novo.js num Worker de verdade (miniflare), sem rede. Uso, na raiz do repo: MF=/tmp/mf node ferramentas/perfis-lancamento-2026-12-26/testes/porteiro_teste.mjs [pasta de saída] [corpos.json]
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const D = process.argv[2] || 'ferramentas/perfis-lancamento-2026-12-26', CORPOS = process.argv[3] ? JSON.parse(fs.readFileSync(process.argv[3])) : {};
const K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org', novo = fs.readFileSync(D + '/porteiro-novo.js', 'utf8'), velho = fs.readFileSync('worker/porteiro.js', 'utf8');
const FORA = Object.fromEntries([...novo.match(/const PERFIS_FORA[\s\S]*?\}\)\);/)[0].matchAll(/'([^']+)': '([^']+)'/g)].map(m => [m[1], m[2]]));
const liga = c => new Miniflare({ modules: [{ type: 'ESModule', path: 'index.js', contents: `import { porteiro, ABERTURA, limpaSitemap, escondida } from './porteiro.js'; export default { fetch(q, e, c) { const u = new URL(q.url), h = q.headers;
    if (h.get('x-limpa')) return q.text().then(t => new Response(limpaSitemap(t))); if (h.get('x-esc')) return new Response(String(escondida(u.pathname)));
    const n = new Request(q); Object.defineProperty(n, 'cf', { value: { country: 'BR' } }); return porteiro(n, u, ABERTURA + (h.get('x-t') ? 1 : -864e5), c); } }` },
  { type: 'ESModule', path: 'porteiro.js', contents: c.replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`) }, ...['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'].map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  compatibilityDate: '2026-08-01', outboundService: q => { const p = new URL(q.url).pathname; return new R('<!doctype html><html><head><title>t</title></head><body><h1>x</h1>' + (CORPOS[p] || p) + '</body></html>', { headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
const N = liga(novo), V = liga(velho); let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, x)); };
const pede = async (mf, p, h) => { const r = await mf.dispatchFetch(W + p, { redirect: 'manual', headers: { 'accept-language': 'pt', 'user-agent': 'Mozilla/5.0 Chrome', ...h } }); return { s: r.status, l: r.headers.get('location'), t: await r.text() }; };
const dep = { 'x-t': '1' }, link = { cookie: 'was_porta=' + K }, lgs = ['', '/en', '/es', '/fr'];
try {
  for (const [k, d] of Object.entries(FORA)) for (const l of lgs) for (const f of ['', '/', '?a=1']) for (const [n, h] of [['aberto', dep], ['link', link]]) { const r = await pede(N, l + '/' + k + f, h); ok(n + ' ' + l + '/' + k + f, r.s === 302 && r.l === l + d, r.s + ' ' + r.l); }
  for (const d of new Set(Object.values(FORA))) for (const l of lgs) { const r = await pede(N, l + d, dep); ok('o destino abre ' + l + d, r.s === 200, r.s + ' ' + r.l); }
  // nenhuma outra página muda de resposta
  const itens = JSON.parse(fs.readFileSync('v1/busca/indice.json')).itens.map(x => x.p), todos = itens.flatMap(p => lgs.map(l => l + (p === '/' && l ? '' : p))); let iguais = 0, novos = 0; const antes = velho.match(/const PERFIS_FORA[\s\S]*?\}\)\);/), VOLTAM = new Set(antes ? [...antes[0].matchAll(/'([^']+)': '/g)].map(m => m[1]).filter(k => !(k in FORA)) : []);
  for (const p of todos) { const a = await (await V.dispatchFetch(W + p, { headers: { 'x-esc': '1' } })).text(), b = await (await N.dispatchFetch(W + p, { headers: { 'x-esc': '1' } })).text(), f = p.replace(/^\/(en|es|fr)(?=\/)/, '').slice(1) in FORA; if (f) { ok('sai do mapa ' + p, b === 'true'); novos += a !== b; } else if (VOLTAM.has(p.replace(/^\/(en|es|fr)(?=\/)/, '').slice(1))) { ok('volta ' + p, b === 'false'); novos--; } else { ok('não muda ' + p, a === b); iguais += a === b; } }
  for (const p of itens.filter(p => /^\/(aventureiros-e-exploradores|explorers|staff|autores)\//.test(p) && !(p.slice(1) in FORA) && !VOLTAM.has(p.slice(1)) && !CORPOS[p])) { const a = await pede(V, p, dep), b = await pede(N, p, dep); ok('igual ' + p, a.s === b.s && a.l === b.l && a.t === b.t); }
  const sm = '<urlset>' + todos.map(p => '<url><loc>' + W + p + '</loc></url>').join('') + '</urlset>', limpa = async mf => (await (await mf.dispatchFetch(W + '/', { method: 'POST', body: sm, headers: { 'x-limpa': '1' } })).text()).match(/<loc>/g).length;
  const a = await limpa(V), b = await limpa(N); ok('mapa do site: saem só eles', a - b === novos, a + ' -> ' + b);
  // páginas reais que têm cartão ou link para os escondidos
  let cart = 0; const conta = t => (t.match(/ds-card-link/g) || []).length;
  for (const p of Object.keys(CORPOS)) for (const h of [dep, link]) { const x = await pede(V, p, h), y = await pede(N, p, h); if (p.replace(/^\/(en|es|fr)(?=\/)/, '').slice(1) in FORA) continue;
    const sobra = Object.keys(FORA).filter(k => new RegExp('href=.?[^>]{0,60}/' + k + '["\'/?# >]').test(y.t)); ok('sem link em ' + p, !sobra.length, sobra); ok('tinha link em ' + p, Object.keys(FORA).some(k => CORPOS[p].includes('/' + k))); cart += conta(x.t) - conta(y.t); ok('o resto da página fica ' + p, y.t.includes('</html>') && y.t.length > x.t.length * .8, y.t.length + '/' + x.t.length); }
  console.log(JSON.stringify({ certos: bom, falhas: ruim, escondidos: Object.keys(FORA).length, 'páginas que não mudam': iguais, 'páginas reais lidas': Object.keys(CORPOS).length, 'cartões tirados (2 modos)': cart }));
} finally { await N.dispose(); await V.dispose(); }
process.exit(ruim ? 1 : 0);
