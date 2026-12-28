// MF=/tmp/mf node ferramentas/series/duelos/estrutura/porteiro/teste.mjs   (na raiz; sem rede). MF: pasta com miniflare. PG: pasta das páginas montadas.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const req = createRequire(path.join(path.resolve(process.env.MF || '.'), 'x.js')), { Miniflare, Response } = req('miniflare');
const A = 'ferramentas/series/duelos/estrutura/', PG = process.env.PG || A + 'teste/saida/', D = process.env.DUELO || 'teste-haeckel-maclay';
const pg = '<html><head></head><body><header class="pg-avex-section"><h1>T</h1></header><section id="casos">x</section><div class="corpo w-richtext"><p>caso</p></div><footer></footer></body></html>';
const mf = new Miniflare({ modules: [{ type: 'ESModule', path: 'i.js', contents: `import { comCorpo } from './corpos.js'; export default { async fetch(q, e) { const u = new URL(q.url); return comCorpo(new Response(${JSON.stringify(pg)}, { status: +(u.searchParams.get('s') || 200), headers: { 'content-type': u.searchParams.get('t') || 'text/html; charset=utf-8' } }), u, { ASSETS: { fetch: r => globalThis.fetch(r) } }); } }` }, { type: 'ESModule', path: 'corpos.js', contents: fs.readFileSync(A + 'porteiro/corpos.js', 'utf8') }], compatibilityDate: '2026-08-01',
  outboundService: async r => { const p = new URL(r.url).pathname.slice(1), f = [p.replace('v1/series/duelos/', PG + '/'), p].find(x => fs.existsSync(x)); return f ? new Response(fs.readFileSync(f, 'utf8')) : new Response('', { status: 404 }); } });
let ruim = 0; const ve = (n, ok) => { if (!ok) ruim++; console.log(ok ? 'ok   ' : 'FALHA', n); }, pega = async p => (await mf.dispatchFetch('https://www.worldadventuresociety.org' + p)).text();
const depois = (h, id, de) => h.split('id="' + id + '"').length === 2 && h.indexOf(de) < h.indexOf('id="' + id) && h.indexOf('id="' + id) < h.indexOf('<footer>');
for (const [l, g] of [['', 'Os duelos'], ['/en', 'The duels'], ['/es', 'Los duelos'], ['/fr', 'Les duels']]) {
  let h = await pega(l + '/duel-of-ideas'); ve((l || '/pt') + ' entrada', depois(h, 'was-duelos', '</header>') && h.includes(g));
  h = await pega(l + '/duel-of-ideas/' + D + '/'); ve((l || '/pt') + ' duelo, com barra no fim', depois(h, 'was-duelos', '</header>') && h.includes('du-lados'));
  h = await pega(l + '/court-of-history'); ve((l || '/pt') + ' entrada do Tribunal, depois da lista', depois(h, 'was-duelos-volta', '>x</section>') && h.indexOf('was-duelos-volta') < h.indexOf('w-richtext'));
  h = await pega(l + '/court-of-history/peary-cook-north-pole'); ve((l || '/pt') + ' caso do Tribunal, depois do texto', depois(h, 'was-duelos-volta', '<p>caso</p></div>') && h.includes('href="' + l + '/duel-of-ideas')); }
ve('Encontros continua', depois(await pega('/es/encounters/goss-dinelli-southern-ocean'), 'was-encontros', '</header>')); ve('fim do mundo continua', (await pega('/fr/world/where-is-the-end-of-the-world')).includes('was-fim-do-mundo'));
for (const p of ['/duel-of-ideas/nao-existe', '/court-of-history/nao-existe', '/duel-of-ideas/a/b', '/survivors/tony-bullimore', '/constructor', '/duel-of-ideas?s=404', '/duel-of-ideas?t=application/json']) ve(p + ' não muda', await pega(p) === pg);
await mf.dispose(); console.log('falhou', ruim); process.exit(ruim ? 1 : 0);
