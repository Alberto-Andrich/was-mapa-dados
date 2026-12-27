// A história abre nas 4 línguas; Um Amigo na Fronteira segue desviado. Sem rede. Uso, na raiz: MF=/tmp/mf node ferramentas/arthur-iemen-2026-12-27/testes/porteiro.mjs <porteiro com o diff>
import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { createRequire } from 'node:module';
const { Miniflare, Response: R } = createRequire(path.join(path.resolve(process.env.MF || '/tmp/mf'), 'x.js'))('miniflare');
const src = fs.readFileSync(process.argv[2], 'utf8'), K = 'ensaio', W = 'https://www.worldadventuresociety.org', H = createHash('sha256').update(K).digest('hex');
const mods = [...new Set([...src.matchAll(/^import .* from '\.\/([^']+)'/gm)].map(m => m[1]))];
const cart = s => `<div class="w-dyn-item"><a href="/historias/${s}">${s}</a><p>texto ${s}</p></div>`, pag = b => `<html><head><title>x</title></head><body>${b}</body></html>`;
const LISTA = pag('<div class="w-dyn-list">' + ['nos-trilhos-da-vida', 'escoltado-no-iemen', 'um-amigo-na-fronteira'].map(cart).join('') + '</div>');
const mf = new Miniflare({ modules: [{ type: 'ESModule', path: 'index.js', contents: `import { porteiro, ABERTURA } from './porteiro.js'; export default { fetch(q, e, c) { return porteiro(q, new URL(q.url), ABERTURA + (q.headers.get('x-t') === 'depois' ? 1 : -864e5), c); } }` },
  { type: 'ESModule', path: 'porteiro.js', contents: src.replace(/const HASH = '[0-9a-f]{64}'/, `const HASH = '${H}'`) }, ...mods.map(x => ({ type: 'ESModule', path: x, contents: fs.readFileSync('worker/' + x, 'utf8') }))],
  compatibilityDate: '2026-08-01', outboundService: q => { const p = new URL(q.url).pathname; return new R(/autores|one-photo/.test(p) ? LISTA : /historias\/(escoltado|um-amigo)/.test(p) ? pag('<h1>historia</h1>') : '404', { status: /autores|one-photo|historias/.test(p) ? 200 : 404, headers: { 'content-type': 'text/html; charset=utf-8' } }); } });
let bom = 0, ruim = 0; const ok = (n, c, x = '') => { c ? bom++ : (ruim++, console.log('FALHOU', n, x)); };
try { for (const modo of ['link', 'depois']) for (const g of ['', '/en', '/es', '/fr']) {
  const pede = async p => { const r = await mf.dispatchFetch(W + g + p, { redirect: 'manual', headers: modo === 'depois' ? { 'x-t': 'depois' } : { cookie: 'was_porta=' + K } }); return { s: r.status, l: r.headers.get('location'), t: await r.text() }; };
  let r = await pede('/historias/escoltado-no-iemen'); ok(modo + g + ' Iêmen abre', r.s === 200 && r.t.includes('historia'), r.s + ' ' + r.l);
  r = await pede('/historias/um-amigo-na-fronteira'); ok(modo + g + ' Amigo desvia', r.s === 302 && r.l === g + '/world/one-photo-one-story', r.s + ' ' + r.l);
  for (const p of ['/world/one-photo-one-story', '/autores/arthur-simoes']) { r = await pede(p); ok(modo + g + p, r.s === 200 && r.t.includes('texto escoltado') && r.t.includes('texto nos-trilhos') && !r.t.includes('texto um-amigo'), r.s + ' ' + r.t.slice(0, 200)); }
} } finally { await mf.dispose(); }
console.log(`${bom} certos, ${ruim} falhas`); process.exit(ruim ? 1 : 0);
