// Testes do RSS num Worker de verdade (miniflare), sem rede. Roda DENTRO da cópia feita por copia.sh:  cd /tmp/rss-copia && MF=/tmp/mf node <repo>/ferramentas/rss-2026-12-26/testes/rss_teste.mjs /tmp/rss-saida
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js'))('miniflare');
const SAIDA = process.argv[2] || '/tmp/rss-saida'; fs.mkdirSync(SAIDA, { recursive: true });
const K = 'ensaio', H = createHash('sha256').update(K).digest('hex'), W = 'https://www.worldadventuresociety.org', LG = ['pt', 'en', 'es', 'fr'], pre = l => l === 'pt' ? '' : '/' + l;
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, String(x).slice(0, 300))); };
const { default: dados } = await import(pathToFileURL(path.resolve('worker/rss-dados.js')).href), le = f => fs.readFileSync('worker/' + f, 'utf8');
const nomes = ['teaser-html.js', 'robots.js', 'alts.js', 'alts-destinos.js'], idas = [];
function liga({ tira = '', d = null } = {}) {
  let p = le('porteiro.js').replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`); if (tira) p = p.replace("const RETIDAS = '", "const RETIDAS = '" + tira + "|");
  return new Miniflare({ modules: [
    { type: 'ESModule', path: 'entra.js', contents: `import { porteiro, ABERTURA } from './porteiro.js'; import * as rss from './rss.js'; export default { fetch(q, e, c) { const n = new Request(q), t = Number(q.headers.get('x-t')), s = q.headers.get('x-sem'); n.headers.delete('x-t'); n.headers.delete('x-sem'); return porteiro(n, new URL(q.url), ABERTURA + t, c, s ? undefined : rss); } }` },
    { type: 'ESModule', path: 'porteiro.js', contents: p }, { type: 'ESModule', path: 'rss.js', contents: le('rss.js') }, { type: 'ESModule', path: 'rss-dados.js', contents: d ? 'export default ' + JSON.stringify(d) : le('rss-dados.js') },
    ...nomes.map(x => ({ type: 'ESModule', path: x, contents: le(x) }))], compatibilityDate: '2026-08-01',
    outboundService: q => { const u = new URL(q.url); idas.push(u.pathname); return new R('<!doctype html><html><head><title>t</title>' + (u.pathname === '/com-feed' ? '<link href="' + W + '/films/rss.xml" rel="alternate" type="application/rss+xml" title="velho"/>' : '') + '</head><body><h1>x</h1></body></html>', { headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
}
const cliente = mf => async (p, o = {}) => { const r = await mf.dispatchFetch((o.casa || W) + p, { redirect: 'manual', method: o.m || 'GET', headers: { 'x-t': String(o.t ?? 1), 'accept-language': 'pt', ...(o.sem ? { 'x-sem': '1' } : {}), ...o.h } }); return { s: r.status, h: r.headers, l: r.headers.get('location'), t: await r.text() }; };
const link = { t: -864e5, h: { cookie: 'was_porta=' + K } };

let mf = liga(), pede = cliente(mf);
try {
  const guids = {};
  for (const l of LG) { const f = pre(l) + '/rss.xml'; idas.length = 0;
    // antes da abertura: igual a qualquer outra página, para todos, inclusive robôs
    for (const t of [-864e5 * 5, -6e4, -1]) for (const ua of ['Mozilla/5.0', 'Googlebot/2.1', 'Feedly/1.0', 'GPTBot/1.0']) for (const m of ['GET', 'HEAD']) { const r = await pede(f, { t, m, h: { 'user-agent': ua } }); ok('antes: desvia ' + f, r.s === 302 && r.l === (pre(l) || '/') && !/<item/.test(r.t) && !r.h.get('etag'), r.s + ' ' + r.l); }
    // depois
    let r = await pede(f, { t: 0 }); ok('depois: abre no minuto certo ' + f, r.s === 200 && r.h.get('content-type') === 'application/rss+xml; charset=utf-8' && /public, max-age=1800/.test(r.h.get('cache-control')) && !r.h.get('x-robots-tag'), r.s); fs.writeFileSync(SAIDA + '/' + l + '.xml', r.t);
    ok('até 40 itens', (r.t.match(/<item>/g) || []).length === dados.itens.length && dados.itens.length <= 40); guids[l] = [...r.t.matchAll(/<guid isPermaLink="true">([^<]+)/g)].map(m => m[1]);
    const tag = r.h.get('etag'); let z = await pede(f, { h: { 'if-none-match': 'W/' + tag } }); ok('304 sem corpo', z.s === 304 && !z.t && z.h.get('etag') === tag); z = await pede(f, { h: { 'if-none-match': '"outra"' } }); ok('etiqueta velha baixa de novo', z.s === 200);
    z = await pede(f + '?x=1', {}); ok('parâmetro não muda nada', z.s === 200 && z.t === r.t); z = await pede(f, { m: 'HEAD' }); ok('HEAD', z.s === 200 && !z.t); z = await pede(f, { m: 'POST' }); ok('POST recusado', z.s === 405);
    for (const ua of ['GPTBot/1.1', 'ClaudeBot/1.0', 'CCBot/2.0', 'AhrefsBot/7']) { z = await pede(f, { h: { 'user-agent': ua } }); ok('treino de IA e SEO: 403 ' + ua, z.s === 403); } for (const ua of ['Googlebot/2.1', 'bingbot/2.0', 'Feedly/1.0', 'OAI-SearchBot/1.0']) { z = await pede(f, { h: { 'user-agent': ua } }); ok('passa ' + ua, z.s === 200); }
    z = await pede(f, { casa: 'https://worldadventuresociety.org' }); ok('sem www', z.s === 301 && z.l === W + f);
    z = await pede(f, link); ok('ensaio pelo link secreto', z.s === 200 && z.t === r.t && /no-store/.test(z.h.get('cache-control')) && /noindex/.test(z.h.get('x-robots-tag')));
    for (const v of ['/historias/rss.xml', '/films/rss.xml', '/a/b/rss.xml', '/feed', '/feed/', '/rss', '/atom.xml', '/feed.xml', '/rss.xml/']) { z = await pede(pre(l) + v); ok('RSS antigo vai para o novo ' + v, z.s === 301 && z.l === f, z.s + ' ' + z.l); z = await pede(pre(l) + v, { t: -1 }); ok('RSS antigo antes da abertura', z.s === 302 && z.l === (pre(l) || '/')); }
    ok('nada disso foi ao Webflow', idas.length === 0, idas);
    // etiqueta nas páginas
    for (const p of ['/pagina', '/com-feed', '/en-algo']) { z = await pede((p === '/com-feed' ? '' : pre(l)) + p, {}); const e = z.t.match(/<link[^>]*rss\+xml[^>]*>/g) || []; ok('uma etiqueta, na língua ' + p, e.length === 1 && e[0].includes('href="' + W + (p === '/com-feed' ? '' : pre(l)) + '/rss.xml"'), e); }
    z = await pede(pre(l) + '/pagina', { t: -1 }); ok('antes: sem etiqueta', !/rss\+xml/.test(z.t)); if (l !== 'pt') { z = await pede('/' + l, { t: -1 }); ok('teaser sem etiqueta', z.s === 200 && !/rss\+xml/.test(z.t)); }
    z = await pede(pre(l) + '/pagina', { sem: 1 }); ok('sem o módulo: nenhuma etiqueta', !/rss\+xml/.test(z.t));
  }
  ok('as 4 línguas têm os mesmos itens', LG.every(l => guids[l].map(g => g.slice((W + pre(l)).length)).join() === guids.pt.map(g => g.slice(W.length)).join()));
  // cada link passa pelo porteiro depois da abertura
  const indice = new Map(JSON.parse(fs.readFileSync('v1/busca/indice.json')).itens.map(i => [i.p, i]));
  for (const l of LG) for (const g of guids[l]) { const p = g.slice(W.length), r = await pede(p, { t: 1 }); ok('link aberto ' + p, r.s === 200 && !r.h.get('x-robots-tag') && !/noindex/.test(r.t), r.s + ' ' + r.l); const i = indice.get(p.slice(pre(l).length)); ok('existe nas 4 línguas ' + p, i && LG.every(k => i.l[k])); }
  for (const i of dados.itens) { ok('data', !isNaN(new Date(i.d)) && new Date(i.d) <= new Date(dados.gerado), i.d); if (i.i) { const f = decodeURIComponent(new URL(i.i[0]).pathname.slice(1)); ok('foto existe com o tamanho certo ' + f, fs.statSync(f).size === i.i[1]); } }
  let e = await pede('/feed-do-mundo'); ok('endereço parecido segue normal', e.s === 200); e = await pede('/rss-antigo'); ok('endereço parecido segue normal 2', e.s === 200);
} finally { await mf.dispose(); }

// escondida depois de gerado: some na hora, sem gerar de novo. E letras difíceis.
const base = dados.itens[0], ruins = 'A & B <i>"x"</i> ]]> &amp; ’ “ł” 日本 🐋 \u0007\ud83d fim';
const d2 = { gerado: dados.gerado, itens: [{ ...base, p: '/historias/segredo' }, { ...base, p: '/world/huni-kuin' }, { ...base, p: '/staff/adson-lins' }, { ...base, p: '/films/dificil', l: Object.fromEntries(LG.map(l => [l, [ruins, ruins]])), i: null }] };
mf = liga({ tira: 'segredo', d: d2 }); pede = cliente(mf);
try { for (const l of LG) { const r = await pede(pre(l) + '/rss.xml'); ok('escondidas somem', (r.t.match(/<item>/g) || []).length === 1 && !/segredo|huni|staff/.test(r.t)); fs.writeFileSync(SAIDA + '/dificil-' + l + '.xml', r.t); } } finally { await mf.dispose(); }
mf = liga({ d: { gerado: dados.gerado, itens: [] } }); pede = cliente(mf);
try { idas.length = 0; const r = await pede('/pagina'); ok('sem itens: sem etiqueta', !/rss\+xml/.test(r.t)); await pede('/rss.xml'); ok('sem itens: segue para o site', idas.includes('/rss.xml')); } finally { await mf.dispose(); }
console.log('ok', bom, 'falhas', ruim); process.exit(ruim ? 1 : 0);
