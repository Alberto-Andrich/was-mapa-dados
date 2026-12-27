// MF=/tmp/mf node ferramentas/series/encontros/aprovados/molde/porteiro/teste.mjs   (na raiz; sem rede). MF: pasta com miniflare instalado.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const req = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js')), { Miniflare, Response } = req('miniflare');
const A = 'ferramentas/series/encontros/aprovados/';
const pg = '<html><head></head><body><header class="pg-avex-section"><h1>T</h1></header><footer></footer></body></html>';
const mf = new Miniflare({ modules: [{ type: 'ESModule', path: 'i.js', contents: `import { comCorpo } from './corpos.js'; export default { async fetch(q, e) { const u = new URL(q.url); const s = u.searchParams.get('s') || 200; return comCorpo(new Response(${JSON.stringify(pg)}, { status: +s, headers: { 'content-type': u.searchParams.get('t') || 'text/html; charset=utf-8' } }), u, { ASSETS: { fetch: r => globalThis.fetch(r) } }); } }` }, { type: 'ESModule', path: 'corpos.js', contents: fs.readFileSync(A + 'molde/porteiro/corpos.js', 'utf8') }], compatibilityDate: '2026-08-01',
  outboundService: async r => { const p = new URL(r.url).pathname.slice(1), f = [p, p.replace(/^v1\//, A + 'v1-novos/')].find(x => fs.existsSync(x)); return f ? new Response(fs.readFileSync(f, 'utf8')) : new Response('', { status: 404 }); } });
let ruim = 0; const ve = (n, ok) => { if (!ok) ruim++; console.log(ok ? 'ok   ' : 'FALHA', n); }, pega = async p => (await mf.dispatchFetch('https://www.worldadventuresociety.org' + p)).text();
const uma = h => h.split('id="was-encontros"').length === 2 && h.indexOf('</header>') < h.indexOf('was-encontros') && h.indexOf('was-encontros') < h.indexOf('<footer>');
for (const [l, e, g] of [['', 'As histórias', 'Uma balsa entre as ondas'], ['/en', 'The stories', 'A raft among the waves'], ['/es', 'Las historias', 'Una balsa entre las olas'], ['/fr', 'Les histoires', 'Un radeau entre les vagues']]) {
  let h = await pega(l + '/encounters'); ve((l || '/pt') + ' entrada', uma(h) && h.includes(e));
  h = await pega(l + '/encounters/goss-dinelli-southern-ocean/'); ve((l || '/pt') + ' história, com barra no fim', uma(h) && h.includes(g)); }
ve('história que não existe não muda', await pega('/encounters/nao-existe') === pg); ve('/encounters/a/b não muda', await pega('/encounters/a/b') === pg);
ve('outra série não muda', await pega('/survivors/tony-bullimore') === pg); ve('/constructor não quebra', await pega('/constructor') === pg); ve('404 não muda', await pega('/encounters?s=404') === pg); ve('JSON não muda', await pega('/encounters?t=application/json') === pg);
ve('a reportagem do fim do mundo continua', (await pega('/fr/world/where-is-the-end-of-the-world')).includes('was-fim-do-mundo'));
await mf.dispose(); console.log('falhou', ruim); process.exit(ruim ? 1 : 0);
